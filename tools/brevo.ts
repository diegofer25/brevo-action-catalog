// Agent-facing CLI over the action catalog.
//   brevo search <words...>             rank actions by keyword (id, name, area, description)
//   brevo describe <id>                 full action record: inputs, request template, evidence, status
//   brevo run <id> [json] [--dry-run] [--yes]
//                                       execute; prints {ok,status,data,extracted} as JSON
//   brevo session                       is the browser session alive (private actions need it)
// Public actions call api.brevo.com/v3 with BREVO_API_KEY (from the vault / env / .env); the few
// capabilities only Brevo's official MCP server offers go there with BREVO_MCP_API_KEY.
// Private actions run as fetch() inside a tab of the signed-in session Chrome, from the origin the
// web app itself uses. Brevo revokes a session whose cookie shows up from another client (observed
// 2026-12-02), so private calls never leave the browser's own network stack.
import { appendFileSync, readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs'
import { basename, extname, join } from 'node:path'
import { chromium } from 'playwright'
import type { Page } from 'playwright'
import { CAPS, CDP, ROOT, redactBody, redactUrl } from './lib.ts'
import { MCP_URL, mcpCall } from './mcp.ts'

export interface Action {
  id: string
  name: string
  area: string
  description?: string
  kind: 'read' | 'write' | 'destructive' | 'sends_messages' | 'billing' | 'account_security' | 'integration'
  visibility: 'public' | 'private'
  inputs?: { type: 'object', properties?: Record<string, any>, required?: string[] }
  request: {
    transport: 'public_api' | 'browser_session' | 'mcp'
    tool?: string // mcp: tool name on Brevo's official MCP server; the inputs are its arguments
    method: string
    url: string // {name} path placeholders are filled from inputs
    query?: Record<string, unknown> // "{{name}}" placeholders; keys whose value resolves to undefined are dropped
    headers?: Record<string, string>
    body?: unknown // same placeholder rules as query
    bodyType?: 'json' | 'form' | 'multipart' // default json; form = urlencoded; multipart: body is a flat field map
    files?: Record<string, string> // multipart only: form field -> name of the input holding a local file path
    origin?: string // browser_session: page origin the web app sends this from (a full page URL when the bare origin redirects)
  }
  output?: Record<string, string> // name -> dotted path into the response body, e.g. "id" or "data.0.id"
  // evidence ladder, weakest first: inferred (seen in code/docs only) < documented (public spec) <
  // captured (observed in UI traffic) < replayed (re-executed with new inputs by the explorer) <
  // verified (a fresh agent executed it from the catalog alone)
  status: 'inferred' | 'documented' | 'captured' | 'replayed' | 'verified'
  public_equivalent?: string | null // operationId of the public API operation doing the same thing
  evidence?: Record<string, unknown>
  notes?: string
}

// The catalog is every catalog/<surface>/*.json: explorers each own a file. catalog/catalog.json is the
// same content merged into one file by tools/build_catalog.py, for consumers that want a single read.
const CATALOG = process.env.BREVO_CATALOG || join(ROOT, 'catalog')
const PUBLIC_BASE = 'https://api.brevo.com/v3'
const LADDER = ['inferred', 'documented', 'captured', 'replayed', 'verified']
export const GUARDED = new Set(['billing', 'account_security', 'destructive', 'sends_messages'])
const RUNS = join(CAPS, 'runs.jsonl')

export function loadCatalog(dir = CATALOG): Action[] {
  const files = statSync(dir).isFile() ? [dir] : readdirSync(dir, { recursive: true, encoding: 'utf8' })
    .filter(f => f.endsWith('.json') && f.split('/').length === 2).map(f => join(dir, f))
  const seen = new Map<string, Action>()
  for (const f of files.sort()) {
    const data = JSON.parse(readFileSync(f, 'utf8'))
    if (Array.isArray(data)) for (const a of data) if (a?.id && a.request) seen.set(a.id, a)
  }
  return [...seen.values()]
}

// "{{x}}" alone -> the raw input value (keeps numbers/objects); inside text -> interpolated
export function fill(t: unknown, input: Record<string, unknown>): unknown {
  if (typeof t === 'string') {
    const whole = t.match(/^\{\{(\w+)\}\}$/)
    if (whole) return input[whole[1]!]
    return t.replace(/\{\{(\w+)\}\}/g, (_m, k: string) => input[k] === undefined ? '' : String(input[k]))
  }
  if (Array.isArray(t)) return t.map(x => fill(x, input)).filter(x => x !== undefined)
  if (t && typeof t === 'object') {
    const key = (k: string) => k.replace(/\{\{(\w+)\}\}/g, (_m, n: string) => input[n] === undefined ? '' : String(input[n]))
    return Object.fromEntries(Object.entries(t).map(([k, v]) => [key(k), fill(v, input)]).filter(([, v]) => v !== undefined))
  }
  return t
}

export function resolve(a: Action, input: Record<string, unknown>) {
  const missing = (a.inputs?.required ?? []).filter(k => input[k] === undefined)
  if (missing.length) throw new Error(`missing required input(s): ${missing.join(', ')} (see: brevo describe ${a.id})`)
  let url = a.request.url.replace(/\{(\w+)\}/g, (_m, k: string) => {
    if (input[k] === undefined) throw new Error(`missing path input: ${k}`)
    return encodeURIComponent(String(input[k]))
  })
  if (url.startsWith('/')) url = PUBLIC_BASE + url
  const query = fill(a.request.query ?? {}, input) as Record<string, unknown>
  const qs = new URLSearchParams()
  for (const [k, v] of Object.entries(query)) {
    for (const item of Array.isArray(v) ? v : [v]) qs.append(k, typeof item === 'object' ? JSON.stringify(item) : String(item))
  }
  if ([...qs].length) url += (url.includes('?') ? '&' : '?') + qs
  const body = a.request.body === undefined ? undefined : fill(a.request.body, input)
  const files = Object.entries(a.request.files ?? {}).map(([field, k]) => {
    const path = input[k]
    if (typeof path !== 'string') throw new Error(`input ${k} must be a local file path`)
    return { field, name: basename(path), type: MIME[extname(path).toLowerCase()] ?? 'application/octet-stream', b64: readFileSync(path).toString('base64') }
  })
  return { method: a.request.method.toUpperCase(), url, headers: a.request.headers ?? {}, body, bodyType: a.request.bodyType ?? 'json', files }
}

const MIME: Record<string, string> = {
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.gif': 'image/gif', '.webp': 'image/webp', '.svg': 'image/svg+xml',
  '.pdf': 'application/pdf', '.csv': 'text/csv', '.txt': 'text/plain', '.html': 'text/html', '.json': 'application/json',
  '.woff': 'font/woff', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.otf': 'font/otf',
}
// a response that is not text comes back as { binary, contentType, bytes, base64 }; the CLI writes it with --out
const TEXTUAL = 'json|text|xml|javascript|html|csv|urlencoded'

export const pick = (data: unknown, path: string): unknown =>
  path.split('.').reduce<any>((v, k) => v == null ? undefined : v[k], data)

type Req = ReturnType<typeof resolve>
type Res = { status: number, data: unknown }

async function viaApiKey(r: Req): Promise<Res> {
  try { process.loadEnvFile(join(ROOT, '.env')) } catch { /* the vault may inject env vars instead */ }
  const key = process.env.BREVO_API_KEY
  if (!key) throw new Error('BREVO_API_KEY is not set (vault, env var, or .env)')
  let body: string | FormData | undefined
  if (r.bodyType === 'multipart') { // fetch sets the boundary itself
    body = new FormData()
    for (const [k, v] of Object.entries((r.body ?? {}) as Record<string, unknown>)) body.append(k, typeof v === 'object' ? JSON.stringify(v) : String(v))
    for (const f of r.files) body.append(f.field, new Blob([Buffer.from(f.b64, 'base64')], { type: f.type }), f.name)
  } else if (r.bodyType !== 'json') throw new Error('public actions take JSON or multipart bodies only')
  else if (r.body !== undefined) body = JSON.stringify(r.body)
  const res = await fetch(r.url, {
    method: r.method,
    headers: { 'api-key': key, accept: 'application/json', ...(typeof body === 'string' ? { 'content-type': 'application/json' } : {}), ...r.headers },
    body,
  })
  const contentType = res.headers.get('content-type') ?? ''
  if (contentType && !new RegExp(TEXTUAL).test(contentType)) {
    const buf = Buffer.from(await res.arrayBuffer())
    return { status: res.status, data: { binary: true, contentType, bytes: buf.length, base64: buf.toString('base64') } }
  }
  const text = await res.text()
  let data: unknown = text
  try { data = text ? JSON.parse(text) : null } catch { /* not JSON */ }
  return { status: res.status, data }
}

// One tab per origin, reused across calls, marked through window.name so explorers' tabs stay untouched.
async function execTab(origin: string): Promise<{ page: Page, close: () => Promise<void> }> {
  let browser: Awaited<ReturnType<typeof chromium.connectOverCDP>> | undefined
  for (let i = 0; !browser; i++) { // a busy browser (many tabs, other agents attached) can answer late
    browser = await chromium.connectOverCDP(CDP).catch(async () => {
      if (i === 2) throw new Error(`no session browser at ${CDP}: run "npm run session -- open", sign in, retry`)
      await new Promise(r => setTimeout(r, 3000 * (i + 1)))
      return undefined
    })
  }
  const context = browser.contexts()[0]!
  // `origin` may be a full page URL: some hosts (my.brevo.com) redirect their bare origin to another one
  const at = new URL(origin)
  const mark = 'brevo-exec ' + at.origin
  let page: Page | undefined
  for (const p of context.pages()) {
    if (p.url().startsWith(at.origin) && await p.evaluate(() => window.name).catch(() => '') === mark) { page = p; break }
  }
  if (!page) {
    page = await context.newPage()
    await page.goto(at.href, { waitUntil: 'domcontentloaded' })
    await page.evaluate(m => { window.name = m }, mark)
  }
  if (/login\.brevo\.com/.test(page.url())) {
    throw new Error('the browser session is signed out: sign in again in the session Chrome, then retry')
  }
  if (new URL(page.url()).origin !== at.origin) {
    const landed = new URL(page.url()).origin
    await page.close()
    throw new Error(`${at.origin} redirected to ${landed}: this action needs request.origin set to a page URL that stays on ${at.origin}`)
  }
  return { page, close: () => browser!.close() } // over CDP, close() only disconnects
}

// Brevo Conversations is a Meteor app: its actions are DDP frames on a websocket, not HTTP calls.
// Runs inside the tab: connect, log in with the session's short-lived token, send one `sub` or `method`
// frame, and return what came back ({ result } for a method, { documents } for a subscription).
async function ddp({ url, frame }: { url: string, frame: Record<string, unknown> }): Promise<Res> {
  const { loginToken } = await (await fetch('/sib-auth-jwt', { credentials: 'include' })).json()
  return new Promise<Res>(done => {
    const ws = new WebSocket(url)
    const docs = new Map<string, Record<string, unknown>>() // merged over the whole connection
    const touched = new Set<string>() // what the call itself added or changed
    let called = false
    const documents = () => [...touched].map(k => docs.get(k))
    const end = (status: number, data: unknown) => { clearTimeout(timer); ws.close(); done({ status, data }) }
    const timer = setTimeout(() => end(504, { error: 'no DDP answer in 25 s', documents: documents() }), 25000)
    const send = (m: object) => ws.send(JSON.stringify(m))
    ws.onerror = () => end(502, { error: 'websocket error' })
    ws.onopen = () => send({ msg: 'connect', version: '1', support: ['1', 'pre2', 'pre1'] })
    ws.onmessage = e => {
      const m = JSON.parse(e.data)
      if (m.msg === 'ping') send({ msg: 'pong' })
      else if (m.msg === 'connected') send({ msg: 'method', id: 'login', method: 'login', params: [{ methodName: 'sibCookie', jwtToken: loginToken }] })
      else if (m.msg === 'result' && m.id === 'login') m.error ? end(401, { error: m.error }) : (called = true, send({ ...frame, id: 'call' }))
      else if (m.msg === 'added' || m.msg === 'changed') {
        const k = m.collection + '/' + m.id
        docs.set(k, { ...(docs.get(k) ?? { collection: m.collection, id: m.id }), ...m.fields })
        if (called) touched.add(k)
      }
      else if (m.msg === 'result' && m.id === 'call') m.error ? end(400, { error: m.error }) : end(200, { result: m.result ?? null })
      else if (m.msg === 'ready' && m.subs?.includes('call')) end(200, { documents: documents() })
      else if (m.msg === 'nosub' && m.id === 'call') end(400, { error: m.error ?? 'nosub' })
    }
  })
}

async function viaBrowser(r: Req, origin: string): Promise<Res> {
  const { page, close } = await execTab(origin)
  try {
    if (r.method === 'DDP') return await page.evaluate(ddp, { url: r.url, frame: r.body as Record<string, unknown> })
    return await page.evaluate(async ({ method, url, headers, body, bodyType, files, textual }) => {
      // Native fetch from a fresh same-origin iframe: the app wraps window.fetch, we want the raw call.
      const frame = document.createElement('iframe')
      frame.style.display = 'none'
      document.documentElement.appendChild(frame)
      try {
        let payload: BodyInit | undefined
        const h: Record<string, string> = { accept: 'application/json, text/plain, */*', ...headers }
        if (bodyType === 'multipart') { // the browser sets the boundary itself
          const fd = new FormData()
          for (const [k, v] of Object.entries((body ?? {}) as Record<string, unknown>)) fd.append(k, typeof v === 'string' ? v : JSON.stringify(v))
          for (const f of files) fd.append(f.field, new Blob([Uint8Array.from(atob(f.b64), c => c.charCodeAt(0))], { type: f.type }), f.name)
          payload = fd
          delete h['content-type']
        } else if (body !== undefined && bodyType === 'form') {
          payload = new URLSearchParams(Object.entries(body as Record<string, unknown>).map(([k, v]) => [k, String(v)]))
          h['content-type'] ??= 'application/x-www-form-urlencoded'
        } else if (body !== undefined) {
          payload = JSON.stringify(body)
          h['content-type'] ??= 'application/json'
        }
        const res = await frame.contentWindow!.fetch(url, { method, credentials: 'include', headers: h, body: payload })
        const contentType = res.headers.get('content-type') ?? ''
        if (contentType && !new RegExp(textual).test(contentType)) {
          const bytes = new Uint8Array(await res.arrayBuffer())
          let bin = ''
          for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000))
          return { status: res.status, data: { binary: true, contentType, bytes: bytes.length, base64: btoa(bin) } }
        }
        const text = await res.text()
        let data: unknown = text
        try { data = text ? JSON.parse(text) : null } catch { /* not JSON */ }
        return { status: res.status, data }
      } finally { frame.remove() }
    }, { ...r, textual: TEXTUAL })
  } finally { await close() }
}

