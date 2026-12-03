// Reader for the capture log: the redacted, low-noise view explorers and synthesizers work from.
//   cap mark <session> <label>     label what the session's tab is about to do
//   cap since <session> [label]    first-party API calls on that tab since its last (or the named) mark
//   cap show <id> [--full]         one exchange in full
//   cap grep <regex>               exchanges whose URL matches
//   cap endpoints                  distinct METHOD host/path-template seen so far, with counts
//   cap unclaimed                  the same, minus endpoints a catalog action already uses: the harvest worklist
import { execFileSync } from 'node:child_process'
import { loadCatalog } from './brevo.ts'
import { FIRST_PARTY, ROOT, readLog, scrub, templatePath } from './lib.ts'
import type { Capture } from './lib.ts'

const [cmd, a = '', b] = process.argv.slice(2)
const STATIC = new Set(['image', 'font', 'stylesheet', 'media', 'script', 'manifest'])
const host = (r: Capture): string => { try { return new URL(r.url!).hostname } catch { return '' } }
// telemetry and session-replay beacons are never the action
const NOISE = /(^|\.)(fsrelay|metrics|dt|ph|get)\.brevo\.com$/
const api = (r: Capture): boolean => r.type === 'http' && !STATIC.has(r.kind!) && r.kind !== 'document' && FIRST_PARTY.test(host(r)) && !NOISE.test(host(r)) && !r.url!.includes('/cdn-cgi/')
const keys = (v: unknown): string => v && typeof v === 'object'
  ? `{${Object.keys((Array.isArray(v) ? v[0] : v) ?? {}).slice(0, 12).join(',')}}${Array.isArray(v) ? `[${v.length}]` : ''}`
  : v == null ? '' : typeof v
const line = (r: Capture): string => {
  const u = new URL(r.url!)
  return `${r.id}  ${r.method!.padEnd(6)} ${String(r.status ?? r.failed ?? '?').padEnd(4)} ${u.hostname}${u.pathname}${u.search ? '?…' : ''}  ${r.req_body ? 'req' + keys(r.req_body) : ''} -> ${keys(r.res_body)}`
}

if (cmd === 'mark') {
  const mark = JSON.stringify({ session: a, label: process.argv.slice(4).join(' ') || 'mark' })
  execFileSync('npx', ['playwright', 'cli', `-s=${a}`, 'eval', `() => console.info('@@mark ' + ${JSON.stringify(mark)})`], { cwd: ROOT, stdio: 'ignore' })
  console.log('marked', mark)
} else if (cmd === 'since') {
  const log = readLog()
  const m = log.filter(r => r.type === 'mark' && r.session === a && (!b || r.label === b)).at(-1)
  if (!m) { console.log(`no mark for session ${a}: run "cap mark ${a} <label>" first`); process.exit(1) }
  const rows = log.filter(r => r.id > m.id && r.page === m.page && api(r))
  console.log(`# ${rows.length} first-party calls on ${m.page} since mark "${m.label}" (${m.id})`)
  rows.forEach(r => console.log(line(r)))
} else if (cmd === 'show') {
  const r = readLog().find(r => r.id === a)
  if (!r) { console.log('no such capture', a); process.exit(1) }
  const clip = (v: unknown): unknown => {
    const s = typeof v === 'string' ? v : JSON.stringify(v, null, 1)
    return b === '--full' || !s || s.length <= 4000 ? v : s.slice(0, 4000) + ` …[+${s.length - 4000} chars, --full to see]`
  }
  console.log(scrub(JSON.stringify({ ...r, req_body: clip(r.req_body), res_body: clip(r.res_body) }, null, 1)))
} else if (cmd === 'grep') {
  const re = new RegExp(a, 'i')
  readLog().filter(r => r.type === 'http' && re.test(r.url!)).forEach(r => console.log(line(r)))
} else if (cmd === 'endpoints' || cmd === 'unclaimed') {
  const claimed = cmd === 'endpoints' ? [] : Object.values(loadCatalog()).filter(x => x.request.url?.startsWith('http')).map(x => ({
    method: x.request.method,
    re: new RegExp('^' + x.request.url.split('?')[0]!.replace(/[.*+?^$()|[\]\\]/g, '\\$&').replace(/\{[^}]+\}/g, '[^/]+') + '/?$'),
  }))
  const seen = new Map<string, { n: number, first: string, statuses: Set<number | undefined> }>()
  for (const r of readLog().filter(api)) {
    const u = new URL(r.url!)
    if (claimed.some(c => c.method === r.method && c.re.test(u.origin + u.pathname))) continue
    const k = `${r.method} ${u.hostname}${templatePath(u.pathname)}`
    const e = seen.get(k) ?? seen.set(k, { n: 0, first: r.id, statuses: new Set() }).get(k)!
    e.n++
    e.statuses.add(r.status)
  }
  ;[...seen].sort().forEach(([k, e]) => console.log(`${String(e.n).padStart(4)}  ${k}  [${[...e.statuses].join(',')}]  first=${e.first}`))
  console.log(`# ${seen.size} distinct endpoints${cmd === 'unclaimed' ? ' not used by any catalog action' : ''}`)
} else {
  console.log('usage: cap mark <session> <label> | since <session> [label] | show <id> [--full] | grep <regex> | endpoints | unclaimed')
}
