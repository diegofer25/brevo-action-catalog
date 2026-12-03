// Self-check for the redaction boundary: fails if a secret survives, or if redaction eats what
// the catalog needs (cookie names, auth scheme, error codes, repeated params).
// Run: npm test
import assert from 'node:assert/strict'
import { redactBody, redactHeaders, redactUrl, scrub, templatePath } from './lib.ts'

const TOKEN = 'tok_9f8e7d6c5b4a39281706f5e4d3c2b1a0'
const JWT = 'eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.dozjgNryP4J3jVmNHl0w5N_XgL0n3I9PlFUP0THsR8U'
const APIKEY = 'xkeysib-' + 'a1b2c3d4'.repeat(8) + '-AbCdEfGhIjKlMnOp'
const PASS = 'hunter2-correct-horse'
const SECRETS = [TOKEN, JWT, APIKEY, PASS, 'sessvalue1234567890abcdef']

const headers = redactHeaders({
  cookie: 'lang=en; PHPSESSID=sessvalue1234567890abcdef', authorization: `Bearer ${JWT}`,
  'x-csrf-token': TOKEN, 'set-cookie': `sid=${TOKEN}; Path=/; HttpOnly\nlang=en; Path=/`, accept: 'application/json',
})
assert.match(headers.cookie!, /^lang=«cookie»; PHPSESSID=«cookie:[0-9a-f]{8}»$/) // names kept, values gone
assert.match(headers.authorization!, /^Bearer «token:[0-9a-f]{8}»$/) // scheme kept
assert.match(headers['set-cookie']!, /^sid=«\w+:[0-9a-f]{8}»; Path=\/; HttpOnly\nlang=«cookie»; Path=\/$/) // attributes kept
assert.ok(headers['set-cookie']!.includes(headers['x-csrf-token']!), 'a double-submit cookie and its header share one placeholder')
assert.equal(headers.accept, 'application/json')

const json = redactBody(JSON.stringify({
  email: 'someone@example.com', password: PASS, nested: { access_token: TOKEN, code: 'invalid_parameter', count: 3 },
  note: `the same token again: ${TOKEN}`, key: APIKEY, ids: [1, 2],
}), 'application/json') as any
assert.equal(json.password, '«password»')
assert.equal(json.nested.code, 'invalid_parameter') // error codes must stay readable
assert.equal(json.nested.count, 3)
assert.equal(json.email, 'someone@example.com')
assert.ok(json.note.includes(json.nested.access_token), 'one secret, one placeholder everywhere')
assert.equal(headers['x-csrf-token'], json.nested.access_token, 'header and body placeholder correlate')

const form = redactBody(`email=a%40b.co&password=${PASS}&ids%5B%5D=1&ids%5B%5D=2`, 'application/x-www-form-urlencoded') as string
assert.ok(form.includes('password=«password»') && form.includes('ids%5B%5D=1&ids%5B%5D=2'))

const multipart = redactBody(`--b\r\nContent-Disposition: form-data; name="password"\r\n\r\n${PASS}\r\n--b\r\nContent-Disposition: form-data; name="name"\r\n\r\nzz-agent\r\n--b--`, 'multipart/form-data; boundary=b') as string
assert.ok(multipart.includes('«password»') && multipart.includes('zz-agent'))

const url = redactUrl(`https://app.example.com/api/x?limit=10&token=${TOKEN}&tag=a&tag=b#frag`)
assert.ok(url.includes('limit=10') && url.includes('tag=a&tag=b') && url.endsWith('#frag'))

const JWT2 = JWT.replace('dozjgNry', 'Zm9vYmFy') // not seen before: only its shape gives it away
const text = scrub(`<script>window.cfg={jwt:"${JWT2}",k:"${APIKEY}"}</script>`)
assert.match(text, /«jwt:[0-9a-f]{8}»/)
assert.match(text, /«apikey:[0-9a-f]{8}»/)

const everything = JSON.stringify([headers, json, form, multipart, url, text])
for (const s of [...SECRETS, JWT2]) assert.ok(!everything.includes(s), `secret leaked: ${s.slice(0, 6)}…`)

assert.equal(templatePath('/v3/contacts/123/lists/9f8e7d6c5b4a39281706f5e4d3c2b1a0'), '/v3/contacts/{id}/lists/{hash}')
assert.equal(templatePath('/x/3fa85f64-5717-4562-b3fc-2c963f66afa6/a%40b.co'), '/x/{uuid}/{email}')
console.log('redaction self-check passed')
