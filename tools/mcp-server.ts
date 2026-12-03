// The catalog as an MCP server (stdio, newline-delimited JSON-RPC), for agent runtimes without a shell.
// Three tools instead of one per action: the catalog is searched, not loaded into the context window.
//   claude mcp add brevo-actions -- node --experimental-strip-types /abs/path/tools/mcp-server.ts
// Same credentials and the same session browser as bin/brevo (see SKILL.md).
import { writeFileSync } from 'node:fs'
import { createInterface } from 'node:readline'
import { GUARDED, loadCatalog, preview, run, search } from './brevo.ts'

const str = { type: 'string' }
const TOOLS = [
  { name: 'brevo_search', description: 'Find Brevo actions by words (e.g. "create segment"). Returns one line per action: id [surface/kind/status] name. status is the evidence level: verified > replayed > captured > documented > inferred.',
    inputSchema: { type: 'object', properties: { query: str }, required: ['query'] } },
  { name: 'brevo_describe', description: 'Full record of one action: inputs (JSON Schema), request template, named outputs, evidence, notes. Read it before running the action.',
    inputSchema: { type: 'object', properties: { id: str }, required: ['id'] } },
  { name: 'brevo_run', description: 'Execute an action with the given input object. Returns {ok, status, extracted, data}. Actions of kind destructive, sends_messages, billing or account_security are refused unless confirm is true: set it only when the user asked for that effect. dry_run returns the resolved request and sends nothing.',
    inputSchema: { type: 'object', properties: { id: str, input: { type: 'object' }, confirm: { type: 'boolean' }, dry_run: { type: 'boolean' }, save_to: { type: 'string', description: 'local path for a binary response' } }, required: ['id'] } },
]

async function call(name: string, args: any): Promise<unknown> {
  const catalog = loadCatalog()
  if (name === 'brevo_search') return search(String(args.query).split(/\s+/), catalog).map(({ a }) => `${a.id}  [${a.visibility}/${a.kind}/${a.status}]  ${a.name}`).join('\n') || 'no match'
  const a = catalog.find(x => x.id === args.id)
  if (!a) throw new Error(`unknown action ${args.id}: use brevo_search`)
  if (name === 'brevo_describe') return a
  if (name !== 'brevo_run') throw new Error(`unknown tool ${name}`)
  if (args.dry_run) return preview(a, args.input ?? {})
  if (GUARDED.has(a.kind) && !args.confirm) throw new Error(`${a.id} is "${a.kind}": call again with confirm=true once the user has approved this effect`)
  const res: any = await run(a, args.input ?? {})
  if (res.data?.binary) { // a file: written next to the server, never returned as base64 text
    if (args.save_to) writeFileSync(String(args.save_to), Buffer.from(res.data.base64, 'base64'))
    res.data = { ...res.data, base64: undefined, ...(args.save_to ? { saved_to: args.save_to } : { hint: 'binary body: call again with save_to=<local path>' }) }
  }
  return res
}

for await (const line of createInterface({ input: process.stdin })) {
  let msg: any
  try { msg = JSON.parse(line) } catch { continue }
  if (msg.id === undefined) continue // notifications need no answer
  const reply = (body: object) => process.stdout.write(JSON.stringify({ jsonrpc: '2.0', id: msg.id, ...body }) + '\n')
  if (msg.method === 'initialize') reply({ result: { protocolVersion: msg.params?.protocolVersion ?? '2025-06-18', capabilities: { tools: {} }, serverInfo: { name: 'brevo-actions', version: '1.0.0' } } })
  else if (msg.method === 'ping') reply({ result: {} })
  else if (msg.method === 'tools/list') reply({ result: { tools: TOOLS } })
  else if (msg.method === 'tools/call') {
    const text = await call(msg.params?.name, msg.params?.arguments ?? {})
      .then(v => ({ text: typeof v === 'string' ? v : JSON.stringify(v, null, 1), isError: false }), e => ({ text: (e as Error).message, isError: true }))
    reply({ result: { content: [{ type: 'text', text: text.text.slice(0, 60_000) }], isError: text.isError } }) // ponytail: hard 60 KB cap; paginate if a list action needs more
  } else reply({ error: { code: -32601, message: `method not found: ${msg.method}` } })
}