export async function run(a: Action, input: Record<string, unknown>) {
  if (a.request.transport === 'mcp') {
    const missing = (a.inputs?.required ?? []).filter(k => input[k] === undefined)
    if (missing.length) throw new Error(`missing required input(s): ${missing.join(', ')}`)
    const res = await mcpCall(a.request.tool!, input)
    appendFileSync(RUNS, JSON.stringify({ ts: new Date().toISOString(), action: a.id, transport: 'mcp', url: MCP_URL, tool: a.request.tool, ok: res.ok }) + '\n')
    const extracted = res.ok && a.output ? Object.fromEntries(Object.entries(a.output).map(([k, p]) => [k, pick(res.data, p)])) : undefined
    return { ok: res.ok, status: res.ok ? 200 : null, extracted, data: res.data }
  }
  const r = resolve(a, input)
  const res = a.request.transport === 'public_api' ? await viaApiKey(r) : await viaBrowser(r, a.request.origin || 'https://app.brevo.com')
  const ok = res.status >= 200 && res.status < 300
  const extracted = ok && a.output ? Object.fromEntries(Object.entries(a.output).map(([k, p]) => [k, pick(res.data, p)])) : undefined
  appendFileSync(RUNS, JSON.stringify({
    ts: new Date().toISOString(), action: a.id, transport: a.request.transport, method: r.method, url: redactUrl(r.url),
    status: res.status, ok, extracted: redactBody(JSON.stringify(extracted ?? null)),
  }) + '\n')
  return { ok, status: res.status, extracted, data: res.data }
}

