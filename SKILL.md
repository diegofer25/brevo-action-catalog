---
name: brevo-actions
description: Execute business actions in a Brevo account (contacts, lists, campaigns, templates, automations, CRM, conversations, settings...) through a catalog of public API operations and private web-app endpoints. Use when a task means doing something inside Brevo.
---

# Brevo action catalog

Every action is one thing a user can do in Brevo, with a request template you can execute
without touching the UI. Three surfaces, one command:

- **public** (`api.*`): the documented REST API (`api.brevo.com/v3`), authenticated with the account's API key.
- **private** (`<area>.*`): endpoints the Brevo web app calls that the public API does not offer. They
  run inside the signed-in browser session, from the page origin the web app itself uses.
- **mcp** (`mcp.*`): the few capabilities only Brevo's official MCP server offers (brand kit, email
  editor conversion). Everything else on that server duplicates the public API and is not repeated here.

`catalog/INDEX.md` lists every action on one line (id, surface, kind, status, name), grouped by area.

## Commands (run from the repository root)

```bash
bin/brevo search create contact list        # find actions by words; shows id [visibility/kind/status]
bin/brevo describe contacts.create_list     # inputs (JSON Schema), request template, outputs, evidence, notes
bin/brevo run contacts.create_list '{"name":"Q3 leads"}'           # execute; prints {ok,status,extracted,data}
bin/brevo run contacts.create_list '{"name":"Q3 leads"}' --dry-run # show the resolved request, send nothing
bin/brevo session                            # is the browser session alive (private actions need it)
```

- `extracted` holds the action's named outputs (for example the id of what was created). Chain
  actions by passing those values as inputs of the next one.
- Big responses are truncated: add `--full`, or `--out file.json` to save the whole result (the same
  `{ok, status, extracted, data}` envelope, untruncated).
- A few actions (Brevo Conversations) travel over a websocket instead of HTTP; you call them the same
  way. A subscription answers `data.documents`, a method answers `data.result`.
- Files: an input described as a local file path is uploaded as a typed multipart part. A response
  that is a file (PDF, CSV export, image) comes back as `{binary, contentType, bytes}`; add
  `--out <file>` to write the raw bytes.
- Actions whose kind is `destructive`, `sends_messages`, `billing` or `account_security` refuse to run
  without `--yes`. Add it only when the user asked for that effect.
- Many actions need an id from another action (a list id, a deal id...). `describe` says which
  action provides it in `notes` or in the input's description.

## Choosing an action

1. Prefer `public` when both exist (`public_equivalent` names the operation): it is a stable contract.
2. Then the strongest `status`: `verified` (a fresh agent executed it from this catalog) >
   `replayed` (re-executed with new inputs after discovery) > `captured` (seen once in web-app
   traffic) > `documented` (public spec, not executed here) > `inferred` (endpoint known, never run).
3. Read `notes` before running: plan limits, preconditions, side effects.

## Credentials (from your vault, never from this repository)

- `BREVO_API_KEY`: the account's API key, used for public actions. Export it, inject it with your
  vault's CLI, or put it in `.env` (git-ignored).
- `BREVO_MCP_API_KEY`: only for `mcp.*` actions; an API key created with the MCP option enabled.
- Browser session, for private actions: a person signs in once in the session browser:
  `npm run session -- open https://app.brevo.com`, then signs in with the vault's email and
  password. Brevo's login is protected by CAPTCHA, so this step is human by design. The session lasts
  about 15 days. Do not copy its cookies into another HTTP client: Brevo revoked the session when the
  cookie was replayed from outside the browser (observed 2026-12-02); `bin/brevo` keeps every private
  call inside the browser for that reason.

## Errors

- `the browser session is signed out` or HTTP 401/403 with `auth_required`: ask a person to sign in again.
- HTTP 429, or a "Just a moment..." page: rate limited. Wait and slow down. Never try to get past it.
- 4xx with a validation message: compare your input with `describe`; the message usually names the field.
