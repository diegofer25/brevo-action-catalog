# Brevo, mapped into an agent-ready action catalog

Take-home for the Senior AI Systems Engineer role. The brief: reverse engineer Brevo into a catalog
of business actions that a fresh AI agent can execute, both through the documented API and through
the private endpoints the web app uses, without repeating the UI steps.

<!-- NUMBERS:START -->
| surface | actions | verified by a fresh agent | replayed | captured | documented | inferred |
|---|---:|---:|---:|---:|---:|---:|
| private: the web app's own endpoints, run inside the signed-in browser | 1848 | 810 | 20 | 17 |  | 1001 |
| public: REST API with the account's API key | 306 | 119 |  |  | 187 |  |
| mcp: only what Brevo's MCP server offers beyond the REST API | 10 | 7 |  |  | 3 |  |
| **total** | **2164** | **936** | **20** | **17** | **190** | **1001** |

Coverage is measured against a feature map of 1,765 things a user can do in Brevo (built from 715 help-center articles and the API spec, all plans included): **1,067** have at least one catalog action; for **477** of them that action was executed here (replayed or verified), 183 more go through a generic action that was executed with another variant (one trigger type of "add a trigger"), 6 were captured in live traffic, 170 rest on the public spec and 231 on code reading alone. The mapping was made by one set of agents and pruned by a second, skeptical one (`discovery/coverage/`). Of the 873 core (P0) actions, 598 are covered and 392 executed.
<!-- NUMBERS:END -->

## Start here

| If you are | Read |
|---|---|
| an agent that has to do something in Brevo | [`SKILL.md`](SKILL.md), then `bin/brevo search <words>` |
| an agent runtime without a shell | `npm run mcp:serve`: the same catalog as an MCP server with three tools (`brevo_search`, `brevo_describe`, `brevo_run`) |
| a reviewer who wants the catalog | [`catalog/INDEX.md`](catalog/INDEX.md) (one line per action) and [`catalog/catalog.json`](catalog/catalog.json) (everything, one file) |
| a reviewer who wants the proof | [`catalog/RELIABILITY.md`](catalog/RELIABILITY.md), [`verification/`](verification) and [`evidence/`](evidence) |
| curious about how it was built | the rest of this file, then [`tools/`](tools) |

```bash
npm install
bin/brevo search create segment          # find actions; prints id [surface/kind/status] name
bin/brevo describe lists_segments.create_segment
bin/brevo run api.get_account            # public action, needs BREVO_API_KEY
bin/brevo run lists_segments.list_lists '{}'   # private action, needs the signed-in session browser
```

## Running it with your own account

Nothing secret is in this repository. A reviewer (or the consuming agent's vault) supplies three things at runtime:

1. **`BREVO_API_KEY`** for public actions. Export it, inject it from a vault CLI
   (`op run --env-file=.env -- bin/brevo run ...` or equivalent), or copy `.env.example` to `.env`.
2. **`BREVO_MCP_API_KEY`** only for the ten `mcp.*` actions (an API key created with the MCP option on).
3. **A signed-in browser session** for private actions:
   ```bash
   npm run session -- open https://app.brevo.com   # opens a real Chrome with its own profile under .auth/
   # sign in there once with the vault's email and password (or Google), then:
   bin/brevo session                                # -> "session alive at https://app.brevo.com/..."
   ```
   Brevo's login sits behind a CAPTCHA and Cloudflare, so the sign-in is done by a person (or an
   agent with a password manager and a human for the challenge). It lasts about 15 days. After that
   every private action is a plain command; no UI step is repeated.

Requirements: Node 22.6+ (TypeScript runs natively, no build step), Google Chrome, and `uv` only if
you want to regenerate the public catalog from the OpenAPI spec.

## The catalog

One record per thing a user can do, the same shape on all three surfaces (`public_api`, `browser_session`, `mcp`),
so the consuming agent does not care which one it is using. Abridged:

```jsonc
{
  "id": "email_campaigns.suspend_campaign",
  "name": "Suspend (unschedule) a scheduled campaign",
  "kind": "write",       // read | write | destructive | sends_messages | billing | account_security | integration
  "inputs": { "type": "object", "properties": { "campaignId": { "type": "integer" } }, "required": ["campaignId"] },
  "request": { "transport": "browser_session", "origin": "https://app.brevo.com", "method": "PUT",
               "url": "https://email-campaigns-backend.brevo.com/email-campaign/api/{campaignId}/suspend" },
  "status": "verified",  // inferred < documented < captured < replayed < verified
  "public_equivalent": "updateCampaignStatus",
  "evidence": { "captures": ["c033726"], "ui_path": "Campaigns > ... > Suspend" },
  "notes": "preconditions, plan gates, side effects, quirks"
}
```

- **Search, describe, run**: three commands (or three MCP tools) instead of two thousand tool definitions in
  the context window. Search ranks equal matches by evidence, so a verified action comes before a guess.