// what `run` would send, without sending it
export const preview = (a: Action, input: Record<string, unknown>) =>
  a.request.transport === 'mcp' ? { mcp: MCP_URL, tool: a.request.tool, arguments: input } : resolve(a, input)

export function search(words: string[], actions: Action[]) {
  const terms = words.join(' ').toLowerCase().split(/\W+/).filter(Boolean)
  return actions.map(a => {
    const hay = `${a.id} ${a.name} ${a.area} ${a.description ?? ''}`.toLowerCase()
    const name = `${a.id} ${a.name}`.toLowerCase()
    return { a, score: terms.reduce((s, t) => s + (name.includes(t) ? 3 : hay.includes(t) ? 1 : 0), 0) }
  }).filter(x => x.score > 0) // equal relevance: the action with the stronger evidence first
    .sort((x, y) => y.score - x.score || LADDER.indexOf(y.a.status) - LADDER.indexOf(x.a.status)).slice(0, 25)
}

if (process.argv[1]?.endsWith('brevo.ts')) { // run as CLI, not when imported
  const [cmd, ...rest] = process.argv.slice(2)
  const flags = new Set(rest.filter(x => x.startsWith('--')))
  const args = rest.filter((x, i) => !x.startsWith('--') && rest[i - 1] !== '--out')
  const LIMIT = 8000
  const out = (v: any, clip = true) => {
    const save = rest[rest.indexOf('--out') + 1]
    if (v?.data?.binary) { // raw bytes go to the file; the base64 never reaches the agent's context
      const { base64, ...info } = v.data
      if (rest.includes('--out') && save) writeFileSync(save, Buffer.from(base64, 'base64'))
      v = { ...v, data: { ...info, ...(rest.includes('--out') && save ? { saved_to: save } : { hint: 'binary body: run again with --out <file> to save it' }) } }
    } else if (rest.includes('--out') && save) { writeFileSync(save, JSON.stringify(v, null, 2)); v = { ...v, data: `saved to ${save}` } }
    let text = JSON.stringify(v, null, 2)
    if (clip && v?.data !== undefined && text.length > LIMIT && !flags.has('--full')) {
      text = JSON.stringify({ ...v, data: JSON.stringify(v.data).slice(0, LIMIT) + '…', truncated: true, hint: 'add --full, or --out <file> to save the whole response' }, null, 2)
    }
    console.log(text)
  }
  try {
    if (cmd === 'search') {
      for (const { a } of search(args, loadCatalog())) {
        console.log(`${a.id}  [${a.visibility}/${a.kind}/${a.status}]  ${a.name}`)
      }
    } else if (cmd === 'describe') {
      const a = loadCatalog().find(x => x.id === args[0])
      if (!a) throw new Error(`unknown action ${args[0]}: try "brevo search <words>"`)
      out(a, false) // the record is the contract: never clipped
    } else if (cmd === 'run') {
      const a = loadCatalog().find(x => x.id === args[0])
      if (!a) throw new Error(`unknown action ${args[0]}: try "brevo search <words>"`)
      const input = args[1] ? JSON.parse(args[1]) : {}
      if (flags.has('--dry-run')) out(preview(a, input))
      else if (GUARDED.has(a.kind) && !flags.has('--yes')) {
        throw new Error(`${a.id} is "${a.kind}": re-run with --yes once the user has approved this effect`)
      } else out(await run(a, input))
    } else if (cmd === 'session') {
      const { page, close } = await execTab('https://app.brevo.com')
      console.log('session alive at', page.url().split('?')[0])
      await close()
    } else {
      console.log('usage: brevo search <words> | describe <id> | run <id> [json] [--dry-run] [--yes] [--full] [--out file] | session')
    }
  } catch (e) {
    out({ ok: false, error: (e as Error).message })
    process.exitCode = 1
  }
}
