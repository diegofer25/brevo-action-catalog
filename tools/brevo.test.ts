// npm test: the executor's request templating, the part every action depends on
import assert from 'node:assert/strict'
import { fill, resolve } from './brevo.ts'

assert.deepEqual(fill({ 'a.{{k}}': '{{v}}', b: ['{{v}}', 'x{{k}}'], gone: '{{missing}}' }, { k: 'pt', v: true }), { 'a.pt': true, b: [true, 'xpt'] })
const r = resolve({ id: 't', name: 't', kind: 'read', inputs: { type: 'object', properties: { id: {}, q: {} }, required: ['id'] },
  request: { transport: 'public_api', method: 'get', url: '/things/{id}', query: { q: '{{q}}', limit: '{{limit}}' } } } as any, { id: 'a b', q: 'x' })
assert.equal(r.url, 'https://api.brevo.com/v3/things/a%20b?q=x')
assert.equal(r.method, 'GET')
console.log('executor self-check passed')
