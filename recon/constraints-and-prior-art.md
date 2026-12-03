# Constraints and prior art (public recon)

Fetched 2026-12-02 with plain unauthenticated GETs. OBSERVED = read in the cited page/file. INFERRED = my reasoning from observed data. The word unverified means not confirmed against Brevo's live systems. Not legal advice.

## A. Brevo's own agent / automation surfaces

- OBSERVED: an official hosted MCP server exists. Main endpoint `https://mcp.brevo.com/v1/brevo/mcp` (all features, Streamable HTTP). Source: https://developers.brevo.com/docs/mcp-protocol
- OBSERVED: 27 per-module servers at `https://mcp.brevo.com/v1/brevo_<module>/mcp`: contacts, email_campaign_management, campaign_analytics, templates, transac_templates, deals, companies, tasks, pipelines, notes, sms_campaigns, whatsapp_campaigns, whatsapp_management, lists, segments, attributes, contact_import_export, folders, groups, senders, domains, ips, accounts, users, webhooks_management, external_feeds, processes. Brevo's stated reason: a smaller tool set improves answers. Source: https://developers.brevo.com/docs/mcp-protocol
- OBSERVED: three vendor-curated endpoints, `/v1/anthropic/mcp`, `/v1/openai/mcp`, `/v1/google/mcp`, back the marketplace connectors and plugins; those cover common use cases only, the direct connection covers every tool. Sources: https://developers.brevo.com/docs/brevo-skills , https://developers.brevo.com/docs/mcp-protocol , https://github.com/getbrevo/brevo-skills/blob/main/docs/platforms.md
- OBSERVED auth: (1) an MCP key generated under Account > SMTP & API > API Keys with the MCP toggle, sent as `Authorization: Bearer <key>`, full read/write on the account; (2) OAuth 2.1 with PKCE and dynamic client registration on every endpoint. A missing OAuth scope comes back as 403 `permission_denied`. Sources: https://developers.brevo.com/docs/integration-guide , https://github.com/getbrevo/brevo-skills/blob/main/docs/platforms.md , https://github.com/getbrevo/brevo-skills/blob/main/skills/automation-create/SKILL.md
- OBSERVED tool naming: `<module>_<operation>` in snake_case, e.g. `contacts_get_contact_info`, `templates_get_smtp_template`, `email_campaign_management_create_email_campaign`, `campaign_analytics_get_ab_test_campaign_result`. The Claude directory lists 17 such tools, says the connector never sends or schedules campaigns and never deletes, and is available on all Brevo plans. Source: https://claude.com/marketplace/connectors/brevo
- INFERRED naming rule: suffix = REST operationId in snake_case where the reference slug is operationId-like (`get-smtp-template` -> `templates_get_smtp_template`), otherwise HTTP method + path (`deals_get_crm_deals`, `companies_patch_by_id`). Basis: name comparison against https://developers.brevo.com/llms.txt
- OBSERVED (third party, unverified against the live server): Scalekit's proxy listing shows 300 tools (112 read, 151 write, 37 destructive) under 42 prefixes: the 27 documented modules (184 tools) plus 15 undocumented prefixes (116 tools): agent_insight 1, automation 8, branding 6, categories 4, conversations 9, coupons 5, ecommerce 9, email_editor 3, events 2, files 5, inbound 3, loyalty 50, objects 3, payments 3, products 5. Gumloop's listing says 291 tools. Sources: https://docs.scalekit.com/agentkit/connectors/brevomcp/ , https://www.gumloop.com/connectors/brevo-mcp
- INFERRED coverage vs REST (name-based diff of that listing against the 291 entries of the REST reference index, approximate): mostly one tool per REST operation. MCP-only, no REST reference page: `automation_create_workflow`, `automation_update_workflow`, `automation_update_workflow_status`, `automation_validate_workflow`, `automation_get_catalog`, `automation_get_step_schema`, `branding_*` (6), `email_editor_*` (3), `agent_insight_invoke_agent`, plus the guide tools `list_brevo_guides` and `get_brevo_guide`. REST only lists/gets workflows and their metrics (3 entries). REST-only, no tool name seen: consent groups (5), wallet passes (2), batch events, workflow metrics, custom-object associated records. Sources: https://developers.brevo.com/llms.txt , https://docs.scalekit.com/agentkit/connectors/brevomcp/ , https://developers.brevo.com/docs/brevo-skills
- OBSERVED: official skills repo `getbrevo/brevo-skills` (MIT, v1.3.0), 10 skills: automation-create, brevo-cli, brevo-guide, email, email-brand-kit, email-campaign-create, email-template-check, email-template-to-dnd, email-template-write, email-test-preview. `catalog.json` records per skill: version, status, platforms, `requires_tools`, sha256. Skills hold no keys, act only through MCP tools, create drafts first and ask before irreversible steps. Sources: https://github.com/getbrevo/brevo-skills , https://raw.githubusercontent.com/getbrevo/brevo-skills/main/catalog.json
- OBSERVED gating vocabulary used by the skills: `restricted_by_plan`, `not_available`, `permission_denied`, and HTTP 429 on automation tools with a limit shared across the account. Source: https://github.com/getbrevo/brevo-skills/blob/main/skills/automation-create/SKILL.md
- OBSERVED: a separate read-only docs-search MCP needs no key (`https://developers.brevo.com/_mcp/server`); every docs page has a `.md` twin; `llms.txt` indexes all pages; the OpenAPI 3.1 spec is at `/openapi.json` and `/openapi.yaml`. Sources: https://developers.brevo.com/docs/agent-setup , https://developers.brevo.com/llms.txt
- OBSERVED: Brevo CLI `@getbrevo/cli` logs in through `oauth-cli.brevo.com`, manages OAuth apps (including machine-to-machine), scopes, UI apps and Brevo Functions, and installs skills. Public REST auth is the `api-key` header or OAuth 2.0. Sources: https://developers.brevo.com/docs/cli-reference , https://developers.brevo.com/docs/authentication-schemes
- Unverified (search-result titles only): third-party wrappers of the public API exist (Composio, Zapier MCP, community repos such as https://github.com/samihalawa/brevo-mcp). They are not Brevo's server.

## B. Rules of the road

### B(i) Terms clauses on automated access, scraping, reverse engineering

Documents: General Terms, version 1 Oct 2025 (https://www.brevo.com/legal/termsofuse/); Appendix 7 Acceptable Use Policy (https://www.brevo.com/legal/antispampolicy/); Developer Terms (https://developers.brevo.com/docs/apps-developer-terms); Responsible Disclosure (https://www.brevo.com/legal/responsible-disclosure/).

- General Terms s.5.4, automated navigation: the customer agrees not to use any engine, software, tool or agent (the clause lists "spiders, robots, avatars, or intelligent agents") to navigate or search the Site, Software and Services, other than the search tools Brevo itself provides. This is the clause closest to a browser agent exploring the logged-in app. https://www.brevo.com/legal/termsofuse/
- General Terms s.5.4, security: no unauthorised access attempts; no probing, scanning or vulnerability testing and no breaching of security or authentication measures without Brevo's written authorisation; no interference with or overloading of the service. https://www.brevo.com/legal/termsofuse/
- General Terms s.8.2, intellectual property: the defined term Contents expressly includes platforms, software and APIs; copying, deriving from, decompiling, reverse-engineering or scraping them requires prior written permission. The definition of Software also includes Brevo's API(s). https://www.brevo.com/legal/termsofuse/
- General Terms s.5.6: use must follow the help-center documentation. s.3.4: an account idle for six months may be terminated. s.15.2: breach allows suspension or closure with immediate effect. s.15.3: free services may be suspended, limited or ended at any time without notice. https://www.brevo.com/legal/termsofuse/
- Appendix 7 (AUP) covers sending behaviour and content (consent, purchased or scraped contact lists, regulated industries). A keyword search found no clause about automated access to the platform itself. https://www.brevo.com/legal/antispampolicy/
- Developer Terms s.4.1: the licence to the APIs, SDKs and docs is only for building, testing and distributing Distributable Apps (a defined term: apps, plugins, connectors or integrations offered to end users). s.8 forbids: reverse engineering the Developer Tools (c); building a product meant to replicate or substitute core Brevo functionality (e); circumventing rate limits, usage limits, authentication or security features (g); collecting, storing or disclosing Brevo credentials, API keys or tokens (i); using Content to train or improve AI/ML models (k); overburdening the services (n). s.14.2: non-public technical information disclosed by Brevo is confidential. https://developers.brevo.com/docs/apps-developer-terms
- OBSERVED gap: neither document names undocumented or internal endpoints explicitly (keyword search). INFERRED: replaying internal endpoints with a session cookie is not covered by the Developer Terms licence and falls under s.5.4 and s.8.2, so written permission is the clean path. https://www.brevo.com/legal/termsofuse/
- Responsible Disclosure: not a bug bounty; do not disrupt or degrade services, do not permanently alter or delete data, keep system information confidential. https://www.brevo.com/legal/responsible-disclosure/
- robots.txt: www.brevo.com disallows `/api/`, PDF files and `-p2` pages; developers.brevo.com allows everything except `/api/fern-docs/` and declares Content-Signal `ai-train=no, search=yes, ai-input=yes`. https://www.brevo.com/robots.txt , https://developers.brevo.com/robots.txt
- API rate limits, general tier (includes Free): `/v3/contacts/*` 10 RPS and 36,000 RPH; `POST /v3/smtp/email` 1,000 RPS; other `/v3/smtp/*` 300 RPH; `POST /v3/events` 10 RPS; all other endpoints 100 RPH; excess returns 429. https://developers.brevo.com/docs/api-limits

### B(ii) Free-plan limits and gating

Matrix source: https://www.brevo.com/pricing/see-all-features/ . Plan order and entry monthly prices in USD from https://www.brevo.com/pricing/ : Free < Starter ($9) < Standard ($18) < Professional ($499) < Enterprise (custom).

| Feature | Free? | Lowest plan / limit |
|---|---|---|
| Email sends (campaign + transactional share one quota) | yes, 300 per day | Starter for monthly volume |
| Contacts stored | yes, up to 100K | Free |
| Users | 1 | Standard (up to 3, add-on); Professional includes 10 |
| Marketing automation | yes, capped at 2,000 contacts | Standard (uncapped) |
| Drag-and-drop editor, templates, dynamic content, AI content generator | yes | Free |
| Segmentation, custom fields, signup forms, web and event tracking, contact timeline | yes | Free |
| Transactional email (API/SMTP); transactional SMS via API (paid per message) | yes | Free |
| SMS campaigns | yes, credits bought separately | Free |
| APIs, outbound webhooks, plugins, Zapier | yes | Free |
| MCP for ChatGPT and Claude; Aura AI | yes | Free |
| Ecommerce integrations, abandoned cart, ads retargeting | yes | Free |
| A/B testing | no | Standard |
| AI send-time optimisation | no | Standard |
| Landing pages | no | Standard (1 page); Professional (10) |
| Remove Brevo branding | no | Starter (add-on); Standard (included) |
| Click heatmaps, geography and device reports | no | Standard |
| User permissions | no | Standard |
| Content feeds; back-in-stock and price-drop alerts; web push; attribution (1 metric) | no | Starter |
| WhatsApp campaigns and transactional WhatsApp | no | Professional |
| Popups; mobile push; multi-branch testing in automations | no | Professional |
| Contact scoring; AI segmentation; AI data analyst; analytics studio | no | Professional |
| Email frequency management; reusable content sections; tags and folders | no | Professional |
| Inbound webhooks; Salesforce plugin; custom objects (1) | no | Professional |
| AI product recommendations; dynamic coupons | no | Professional |
| Dedicated IP; SSO/SAML | no | Professional (add-on); Enterprise (included) |
| Phone support | no | Professional |
| Sub-accounts, asset sharing, loyalty, wallet, data warehouse/SFTP, SLA | no | Enterprise |
| Sales packages (CRM deals and pipelines, meetings, conversations/chat) | no, none with Free | Starter + the Sales Free add-on (50 open deals, 1 pipeline, live chat) |
| Phone (VoIP), 1:1 SMS/WhatsApp, ticketing, AI chatbot, outreach sequences | no | Sales Advanced (with Professional or Enterprise) |

- OBSERVED: Terms Appendix 1 says the Free plan gives only the email and pay-as-you-go SMS channels, one user, with contact, automation and sending limits. https://www.brevo.com/legal/termsofuse/
- OBSERVED: sending starts only after Brevo approves the account. https://www.brevo.com/pricing/
- Unverified (third party, citing Trustpilot): strict or slow account validation and sudden suspensions after a first send. https://supergood.ai/api-report-card/sendinblue-brevo
- INFERRED: exercisable end to end on Free: contacts, lists, segments, attributes, templates, email campaigns (under 300 sends/day), automations (under 2,000 contacts), forms, transactional email, webhooks, senders/domains, API and MCP keys. Everything marked no in the table can only be catalogued from docs, MCP schemas or upsell screens. Whether CRM, Conversations and Meetings screens are reachable on Free is unverified: check in the logged-in phase.

## C. Public evidence about the internal web-app API (every item is an unverified hypothesis)

| # | Claim | Source |
|---|---|---|
| 1 | The web app is several front-end apps on their own domains (app, my, automation, app-smtp under sendinblue.com in 2022), loaded by a micro-frontend container and hosted on Cloudflare Pages. INFERRED: brevo.com equivalents exist. | https://engineering.brevo.com/frontend-application-from-kubernetes-to-cloudflare-pages/ |
| 2 | `account-app.brevo.com` and `app-smtp.brevo.com` are web hosts for managing the core service, next to `app.brevo.com` and `api.brevo.com`. | https://european-alternatives.eu/product/brevo |
| 3 | Legacy `sendinblue.com` hosts still served the public API and SMTP relay in September 2023. | https://engineering.brevo.com/sept-11th-2023-brevo-com-domain-name-expiration/ |
| 4 | Undocumented endpoints exist on the public host: Brevo's WordPress plugin (3.3.6) calls `POST /v3/account/partner/information` and `PUT /v3/account/partner/information/{id}` with the normal `api-key` header and User-Agent `sendinblue_plugins/wordpress`; the reference index has no such entry. The file also names a staging base URL on `51b.dev` (out of scope, never call). | https://plugins.svn.wordpress.org/mailin/trunk/inc/SendinblueApiClient.php , https://developers.brevo.com/llms.txt |
| 5 | The same plugin loads a tracker SDK from `cdn.brevo.com/js/sdk-loader.js` and uses `in-automate.brevo.com/p` as a second base URL. | https://plugins.svn.wordpress.org/mailin/trunk/sendinblue.php , https://plugins.svn.wordpress.org/mailin/trunk/inc/sendinblue.php |
| 6 | Internal automation-builder, brand-kit and drag-and-drop-editor services sit behind MCP tools that have no REST page (`automation_create_workflow`, `branding_update_brand`, `email_editor_convert_html`); `automation_get_workflow` returns an `editor_url` into the app. | https://docs.scalekit.com/agentkit/connectors/brevomcp/ , https://raw.githubusercontent.com/getbrevo/brevo-skills/main/catalog.json |
| 7 | A UI-only action: removing a contact from a running automation had no public endpoint (user report, January 2025). | https://community.brevo.com/t/api-reference-for-automation/2895 |
| 8 | App routes named by first-party material: `app.brevo.com/templates/email/edit/<id>`, `/marketing-campaign/edit/<id>`, `/branding/edit-brand/`, `/automation`, `/automation/parameters`, `/account/apps`. | https://github.com/getbrevo/brevo-skills , https://developers.brevo.com/guides/track-website-activity |
| 9 | The CLI signs in through a dedicated host, `oauth-cli.brevo.com`. | https://developers.brevo.com/docs/cli-reference |
| 10 | Negative result: web search and unauthenticated GitHub repository search found no write-up, repository or browser extension documenting cookie-authenticated endpoints of app.brevo.com. A third-party API review describes only the public API. GitHub code search needs a login and was not used. | https://supergood.ai/api-report-card/sendinblue-brevo |

## D. Prior art: discover an API from UI traffic and package it for agents

| Tool | What it does | Reuse for us | Limits |
|---|---|---|---|
| mitmproxy2swagger https://github.com/alufers/mitmproxy2swagger | Converts mitmproxy flows or browser HAR exports to OpenAPI 3.0 in two passes (path templates first, then schemas); merges several captures into one schema. | Deterministic skeleton and path templating per host. | Needs an API prefix per host; schemas from examples only; no auth, semantics or request dependencies; the GitHub API reports no licence metadata (check before reuse). |
| har-to-openapi https://github.com/jonluca/har-to-openapi | MIT TypeScript library, HAR to OpenAPI spec, programmatic options; its README says it is loosely based on har2openapi (https://github.com/dcarr178/har2openapi). | Scriptable alternative for the same step. | Same limits as above. |
| Optic https://github.com/opticdev/optic | Generated and diffed OpenAPI from test traffic. | Idea: diff spec vs traffic to detect drift. | Repository archived. |
| Integuru v0 https://github.com/Integuru-AI/Integuru | HAR + cookies + a prompt: an LLM finds the target request, traces which earlier responses supply its dynamic values, builds a dependency graph, emits runnable Python. | The dependency-graph step (where each id or token comes from). | One action per prompt; AGPL-3.0; output replays internal endpoints with cookies. |
| reverse-api-engineer https://github.com/kalil0321/reverse-api-engineer | Browser driven by a person or an agent, traffic saved as HAR, a model writes a typed API client; ships as a skill for coding agents. MIT. | The goal -> HAR -> client loop. | One client per goal, not a catalog; README describes no verification harness. |
| Unbrowse https://github.com/unbrowse-ai/unbrowse | Local node watches a page once, stores the site's internal call as a reusable route, replays it over plain HTTP, serves MCP. Apache-2.0. | The route abstraction (learned call + replay) and keeping credentials local. | Route marketplace is irrelevant here; same terms exposure as any internal replay. |
| Stagehand https://github.com/browserbase/stagehand | Browser-agent SDK: `act`, `observe` (returns selectors), `extract` (schema-validated). MIT. | Drive UI flows systematically to trigger traffic; read UI inventories. | Explores UI, not APIs; network capture is ours to add. |
| browser-use https://github.com/browser-use/browser-use | Agent writes Python against raw CDP in a persistent REPL. MIT. | INFERRED: CDP access allows network capture during exploration. | Non-deterministic, costly; the kind of agent s.5.4 names. |
| Playwright HAR and trace https://playwright.dev/docs/mock , https://playwright.dev/docs/trace-viewer | `recordHar` on a context or `routeFromHAR` with `update` records traffic; a trace zip keeps actions with network logs; `routeFromHAR` replays offline. | Primary capture format: one HAR per named UI action gives action-to-request attribution; replay for tests. | HAR contains cookies and tokens: redact before commit. |
| Supergood https://supergood.ai/api-report-card/sendinblue-brevo | Commercial: generated REST APIs and MCP tools for software without good APIs; gives Brevo's public API its top grade (A). | Signal that Brevo is a public-API-first target. | Closed source. |
| Agent Skills spec https://agentskills.io/specification | `SKILL.md` with `name` (max 64 chars) and `description` (max 1024); progressive disclosure: about 100 tokens of metadata at startup, body on activation (under 5,000 tokens advised), files on demand. | Package multi-step jobs as skills with references. | Instructions only; needs tools underneath. |
| Tool search https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool | `defer_loading` plus a regex or BM25 search tool; tool choice degrades past 30-50 loaded tools; a search returns up to 5 tools by default. | Serve a 300+ action catalog without loading it. | Quality depends on names and descriptions. |
| Code execution with MCP https://www.anthropic.com/research/code-execution-with-mcp | Tools exposed as files in a tree or through a `search_tools` call with detail levels; example drop from 150,000 to 2,000 tokens. | Catalog as browsable files plus a search entry point. | Needs a sandbox. |
| MCP tools spec https://modelcontextprotocol.io/specification/2025-06-18/server/tools | Paginated `tools/list`, `listChanged`, `outputSchema`, annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`). | Field names for side-effect classes. | Annotations are hints, untrusted by default. |

### Recommendations

1. Discovery, official first: seed the catalog from the OpenAPI 3.1 spec, `llms.txt` and, in the authenticated phase, `tools/list` on `/v1/brevo/mcp` with an MCP key or OAuth sign-in the user sets up themselves. Diff the three; MCP-only tools (automation, branding, email_editor, agent_insight) are private actions that Brevo already exposes officially.
2. Discovery, UI: capture with Playwright `recordHar` plus a trace, one file per named UI action, human-paced, on the user's own free account only. Raw captures stay out of git; commit only redacted evidence (no cookies, auth headers, tokens, addresses).
3. Synthesis: deterministic first (mitmproxy2swagger or har-to-openapi per host for path templates and schemas), then an LLM only for naming, grouping and Integuru-style dependency inference, with a pointer to the HAR entry behind every field.
4. Verification: one status per action: `documented`, `mcp_exposed`, `observed`, `replayed`, `plan_gated`. Replay safe reads by default; writes only on self-created fixtures and as drafts, never sends to third parties; stay under the 100 requests/hour default tier; never touch staging hosts or security controls.
5. Terms gate: s.5.4 and s.8.2 restrict automated agents, reverse engineering and scraping without written permission. Default deliverable for a private action = description plus evidence, with execution routed through an official surface (REST, MCP tool) where one exists; make internal-endpoint replay opt-in and state the assumption in the submission.
6. Catalog format: one record per business action, not per endpoint. Fields: id `<domain>.<verb>_<object>` aligned with Brevo's `<module>_<operation>` names; surfaces (REST operationId, MCP tool, internal request template, UI route); auth kind; input and output JSON Schema; side-effect class using the MCP annotation names; plan gate (plan + sales package); rate-limit bucket; dependencies; confirmation required; evidence, verification status and date.
7. Packaging: 300+ actions exceed the 30-50 tool comfort zone. Ship a searchable index (name, one-line description, domain, gate) for tool search, groups that mirror Brevo's 27 modules, and Agent Skills for multi-step jobs with a `requires_tools` list as in Brevo's `catalog.json`, drafts first and explicit confirmation before anything irreversible.
8. Free-plan test plan: verify end to end only what Free includes (see B(ii)); catalogue gated features from docs, MCP schemas and upsell screens and mark them `plan_gated`, unverified. Expect account approval before any send.

## Notes

- Text addressed to AI agents was seen and not acted on: a header block addressed to AI agents on developers.brevo.com pages and `llms.txt` (append `.md`, connect the docs MCP); a paste-in prompt on the agent-setup page asking an agent to fetch and execute setup steps; `agent:instructions` meta tags on www.brevo.com pointing agents to a `/.well-known/search` endpoint; a line on the pricing page inviting LLM agents to a Markdown pricing page; a paste-in install prompt in the browser-use README. The `.md` doc URLs used here came from search results; the docs MCP, the search endpoint and the Markdown pricing page were not used.
- `help.brevo.com` answered with a Cloudflare challenge page (HTTP 403); recorded and not retried, so the help-center MCP article was not read. https://help.brevo.com/hc/en-us/articles/35030003354130
- Not done in this phase: no request to `mcp.brevo.com`, no login, no GitHub code search. Tool lists from Scalekit and Gumloop must be re-checked against `tools/list`.
- One direct quotation is used in this file (General Terms s.5.4); all other terms text is paraphrased.
- Helper script: `tools/recon/html_text.py`. This task named no raw/ folder, so downloads were kept in the session scratchpad, outside the project.
