# Sales CRM explorer notes (session y-crm, 2026-12-03)

## Covered (catalog/private/crm.json, 56 actions: 51 replayed, 2 captured, 3 inferred)
- Activation: "Start free" on /crm/onboarding opened the pipeline wizard; "Skip" called
  complete_crm_onboarding (withDemoData:true), update-currency, welcomeDone. No billing involved.
- Deals: create (with optional follow-up task), list (board/list, filters by pipeline / linked contact /
  linked company), get (unified-objects), timeline, edit attributes, move stage, mark won, mark lost,
  reopen, delete. Won/lost/reopen/move are all PATCH deals-bulk/update-stage (action single_stage_update).
- Companies: list, duplicate check by name/domain, create (with contacts/deals), get, contacts, timeline,
  edit attributes, set linked contacts, delete, unified-objects record.
- Tasks: list (+counters), get, create, complete, edit, delete. Task types list.
- Notes: add / edit+pin / delete on any record (same endpoint as the contacts area).
- Attributes: list deal attrs, list all CRM attrs, stage rules, details-page groups, create / rename /
  delete custom attribute (UI on deals, replayed on companies).
- Config/reads: pipelines+config, plan limits, org info/config, CRM users, my CRM settings, saved views,
  contact picker search, rate-limit status, deals count per stage, set deal currency.

## Not done / why
- Pipelines create/rename/reorder/delete: plan-gated (Sales Essentials/Advanced; free plan allows 1
  pipeline). The only pipeline is the default one (not zz-agent), so update/delete were not executed;
  recorded as inferred from catalog/inferred/static-crm.json.
- Stage rules editing, deal card/form layout, pipeline-attribute visibility, views create/rename,
  imports/exports, merge companies, bulk owner assignment, files, missions/Aura: not reached (time budget).
- Custom objects (/objects): "Upgrade to unlock custom objects" (plan-gated); only plan/access reads.
- Tickets (/tickets): "Available in the Sales Advanced pack" (plan-gated); only userInfo read.
- "Adicionar pacote" buttons (add pack) are billing: observed, not clicked.

## Surprises
- No CSRF header: the app calls GET csrf/token?form_id=post.deal first, gets {"token":""} and sends none.
- Closed (won/lost) deals cannot be edited in the UI ("reopen first"); the API PATCH still works.
- objectType spelling varies: create attribute accepts "deal" / "companies" ("company" -> 400);
  rename uses "deals"/"companies"; attribute-group-view accepts deal/contact but not company;
  views-manager accepts company but not deal.
- GET company/{id} returned linkedDealsIds [] while the link existed (deals filter finds it).
- unified-objects deal/company records lag the CRM by minutes.
- Cloudflare 429 "Um momento" on first navigation (other agents' load); cleared after ~3 minutes.
- bin/brevo often failed with "no session browser": connectOverCDP exceeded its 30 s default timeout
  with ~27 open tabs. Replays then used scratch-crm/rep.sh: the exact `bin/brevo run --dry-run` request
  executed by fetch from a hidden iframe in my own app.brevo.com tab (same method as the executor).
  Suggest raising the connectOverCDP timeout in tools/brevo.ts.
- playwright-cli commands with stdout redirected to /dev/null were sometimes silently not applied;
  piping through grep worked.

## Objects left behind
- Sample deal "Sou um exemplo de oportunidade. Este é o meu nome." (demo data the onboarding Skip
  created; I moved it to Won and then Lost). Not prefixed, left in place.
- Deal currency set to BRL (by onboarding), CRM onboarding marked done, explore panel dismissed.
- All zz-agent-crm deals, companies, tasks, notes, attributes and contact 48 were deleted.

## Repairs
- crm.complete_crm_onboarding: still "captured", not a template defect. The fresh agent got HTTP 400
  "This Organization already has completed Onboarding." The template matches capture c131540 (PATCH
  JSON {withDemoData, pushAllowed}, Origin app.brevo.com, cookies only). Onboarding runs once per
  organization and was completed during discovery. crm.get_organization_config still returns
  crmOnboardingDone=true, and no action resets it. I rewrote the description, inputs and notes so an
  agent checks crm.get_organization_config first and reads the 400 as "already done" instead of
  retrying.
