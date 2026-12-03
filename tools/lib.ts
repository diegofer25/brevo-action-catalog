// Shared paths, the capture-record contract, and redaction.
// Redaction is the trust boundary of this repo: secrets are replaced when a capture is WRITTEN,
// so neither the log nor any agent that reads it ever holds a password, cookie or token.
import { createHash, randomBytes } from 'node:crypto'
import { appendFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'

export const ROOT = fileURLToPath(new URL('..', import.meta.url))
export const AUTH = process.env.AUTH_DIR || join(ROOT, '.auth') // AUTH_DIR: tests point this at a temp dir
export const CAPS = join(ROOT, 'captures')
export const LOG = join(CAPS, 'log.jsonl')
export const STATE = join(AUTH, 'state.json')
export const CDP = process.env.CDP_URL || 'http://127.0.0.1:9222'
// The only product-specific line of the capture tooling: which hosts count as "the product".
export const FIRST_PARTY = /(^|\.)(brevo\.com|sendinblue\.com|sibforms\.com|brevo\.co)$/

/** One line of captures/log.jsonl. `http` is an exchange; the other types give it context. */
export interface Capture {
  id: string // c000123, monotonic across recorder runs
  ts: string
  type: 'http' | 'ws' | 'nav' | 'page' | 'page_close' | 'mark' | 'start' | 'stop' | 'error'
  page?: string | null // tab that issued it, e.g. r2p5 (recorder run 2, 5th tab)
  kind?: string // Playwright resource type: xhr, fetch, document, ...
  method?: string
  url?: string
  status?: number
  failed?: string
  req_headers?: Record<string, string>
  req_body?: unknown
  req_body_via?: 'page-shim' // body came from the in-page shim (Chrome's protocol had none)
  res_headers?: Record<string, string>
  res_body?: unknown
  res_body_unavailable?: boolean
  session?: string // mark: which explorer session
  label?: string // mark: what it is about to do
  dir?: 'in' | 'out' // ws
  data?: unknown // ws
  run?: string
  message?: string
}

mkdirSync(AUTH, { recursive: true, mode: 0o700 })
mkdirSync(CAPS, { recursive: true })

const saltFile = join(AUTH, 'salt')
if (!existsSync(saltFile)) writeFileSync(saltFile, randomBytes(16).toString('hex'), { mode: 0o600 })
const SALT = readFileSync(saltFile, 'utf8')

// Taint map: secret value -> stable placeholder. One token keeps one name everywhere it shows
// up, so "this request header came from that response field" stays traceable without the token.
const taintFile = join(AUTH, 'taint.jsonl')
const taint = new Map<string, string>(existsSync(taintFile)
  ? readFileSync(taintFile, 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l) as [string, string]) : [])

export function fp(value: unknown, kind = 'secret'): string {
  const v = String(value)
  // too short to be a credential worth tracing; URLs (referrer-type cookies) are masked but never
  // tainted, or the taint map would rewrite that URL everywhere else
  if (v.length < 12 || /^https?(:|%3A)/i.test(v)) return v ? `«${kind}»` : ''
  if (!taint.has(v)) {
    const ph = `«${kind}:${createHash('sha256').update(SALT + v).digest('hex').slice(0, 8)}»`
    taint.set(v, ph)
    appendFileSync(taintFile, JSON.stringify([v, ph]) + '\n', { mode: 0o600 })
  }
  return taint.get(v)!
}

const PASSWORD_KEY = /pass(word|wd)?|^pwd$/i
const SECRET_KEY = /pass(word|wd)?|^pwd$|secret|token|jwt|(api|smtp|access|private|secret)[-_]?key|^authorization$|^cookie$|session[-_]?id|^sid$|csrf|xsrf|^otp$|(verification|auth)[-_]?code|signature|credential/i
const SECRET_HEADER = /token|csrf|xsrf|secret|session|api-?key|signature|^x-auth/i
const TOKEN_SHAPES: [RegExp, string][] = [
  [/eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{4,}/g, 'jwt'],
  [/x(?:keysib|smtpsib)-[A-Za-z0-9-]{20,}/g, 'apikey'],
]

const byKey = (key: string, value: string): string =>
  PASSWORD_KEY.test(key) ? '«password»' // never fingerprinted: low entropy
    : SECRET_KEY.test(key) ? fp(value) : scrub(value)

