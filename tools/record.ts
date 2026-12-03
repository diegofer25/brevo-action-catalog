// Flight recorder. Attaches to the session Chrome over CDP and appends every exchange of every
// tab to captures/log.jsonl, redacted at write time. It drives nothing: whoever operates the tabs
// (AI explorers through playwright-cli, or a human clicking) is interchangeable.
import { appendFileSync } from 'node:fs'
import { chromium } from 'playwright'
import type { Page, Request } from 'playwright'
import { CDP, FIRST_PARTY, LOG, readLog, redactBody, redactHeaders, redactUrl } from './lib.ts'
import type { Capture } from './lib.ts'

const STATIC = new Set(['image', 'font', 'stylesheet', 'media', 'script', 'manifest'])
const TEXTUAL = /json|text|xml|javascript|urlencoded|graphql|event-stream/i
const MAX_BODY = 300_000

const prior = readLog()
let seq = Number(prior.at(-1)?.id.slice(1) ?? 0) // ids stay unique even if lines were pruned
const run = 'r' + (prior.filter(r => r.type === 'start').length + 1)
const write = (rec: Omit<Capture, 'id' | 'ts'>): string => {
  const out = { id: 'c' + String(++seq).padStart(6, '0'), ts: new Date().toISOString(), ...rec }
  appendFileSync(LOG, JSON.stringify(out) + '\n')
  return out.id
}

const pages = new Map<Page, string>()
const pid = (page: Page | null): string | null => {
  if (!page) return null
  if (!pages.has(page)) pages.set(page, `${run}p${pages.size + 1}`)
  return pages.get(page)!
}

const firstParty = (url: string): boolean => { try { return FIRST_PARTY.test(new URL(url).hostname) } catch { return false } }

// Chrome's protocol omits request bodies that are not plain strings: fetch(new Request(...)), Blob,
// FormData. This page-side shim reports exactly those through the console; `record` joins them to
// the exchange. It stays out of login pages (credentials) and of error/challenge documents.
const SHIM = `(() => {
  try {
    if (window.__capShim || !/(^|\\.)brevo\\.com$/.test(location.hostname) || /^login\\./.test(location.hostname)) return
    const nav = performance.getEntriesByType('navigation')[0]
    if (nav && nav.responseStatus >= 400) return
    window.__capShim = true
    const mask = t => String(t).slice(0, 100000).replace(/("?(?:pass(?:word|wd)?|pwd)"?\\s*[:=]\\s*"?)[^"&,}]+/gi, '$1«password»')
    const send = (method, url, body) => { try { console.debug('@@body ' + JSON.stringify({ method: String(method || 'GET').toUpperCase(), url: new URL(url, location.href).href, body: mask(body) })) } catch {} }
    const read = (body, cb) => { try {
      if (body == null || typeof body === 'string') return
      if (body instanceof URLSearchParams) return cb(body.toString())
      if (body instanceof FormData) return cb(JSON.stringify(Object.fromEntries([...body].map(([k, v]) => [k, typeof v === 'string' ? v : '«file:' + v.name + ':' + v.size + ' bytes»']))))
      if (body instanceof Blob) return void body.text().then(cb, () => {})
      if (body instanceof ArrayBuffer || ArrayBuffer.isView(body)) return cb(new TextDecoder().decode(body))
    } catch {} }
    const f = window.fetch
    window.fetch = function (input, init) {
      try {
        if (init && init.body != null) read(init.body, t => send(init.method || (input instanceof Request ? input.method : 'POST'), input instanceof Request ? input.url : input, t))
        else if (input instanceof Request && input.method !== 'GET' && input.method !== 'HEAD' && input.body) { const c = input.clone(); c.text().then(t => t && send(c.method, c.url, t), () => {}) }
      } catch {}
      return f.apply(this, arguments)
    }
    const open = XMLHttpRequest.prototype.open, xsend = XMLHttpRequest.prototype.send
    XMLHttpRequest.prototype.open = function (m, u) { this.__cap = [m, u]; return open.apply(this, arguments) }
    XMLHttpRequest.prototype.send = function (b) { const c = this.__cap; if (c) read(b, t => send(c[0], c[1], t)); return xsend.apply(this, arguments) }
  } catch {}
})()`
const shimBodies = new Map<string, string[]>() // page|METHOD|url -> bodies the shim reported, oldest first