- **`status` is evidence, not confidence.** `captured`: seen in live traffic. `replayed`: the explorer ran it
  again through the executor with other inputs. `verified`: a fresh agent, given only `SKILL.md` and the
  catalog, ran it and confirmed the effect with an independent read. `inferred`: read from the JavaScript
  bundles, never called; a hypothesis and labelled as one.
- **`kind` is a safety rail.** `destructive`, `sends_messages`, `billing` and `account_security` refuse to run
  without `--yes`.

## Approach

The plan was to treat "coverage" and "reliability" as things to measure, then design the discovery so both
numbers come out of the pipeline instead of out of a summary:

```
 public recon ──► feature map: what a user can do (715 help-center articles + API spec) = the coverage denominator
       │          public catalog, generated from the OpenAPI spec
 session broker ─ a real Chrome with its own profile; a person signs in once, agents only attach
 flight recorder  passive, over CDP: every exchange of every tab → log, secrets replaced at write time
 explorers ────── one AI agent per product area: mark → do it in the UI → read the captures since the mark →
       │          write the action record → replay it through bin/brevo with new inputs → clean up
 verifiers ────── fresh agents with only SKILL.md and the catalog: execute, confirm with an independent read;
       │          fail → repair agent → verify again
 passive lanes ── bundle static analysis (endpoints nobody clicked, kept as `inferred`; promoted to `captured`
       │          when the recorder later saw the same call succeed, or verified when a fresh
       │          agent's read probe passed), read-only crawl
 build ────────── lint every record, fold verification into statuses, measure coverage of the feature map
```

Nothing above is Brevo-specific except one host pattern (`tools/lib.ts`), the seed URLs and the list of
product areas; pointing it at another product means changing those three.

**What I prioritized, and why**

1. **Private actions first.** The public API is already a contract and was generated mechanically; the value
   is in what sits beyond it (segments, forms, folders, editor and settings operations).
2. **Reliability over count.** An explorer saying "it works" is not evidence, so most tokens went to replay
   and to fresh-agent verification. Whatever nobody executed stays visibly lower on the ladder.
3. **Core objects of the free plan before the long tail**: contacts, lists and segments, forms, campaigns,
   templates; then SMS/WhatsApp/push, automations, transactional, CRM, conversations, settings, commerce.
4. **Reversible writes only.** Agents create their own `zz-*` objects and delete them. Billing, account
   security, user management, OAuth connections and sends to anyone but the account owner are catalogued
   when seen, never executed.

**Findings that changed the design** (the real-usage pains)

- **Brevo revokes a session whose cookie shows up outside the browser** (`403 auth_required`, browser signed
  out). So private actions never export cookies: the executor runs `fetch()` inside a tab of the signed-in
  Chrome, from the origin the web app itself uses. It is the only transport that survived.
- **Cloudflare rate-limits fast navigation** (429, then a managed challenge). Everything paces itself and
  stops on a challenge; nothing here touches one.
- **Chrome's protocol drops non-string request bodies**, which is how several Brevo backends are called. The
  recorder injects a page shim that reports them (`req_body_via: page-shim`).
- **Brevo's official MCP server is the public API again**: 290 of its 300 tools map one to one to REST
  operations. Only the 10 that do not became `mcp.*` actions.
- **Conversations is a Meteor app**: its actions are DDP frames on a websocket, not HTTP calls, and the
  HTTP fallback is unusable behind a non-sticky load balancer. The executor got a DDP mode that runs in the
  same signed-in tab, so those actions are called like any other.
- **Things only fresh-agent verification found**: PDF downloads arrived corrupted (the executor read every
  body as text) and image uploads were refused (file parts had no MIME type); `my.brevo.com` redirects its
  bare origin, so legacy actions need a page URL as origin; listing webhooks on an account with none returns
  400; three public upload operations need multipart, which the spec-driven generator had missed. All fixed
  and verified again. See `catalog/RELIABILITY.md`.

## How AI was used

- **Tools.** Claude Code as orchestrator, its Workflow tool for deterministic multi-agent scripts,
  `playwright cli` as the agents' hands in the browser, and the tooling in `tools/` (written in the session):
  TypeScript for what touches the browser or runs at action time, Python for offline processing.
- **Models.** Claude Fable 5.2 as orchestrator and for the first agents; Claude Opus 5.5 for explorers and
  verifiers once the token budget became the constraint; Claude Sonnet 5.5 for the offline coverage mapping.
- **Workflows.**
  | workflow | shape |
  |---|---|
  | public recon | parallel readers (OpenAPI, help center in 5 buckets, app surface, terms and prior art) → synthesis → completeness critic |
  | private discovery | 12 product areas, 4 to 5 at a time: explore → fresh-agent verify → repair → verify again |
  | repair and re-verify | per area: fix what fresh agents could not run or found unclear, then verify what had no pass yet |
  | public verification | fresh agents with the API key and a call budget under the rate limits, two rounds |
  | static analysis | 34 offline agents over 5,031 downloaded bundles; output is `inferred` only |
  | inferred read probe | 18 fresh agents, 8 at a time, ran the 427 code-read GETs → repair from their diagnoses → fresh re-verify; 214 became `verified`; 8 turned out to duplicate explorer actions and were merged |
  | coverage mapping | feature map × catalog: 10 agents match, 10 skeptics prune; coverage is measured, not asserted |