/** Free text: mask token-shaped strings and every value already known to be secret. */
export function scrub(text: string): string {
  if (text.length < 12) return text
  for (const [re, kind] of TOKEN_SHAPES) text = text.replace(re, m => fp(m, kind))
  for (const [value, ph] of taint) if (value.length >= 16 && text.includes(value)) text = text.replaceAll(value, ph)
  return text
}

function walk(v: unknown, key = ''): unknown {
  if (typeof v === 'string') return byKey(key, v)
  if (Array.isArray(v)) return v.map(x => walk(x, key))
  if (v && typeof v === 'object') return Object.fromEntries(Object.entries(v).map(([k, x]) => [k, walk(x, k)]))
  return v
}

const redactPairs = (qs: string): string =>
  new URLSearchParams([...new URLSearchParams(qs)].map(([k, v]) => [k, byKey(k, v)]))
    .toString().replaceAll('%C2%AB', '«').replaceAll('%C2%BB', '»')

// multipart/form-data: redact by field name, same rules as JSON keys
const redactMultipart = (text: string): string =>
  scrub(text.replace(/(name="([^"]+)"[^\r\n]*\r?\n(?:[^\r\n]+\r?\n)*\r?\n)([^\r\n]*)/g,
    (_m, head: string, name: string, value: string) => head + byKey(name, value)))

export function redactUrl(url: string): string {
  if (url.startsWith('data:')) return url.slice(0, 48) + '…'
  const q = url.indexOf('?')
  if (q < 0) return scrub(url)
  const h = url.indexOf('#', q)
  return scrub(url.slice(0, q)) + '?' + redactPairs(url.slice(q + 1, h < 0 ? undefined : h)) + (h < 0 ? '' : scrub(url.slice(h)))
}

/** Returns a parsed object for JSON bodies (handy for jq) and a string otherwise. */
export function redactBody(text: string | null | undefined, ctype = ''): unknown {
  if (text == null) return null
  if (/json/i.test(ctype) || /^\s*[[{]/.test(text)) { try { return walk(JSON.parse(text)) } catch { /* not JSON after all */ } }
  if (/x-www-form-urlencoded/i.test(ctype)) return redactPairs(text)
  if (/multipart\/form-data/i.test(ctype)) return redactMultipart(text)
  return scrub(text)
}

const cookiePair = (c: string): string => { const i = c.indexOf('='); return i < 0 ? c : c.slice(0, i + 1) + fp(c.slice(i + 1), 'cookie') }

export function redactHeaders(headers: Record<string, string>): Record<string, string> {
  const out: Record<string, string> = {}
  for (const [name, v] of Object.entries(headers)) {
    const k = name.toLowerCase()
    if (k === 'cookie') out[k] = v.split(/;\s*/).map(cookiePair).join('; ')
    else if (k === 'set-cookie') out[k] = v.split('\n').map(c => { const [nv = '', ...attrs] = c.split(/;\s*/); return [cookiePair(nv), ...attrs].join('; ') }).join('\n')
    else if (k === 'authorization' || k === 'proxy-authorization') { const [scheme, ...rest] = v.split(' '); out[k] = rest.length ? `${scheme} ${fp(rest.join(' '), 'token')}` : fp(v, 'token') }
    else if (SECRET_HEADER.test(k)) out[k] = fp(v, 'token')
    else if (k === 'referer' || k === 'location') out[k] = redactUrl(v)
    else out[k] = scrub(v)
  }
  return out
}

/** /contacts/123/lists/9f8e... -> /contacts/{id}/lists/{hash}: one line per endpoint, not per call. */
export function templatePath(pathname: string): string {
  return pathname.split('/').map(s =>
    /^\d+$/.test(s) ? '{id}'
      : /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(s) ? '{uuid}'
        : /^[0-9a-f]{16,}$/i.test(s) ? '{hash}'
          : /^[^@\s]+(@|%40)[^@\s]+\.[a-z]{2,}$/i.test(s) ? '{email}'
            : s).join('/')
}

export function readLog(): Capture[] {
  if (!existsSync(LOG)) return []
  const buf = readFileSync(LOG) // as bytes: a long session passes V8's 512 MB string limit
  const out: Capture[] = []
  for (let i = 0; i < buf.length;) {
    let j = buf.indexOf(10, i)
    if (j < 0) j = buf.length
    if (j > i) out.push(JSON.parse(buf.toString('utf8', i, j)) as Capture)
    i = j + 1
  }
  return out
}
