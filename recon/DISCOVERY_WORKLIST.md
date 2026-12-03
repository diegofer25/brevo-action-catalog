# Brevo discovery work-list for the authenticated phase

Built 2026-12-02 from `recon/feature-map.json` (`python3 -I tools/recon/merge_feature_map.py`): 1,759 actions in 29 areas,
883 P0 / 180 P1 / 696 P2, 461 mapped to a public operationId, 118 of them public-API-only (no help-center article).
Sizes below are action counts from that file. Sources are cited in each action's `sources` (`hc:<id>` = https://help.brevo.com/hc/en-us/articles/<id>, `oas:<operationId>` = https://api.brevo.com/v3/swagger_definition_v3.yml).

## Ground rules (from recon/constraints-and-prior-art.md and recon/app-surface/auth-notes.md)
- Decide the terms question first. General Terms s.5.4 forbids robots and "intelligent agents" navigating the Services; s.8.2 forbids reverse engineering and scraping without written permission (https://www.brevo.com/legal/termsofuse/). The user decides; the default is a human-driven browser with HAR capture.
- Use the user's own free account only. The user does login, new-device 2FA and every step-up OTP by hand. No scripted login, no reCAPTCHA handling, no `?recaptcha=false`.
- Test data: every object name starts with `zz-agent-test-`. Contacts use only addresses and phone numbers the user owns. Each chain ends by deleting what it created, in reverse order.
- For each action, record the UI route; the XHR method, host and path; the request and response JSON shape; the status; and the matching public operationId, or `private`. Commit only redacted evidence: no cookies, tokens, keys or addresses.
- Pace like a human. Keep public-API replays under the 100 requests/hour default tier (https://developers.brevo.com/docs/api-limits). Never touch `*.51b.dev`, `*.brevo.dev` or `*-st-gke` staging hosts.
- OBSERVE ONLY means open the screen, capture its GET traffic and the form shape, and stop before the final submit, confirm, buy or connect button.
- Entry-URL tags: [hc] = linked from a help-center article (recon/help-center/app-links.tsv, OBSERVED). [mfe] = route prefix in the SPA route table (recon/app-surface/hosts.md App. A, OBSERVED). [cfg] = backend host in the production config (hosts.md App. B; its role is INFERRED). (guess) = not observed. All paths are on app.brevo.com unless a host is given.

## P0 areas: exercise end to end on test data

### Contacts (P0, 157 actions: 140 P0 / 0 P1 / 17 P2; 69 with public API)
- Entry: /contact/list, /contact/list-listing, /contact/segment, /contact/settings, /objects/list, /import-export [hc]; /contact/import, /contact/index [mfe]; my.brevo.com/lists/add-attributes (legacy) [hc].
- Exercise: create text attribute > create folder > create list > create contact (own address) > edit attributes > add to list > import a 3-row CSV > read the import report > create, edit, duplicate and delete a segment > create, rename and delete a view > export contacts and download from notifications > blocklist and unblock the test contact > create a custom object and record (gate says 'no'; confirm) > delete contacts > delete list and folder > delete attribute.
- OBSERVE ONLY: consent groups (feature switch, Professional), calculated values (gate conflict, Professional vs Enterprise), AI segment generation, the "erase attribute data by importing empty fields" import mode on non-test data.
- API overlap: contacts, lists, folders, attributes, import/export (processId) are public; segments are read-only in the API; views, calculated values and scores are private candidates. Backends: contacts-api, contacts-api-v2, segments-api, folder-engine, views-manager-service, unified-objects-http .brevo.com [cfg].

### Automations (P0, 187: 129 / 18 / 40; 53 with public API)
- Entry: /automation/automations, /automation/messages, /automation/logs/events, /event-logs, /automation/parameters [hc]; /automation [mfe]; automation.brevo.com/log/scenarios (legacy, 301s into the app per hosts.md) [hc].
- Exercise: create a workflow from scratch (trigger "contact added to list" on the test list) > add Wait, Update attribute and Add-to-list steps > move, duplicate and delete a step > add exit and restart conditions > rename > create, assign, remove and delete a tag > pause, deactivate and delete. Then read the logs, contacts-in-workflow and event logs; export the CSV.
- Exercise (P1, test contacts only): activate a workflow whose send steps reach only the user's own address; test messages; add a test contact manually and remove them.
- OBSERVE ONLY: activation with send steps aimed at non-test contacts; the "permanently delete contacts" automation; CRM steps (Sales Essentials); multi-branch testing (Professional); shared-workflow import from links found elsewhere.
- API overlap: list, get and metrics in the reference; create, update, status, validate and catalog only in the spec (unverified), plus MCP automation_* tools. Backends: workflow-apis, automation-engine-http-public .brevo.com [cfg].

### Sales CRM (P0, 144: 111 / 1 / 32; 61 with public API)
- Entry: /crm/deals/kanban, /crm/deals/list, /companies, /crm/tasks, /crm/settings/deals/pipeline, /crm/dashboard/reports, /missions [hc]; /crm, /crm/settings, /tasks [mfe].
- Do first: open /crm and record whether Free shows the app or an upsell. The pricing page says no sales package comes with Free; help-center articles mark 101 of these actions 'no' gate.
- Exercise: create a company > create a deal in the default pipeline > associate the test contact and company > move the stage > mark won, then lost, then reopen > create a task and mark it done > create, edit, pin and delete a note > upload, download and delete a file > create, edit and delete a custom deal attribute > create and delete a view > delete the deal and the company.
- OBSERVE ONLY: create a pipeline, stage rules, task navigator (Sales Essentials); Missions (21, Sales Essentials); PandaDoc; automatic company enrichment.
- API overlap: companies, deals, tasks, notes, files are public; pipelines are read-only; DELETE and PATCH /crm/attributes/{id} have no operationId. Backends: crm-api, crm-backend-api, crm-dashboard-backend, crm-import-export-backend-api .brevo.com [cfg].

### Conversations (P0, 130: 74 / 20 / 36; 12 with public API)
- Entry: conversations-app.brevo.com /conversations/open, /conversations/myopen, /settings/integrations/widget, /settings/saved-replies, /settings/groups, /settings/bot, /visitors, /reports [hc]; /tickets [hc][mfe]; /inbox [mfe].
- Exercise: create, edit and delete a saved reply > create, edit and delete an agent group > edit widget colour and greeting (no install) > switch agent status > edit contact-form bot fields > draft a chatbot scenario. For a live thread, the user chats with their own widget preview (guess: a preview exists); then reply, comment, close and delete.
- OBSERVE ONLY: connecting Facebook, Instagram, WhatsApp or a mailbox (OAuth); AI chatbot (Sales Advanced); tickets (gated); one-to-one emails to real contacts; co-browsing.
- Capture: live updates use GET /feApi/liveUpdatesToken plus wss DDP (auth-notes.md), so record the websocket frames too.
- API overlap: messages, automated messages, agent ping only; no list, assign or settings in the API. Backends: inbox-backend-api, mailbox-templates-api .brevo.com [cfg].

### Email design editor (P0, 111: 109 / 0 / 2; 2 with public API)
- Entry: editor.brevo.com, editor-beta.brevo.com (both answered 200 in hosts.md); /editor, /editor/classic, /content-hub, /branding [mfe]; reached from the Design step of a template or campaign.
- Exercise inside a test template: start from scratch > insert each block type > save, insert, rename and delete a section > set styles > add and remove a Google font > upload a test image > create, move into and delete an image folder > restore from version history > open developer mode > save.
- OBSERVE ONLY: "edit saved section across emails" (Professional); brand auto-setup from a site the user does not own.
- API overlap: almost none (the design is sent as htmlContent). Brevo's MCP has email_editor_* and branding_* tools (constraints doc A); diff them. Backends: editor-api, content-library-api, branding-api .brevo.com [cfg].

### Email campaigns (P0, 103: 76 / 11 / 16; 43 with public API)
- Entry: /campaigns/listing/email, /campaigns/listing, /marketing-campaign/campaign-setup [hc]; /marketing-campaign, /marketing-reports/email, /campaigns [mfe]; my.brevo.com/camp/listing (legacy) [hc].
- Exercise: create a folder > create a draft (test list, verified own sender, subject, design) > duplicate it > build an A/B draft > preview as contact > edit the plain text > download the PDF > move to the folder > archive > delete > delete the folder.
- Exercise (P1): one test send and one real send, only to a list holding the user's own address, after Brevo approves the account; then read every report tab and export the CSV.
- OBSERVE ONLY: resend to non-openers or new contacts; send at best time (Standard); multi-language (6, Professional); social sharing; sends to any other recipient.
- API overlap: CRUD, sendNow, sendTest, status and reports are public; folders, archive and share are private candidates. Backends: marketing-campaign-api, email-campaigns-backend, campaign-common-api, reports .brevo.com [cfg].

### Account & settings (P0, 77: 44 / 2 / 31; 9 with public API)
- Entry: /, /notifications, /global/tags, /localization, /external-feeds/listing, /campaign-settings, /campaign/pages/unsubscription, /senders/sending-cadence, /profile/information [hc]; account-app.brevo.com/account/profile [hc]; my.brevo.com/advanced/config [hc].
- Exercise: add, edit and delete a language > create, preview, edit and delete a data feed (a public test JSON URL the user picks) > create and edit an unsubscribe page > change and revert campaign defaults, sending cadence, time zone and home widgets > ask Aura a read-only question.
- OBSERVE ONLY: tags (Professional, 15); account closure; support tickets (they reach Brevo staff); email, password and owner changes (step-up); add-on purchases; creating an MCP key.
- API overlap: getAccount and external feeds only. Backends: header, sidebar-backend, external-feeds-api, tag-engine, marketing-common-api .brevo.com [cfg].

### Forms (P0, 61: 45 / 1 / 15; 1 with public API)
- Entry: /contact/forms/subscription, /forms/subscription, /forms/update, /forms/unsubscription, /contact/forms-app/update [hc]; /forms, /contact/forms, /contact/forms-app [mfe].
- Exercise: create a sign-up form (test list, simple confirmation) > add fields and blocks > design > mobile preview > copy the embed code > submit the hosted form once with the user's own address > edit. Then create and edit an unsubscribe form and a profile-update form.
- OBSERVE ONLY: pop-up forms (Professional, 13); Captcha block setup (third-party key).
- API overlap: only createDoiContact, so the forms CRUD is a private-API candidate. Backend: forms-api.brevo.com [cfg].

### Transactional (P0, 41: 36 / 5 / 0; 25 with public API)
- Entry: /transactional/email/real-time, /transactional/email/logs, /transactional/email/statistics, /transactional/email/settings, /transactional/email/settings/blocked-contacts, /transactional/email/settings/blocked-domains [hc]; /transactional/sms [mfe].
- Exercise: block, list and unblock a test domain > block and unblock the test contact > set log retention > read real-time, statistics and logs > export the logs CSV. After one public-API send to the user's own address: open the log details, then delete the log and its preview.
- OBSERVE ONLY: resend; transactional SMS send (credits); dedicated IP use.
- API overlap: high (smtp/* reports, blocked contacts and domains, logs). Retention settings and CSV export are private candidates. Backends: transactional-app-backend, transactional-app-backend-sms .brevo.com [cfg].

### Meetings (P0, 31: 20 / 9 / 2; 0 with public API)
- Entry: /meetings, /meetings/offer/all, /meetings/availability, /meetings/appointments, /meetings/settings, /meetings/customize_booking [hc]; backend meetings-api.brevo.com [cfg].
- Exercise: run onboarding > create, edit and delete a meeting type > set availability and exceptional dates > customise the booking page > copy the link and embed code > block an unavailability > set reminders.
- OBSERVE ONLY: calendar connect (Google or Outlook OAuth), Zoom, Stripe, booking or rescheduling with anyone but the user (sends invites), round robin (Sales Advanced). Whether Free can reach it is open (Sales package question).
- API overlap: none, so the whole area is private.

### Ecommerce (P0, 31: 28 / 0 / 3; 17 with public API)
- Entry: /ecommerce, /ecommerce/settings, /ecommerce/products, /ecommerce/coupons, /ecommerce/feeds, /ecommerce/revenue, /ecommerce/retention [hc]; backends analytics-api, ecom-products, ecom-products-http .brevo.com [cfg].
- Exercise: activate eCommerce (ask the user first: a feature switch with no observed way to undo it) > create a test product, category and order through the public API > read the dashboards > change and revert settings > create a coupon collection, upload codes, edit it > create a product feed.
- OBSERVE ONLY: store connections (plugins, OAuth); product alerts (Professional).
- API overlap: products, categories, orders, coupons, attribution are public; dashboard and settings screens are private candidates.

### SMS campaigns (P0, 29: 21 / 4 / 4; 11 with public API)
- Entry: /campaigns/listing/sms, /sms-compliance/listing [hc]; /sms-campaign, /sms-templates/create [mfe]; my.brevo.com/camp/message/stats/sms [hc].
- Exercise: create a draft SMS campaign (test segment) > edit content and variables > export recipients > update the status > delete it.
- OBSERVE ONLY: test or real SMS sends (credits bought separately); Sender ID registration (goes to carriers and regulators); US compliance.
- API overlap: smsCampaigns CRUD, status and reports. Backends: unified-campaign-creation, unified-templates, compliance-centre .brevo.com [cfg].

### Email templates (P0, 28: 27 / 1 / 0; 21 with public API)
- Entry: /templates/listing/email [hc]; /templates [mfe]; my.brevo.com/camp/lists/template (legacy) [hc].
- Exercise: create > rename > set sender and subject > save inactive > activate > duplicate > get a share link > deactivate > delete (the API deletes inactive templates only).
- OBSERVE ONLY: none beyond "send template to test list" (P1, user's own address only).
- API overlap: high (smtp/templates CRUD, preview, sendTest). Backend: email-campaigns-backend.brevo.com (EMAIL_TEMPLATE_API_URL) [cfg].

## P1 areas: exercise with care (third parties, DNS, verified identities)

### Integrations (P1, 85: 0 / 75 / 10; 8 with public API)
- Entry: /app-store, /app-store/app-info?id=N, /app-store/manage-integrations, /app-store/webhooks [hc]; /webhooks, /webhooks/outbound, /integrations, /integration-workflows, /apps [mfe].
- Exercise: create an outbound webhook to an endpoint the user controls > send its test request > read the stats > deactivate, reactivate, delete. Create an inbound webhook > read its logs > delete. Browse the App Store and My integrations (read only).
- OBSERVE ONLY: every third-party connection (HubSpot, Shopify, WooCommerce, Canva, Meta, Google, TikTok Ads, Claude or ChatGPT connectors are OAuth grants or API-key handoffs); sync now; plugin settings.
- API overlap: outbound webhooks only. Backends: app-store-backend, webhooks-backend, inbound-webhooks-backend, integration-workflow-backend, plugin .brevo.com [cfg].

### Deliverability (P1, 30: 0 / 20 / 10; 14 with public API)
- Entry: /senders/list, /senders/domain/list, /senders/ip/list, /compliance [hc]; /senders [mfe].
- Exercise: create a sender with the user's own address (the verification email goes to the user) > edit > delete. Add a domain only if the user owns it and can edit its DNS; otherwise open the wizard and stop before Authenticate.
- OBSERVE ONLY: dedicated IPs (paid); automatic DNS setup through a provider login; deliverability support requests.
- API overlap: senders, domains, IPs are public. Backends: ip-management-api, deliv-compliance-centre .brevo.com [cfg].

## P2 areas: observe only (plan-gated, money, security, admin)

### Enterprise admin (P2, 73; 30 with public API)
- Entry: corporate.brevo.com /groups, /manage/api, /manage/authorised-ips, /saml/configure, /billing/my-plan, /ip/assignment, /organization/invited/users [hc]; backend corporate-api.brevo.com [cfg].
- OBSERVE ONLY: expected to be closed to a Free account; record the redirect, 403 or upsell. The 26 public /corporate/* operations stay documented-only.

### Loyalty (P2, 53; 48 with public API, 41 API-only)
- Entry: /loyalty, /loyalty/{id}/dashboard [hc]; /rewards [mfe]; loyalty-api.brevo.com [cfg].
- OBSERVE ONLY: Enterprise (pricing). Capture the upsell screen; the catalog leans on the 50 /loyalty/* operations.

### Analytics (P2 overall, 53: 23 P0 / 0 / 30; 4 with public API)
- Entry: /conversions/listing, /conversions/statistics, /analytics, /global/utms, /global/carbon-footprint [hc]; my.brevo.com/lists/global-computed-values [hc]; conversions-backend, cdp-analytics-api .brevo.com [cfg].
- Exercise (the P0 part): toggle and edit global UTM settings, then revert; create, edit and delete a global computed value; toggle Apple MPP and bot exclusions, then revert.
- OBSERVE ONLY: conversions (Starter or Professional); dashboards and explorations (Professional); scheduled deliveries.

### Users, keys & security (P2, 53: 0 / 13 / 40; 14 with public API)
- Entry: /settings/keys/api, /settings/keys/smtp, /security/authorised_ips, /security/two-factor-authentication, /security/saml, /user/member, /account/organization/invited/users [hc]; account-app.brevo.com/account/user/roles [hc]; /settings, /security, /user [mfe].
- OBSERVE ONLY: every write sits behind step-up OTP (step-up-auth.brevo.com, auth-notes.md). Open the list pages and redact them. If the user wants public-API replays, the user creates one restricted API key and keeps it; the agent never sees the value.
- API overlap: /organization/* users, permissions, roles (roles are Enterprise and spec-only). Backends: account-management-backend, user-management-api .brevo.com [cfg].

### Landing pages (P2, 49; 0 with public API)
- Entry: /contact/landing-pages [hc][mfe]; /pages [mfe]; my.brevo.com/pages [hc]. OBSERVE ONLY: Standard plan; capture the upsell or editor shell. Wholly private if reachable.

### Payments (P2, 37; 3 with public API)
- Entry: /payment, /payment/links, /payment/requests, /payment/transactions, /payment/cards, /payment/settings [hc]; /payment [mfe]. OBSERVE ONLY: France-only, KYC documents, real money, cards. Never submit.

### Push & pop-ups (P2, 31; 0 with public API)
- Entry: /push-settings, /push-settings/pressure-settings, /marketing-push/onboarding/setup, /campaigns/listing/popup [hc]; /push-campaign, /popup-campaign, /popups-editor, /marketing-push [mfe]. OBSERVE ONLY: Starter (web push) and Professional (pop-ups, mobile push); the WonderPush dashboard is a third party.

### WhatsApp (P2, 30; 11 with public API)
- Entry: /campaigns/listing/whatsapp, /templates/listing/whatsapp, /whatsapp-campaign/whatsapp-settings [hc]; /whatsapp-campaign [mfe]; whatsapp-api.brevo.com [cfg]. OBSERVE ONLY: Professional plus a Meta Business account; template submissions go to Meta.

### Wallet (P2, 30; 2 with public API)
- Entry: /wallet/passes, /wallet-settings, /wallet-settings/locations [hc]; /wallet, /marketing-wallet [mfe]; wallet-app, wallet-campaign-api .brevo.com, admin.captainwallet.com (third party) [cfg]. OBSERVE ONLY: Enterprise.

### Billing & plans (P2, 30; 2 with public API)
- Entry: /billing/account/plans/subscriptions, /billing/my-plan, /billing/account/plans/billing-info, /billing/account/plans/billing-history, /billing/account/customize/message-credits [hc]; /billing, /billing/account [mfe]; billing-v2, pricing-backend .brevo.com [cfg].
- OBSERVE ONLY: capture the plan, credit and invoice GETs. Never press buy, upgrade, downgrade, pause, cancel or add-payment-method.

### Ad Studio (P2, 28; 0 with public API)
- Entry: /ads [hc][mfe]; ads.brevo.com/pricing [hc]. OBSERVE ONLY: billed separately and needs ad-network accounts.

### Phone (P2, 22; 1 with public API)
- Entry: /phone, /phone/lines, /phone/call-history, /phone/reports [hc]; phone.brevo.com/dialer, phone-management-api.brevo.com [cfg]. OBSERVE ONLY: Sales Advanced; buying lines costs money.

### Customer Data Platform (P2, 21; 0 with public API)
- Entry: brevo.partner.octolis.cloud (legacy CDP, third-party host) [hc]; /ingestion [mfe] (guess: the newer data-import UI, from the remote's name only); unified-ingestion-api-bff.brevo.com [cfg]. OBSERVE ONLY: Enterprise with CDP Analytics.

### Agency partner program (P2, 4; 0 with public API)
- Entry: /user/client [hc]; account-app.brevo.com/account/session/organization [hc]. OBSERVE ONLY: needs Agency Partner Program membership.

## Cross-cutting captures (do once)
- Session: names and lifetimes of the HttpOnly cookies set by account-app at login, whether backends check Origin or CSRF headers, and the 401 + `method` step-up body (auth-notes.md INFERRED list).
- Official surfaces: with an MCP key the user creates, run `tools/list` on https://mcp.brevo.com/v1/brevo/mcp and diff it against feature-map.json (automation_*, branding_*, email_editor_* look private-but-official).
- Public API: replay safe GETs for each P0 area with the user's key, verify the 16 spec-only operations, and map OAuth scopes per operation (the scope catalog is rendered client-side).

## Critic pass (2026-12-02)

A completeness check of `recon/feature-map.json`, run without logging in. Pages were read with plain GET only: https://www.brevo.com/ (navigation) and https://www.brevo.com/pricing/see-all-features/ (feature matrix). Everything else came from files already in `recon/`. The counts at the top of this file (1,759 actions, 29 areas) are now out of date. Re-running `python3 -I tools/recon/merge_feature_map.py` gives **1,765 actions in 30 areas and 227 capabilities: 873 P0, 180 P1, 712 P2**, with 464 actions mapped to a public operation and 118 public-API-only actions. The helper `tools/recon/critic_checks.py` (subcommands `dups`, `routes`, `sample`) reproduces checks 2 and 3 and the duplicate scan.

### What the five checks found (OBSERVED)
1. **Public API coverage.** All 37 tags and all 306 operations in `recon/public-api/operations.jsonl` were already represented. The self-check in the merge script still passes. No gap.
2. **Help Center sections.** I sampled 377 articles from 86 sections (5 per section, or every article when a section had fewer), read each body in `recon/help-center/bodies/`, and compared its headings with the actions that cite it. Every sampled article had cited actions. Walkthrough steps with no matching action were added:
   - hc:10635646979218 edit a transactional attribute
   - hc:4411394977810 suspend or cancel a scheduled campaign
   - hc:5639632389906 confirm or block a suspicious login
   - hc:5744139225106 reply from the Conversations mobile app
   - hc:10566359513106 call from the Phone mobile app
   - hc:209298225 credit notes
   - hc:208589409 deal forecast
3. **App hosts and routes.** Compared `recon/help-center/app-links.tsv` and `recon/app-surface/hosts.md` with action ui_hints. Route families that had no action:
   - /social/* (social-tool micro-frontend). This became the new "Social media" area.
   - /referral and /challenge (Loyalty).
   - /aura-settings and /knowledge (AI assistant).
   - /sms-campaign/rcs/design.
   - /marketing-dashboard.
   - /billing/account/plans/credit-notes.
   - /request-permission/:appname.
   - login.brevo.com and onboarding.brevo.com sign-in, sign-up, forgot-password and new-device flows.
   - The marketing-notification and notifications-banner endpoints.
   
   These were added. Routes still unexplained are listed under "Still unknown".
4. **Public navigation and pricing matrix.** Added the following, with gates taken from the matrix:
   - Geography & device reports (Standard).
   - Dashboard builder (Professional).
   - Outreach sequences (Sales Advanced).
   - Remove Brevo branding on chat (Sales Essentials).
   - Forecasting (all Sales packages, so `no`).
   - Phone VoIP mobile app (Sales Advanced).
   
   The matrix gates contact scoring to Professional and up ("Contact scoring ... Not included | Not included | Not included | Included | Included"). Three score actions in bucket-1 were set to `no` and are now Professional. Tags & folders (Professional) were already correct.
5. **Generic SaaS actions.** Already present: profile and preferences, per-product notification settings, saved views and filters, bulk actions, exports, duplicate and clone, tags and folders, notes, account activity logs, users and roles, API keys and webhooks, plan and billing views. Added: unarchive (campaign status), in-app notification read and dismiss, and sign-in, sign-up and password reset. Global search was **not** observed anywhere and was not added (see "Still unknown").

### What changed
- **`recon/help-center/features/critic-additions.json`**: new file with 36 actions. Sources use two new prefixes, `url:<public page>` and `str:<literal in recon/app-surface/endpoint-strings.tsv>`. The merge script now accepts `hc:`, `oas:`, `url:` and `str:`. Actions that are only inferred from a route or feature-flag string say INFERRED in their ui_hint. The additions by area:
  - Users, keys & security > Sign-in and sign-up (5): log in, reset password, verify new device, confirm or block suspicious login, sign up. All are account_security.
  - Users, keys & security > Users and permissions (1): request app access from an admin.
  - Account & settings (4): mark notifications read, dismiss announcement banner, configure Aura settings, manage knowledge base.
  - Contacts (1): edit a transactional attribute (`updateAttribute`).
  - Email campaigns (3): suspend or cancel a scheduled campaign and unarchive (`updateCampaignStatus`); geography and device report.
  - SMS campaigns (2): duplicate (`updateSmsCampaignStatus` with status replicate); design an RCS message.
  - Sales CRM (3): deal forecast; create an outreach sequence; enroll contacts in a sequence (sends_messages).
  - Analytics (2): custom dashboard; marketing dashboard.
  - Conversations (2): remove "Powered by Brevo"; reply from the mobile app.
  - Phone (2): call from the mobile app; draft a follow-up email from a call.
  - Ecommerce (1): activate the eCommerce app (`activateTheECommerceApp`).
  - Loyalty (4): list and create referral programs; list and create challenges.
  - Billing & plans (1): view credit notes.
  - **Social media (new area, 5 actions, all INFERRED from routes and flags):** dashboard, connect account, compose and publish, AI caption, post analytics.
- **Duplicates merged (30 new MANUAL_MERGES entries in `tools/recon/merge_feature_map.py`):**
  - 9 Automations > Tags and 1 campaign-tag action now point to Account & settings > Tags (the same /global/tags screen).
  - 6 Sales CRM > Views actions now point to Contacts > Views.
  - Email campaigns > create template now points to Email templates.
  - Share an automation with sub-organizations now points to Enterprise admin.
  - 2 calculated-value actions and 1 score-window action now point to Contacts > Contact attributes.
  - 5 Integrations > Data import connectors actions now point to Customer Data Platform.
  - Pin a note now points to Sales CRM > Notes.
  - View billing history now points to Billing & plans > Invoices.
  - View notifications and all activity now points to View in-app notifications.
  - The product-alert widget action now points to the store-plugin action for back-in-stock product alerts.
- **Merge placement rule:** MANUAL_MERGES duplicates are now processed after the copies they are merged into, so the kept copy decides placement. Before this, the first file processed won, which put the tags actions under Automations. As a side effect, two older merges moved into their own capability: `view_the_home_page_dashboard` moved to Profile and preferences, and `open_a_support_ticket` moved to Support.
- **Wrong kinds (20 KIND_OVERRIDES):**
  - Changed to sends_messages:
    - `sendTransacEmail`, `sendTransacSms`, `sendAsyncTransactionalSms`
    - send test template, send WhatsApp message, pushed conversation message
    - create DOI contact (sends the confirmation email)
    - save and activate a workflow, activate a received shared automation
    - resume paused campaigns
    - contact deliverability specialists, request a warm-up restart
  - Changed to account_security: delete an API key, delete an SMTP key, delete a user role, delete a rejected user, generate an SSO token for a sub-account, create a sub-account API key.
  - Changed to billing: update a sub-account's plan.
  - Changed to destructive: delete hard bounces.
- **Wrong public_api mappings (out of 30 spot-checked; 3 API_OVERRIDES):**
  - `createProductAlert` subscribes one contact to an alert. It does not switch on the store widget, so it is unmapped and now appears as an API-only action.
  - `activateTheECommerceApp` moved from a Shopware dashboard action to the new eCommerce-app activation action.
  - `createWhatsAppCampaign` was added to "schedule a WhatsApp campaign" because the operation takes `scheduledAt`.
  
  The other spot-checked mappings were acceptable. Automation trigger and step actions map to `createWorkflow`/`updateWorkflow`, which are spec-only operations still to be verified.

### Still unknown (not added)
- **Global search:** no route, endpoint string or help article observed. Check for it in the app.
- **Active-session management** (list or revoke sessions): not observed. Covered by the Session capture above.
- **Routes with no known purpose** (from `recon/app-surface/endpoint-strings.tsv`):
  - /portal (ClientPortal)
  - /connected-accounts
  - /calendar-sync and /google-calendar-integration (INFERRED: Meetings calendar connection)
  - /ecommerce/bfcm
  - /scores/upgrade
  - /crm/onboarding
- **Backends with no area** (from `recon/app-surface/hosts.md`):
  - ai-tactician-orchestrator and ai-onboarding-agent (INFERRED: Aura agents)
  - sdm-backend
  - events-management-http (INFERRED: custom event definitions)
  - asset-sharing (pricing matrix: Enterprise "Asset sharing")
  - outbound-campaign-api (INFERRED: backend for outreach sequences)
- **Social media area:** comes only from route and feature-flag strings. It is not on the public navigation or pricing pages, so it may be unreleased or behind a flag. All 5 actions are INFERRED. Verify first.
- **Outreach sequences, forecast, custom dashboards:** from the pricing matrix only. No help-center how-to was found and no screen was observed.
- **Not app actions (left out on purpose):**
  - Brevo CLI, and "Agents" and "Skills" in the developer navigation (developer surfaces).
  - The DPA (part of the Terms).
  - BIMI and SPF merging (DNS-side).
  - Affiliate payouts (PartnerStack, third party).
  - GTM tracking setup.
  - Legacy sendinblue, asset and docs hosts in app-links.tsv.
- **Mobile apps:** only the two actions above were added. The full feature set of the mobile apps is unknown.
- **Plan conflicts still open** (printed by the merge script): calculated values are Professional in one article and Enterprise in another; the back-in-stock widget is Starter in one and no gate in the other.
- **Text addressed to AI agents:** the pricing page and the homepage meta contain text aimed at AI agents (also noted in recon/constraints-and-prior-art.md). It was treated as data and not acted on.