const body = (text: string, ctype?: string): unknown => text.length > MAX_BODY
  ? { truncated_bytes: text.length, head: redactBody(text.slice(0, 20_000), 'text/plain') }
  : redactBody(text, ctype)

async function record(req: Request, failure?: string): Promise<string> {
  const kind = req.resourceType()
  let page: Page | null = null
  try { page = req.frame().page() } catch { /* service-worker requests have no frame */ }
  // Privacy: other sites open in the same Chrome are none of our business. A third-party call is
  // kept (URL only) just when a product page made it; everything else is dropped unrecorded.
  const ours = firstParty(req.url())
  if (!ours && !(page && firstParty(page.url()))) return ''
  const rec: Omit<Capture, 'id' | 'ts'> = { type: 'http', page: pid(page), kind, method: req.method(), url: redactUrl(req.url()) }
  const res = failure ? null : await req.response()
  if (STATIC.has(kind) || !ours) return write({ ...rec, status: res?.status() }) // URL only: enough for bundle mining
  rec.req_headers = redactHeaders(await req.allHeaders())
  const post = req.postData()
  if (post != null) rec.req_body = body(post, rec.req_headers['content-type'])
  else if (req.method() !== 'GET') {
    const late = shimBodies.get(`${rec.page}|${req.method()}|${req.url()}`)?.shift()
    if (late != null) { rec.req_body = body(late, rec.req_headers['content-type']); rec.req_body_via = 'page-shim' }
  }
  if (failure) return write({ ...rec, failed: failure })
  if (res) {
    rec.status = res.status()
    rec.res_headers = redactHeaders(await res.allHeaders())
    const ctype = rec.res_headers['content-type'] || ''
    try {
      rec.res_body = !ctype || TEXTUAL.test(ctype) ? body(await res.text(), ctype) : { binary: ctype }
    } catch { rec.res_body_unavailable = true } // redirects, or the page navigated away first
  }
  return write(rec)
}

function hook(page: Page): void {
  const p = pid(page)
  page.on('framenavigated', f => { if (f === page.mainFrame() && firstParty(f.url())) write({ type: 'nav', page: p, url: redactUrl(f.url()) }) })
  page.on('websocket', ws => {
    if (!firstParty(ws.url())) return
    let n = 0 // ponytail: first 200 text frames per socket; raise if a product does real work over WS
    const frame = (dir: 'in' | 'out') => (d: { payload: string | Buffer }) => {
      if (++n <= 200 && typeof d.payload === 'string') write({ type: 'ws', page: p, url: redactUrl(ws.url()), dir, data: redactBody(d.payload.slice(0, 8000)) })
    }
    ws.on('framesent', frame('out'))
    ws.on('framereceived', frame('in'))
  })
}

const browser = await chromium.connectOverCDP(CDP)
const context = browser.contexts()[0]!
write({ type: 'start', run })
context.pages().forEach(hook)
context.on('page', hook)
// Explorers label what they are doing with console.info('@@mark {json}'), see `cap mark`.
context.on('console', msg => {
  const t = msg.text()
  if (t.startsWith('@@mark ')) { try { write({ type: 'mark', page: pid(msg.page()), ...JSON.parse(t.slice(7)) }) } catch { /* not ours */ } }
  if (t.startsWith('@@body ')) {
    try {
      const r = JSON.parse(t.slice(7)) as { method: string, url: string, body: string }
      const k = `${pid(msg.page())}|${r.method}|${r.url}`
      shimBodies.set(k, [...(shimBodies.get(k) ?? []), r.body])
    } catch { /* not ours */ }
  }
})
await context.addInitScript(SHIM) // every document loaded from now on
for (const p of context.pages()) p.evaluate(SHIM).catch(() => {}) // already-open tabs: best effort until their next load
context.on('requestfinished', req => { record(req).catch(e => write({ type: 'error', message: String(e).slice(0, 300) })) })
context.on('requestfailed', req => { record(req, req.failure()?.errorText || 'failed').catch(() => {}) })
browser.on('disconnected', () => { console.log('session Chrome went away, recorder stopping'); process.exit(1) })
process.on('SIGINT', () => { write({ type: 'stop', run }); process.exit(0) })
console.log(`recording ${CDP} -> ${LOG} (run ${run}, resuming at #${seq})`)
