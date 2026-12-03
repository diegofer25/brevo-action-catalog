// Surface crawl: visit every reachable screen of the signed-in app, read-only, one dedicated tab.
// Seeds: discovery/seeds.txt (one URL per line). Follows first-party links found on each page
// (BFS, depth <= 2). Each visit is announced to the recorder with a mark, so every route maps to
// the API calls that loaded it. Resumable: visits are appended as they happen.
//   npm run crawl [-- --max 400]     crawl, then rebuild discovery/routes.jsonl
//   npm run crawl -- --report         only rebuild routes.jsonl from what was visited
import { appendFileSync, existsSync, readFileSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { chromium } from 'playwright'
import { CDP, FIRST_PARTY, ROOT, readLog, templatePath } from './lib.ts'

const arg = (k: string) => process.argv.indexOf(k)
const MAX = Number(process.argv[arg('--max') + 1]) || 400
let pace = 10_000 // slower than a person clicking around; doubles after every challenge
let challenges = 0
const VISITS = join(ROOT, 'discovery', 'crawl-visits.jsonl')
const OUT = join(ROOT, 'discovery', 'routes.jsonl')
// App hosts only: marketing site, help center and docs are not the product.
const APP = /^https:\/\/(app|my|account-app|conversations-app|automation|app-smtp|content-library|meetings|corporate)\.brevo\.com\//
// Never navigate somewhere a GET could end the session or change state.
const UNSAFE = /log-?in|log-?out|sign-?(in|out|up)|register|delete|remove|cancel|deactivat|disconnect|unsubscribe|close-account|oauth|checkout|purchase|\/buy|upgrade|confirm|activate|verify|reset/i
const CHALLENGE = /just a moment|um momento|attention required|challenges\.cloudflare\.com/i
const STATIC = new Set(['image', 'font', 'stylesheet', 'media', 'script', 'manifest'])
const NOISE = /(^|\.)(fsrelay|metrics|dt|ph|get)\.brevo\.com$|cdn-cgi/

const norm = (u: string): string | null => {
  try {
    const url = new URL(u)
    url.hash = ''; url.search = ''
    const s = url.toString().replace(/\/$/, '')
    return APP.test(s + '/') && !UNSAFE.test(url.pathname) ? s : null
  } catch { return null }
}
const readJsonl = (f: string): any[] => existsSync(f) ? readFileSync(f, 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l)) : []

if (arg('--report') < 0) {
  const visited = readJsonl(VISITS)
  const seen = new Set<string>(visited.map(v => v.route))
  const queue: [string, number][] = []
  const push = (u: string | null, d: number) => { if (u && !seen.has(u)) { seen.add(u); queue.push([u, d]) } }
  readFileSync(join(ROOT, 'discovery', 'seeds.txt'), 'utf8').split('\n').forEach(s => push(norm(s), 0))
  visited.forEach(v => { if (v.depth < 2) (v.links ?? []).forEach((l: string) => push(l, v.depth + 1)) }) // resume the BFS frontier

  const browser = await chromium.connectOverCDP(CDP)
  const page = await browser.contexts()[0]!.newPage()
  let n = 0
  while (queue.length && n < MAX) {
    const [route, depth] = queue.shift()!
    n++
    await page.evaluate(l => console.info('@@mark ' + JSON.stringify({ session: 'crawl', label: l })), `crawl ${route}`).catch(() => {})
    await new Promise(r => setTimeout(r, 200)) // let the recorder write the mark before traffic starts
    const rec: Record<string, any> = { route, depth }
    try {
      const res = await page.goto(route, { waitUntil: 'domcontentloaded', timeout: 30_000 })
      await page.waitForLoadState('networkidle', { timeout: 12_000 }).catch(() => {})
      rec.final = page.url().split(/[?#]/)[0]
      rec.status = res?.status()
      rec.title = await page.title()
      if (rec.status === 429 || CHALLENGE.test(rec.title + ' ' + page.url())) {
        // Cloudflare's managed challenge: we never interact with it. If the browser clears it by
        // itself, back off and continue; if it wants a human, or keeps coming, stop.
        await page.waitForFunction(() => !/just a moment|um momento/i.test(document.title), null, { timeout: 25_000 }).catch(() => {})
        const cleared = !CHALLENGE.test(await page.title() + ' ' + page.url())
        challenges++
        pace *= 2
        console.log(`challenge #${challenges} at ${route}: ${cleared ? `cleared by the browser, pace now ${pace / 1000}s` : 'needs a human'}`)
        if (!cleared || challenges >= 3) { console.log('stopping: look at the session tab'); break }
        queue.unshift([route, depth]); n--
        await new Promise(r => setTimeout(r, pace))
        continue
      }
      if (/login\.brevo\.com/.test(page.url())) { console.log('signed out: stopping'); break }
      const info = await page.evaluate(() => ({
        headings: [...document.querySelectorAll('h1,h2')].slice(0, 3).map(e => (e as HTMLElement).innerText.trim().slice(0, 80)),
        text: document.body.innerText.slice(0, 2000),
        links: [...document.querySelectorAll('a[href]')].map(a => (a as HTMLAnchorElement).href),
      }))
      rec.headings = info.headings
      rec.upsell = /upgrade|unlock|available (on|with|in) the|contact (our )?sales|not included in your plan|buy (now|credits)|assine|fazer upgrade/i.test(info.text)
      rec.links = [...new Set(info.links.map(norm).filter(Boolean))]
      if (depth < 2) (rec.links as string[]).forEach(l => push(l, depth + 1))
    } catch (e) { rec.error = String(e).slice(0, 200) }
    appendFileSync(VISITS, JSON.stringify(rec) + '\n')
    if (n % 10 === 0) console.log(`${n} visited this run, ${queue.length} queued`)
    await new Promise(r => setTimeout(r, pace))
  }
  await page.close()
  await browser.close()
  console.log(`visited ${n}; ${queue.length} still queued (re-run to continue)`)
}

// Attribute API calls to routes: everything the crawl tab did between a route's mark and the next mark.
const log = readLog()
const marks = log.filter(r => r.type === 'mark' && r.session === 'crawl')
const routes = new Map<string, any>()
for (const v of readJsonl(VISITS)) {
  const i = marks.findLastIndex(m => m.label === `crawl ${v.route}`)
  const m = marks[i]
  if (!m) continue
  const end = marks[i + 1]?.id ?? 'c999999999'
  const calls = log.filter(r => r.type === 'http' && r.page === m.page && r.id > m.id && r.id < end && !STATIC.has(r.kind ?? '') && r.kind !== 'document')
    .filter(r => { const h = new URL(r.url!).hostname; return FIRST_PARTY.test(h) && !NOISE.test(h) })
  const api = [...new Set(calls.map(r => `${r.method} ${new URL(r.url!).hostname}${templatePath(new URL(r.url!).pathname)} ${r.status ?? r.failed}`))]
  const { links: _links, ...rest } = v
  routes.set(v.route, { ...rest, mark: m.id, api, captures: calls.map(r => r.id) })
}
writeFileSync(OUT, [...routes.values()].map(r => JSON.stringify(r)).join('\n') + '\n')
console.log(`routes.jsonl: ${routes.size} routes, ${new Set([...routes.values()].flatMap(r => r.api.map((a: string) => a.split(' ').slice(0, 2).join(' ')))).size} distinct API endpoints`)
