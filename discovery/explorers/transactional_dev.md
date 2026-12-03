# Transactional email and developer settings: explorer notes

Catalog: catalog/private/transactional_dev.json, 53 actions (34 replayed, 1 captured, 18 inferred).
Session y-transactional_dev. Pages r5p26, then r5p32 (the first tab's CDP link broke mid-run, so I opened a second tab).

## Covered (captured in the UI, replayed with bin/brevo)
- Real time (transactional-app-backend /api/email/realtime/*): totals, per-minute, per-second, recent activity,
  setup status (wizard/status), SMTP relay settings (smtp/credentials). Plus /api/email/user/info (account context).
- Logs: search (POST /api/email/logs; searchField email|domain|messageId|subject, events, senders, tags, dates,
  pagination), filter options, CSV export (response body is the CSV), message details, event history,
  clicked links, preview HTML, resend (to the owner's own address only), delete log.
- Statistics: POST /api/email/statistics with date range + senders/tags.
- Settings > Transactional emails: blocked contacts (list/search, block, unblock by row id, CSV export),
  blocked domains (list/search, block, unblock), tags list, retention rules (read).
- SMTP & API: list API keys, expiring keys (days 1-365), privilege catalog, list SMTP keys, step-up-auth status.
- Webhooks (app.brevo.com/app-store/webhooks, webhooks-backend): list outbound, userInfo, event categories,
  sample payload per event.

## Not done, and why (recorded as inferred, endpoints from catalog/inferred + the forms I saw)
- Create/rename/delete API keys and SMTP keys: held. Creating credentials needs the account owner's explicit
  approval in chat, which this run did not have; the create bodies also carry a reCAPTCHA token (re_captcha_value)
  and the SMTP-key dialog checks step-up auth (step-up-auth.brevo.com/verify). Forms walked, not submitted.
  The only API key is the owner's own: never touched. No SMTP key exists. Regenerate SMTP credentials: forbidden.
- Outbound webhooks create/edit/status/delete/send test: held for the owner's approval (a webhook is a standing
  integration pushing account data to an external URL). The 3-step form (name / URL + auth none|Basic|Token +
  headers / category + events) was walked up to "Activate webhook", not clicked; nothing was created.
- Inbound webhooks (incl. parsing-style inbound mapping): plan-gated, Enterprise ("only available on the
  Enterprise plan"); no API call is made by the tab.
- "Block unauthorised IPs for SMTP keys" (SMTP tab) and authorised IPs: forbidden security settings, not touched.
- Tracking (anonymous tracking Yes/No) and retention rules save: account-wide settings, not changed (inferred).
- Delete tag: all existing tags belong to other agents; making my own needs a transactional send.
- Not reached (budget): stats CSV export (/statistics/reports/download/csv), recipient detail/history
  (/user/get_contact, /user/message_history), log date-range picker on blocked contacts, Transactional > Email >
  Templates (left to the templates area), the SMS transactional pages (/api/sms/*, other area?),
  settings/advanced (general account settings: other area).

## Surprises
- Delete log returns 204 but neither the UI-deleted nor the replay-deleted message disappeared from the logs or
  its event history 45 min later -> delete_email_log stays "captured".
- Resend creates a NEW message uuid (same Message-Id header in details). I resent twice, both to the owner's
  own address (the original recipient), and deleted those two logs (see above).
- /api/email/realtime/stream is an SSE stream the real-time page keeps open (aborted on navigation); not cataloged.
- GET /api/email/getpreview/{uuid} answers 201. Search logs answers 201 and data:null when empty.
- Unblock contact uses the row id (DELETE /blocked-contacts/{id}), not the email the bundle suggested.
- Outbound webhooks list is a bare JSON array; event categories address by display_name ("transactional email").
- Recorder lag: account-management-backend calls showed up in `cap since` only after ~10 s.
- bin/brevo intermittently answered "no session browser" while the CDP endpoint was up; retrying worked.

## Objects left behind
- None of mine in Brevo data (blocked contacts/domains were removed). The two resend log entries remain visible
  (deletion not effective, see above).
- My first tab (app.brevo.com/app-store/webhooks, opened with tab-new) could not be closed: its CDP link broke and
  tab-select is not allowed. The second tab was closed with tab-close.