- **Division of labour.** Agents click, read captures and write records. Code does what must be exact:
  redaction, request templating, execution, lint, merging, statistics. The table at the top is generated by
  the build, not written by a model.

**What I had to fix or verify outside the agents' own reports**

- The session revocation above: the first plan (export cookies, replay over HTTP) was wrong and cost a
  sign-in. Found by testing the transport before building on it.
- A privacy leak in my own recorder: it briefly logged non-Brevo sites open in the same Chrome. It now
  records first-party hosts only, and the log was purged.
- A redaction false positive (a cookie whose value was a URL got that URL replaced everywhere).
- Explorer records that claimed `replayed` without an executable request. The build now lints every record,
  and the fresh-agent pass exists because of this.
- Executor bugs reported by the verification agents while using it as a consumer would (`describe` crashing
  on large records, write actions without named outputs, the origin redirect).
- Parallel agents sharing a scratch folder overwrote each other's helper and mis-filed 29 result lines;
  scratch folders are per agent since.
- Templates read from code that were wrong in ways only a call shows, found by the read probe: retired
  hosts of old micro-frontends, a feature flag that moves one API to another host, parameter names and
  enum values the bundle did not make obvious, a public header the Meetings backend requires. 25 were
  repaired from the agents' diagnoses and the bundle; 22 then passed a fresh agent.
- Scale problems of my own tooling, reported by the agents: the capture log passed V8's 512 MB string
  limit and the reader crashed for every explorer; a leak of executor tabs (27 open) made the CDP attach
  time out. Both fixed mid-run.

## Known gaps and limitations

- **Terms of use.** Brevo's General Terms restrict automated navigation (s.5.4) and reverse engineering
  (s.8.2). This ran on a free account created for the exercise, at human pace, without touching any security
  control. Assumption, as in the brief: the consuming agent has authorized access; against a vendor in
  production that means the vendor's permission.
- **One account, free plan.** Verified on a single account. A quarter of the feature map is tied to a paid
  plan (A/B tests, landing pages, WhatsApp, web push, sub-accounts, most of the sales suite); what the free
  account cannot open is catalogued from the spec or from code at best.
- **`inferred` is still close to half the count.** Every inferred read (GET) was probed by a fresh agent:
  214 passed, about 200 were skipped because this account lacks the plan, the app or the data (the
  diagnosis is on each record), 8 still fail. What stays `inferred` is mostly writes and deletes read from
  code, never called, plus the guarded kinds below.
- **Sign-in is human** (CAPTCHA), about every 15 days, and private actions need the session Chrome running.
- **Private endpoints have no contract** and will drift. Input schemas are what the UI sent, not everything
  the endpoint accepts.
- **Not executed by design**: billing, account security (API and SMTP keys included), outbound webhooks,
  sends to third parties, OAuth integrations. They are in the catalog with a guarded `kind`, unverified.
- **Residue in the test account**: a few objects Brevo offers no way to delete (two SMS sender-ID drafts,
  an auto-created push application, one template created through the MCP editor tool).
- **The redactor errs on the side of masking**: a cookie that held a timezone made that timezone masked in
  the local log. Nothing leaks, but a capture can hide a harmless value.
- **The coverage denominator and the feature-to-action mapping are AI-made**, spot-checked, not audited.
- **Rate limits.** Most public endpoints allow about 100 requests per hour on the free tier, so public
  verification covered part of the 306 operations.
- **Only run against Brevo.** "It transfers to another product" is a design claim, not a result.

**With more time**

1. Close the loop on drift: schedule the verification workflow; a failure opens a repair agent with fresh
   captures, and every failure becomes a permanent regression case.
2. Run the `inferred` writes and deletes on fixtures the agent creates and removes, and learn input schemas
   by reading the validation errors of deliberately invalid writes.
3. One account per plan tier to lift the plan gates; session Chrome in a container with credentials from a
   secrets manager.
4. Diff the bundles on every deploy to spot new endpoints before anyone clicks them.

## Repository map

```
SKILL.md        instructions for the consuming agent
bin/brevo       the executor: search, describe, run, session
catalog/        source records per surface; catalog.json, INDEX.md, RELIABILITY.md, STATS.json
verification/   raw results of the fresh-agent runs, one JSON line per attempt
evidence/       shape of every cited capture and every executor run, values removed
recon/          public recon: API inventory, help-center index, feature map, terms and plan notes
discovery/      seeds, crawl output, bundle endpoint candidates, explorer notes, coverage mapping
tools/          session broker, recorder, capture reader, executor, MCP server (TypeScript);
                catalog builders, bundle miner, coverage and evidence export (Python)
```

Not in the repository, on purpose: `.env`, `.auth/` (browser profile, salt, taint map) and `captures/` (the
redacted traffic log, which still contains account data).
