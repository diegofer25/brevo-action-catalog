# SMS, WhatsApp and push explorer notes (2026-12-02)

Catalog: catalog/private/sms_whatsapp_push.json, 59 actions (43 replayed, 2 captured, 14 inferred).
Earlier interrupted run left 17 records: completed their name, kind, description and inputs.

## Covered
- SMS campaigns (unified-campaign-creation.brevo.com): list/search (searchText), create draft, get,
  edit message, set recipients, recipient count, credit breakdown, rename, duplicate, delete (array
  of ids: DELETE /sms-campaigns/api/campaigns {ids}), plus account flags, config, short-link domain.
- SMS sender IDs (compliance-centre.brevo.com): list, country list, country form schema, save draft
  (POST /sms/senders isSubmit:false), edit draft (PATCH ?sender=&country=), get one, compliance status.
- Transactional SMS (transactional-app-backend-sms.brevo.com): setup status, real-time activity,
  real-time totals, logs search, tags, statistics, blocked numbers.
- Web push (push-api.brevo.com): list applications, create application, website name and
  subscription prompts, frequency caps, UTM parameters, tracker and contact sync. Also push campaign
  list and web push onboarding config (push-campaign-api).
- WhatsApp (whatsapp-api.brevo.com): client info, campaigns, templates, business accounts, config,
  upsell eligibility are readable. Writes are recorded as inferred (see below).

## Could not do
- WhatsApp: plan-gated (Professional). Every WhatsApp route redirects to
  /whatsapp-campaign/activate-pro-plan. Template/campaign writes are inferred from the app code.
  Connecting a WABA or verifying a phone number is a third-party integration: observed, not executed.
- SMS campaign tags and folders: plan-gated (upgrade dialog, plan not named). No request was made, so
  the templates are guesses (inferred).
- Sending SMS, test-sending SMS, submitting a sender ID for carrier review (isSubmit true): not done
  (costs credits / real regulatory filing).
- Transactional SMS Real time / Statistics / Logs screens show a setup wizard until one transactional
  SMS is sent ("Funciona!" stays disabled). The statistics, totals and blocked-contacts calls were
  run directly from the app-code templates and worked (status replayed, notes say not seen in the UI).
- Log search with searchText returns 500 "failed to create sms database" on an account that never
  sent SMS. A search without text works.
- Deleting sender ID requests: the app code calls DELETE /sms/sender-ids {ids}, but the server
  answers 404 "page not found" (also for /sms/senders and /sms/sender-ids/{id}). No delete control
  in the UI. Kept as inferred.
- Not reached: push campaign create/edit, web push website onboarding (push-campaign-api /po/*),
  iOS/Android push credentials, SMS campaign reports (reports.brevo.com, no sent campaign), RCS,
  wallet campaigns, MMS media upload.

## Surprises
- Opening /push-settings for the first time silently creates the push application
  (POST /brevo/createApplicationFromPushSettings) when GET /v1/applications returns 400 "No staff
  or application".
- PATCH /v1/applications/{id} is a JSON merge patch: send only the keys to change; null removes a
  nested key (subscriptionBell), but UTM keys set to null are kept with a null value.
- Responses with secrets: push application PATCH responses include clientSecret; whatsapp
  client/info and push-campaign-api client/info include auth_token. No action needs them as a header.
- Several bodies come back as JSON text, not parsed JSON (country list, country form, WhatsApp
  config, transactional SMS statistics).
- Sender draft edit: the query `sender` carries the new sender ID, while formData.senderId kept the
  old value, and the server renamed the draft.
- bin/brevo sometimes fails with "no session browser at 127.0.0.1:9222" when many agents share the
  browser. Retrying after ~10 s worked.

## Left behind
- Sender ID drafts ZZAGENT2 and ZZAGENT3 (Brazil, status draft): they cannot be deleted (see above).
- Push application 01example0appid0 "ACME", created by the app on the first visit. Its settings were
  put back to their defaults (name ACME, no bell, caps 10/day, contact sync on). The UTM keys are
  still stored with null values.
- All zz-agent SMS campaigns were deleted (23, 26, 31, 32).

## Repairs

- **sms_whatsapp_push.update_sms_campaign_content** (reported failure: HTTP 400 "cannot unmarshal bool into ... compliance"). The template was wrong: the capture c080441 shows `compliance` is an object `{compliance_toggle, org, stop_keyword}`, not a boolean. I replaced the `compliance` input with `compliance_toggle` (boolean), `compliance_org` and `compliance_stop_keyword` (strings), all required, and built the object from them in the body. Replay: create_sms_campaign zz-agent-sms_whatsapp_push-fix1 (id 49) -> update with the toggle off -> 204, then with the toggle on ("zz-agent org", "STOP") -> 204; get_sms_campaign 49 showed the new message and the compliance object each time. Status: replayed.
- **sms_whatsapp_push.delete_sms_campaigns** (found while cleaning up). The body used `{{campaign_ids}}` but the inputs schema was empty, so `describe` gave no hint. I declared `campaign_ids` (integer array, required). Replay: deleted campaign 49 -> 200 {result:OK}; get_sms_campaign 49 -> 404.
- **search_transactional_sms_logs, get_transactional_sms_statistics, list_transactional_sms_blocked_contacts** (same class of bug: the templates used placeholders with no declared inputs). I declared startDate/endDate (ISO UTC, taken from capture c136251), limit/page/skip, and the optional searchText/searchField/search. Re-run with bin/brevo: 201, 200, 200 (empty data, as before).
