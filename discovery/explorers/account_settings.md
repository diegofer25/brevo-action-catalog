# Account and settings explorer (session y-account_settings)

74 records in catalog/private/account_settings.json: 60 replayed, 1 captured, 13 inferred.

## Covered (captured in the UI, then replayed with bin/brevo)
- Senders (sdm-backend.brevo.com): list, validate, create (owner address), send verification code, get, rename, delete.
  I stopped at the emailed-code step. The code went to the owner's mailbox 3 times: 2 from the UI, 1 from the replay.
- Domains: add, set config option (cname), DNS records per provider, full config, verify records, provider list, delete.
  Test domains: zz-agent-k7q2.example.com (UI) and zz-agent-r3x9.example.com (replay). Both were deleted.
- Dedicated IPs: list, active list, available-for-sender list, sender/IP feature flags.
- Sending cadence: GET. Its frequency cap and overload updates are plan-gated (inferred).
- Profile: get and update. I set the website through the UI, then reverted it through the replay.
- General settings: timezone, time/date format, notification preferences, invoice email, support access.
  I changed the time format to 12h and reverted it to 24h through the replay. Timezone list.
- Language/localization: I switched to en_US in the UI, then reverted to pt_BR through the replay.
- Users: members and invitations list, partner users, invitation limit, user-management context, activity (audit) log search, members filter.
- Security: 2FA setup (read), authorised IPs list (also type=undetected), IP protection toggles (read).
- Deliverability center (/compliance): account validation status, score breakdown, score history, deliverability support data.
- Billing (view only): account billing context, current plan, credits usage, plans, plans per vertical/term,
  dedicated IP count and price, special discount, currency, billing address, payment methods, invoices,
  upcoming invoice, virtual bank accounts, credit notes, credit balance.
- App store: categories, app detail, installed integrations, Integry integrations, app-store account info.
- Org Localization (multi-language emails): GET settings. Saving them is plan-gated: Professional.

## Not executed (recorded as inferred)
- Forbidden: change password (form seen on Profile > Password; no record), close account, invite users, 2FA enable,
  authorised IP add/remove/toggles, billing address update, add payment card, upgrade checkout.
- Plan-gated: invite users (Standard), frequency cap and email overload (Upgrade button, plan not named),
  content localization (Professional), SAML (Enterprise: no SAML tab under Security), dedicated IPs (upgrade).
- Profile > Legal documents is static links only, so it has no action.

## Left to other areas (already in their files)
- notification-list (contacts.list_process_notifications), event logs (automations.search_event_logs etc.),
  app store /apps search (commerce_analytics.list_store_plugins), API/SMTP keys (transactional_dev).
- "Individual email" settings are served by conversations-app.brevo.com, and connecting a mailbox is OAuth. Not covered.

## Surprises
- captures/log.jsonl is now larger than 512 MB. `npm run cap -- since/show/grep` crash with ERR_STRING_TOO_LONG
  (tools/lib.ts readLog uses readFileSync). From the Users step on, I read the log with a tail-reading copy kept in
  my session scratchpad. The tools need a streaming readLog.
- The redactor masks the timezone value (America/Sao_Paulo) as «cookie:80ebb17f» in captures. Real values came from replays.
- Profile update: the UI sends eHawkTalon, a browser fingerprint string. Replay works without it.
  The UI also silently changed stateCode from '' to 'AL' (the Brazil state picker default). I reverted it to ''.
- Profile and general-settings updates replace every field, so callers must send the current values (from the GET).
- Editing a sender's name makes the UI re-send the verification code email.
- Sender list/domain list return 400 validation_failed without limit and page.
- Domain names with "_" are rejected (INVALID_DOMAIN_FORMAT). The zz-agent-account_settings- prefix cannot be used for domains.
- No CSRF headers were needed for any captured write. Every call runs from origin https://app.brevo.com.

## Objects left behind
None. Domains: 0. Senders: only the original ACME. Profile, time format and locale are back to their original values.
Not reached within budget: Aura AI control center, UTM parameters, the 'Upgrade plan' tab and the cart flow beyond reads,
trusted devices (no UI entry seen), activity-log CSV export.

## Repairs
- account_settings.get_deliverability_support_data (fresh agent: HTTP 400 "deliverability support data is nil").
  Template checked against the UI capture c201097 (read from captures/log.jsonl with grep, since `cap show` still crashes on the
  oversized log): GET, no query, no body, cookies only, Origin https://app.brevo.com. It matches. The UI's own call got the same 400.
  Cause: plan-gated (no deliverability support on the free plan), not a template bug. Description now says the 400 means
  "not in your plan"; notes start with "plan-gated:". Replayed 2026-12-02: same 400. Status stays "captured". No public equivalent.
