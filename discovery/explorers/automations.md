# Automations (automations)

Catalog: catalog/private/automations.json, 60 records (58 replayed, 1 captured, 1 inferred). Account is on the Free plan.

## Hosts
- workflow-apis.brevo.com/v1: almost everything (workflows, triggers, steps, status, audience settings, reporting/*, logs/activecontacts, messages listing, AI builder). Origin https://app.brevo.com, cookies only, no CSRF or extra headers.
- automation.brevo.com (legacy Sails backend, loaded in an iframe): scenario logs (default/getEventData) and scenarios/getAllSteps.
- automation-engine-http-public.brevo.com: processing-details. events-management-http.brevo.com: Event logs page (categories, category events, search).

## Coverage
- Workflows: list, list names, get (graph), get description, get audience settings, create from template, create blank, create with AI (chat + generate), rename, duplicate, activate / pause (PUT status), activation check, delete (PUT status "delete").
- Editor: add trigger, configure trigger (list filter), duplicate trigger, delete trigger; add step, configure delay / send-email / update-contact-attribute steps, duplicate step, deactivate step, delete step; trigger/action type catalog and form definitions; contact attributes; goto mapping; tracker check; unified events.
- Settings tab: re-entry, exit conditions (save_audience_settings).
- Activity / reports: step stats, channel performance, breakdown by step/domain/device/link, unsubscribes, step list.
- Logs: scenario logs, contacts in scenario, all steps; Event logs page (categories, events, search).
- Messages page: list automation messages (search, filters), message usage per template.
- Test: search test contact, test messages (sent only to the account owner, contact 1).
- Sidebar/meta: metaInfo, contact usage, deferred emails, processing details, banner details, option flags.

## Not done / limits
- Tags on automations: plan-gated (upgrade dialog "unlock tags"), recorded as inferred (assign_workflow_tags) with the reads only.
- ai_chat stays "captured": not replayed because every run costs LLM usage (ai/state reported about 0.13 USD for the plan step). It returns an SSE stream, not JSON.
- Not reached (budget): rename step (steps/customize-name), move/swap steps, undo delete, restart conditions, remove a contact from a workflow, classic-editor endpoints, e-commerce onboarding, sender validator. catalog/inferred/static-automation.json still lists them as hypotheses.
- Status "inactive" (deactivate) is in the set_workflow_status enum from the app code; only active, pause and delete were captured.

## Surprises
- Creating a workflow from a template, or with a send-email step, creates a copy of an "Automation Template - Welcome mail" email template (ids 36, 38, 43 here); the send-email step UI also PUTs unified-templates.brevo.com/email/templates/{id}.
- createcustom with is_default true appends " #<id>" to the name; the AI builder did too ("zz-agent-automations-ai-1 #7").
- Duplicates are named "[COPY]<name>" (so they lose the zz-agent prefix at the front).
- Delete is PUT /workflow/{id}/status {"status":"delete"}; DELETE step/trigger send a JSON body.
- Every create/status change also fires POST workflow/sendEvent (analytics, returns status false); not needed for replay.
- Exit conditions only show in get_workflow?audience=true, not in the plain graph.
- The browser host was very loaded (load average above 60): some bin/brevo runs failed with "no session browser" and succeeded on retry.

## Left behind
- Nothing in automations: workflows 1-7 deleted (list_workflows returns 0) and list 41 (zz-agent-automations-list-1) deleted.
- Automation email templates 36, 38, 43 are no longer found by the template API after the workflows were deleted (TEMPLATES_NOT_FOUND).
- Two test emails went to the account owner only (UI test and its replay).
- The AI builder session ec13f9e3-... stays in the AI history (no delete endpoint seen).
