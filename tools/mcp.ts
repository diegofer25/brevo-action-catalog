// Minimal client for Brevo's official MCP server (Streamable HTTP, JSON-RPC over POST).
//   npm run mcp -- list            save tools/list to recon/mcp/tools.json
//   npm run mcp -- call <tool> [json-args]
// Auth: BREVO_MCP_API_KEY (an API key created with the MCP toggle), sent as a Bearer token.
import { mkdirSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { ROOT } from './lib.ts'

export const MCP_URL = process.env.BREVO_MCP_URL || 'https://mcp.brevo.com/v1/brevo/mcp'

async function rpc(method: string, params: unknown, session?: string, id = 1): Promise<{ result?: any, error?: any, session?: string }> {
  try { process.loadEnvFile(join(ROOT, '.env')) } catch { /* vault may inject env */ }
  const key = process.env.BREVO_MCP_API_KEY
  if (!key) throw new Error('BREVO_MCP_API_KEY is not set')
  const res = await fetch(MCP_URL, {
    method: 'POST',
    headers: {
      authorization: `Bearer ${key}`, 'content-type': 'application/json', accept: 'application/json, text/event-stream',
      ...(session ? { 'mcp-session-id': session } : {}), 'mcp-protocol-version': '2025-06-18',
    },
    body: JSON.stringify({ jsonrpc: '2.0', id, method, params }),
  })
  const text = await res.text()
  if (!res.ok) throw new Error(`MCP ${method}: HTTP ${res.status} ${text.slice(0, 300)}`)
  // Streamable HTTP may answer as SSE: take the last data: line carrying our response
  const json = text.trimStart().startsWith('{') ? text : text.split('\n').filter(l => l.startsWith('data:')).map(l => l.slice(5)).at(-1) ?? 'null'
  return { ...JSON.parse(json), session: res.headers.get('mcp-session-id') ?? session }
}

export async function mcpSession(): Promise<string | undefined> {
  const init = await rpc('initialize', { protocolVersion: '2025-06-18', capabilities: {}, clientInfo: { name: 'brevo-action-catalog', version: '1.0' } })
  if (init.error) throw new Error(`initialize: ${JSON.stringify(init.error)}`)
  await rpc('notifications/initialized', {}, init.session).catch(() => {}) // a notification: no response body expected
  return init.session
}

export async function mcpCall(tool: string, args: unknown): Promise<{ ok: boolean, data: unknown }> {
  const s = await mcpSession()
  const r = await rpc('tools/call', { name: tool, arguments: args }, s, 2)
  if (r.error) return { ok: false, data: r.error }
  const content = r.result?.content ?? []
  const text = content.filter((c: any) => c.type === 'text').map((c: any) => c.text).join('\n')
  let data: unknown = r.result?.structuredContent ?? text
  if (typeof data === 'string') { try { data = JSON.parse(data) } catch { /* plain text */ } }
  return { ok: !r.result?.isError, data }
}

if (process.argv[1]?.endsWith('mcp.ts')) {
  const [cmd, tool, args] = process.argv.slice(2)
  if (cmd === 'list') {
    const s = await mcpSession()
    const tools: any[] = []
    let cursor: string | undefined
    do {
      const r = await rpc('tools/list', cursor ? { cursor } : {}, s, 3)
      if (r.error) throw new Error(JSON.stringify(r.error))
      tools.push(...(r.result?.tools ?? []))
      cursor = r.result?.nextCursor
    } while (cursor)
    mkdirSync(join(ROOT, 'recon', 'mcp'), { recursive: true })
    writeFileSync(join(ROOT, 'recon', 'mcp', 'tools.json'), JSON.stringify(tools, null, 1))
    console.log(`${tools.length} tools -> recon/mcp/tools.json`)
  } else if (cmd === 'call' && tool) {
    console.log(JSON.stringify(await mcpCall(tool, args ? JSON.parse(args) : {}), null, 2).slice(0, 8000))
  } else console.log('usage: npm run mcp -- list | call <tool> [json-args]')
}
