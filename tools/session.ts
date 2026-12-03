// Session broker. A human (or an agent holding vault credentials) signs in ONCE in a real Chrome
// with an isolated profile; everything else attaches to it over CDP or reuses the saved state.
//   npm run session -- open [url]   start that Chrome (no automation flags: it is a normal browser)
//   npm run session -- status       is it up, and which first-party cookies exist (names only)
//   npm run session -- save         write .auth/state.json for the HTTP executor
import { spawn } from 'node:child_process'
import { writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { chromium } from 'playwright'
import { AUTH, CDP, FIRST_PARTY, STATE } from './lib.ts'

const up = (): Promise<boolean> => fetch(CDP + '/json/version').then(r => r.ok, () => false)
const cmd = process.argv[2]

if (cmd === 'open') {
  if (await up()) console.log('session Chrome already running at', CDP)
  else {
    const known: Record<string, string> = {
      darwin: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
      win32: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    }
    spawn(process.env.CHROME_PATH || known[process.platform] || 'google-chrome', [
      `--remote-debugging-port=${new URL(CDP).port}`, `--user-data-dir=${join(AUTH, 'chrome-profile')}`,
      '--no-first-run', '--no-default-browser-check', process.argv[3] || 'about:blank',
    ], { detached: true, stdio: 'ignore' }).unref()
    for (let i = 0; i < 40 && !(await up()); i++) await new Promise(r => setTimeout(r, 250))
    console.log(await up() ? `session Chrome started at ${CDP}` : 'Chrome did not come up: set CHROME_PATH')
  }
} else if (cmd === 'status' || cmd === 'save') {
  if (!(await up())) { console.log('session Chrome is not running: npm run session -- open'); process.exit(1) }
  const browser = await chromium.connectOverCDP(CDP)
  const context = browser.contexts()[0]!
  const cookies = (await context.cookies()).filter(c => FIRST_PARTY.test(c.domain.replace(/^\./, '')))
  console.log('tabs:', context.pages().map(p => p.url().split(/[?#]/)[0]).join(' | ') || '(none)')
  console.log(`first-party cookies: ${cookies.length}`, [...new Set(cookies.map(c => `${c.name}@${c.domain}`))].join(', '))
  if (cmd === 'save') { // first-party only: whatever else is signed in on this Chrome stays out of the file
    const state = await context.storageState()
    const origins = state.origins.filter(o => FIRST_PARTY.test(new URL(o.origin).hostname))
    writeFileSync(STATE, JSON.stringify({ cookies, origins }), { mode: 0o600 })
    console.log('saved', STATE)
  }
  await browser.close() // over CDP this only disconnects; Chrome keeps running
} else {
  console.log('usage: npm run session -- open [url] | status | save')
}
