# Brevo web app surface: hosts

Public, unauthenticated recon on 2026-12-02. Plain GET only, one request at a time, User-Agent
`Mozilla/5.0 (compatible; api-research)`, no cookies sent, no login, no form submitted, no API endpoint called.

How to read this file

- OBSERVED = I fetched the URL and saw the status / header / HTML, or the literal string is inside a file I
  downloaded. INFERRED = my reading of names or code shape, not verified. Inferred parts are always marked.
- Evidence names the URL fetched and the local evidence files in `recon/app-surface/raw/`:
  `<name>.hops.txt` = status line + response headers of every hop (cookie VALUES redacted),
  `<name>.body` = body of the last hop. Bundle files are mapped to their source URL in Appendix E.
- Short bundle labels used below: `spa-mfe.422` and `spa-mfe.650` = shell chunks on https://mfe.brevo.com/,
  `fe-common-apps 571 / 448` = header / navigation chunks on https://fe-common-apps.brevo.com/ (full URLs in Appendix E).
- Backend / API hosts were NOT requested (rule of this phase). For them only the string in the JS is OBSERVED;
  whether they answer, and what they do, is INFERRED from config key names.
- Sections 1 to 4 are written by hand. Appendices A to F are generated from the files in `raw/` by
  `python3 -I tools/recon/hosts_table.py` (it rewrites everything below the marker line): A = micro-frontend route
  table, B = hosts in the production config, C = other Brevo hosts seen as literals, D = other environments,
  E = bundles downloaded and skipped, F = status and headers of every request.
- Work was done in two passes on the same day: fetching (19:12 to 19:35 UTC) and, later, the reading of the saved
  files that produced the appendices and auth-notes.md. The second pass sent no request to any Brevo host.

## 1. Hosts fetched (OBSERVED unless marked)

| host | role | evidence |
|---|---|---|
| `app.brevo.com` | Main logged-in web app. Static SPA shell: webpack Module Federation host named `micro-frontend-container`. The same 114,524-byte HTML comes back for `/`, `/sitemap.xml` and deep paths, so routing is client-side. HTML loads `spa-mfe.app.*.js` and `spa-mfe.styles.*.js` from mfe.brevo.com and preloads the product-homepage remote. Cloudflare in front (`server: cloudflare`, `cf-ray`, cookie `__cf_bm`). No Content-Security-Policy (header or meta), no X-Frame-Options, `access-control-allow-origin: *`. robots.txt is `Disallow: /`. | https://app.brevo.com/ 200; https://app.brevo.com/robots.txt 200; https://app.brevo.com/sitemap.xml 200 (shell HTML, not a sitemap). raw: `app-root`, `app-robots`, `app-sitemap` |
| `login.brevo.com` | Login UI. Next.js on an edge runtime (`x-powered-by: Next.js`, `x-edge-runtime: 1`), pages `/` (title "Login - Brevo") and `/forgot-password`. No CSP, no X-Frame-Options. robots.txt is 200 and empty; sitemap.xml is 404. The page does not post to itself: its JS calls account-app.brevo.com (see auth-notes.md). | https://login.brevo.com/ 200; https://login.brevo.com/forgot-password 200; https://login.brevo.com/robots.txt 200 (0 bytes); https://login.brevo.com/sitemap.xml 404. raw: `login-root`, `login-forgot-password`, `login-robots`, `login-sitemap` |
| `account-app.brevo.com` | Account / authentication service. GET `/` -> 302 `/account/logout` -> 302 `/account/login` -> 301 `https://login.brevo.com/`. Sets cookies `tmpl_lang` and `country` (domain brevo.com). CORS headers: `access-control-allow-credentials: true`, allow-headers `Authorization, Origin, X-Requested-With, Content-Type, Accept, x-xsrf-token, x-csrf-token`. `x-envoy-upstream-service-time` header (Envoy behind Cloudflare). robots.txt is `Disallow: /`; sitemap.xml is 404. In JS (strings only, not called): login API under `/account/api/` and OAuth redirect under `/account/oauth/redirect/`. | https://account-app.brevo.com/ (4 hops); https://account-app.brevo.com/robots.txt 200; https://account-app.brevo.com/sitemap.xml 404. raw: `account-app-root`, `account-app-robots`, `account-app-sitemap`. JS: login chunks in Appendix E |
| `my.brevo.com` | Legacy app host. GET `/` -> 302 `https://account-app.brevo.com/account/logout` -> 302 `/account/login` -> 301 `https://login.brevo.com/`. Sets `tmpl_lang` and expires `_pages_session` (Max-Age=0, domain .brevo.com). robots.txt disallows `/public/` and `/nogooglebot/`; `/sitemap.xml` goes through the same redirect chain. JS config still points at `/camp/lists/classic`, `/camp/lists/sms`, `/camp/lists/facebook`, `/users/list`. INFERRED: older server-rendered app for campaign and contact lists whose session cookie is `_pages_session`. | https://my.brevo.com/ (4 hops); https://my.brevo.com/robots.txt 200; https://my.brevo.com/sitemap.xml (4 hops). raw: `my-root`, `my-robots`, `my-sitemap`. Config keys MARKETING_URL, CAMPAIGN_URL, CONTACTS_URL in `spa-mfe.650` |
| `mfe.brevo.com` | Static host of the shell bundles (`spa-mfe.<chunk>.<hash>.js`). GET `/` returns the same shell HTML as app.brevo.com. robots.txt is `Disallow: /`. | https://mfe.brevo.com/ 200; https://mfe.brevo.com/robots.txt 200. raw: `mfe-root`, `mfe-robots`; 7 bundles in Appendix E |
| `app-public.brevo.com` | Host exists: robots.txt 200 with `Disallow: /`, Cloudflare. Root not fetched because of that rule. INFERRED: public (no login) alias of the SPA shell; the shell skips its login redirect when `window.location.hostname.includes("app-public")`. | https://app-public.brevo.com/robots.txt 200. raw: `app-public-robots`. Code: `spa-mfe.422` |
| `product-homepage.brevo.com` | Static micro-frontend for app route `/` (home). Standalone HTML shell + `remoteEntryContainer.js`. Exposes `./ProductHomepageApp`, `./SettingsNavigation`, `./PermissionDenied`, `./OnboardingSetup`, `./PhoneVerification`, `./InsightWidgets`. | https://product-homepage.brevo.com/ 200. raw: `product-homepage-root`; 3 bundles in Appendix E |
| `fe-common-apps.brevo.com` | Static micro-frontend shared by all apps: header, left navigation, GTM wrapper (`commonAppsContainer.js` exposes `./CommonHeader`, `./CommonNavigation`, `./GTMWrapper`, `./SettingsNavigation`). | https://fe-common-apps.brevo.com/ 200. raw: `fe-common-apps-root`; 9 bundles in Appendix E |
| `contacts.brevo.com` | Static micro-frontend for app route `/contact`. Standalone HTML shell + remote entry. | https://contacts.brevo.com/ 200. raw: `contacts-root` |
| `marketing-campaign.brevo.com` | Static micro-frontend for app route `/marketing-campaign` (page title "Campaign Builder"). | https://marketing-campaign.brevo.com/ 200. raw: `marketing-campaign-root` |
| `crm.brevo.com` | Static micro-frontend for app route `/crm` (page title still "Sendinblue"). | https://crm.brevo.com/ 200. raw: `crm-root` |
| `login-device-verification.brevo.com` | Static micro-frontend for app route `/2fa/login/new-device` (new-device check at login). Only the two JS files were fetched. | https://login-device-verification.brevo.com/remoteEntryContainer.js 200 (Appendix E) |
| `fe-account-security.brevo.com` | Static micro-frontend for app route `/security`; exposes `./Security`, `./SecurityApp`, `./StepUpGate`. Only two JS files were fetched. | https://fe-account-security.brevo.com/remoteEntryContainer.js 200 (Appendix E) |
| `account-management.brevo.com` | Static micro-frontend for app route `/settings` (API keys, SMTP keys). Only the remote entry was fetched. | https://account-management.brevo.com/remoteEntryContainer.js 200 (Appendix E) |
| `conversations-app.brevo.com` | Conversations (chat inbox) app. Meteor app: `meteor_runtime_config.js`, `x-powered-by: Express`, page title "Conversations", JS and CSS served from fe-conversations-dashboard.brevo.com. The only app host that sends a CSP (section 2); also HSTS. | https://conversations-app.brevo.com/ 200. raw: `conversations-app-root` |
| `onboarding.brevo.com` | Sign-up SPA: `/` and `/account/register` return the same 5,501-byte HTML. Loads `https://assets.brevo.com/js/fingerprint.js?v=1.0`, a Mutiny script, `app.<hash>.js` and `remoteEntryContainer.js`. Nothing was submitted. | https://onboarding.brevo.com/ 200; https://onboarding.brevo.com/account/register 200. raw: `onboarding-root`, `onboarding-register` |
| `editor.brevo.com` | Email template editor (page title "Template Editor"). AngularJS 1.8.2 app, libraries from `static.brevo.com/js/`. | https://editor.brevo.com/ 200. raw: `editor-root` |
| `editor-beta.brevo.com` | Same editor page family (title "Template Editor"). INFERRED: beta channel of the editor (config key NEW_EDITOR_BETA_DOMAIN). | https://editor-beta.brevo.com/ 200. raw: `editor-beta-root` |
| `editor-app.brevo.com` | 404 with empty body at `/`. Config key CLASSIC_EDITOR_DOMAIN. INFERRED: classic editor, reachable only on deeper paths. | https://editor-app.brevo.com/ 404. raw: `editor-app-root` |
| `phone.brevo.com` | "Brevo Phone" web app (config key PHONE_DIALER_URL = `/dialer`). | https://phone.brevo.com/ 200. raw: `phone-root` |
| `corporate.brevo.com` | "Corporate Organization" app. INFERRED: admin console for enterprise / sub-account organisations (config key CORPORATE_HOMEPAGE_URL). | https://corporate.brevo.com/ 200. raw: `corporate-root` |
| `testbox.brevo.com` | Page titled "TestBox". Not behind Cloudflare: `server: nginx`, `via: 2.0 Caddy` and CloudFront. CSP `frame-ancestors` lists `*.testbox.com`, `*.g2.com`, `*.trustradius.com`, `catalyst.io`, `hootsuite.com`. Brevo's login page and app shell load `https://testbox.brevo.com/sdk.js` when cookie `is_testbox=true` or query `testbox_sdk=true`. INFERRED: demo-environment integration run by TestBox on a Brevo subdomain. | https://testbox.brevo.com/ 200. raw: `testbox-root`. Code: `spa-mfe.422`, login layout chunk |
| `billing.brevo.com` | 404 with empty body at `/` (config key BILLING_URL). INFERRED: legacy billing host; billing UI is now app route `/billing`. | https://billing.brevo.com/ 404. raw: `billing-root` |
| `billing-v2.brevo.com` | 404 with JSON body `{"error":{"message":"Not found",...}}` and an Envoy timing header (config key BILLING_V2_URL). INFERRED: a JSON backend, not a page. | https://billing-v2.brevo.com/ 404. raw: `billing-v2-root` |
| `unified-objects.brevo.com` | 404 with text body `404 page not found`, Envoy timing header (config keys UNIFIED_OBJECTS_APP_DOMAIN, UNIFIED_OBJECTS_FT_API_URL). INFERRED: a backend service, not a page. | https://unified-objects.brevo.com/ 404. raw: `unified-objects-root` |
| `account.brevo.com` | 525: Cloudflare "SSL handshake failed" error page (`x-frame-options: SAMEORIGIN`). Config key ACCOUNT_DOMAIN. INFERRED: legacy account host with no working origin today. This is an error page, not a bot challenge. | https://account.brevo.com/ 525. raw: `account-root` |
| `app-smtp.brevo.com` | 525, same Cloudflare error page. Config keys SMTP_APP_URL, TRANSACTIONAL_URL (`/real-time`). INFERRED: retired transactional-email app; the feature is now app route `/transactional/email`. | https://app-smtp.brevo.com/ 525. raw: `app-smtp-root` |
| `automation.brevo.com` | Legacy alias: 301 -> `https://app.brevo.com/automation/automations`. | https://automation.brevo.com/ 301. raw: `automation-root` |
| `app-sms.brevo.com` | Legacy alias: 301 -> `https://app.brevo.com/transactional/sms/statistics`. | https://app-sms.brevo.com/ 301. raw: `app-sms-root` |
| `designsystem.brevo.com` | Static asset bucket (CSS/JS components, fonts). Root is 403 `AccessDenied` XML from S3 (`x-amz-bucket-region: eu-west-1`, `via: 1.1 google`). | https://designsystem.brevo.com/ 403. raw: `designsystem-root` |
| `static.brevo.com` | Static asset bucket (favicon, images, legacy JS libraries). Root is 403 S3 `AccessDenied`. Config key S3_STATIC_URL. | https://static.brevo.com/ 403. raw: `static-root` |
| `assets.brevo.com` | Static asset bucket. Root is 403 S3 `AccessDenied`; `/js/fingerprint.js` is 200 (device-fingerprint loader, see auth-notes.md). | https://assets.brevo.com/ 403; https://assets.brevo.com/js/fingerprint.js 200. raw: `assets-root`, `assets__fingerprint.js` |
| `app.sendinblue.com` | Old brand alias: 301 -> `https://app.brevo.com/`. | https://app.sendinblue.com/ 301. raw: `legacy-app-sendinblue-root` |
| `my.sendinblue.com` | Old brand alias: 301 -> `https://my.brevo.com/`. | https://my.sendinblue.com/ 301. raw: `legacy-my-sendinblue-root` |

Seen on every Cloudflare-fronted HTML page above (app, login, mfe, onboarding, editor, editor-beta, phone, corporate,
conversations-app and the five micro-frontend hosts): `<meta name="agent:instructions">`, `agent:endpoint`
(`https://<host>/.well-known/search?q={query}`), `agent:method`, `agent:documentation`
(https://developers.cloudflare.com/ai-search/how-to/search-for-agents/). This is text addressed to AI agents telling
them to use a site search endpoint. It was treated as data: not followed, and that endpoint was not requested.

No host answered with a bot challenge page. Checked every saved body for `cf-chl`, `challenge-platform`,
`Just a moment`, Turnstile and hCaptcha markers: none.

## 2. Hosts taken from Content-Security-Policy headers

None of the four seed hosts (app, login, my, account-app) sends a CSP, as header or as meta tag, so there is no CSP
allow-list to read for them. Only two fetched hosts send one: conversations-app.brevo.com (full policy) and
testbox.brevo.com (`frame-ancestors` only). Source: `raw/conversations-app-root.hops.txt`, `raw/testbox-root.hops.txt`.
Strings are OBSERVED in the conversations-app policy; roles are INFERRED from the directive they sit in.

| host in CSP | directives | what it appears to be (INFERRED) |
|---|---|---|
| `*.brevo.com` | script-src, connect-src, img-src, frame-ancestors | Wildcard: any Brevo host may serve scripts, receive XHR and embed the Conversations app |
| `conversations-app.brevo.com` (`ws://`, `wss://`) | connect-src | Meteor DDP websocket of the Conversations app itself |
| `fe-conversations-dashboard.brevo.com` | script-src, style-src, img-src, font-src | Static bundle host of the Conversations dashboard (OBSERVED: the page loads its JS and CSS from there) |
| `conversations-widget.brevo.com` | script-src, frame-src, child-src | The visitor-side chat widget, embedded for preview |
| `designsystem.brevo.com` | font-src | Shared design-system assets |
| `sibautomation.com` | script-src, frame-src, child-src | Brevo tracker / automation script domain (also config key PUSH_TRACKER_VERIFY_URL) |
| `assets.sendinblue.com` | script-src | Old-brand static assets |
| `img.mailinblue.com` | img-src, connect-src, frame-src, child-src, object-src | Brevo image / file hosting domain |
| `conversations-email-sync-api.51b.tech` | img-src, frame-src, child-src, object-src | Email-sync backend for Conversations on Brevo's `51b.tech` infrastructure domain |
| `storage.googleapis.com/sib-whatsapp/` | img-src | Google Cloud Storage bucket for WhatsApp media |
| `brevo.retool.com` | frame-src, child-src | Brevo's tenant on Retool (third party), embedded as a frame |

## 3. Third-party hosts worth knowing (OBSERVED strings)

| host | where seen | what it appears to be (INFERRED) |
|---|---|---|
| `www.google.com/recaptcha/api.js` | preload `api.js?render=<site key>` in the HTML of `/` and `/forgot-password` (`raw/login-root.body`, `raw/login-forgot-password.body`); a second URL `api.js?onload=onloadcallback&render=explicit` is built in the forgot-password chunk | Google reCAPTCHA: v3 (score based, no widget) on login; v2 invisible widget on forgot-password. Details in auth-notes.md |
| `static.cloudflareinsights.com` | script tag on every Cloudflare-fronted page | Cloudflare Web Analytics beacon |
| `a.nel.cloudflare.com` | `report-to` response header | Cloudflare network error logging |
| `client-registry.mutinycdn.com` | script on onboarding.brevo.com | Mutiny personalisation on sign-up |
| `accounts.google.com` | script on testbox.brevo.com | Google sign-in for the TestBox page |
| `*.fullstory.com`, `*.userpilot.io`, `*.qualtrics.com`, `app.planhat.com`, `inapp.planhat.com`, `*.google-analytics.com`, `*.googletagmanager.com` | conversations-app CSP | Session replay, product tours, surveys, customer success, analytics |
| `upload.uploadcare.com`, `ucarecdn.com`, `social.uploadcare.com` | conversations-app CSP | File upload widget and CDN |
| `engine.montiapm.com` | conversations-app CSP | Meteor APM |
| `596808a16dec4fc39413bf34b0a70240.apm.eu-west-1.aws.cloud.es.io` | product-homepage chunk 24710, account-app 404 page | Elastic APM (front-end monitoring) |
| `sendinblue1682320739.zendesk.com` | `spa-mfe.650` | Zendesk help desk |
| `admin.captainwallet.com` | env config key WALLET_URL | Captain Wallet admin (mobile wallet passes) |
| `api.pushowl.com`, `api.pushowl.io/proxy/<service>`, `dashboard.pushowl.io` | env config | PushOwl: a second embedding of the same app where every Brevo backend is reached through a PushOwl proxy path |
| `calendly.com` | fe-common-apps 571 | Booking link |

## 4. Not done, on purpose

- No API path was requested on any host. Rule of this phase: read public HTML, JS and headers only. The hosts of
  kind "backend API", "unclear" and "third party" in Appendix B, and all hosts in Appendix C, got no request at all.
- Exception to know about: section 1 lists five hosts taken from config keys that look like page hosts
  (`billing.brevo.com`, `billing-v2.brevo.com`, `unified-objects.brevo.com`, `account.brevo.com`,
  `app-smtp.brevo.com`). Each got one `GET /`. Two of them (billing-v2, unified-objects) answered 404 the way a
  backend does, so they are backends, not pages. Nothing else was asked of them.
- `bo.brevo.com` (config key BO_DOMAIN) and `app-store-bo-be.brevo.com` were not requested. INFERRED: internal back office.
- Roots of `app-public.brevo.com` and of the 75 micro-frontend hosts listed at the end of Appendix E were not fetched.
- 40 bundle files were downloaded, which is the cap of the task. What was skipped is listed in Appendix E. The most
  useful skipped files for a later phase are the page chunks of each micro-frontend (they hold the API paths).
- Two deep app paths were fetched by accident before I read app.brevo.com's robots.txt (`Disallow: /`): the redirects
  from automation.brevo.com and app-sms.brevo.com were followed into `https://app.brevo.com/automation/automations`
  and `https://app.brevo.com/transactional/sms/statistics` (both returned the public shell HTML). `tools/recon/get.sh`
  now stops before following a redirect into app.brevo.com or account-app.brevo.com. Seven shell JS files were also
  downloaded from mfe.brevo.com before its robots.txt (`Disallow: /`) was read; they are sub-resources of the app
  page that the task asked for.

<!-- GENERATED BELOW by tools/recon/hosts_table.py : do not edit by hand -->

## Appendix A. Micro-frontend route table (79 hosts, 96 table entries)

OBSERVED: strings of the `JSON.parse('[...]')` table in https://mfe.brevo.com/spa-mfe.422.f00fc66a18e26bab4230.js . Each entry maps an app.brevo.com route
prefix to a webpack Module Federation remote (`url`, `scope`, `module`). INFERRED: every one of these hosts is a
static bundle host like the ones fetched in section 1. "fetched" = at least one URL on that host was requested.
Deeper routes named in the same table (hiddenRoutes, settingsRoutes, ...) are rows of kind `route` in
endpoint-strings.tsv.

| host | app route prefix(es) | federation scope | exposed module | remote entry file | fetched |
|---|---|---|---|---|---|
| `account-billing-frontend-v2.brevo.com` | `/billing/account` | accountBillingV2 | ./AccountBillingV2App | remoteEntryContainer.js | no |
| `account-billing-frontend.brevo.com` | `/billing` | accountBilling | ./AccountBillingApp | remoteEntryContainer.js | no |
| `account-management.brevo.com` | `/settings` | accountManagement | ./AccountManagementApp | remoteEntryContainer.js | yes |
| `app-store.brevo.com` | `/app-store` | appStore | ./AppStoreApp | remoteEntryContainer.js | no |
| `apps-and-integrations.brevo.com` | `/apps` | appsAndIntegrations | ./AppsAndIntegrations | remoteEntryContainer.js | no |
| `authorised-ips.brevo.com` | `/security/authorised_ips` | authorisedIps | ./AuthorisedIps | remoteEntryContainer.js | no |
| `branding-frontend.brevo.com` | `/branding` | brandingLibrary | ./BrandingApp | remoteEntryContainer.js | no |
| `classic-editor.brevo.com` | `/editor/classic` | classicEditor | ./ClassicEditorApp | remoteEntryContainer.js | no |
| `companies.brevo.com` | `/companies` | companies | ./CompaniesApp | remoteEntryContainer.js | no |
| `contacts-details.brevo.com` | `/contact/index`, `/contact/settings/visible-attributes` | contactsDetails | ./ContactsDetails | remoteEntryContainer.js | no |
| `contacts-import.brevo.com` | `/contact/import` | contactsImport | ./ContactsImport | remoteEntryContainer.js | no |
| `contacts.brevo.com` | `/contact` | contacts | ./ContactsApp | remoteEntryContainer.js | yes |
| `content-library.brevo.com` | `/content-hub` | contentHub | ./ContentHub | remoteEntryContainer.js | no |
| `crm-dashboard.brevo.com` | `/crm/dashboard` | crmDashboard | ./DashboardApp | remoteEntryContainer.js | no |
| `crm.brevo.com` | `/crm` | crmApplication | ./CrmApp | remoteEntryContainer.js | yes |
| `dashboard.brevo.com` | `/marketing-dashboard` | dashboardCampaign | ./DashboardCampaignApp | remoteEntryContainer.js | no |
| `deals-onboarding.brevo.com` | `/crm/onboarding` | dealsOnboarding | ./DealsOnboarding | remoteEntryContainer.js | no |
| `ecommerce.brevo.com` | `/ecommerce`, `/ads` | ecommerce, ads | ./EcommerceApp, ./AdsApp | remoteEntryContainer.js, remoteEntryAds.js | no |
| `editor-email.brevo.com` | `/editor` | editor | ./editorApp | remoteEntryContainer.js | no |
| `external-feeds.brevo.com` | `/external-feeds` | externalFeeds | ./ExternalFeedsApp | remoteEntryContainer.js | no |
| `fe-account-security.brevo.com` | `/security` | accountSecurity | ./Security | remoteEntryContainer.js | yes |
| `fe-advanced-analytics.brevo.com` | `/analytics` | advancedAnalytics | ./AdvancedAnalytics | remoteEntryContainer.js | no |
| `fe-ai-sales-assistant.brevo.com` | `/missions` | aiSalesAssistantApp | ./aiSalesAssistantApp | remoteEntryContainer.js | no |
| `fe-calendar-sync.brevo.com` | `/calendar-sync` | calendarSync | ./CalendarSyncApp | remoteEntryContainer.js | no |
| `fe-challenge.brevo.com` | `/challenge` | challengeMerchant | ./challengeMerchant | remoteEntryContainer.js | no |
| `fe-conversions.brevo.com` | `/conversions` | conversionsApp | ./conversionsApp | remoteEntryContainer.js | no |
| `fe-deals-settings.brevo.com` | `/crm/settings` | dealsSettings | ./DealsSettingsApp | remoteEntryContainer.js | no |
| `fe-events-logs.brevo.com` | `/event-logs` | eventlogs | ./eventlogs | remoteEntryContainer.js | no |
| `fe-knowledge-base.brevo.com` | `/knowledge` | knowledgeBase | ./KnowledgeBaseApp | remoteEntryContainer.js | no |
| `fe-localization.brevo.com` | `/localization` | localization | ./Localization | remoteEntryContainer.js | no |
| `fe-marketing-stats.brevo.com` | `/marketing-reports/statistics` | statistics | ./StatisticsApp | remoteEntryContainer.js | no |
| `fe-marketing-wallet.brevo.com` | `/marketing-wallet` | marketingWallet | ./MarketingWalletApp | remoteEntryContainer.js | no |
| `fe-meetings-dashboard-frontend.brevo.com` | `/meetings` | meetingsReact | ./MeetingsApp | remoteEntryContainer.js | no |
| `fe-onboarding-experience.brevo.com` | `/portal` | clientportal | ./ClientPortal | remoteEntryContainer.js | no |
| `fe-popup-campaign.brevo.com` | `/popup-campaign` | marketingPopup | ./MarketingPopup | remoteEntryContainer.js | no |
| `fe-popup-editor.brevo.com` | `/popups-editor` | popupEditor | ./PopupEditorApp | remoteEntryContainer.js | no |
| `fe-push-settings.brevo.com` | `/push-settings` | pushSettings | ./MarketingPushSettingsApp | remoteEntryContainer.js | no |
| `fe-referral.brevo.com` | `/referral` | referral | ./referral | remoteEntryContainer.js | no |
| `fe-scoring-engine.brevo.com` | `/scores/upgrade` | scoring_engine_frontend | ./scoring-engine | remoteEntryContainer.js | no |
| `fe-tickets.brevo.com` | `/tickets` | tickets | ./App | remoteEntryContainer.js | no |
| `fe-transactional-sms.brevo.com` | `/transactional/sms` | transactionalSMS | ./TransactionalSMSApp | remoteEntryContainer.js | no |
| `fe-unified-ingestion-customer-app.brevo.com` | `/ingestion` | unifiedIngestion | ./UnifiedIngestionApp | remoteEntryContainer.js | no |
| `fe-unified-rewards-engine.brevo.com` | `/rewards` | reward | ./reward | remoteEntryContainer.js | no |
| `fe-wallet-settings.brevo.com` | `/wallet-settings` | walletSettingsFrontend | ./WalletSettingsApp | remoteEntryContainer.js | no |
| `fe-wallet.brevo.com` | `/wallet` | walletFrontend | ./WalletApp | remoteEntryContainer.js | no |
| `finance.brevo.com` | `/payment` | payment | ./PaymentApp | remoteEntryContainer.js | no |
| `forms-popup.brevo.com` | `/pages`, `/campaign/pages`, `/contact/forms-app`, `/campaigns/popup` | popupforms | ./PopupFormsApp | remoteEntryContainer.js | no |
| `forms.brevo.com` | `/campaign/pages/unsubscription/create`, `/campaign/pages/unsubscription/edit`, `/forms`, `/contact/forms` | forms | ./FormsApp | remoteEntryContainer.js | no |
| `import-export.brevo.com` | `/import-export` | importExport | ./ImportExportApp | remoteEntryContainer.js | no |
| `inbound-webhooks.brevo.com` | `/webhooks` | inboundWebhooks | ./inboundWebhooksApp | remoteEntryContainer.js | no |
| `inbox.brevo.com` | `/inbox` | inbox | ./InboxApp | remoteEntryContainer.js | no |
| `integration-microservice.brevo.com` | `/integrations` | commonPlugin | ./CommonPluginApp | remoteEntryContainer.js | no |
| `integration-workflow.brevo.com` | `/integration-workflows` | n8nIntegrations | ./n8nIntegrationsApp | remoteEntryContainer.js | no |
| `ip-management.brevo.com` | `/senders` | senderIpManagament | ./SenderIpManagamentApp | remoteEntryContainer.js | no |
| `landing-page.brevo.com` | `/contact/landing-pages` | pages | ./LandingPage | remoteEntryContainer.js | no |
| `login-device-verification.brevo.com` | `/2fa/login/new-device` | twoFactorAuthenticationLogin | ./TwoFactorAuthenticationLogin | remoteEntryContainer.js | yes |
| `loyalty.brevo.com` | `/loyalty` | loyalty | ./LoyaltyApp | remoteEntryContainer.js | no |
| `marketing-campaign.brevo.com` | `/marketing-campaign` | marketingCampaign | ./MarketingCampaignApp | remoteEntryContainer.js | yes |
| `marketing-push.brevo.com` | `/marketing-push` | marketingPush | ./MarketingPushApp | remoteEntryContainer.js | no |
| `marketing-reports.brevo.com` | `/marketing-reports/email` | marketingReports | ./MarketingReportsApp | remoteEntryContainer.js | no |
| `marketing-sms-reports.brevo.com` | `/marketing-reports/sms` | smsReports | ./SmsReportsApp | remoteEntryContainer.js | no |
| `meetings.brevo.com` | `/google-calendar-integration` | meetings | ./MeetingsApp | remoteEntryContainer.js | no |
| `objects-details-frontend.brevo.com` | `/objects/details` | objectsDetails | ./ObjectsDetailsApp | remoteEntryContainer.js | no |
| `objects-frontend.brevo.com` | `/objects` | objects | ./objects | remoteEntryContainer.js | no |
| `outbound-webhooks.brevo.com` | `/webhooks/outbound` | outboundWebhooks | ./outboundWebhooksApp | remoteEntryContainer.js | no |
| `phone-dashboard.brevo.com` | `/phone` | phone | ./PhoneApp | remoteEntryContainer.js | no |
| `product-homepage.brevo.com` | `/` | producthomepage | ./ProductHomepageApp | remoteEntryContainer.js | yes |
| `push-campaign.brevo.com` | `/push-campaign` | pushCampaign | ./PushCampaignApp | remoteEntryContainer.js | no |
| `sms-campaign.brevo.com` | `/sms-campaign`, `/sms-templates/create` | marketingSMS | ./MarketingSmsApp | remoteEntryContainer.js | no |
| `sms-compliance.brevo.com` | `/sms-compliance` | smsCompliance | ./SMSCompliance | remoteEntryContainer.js | no |
| `social-tool.brevo.com` | `/social` | social | ./socialApp | remoteEntryContainer.js | no |
| `tasks.brevo.com` | `/tasks` | taskapplication | ./TaskWidget | remoteEntryContainer.js | no |
| `transactional-email.brevo.com` | `/transactional/email` | transactionalEmail | ./TransactionalEmailApp | remoteEntryContainer.js | no |
| `two-factor-authentication.brevo.com` | `/security/two-factor-authentication` | twoFactorAuthentication | ./TwoFactorAuthentication | remoteEntryContainer.js | no |
| `unified-campaign-listing.brevo.com` | `/campaigns` | campaignListing | ./CampaignListingApp | remoteEntryContainer.js | no |
| `unified-marketing.brevo.com` | `/templates`, `/global`, `/carbon-footprint`, `/campaign-settings` | unifiedmarketing | ./unifiedmarketingapp | remoteEntryContainer.js | no |
| `user-management.brevo.com` | `/user` | userManagement | ./UserManagement | remoteEntryContainer.js | no |
| `whatsapp-campaign.brevo.com` | `/whatsapp-campaign` | whatsappCampaign | ./WhatsappCampaignApp | remoteEntryContainer.js | no |
| `workflow.brevo.com` | `/automation` | workflowFrontend | ./WorkflowApp | remoteEntryContainer.js | no |

## Appendix B. Hosts in the production config (119 hosts)

OBSERVED: `production:{KEY:"https://..."}` objects in https://fe-common-apps.brevo.com/571.e79379fbe72793a318a0.js (158 keys), https://login.brevo.com/_next/static/chunks/299-e09e74da83ad70fe.js (53 keys), https://mfe.brevo.com/spa-mfe.650.88e898e8acd1b26d74ce.js (155 keys).
Cell format `KEY=/path` means the config value is `https://<host>/path`. INFERRED: the kind column (rule in
`kind_b` of tools/recon/hosts_table.py, from host and key names only). Hosts of kind "backend API", "unclear" and
"third party" were NOT requested. Other keys: `MAIL_TO_URL` = `mailto:contact@brevo.com`, `ROOT_DOMAIN` = `brevo.com`.
Keys whose value differs between the copies: `OUTBOUND_API_URL` = `https://marketing-dashboard.brevo.com/outbound/api` vs `https://outbound-campaign-api.brevo.com`.

| host | config keys | kind (INFERRED) | seen in bundle |
|---|---|---|---|
| `account-app.brevo.com` | `ACCOUNT_APP_API_URL` (only fe-common-apps 571, mfe 650), `ACCOUNT_APP_URL`, `ANALYTICS_URL=/account/analytics`, `LOGIN_URL=/account/login`, `ONBOARDING_URL=/account/apps` | fetched, see section 1 | fe-common-apps 571, login 299, mfe 650 |
| `account-management-backend.brevo.com` | `ACCOUNT_MANAGEMENT_API_URL=/api`, `ACCOUNT_MANAGEMENT_URL` | backend API | fe-common-apps 571, mfe 650 |
| `account.brevo.com` | `ACCOUNT_DOMAIN` | fetched, see section 1 | fe-common-apps 571, login 299, mfe 650 |
| `admin.captainwallet.com` | `WALLET_URL` | third party | fe-common-apps 571, mfe 650 |
| `ai-assistant-backend.brevo.com` | `AI_ASSISTANT_BACKEND_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `ai-onboarding-agent.brevo.com` | `ONBOARDING_AGENT_URL` | unclear | fe-common-apps 571 |
| `ai-tactician-orchestrator.brevo.com` | `AI_TACTICIAN_ORCHESTRATOR_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `analytics-api.brevo.com` | `ECOMMERCE_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `api.pushowl.com` | `PUSHOWL_API_URL` | third party | fe-common-apps 571, mfe 650 |
| `app-sms.brevo.com` | `TRANSACTIONAL_SMS_DOMAIN`, `TRANSACTIONAL_SMS_URL=/real-time` | fetched, see section 1 | fe-common-apps 571, login 299, mfe 650 |
| `app-smtp.brevo.com` | `SMTP_APP_URL` (only fe-common-apps 571, mfe 650), `TRANSACTIONAL_EMAILS_URL=/real-time`, `TRANSACTIONAL_URL=/real-time` | fetched, see section 1 | fe-common-apps 571, login 299, mfe 650 |
| `app-store-backend.brevo.com` | `APP_STORE_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `app-store-bo-be.brevo.com` | `APP_STORE_BO_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `app.brevo.com` | `APP_DOMAIN`, `CHAT_URL=/chat`, `CRM_URL=/crm`, `ECOMMERCE_URL=/ecommerce`, `FORMS_URL=/form/`, `INBOX_URL=/inbox`, `MARKETING_DASHBOARD_URL=/marketing-dashboard`, `MEETINGS_URL=/meetings`, `OBJECTS_DOMAIN=/objects` (only fe-common-apps 571, mfe 650), `PAYMENT_URL=/payment`, `PHONE_URL=/phone`, `REACT_DND_DOMAIN` (only fe-common-apps 571, mfe 650), `UNIFIED_LISTING_SMS=/campaigns/listing/sms` (only fe-common-apps 571, mfe 650), `WA_TEMPLATE_URL=/templates` | fetched, see section 1 | fe-common-apps 571, login 299, mfe 650 |
| `asset-sharing.brevo.com` | `ASSET_SHARING_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `automation-engine-http-public.brevo.com` | `AUTOMATION_ENGINE_API_URL`, `AUTOMATION_ENGINE_URL`, `AUTOMATION_INTERNAL_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `automation.brevo.com` | `AUTOMATION_DOMAIN` | fetched, see section 1 | fe-common-apps 571, login 299, mfe 650 |
| `billing-v2.brevo.com` | `BILLING_V2_URL` | fetched, see section 1 | fe-common-apps 571, login 299, mfe 650 |
| `billing.brevo.com` | `BILLING_URL` | fetched, see section 1 | fe-common-apps 571, login 299, mfe 650 |
| `bo.brevo.com` | `BO_DOMAIN` | unclear | fe-common-apps 571, mfe 650 |
| `branding-api.brevo.com` | `BRANDING_API_URL=/branding-api` | backend API | fe-common-apps 571, mfe 650 |
| `campaign-common-api.brevo.com` | `CAMPAIGN_COMMON_API` | backend API | fe-common-apps 571, mfe 650 |
| `campaign-creation-ui-library.brevo.com` | `UNIFIED_CAMPAIGN_UI_LIBRARY` | front-end assets | fe-common-apps 571, mfe 650 |
| `cdp-analytics-api.brevo.com` | `CDP_ANALYTICS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `challenge-management-api.brevo.com` | `CHALLENGE_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `compliance-centre.brevo.com` | `SMS_COMPLIANCE_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `contact-service-api.brevo.com` | `CONTACTS_SERVICE_DOMAIN` | backend API | fe-common-apps 571, mfe 650 |
| `contacts-api-v2.brevo.com` | `CONTACTS_API_URL_VERSION_2`, `CONTACTS_LISTS_LISTING_API_URL`, `IMPORT_API_URL=/import` | backend API | fe-common-apps 571, mfe 650 |
| `contacts-api.brevo.com` | `CONTACTS_API_URL=/contact/backend` | backend API | fe-common-apps 571, login 299, mfe 650 |
| `content-library-api.brevo.com` | `CONTENT_LIBRARY_URL` | backend API | fe-common-apps 571, mfe 650 |
| `conversations-app.brevo.com` | `CONVERSATIONS_URL` | fetched, see section 1 | fe-common-apps 571, login 299, mfe 650 |
| `conversions-backend.brevo.com` | `CONVERSIONS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `corporate-api.brevo.com` | `CORPORATE_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `corporate.brevo.com` | `CORPORATE_HOMEPAGE_URL` | fetched, see section 1 | fe-common-apps 571, mfe 650 |
| `crm-api.brevo.com` | `CRM_API_URL=/crm/api/v1` | backend API | fe-common-apps 571, mfe 650 |
| `crm-backend-api.brevo.com` | `COMPANIES_API_URL=/crm/backend`, `CRM_BACKEND_API_URL=/crm/backend` | backend API | fe-common-apps 571, mfe 650 |
| `crm-dashboard-backend.brevo.com` | `CRM_DASHBOARD_API_URL=/crm/dashboard` | backend API | fe-common-apps 571, mfe 650 |
| `crm-import-export-backend-api.brevo.com` | `CRM_IMPORT_EXPORT_API_URL=/crm/import-export/api` | backend API | fe-common-apps 571, mfe 650 |
| `custom-ua-logger.brevo.com` | `CUSTOM_UA_LOGGER_DOMAIN` | unclear | fe-common-apps 571, mfe 650 |
| `deliv-compliance-centre.brevo.com` | `COMPLIANCE_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `developers.brevo.com` | `DEVELOPER_SECTION_URL` | public site | fe-common-apps 571, login 299, mfe 650 |
| `dp-functions-api.brevo.com` | `DP_FUNCTIONS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `ecom-products-http.brevo.com` | `ECOMMERCE_PRODUCTS_API_URL_V2` | backend API | fe-common-apps 571, mfe 650 |
| `ecom-products.brevo.com` | `ECOMMERCE_PRODUCTS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `editor-api.brevo.com` | `EDITOR_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `editor-app.brevo.com` | `CLASSIC_EDITOR_DOMAIN` | fetched, see section 1 | fe-common-apps 571, mfe 650 |
| `editor-beta.brevo.com` | `NEW_EDITOR_BETA_DOMAIN` | fetched, see section 1 | fe-common-apps 571, mfe 650 |
| `editor.brevo.com` | `NEW_EDITOR_DOMAIN` | fetched, see section 1 | fe-common-apps 571, mfe 650 |
| `email-campaigns-backend.brevo.com` | `EMAIL_TEMPLATE_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `event-visibility-http.51b.tech` | `EVENT_VISIBLITY_URL` | backend API | fe-common-apps 571, mfe 650 |
| `events-management-http.brevo.com` | `EVENTS_MANAGEMENT` | backend API | fe-common-apps 571, mfe 650 |
| `events-timeline-http.brevo.com` | `EVENTS_TIMELINE_URL` | backend API | fe-common-apps 571, mfe 650 |
| `external-feeds-api.brevo.com` | `EXTERNAL_FEEDS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `fe-common-apps.brevo.com` | `FE_COMMON_APPS_URL` | fetched, see section 1 | fe-common-apps 571, mfe 650 |
| `fe-editor-common.brevo.com` | `FE_EDITOR_COMMON_URL` | front-end assets | fe-common-apps 571, mfe 650 |
| `fe-integrations-common-apps.brevo.com` | `FE_INTEGRATIONS_COMMON_APPS_URL` | front-end assets | fe-common-apps 571, mfe 650 |
| `fe-scoring-engine.brevo.com` | `FE_SCORING_ENGINE_URL` | front-end assets | fe-common-apps 571, mfe 650 |
| `folder-engine.brevo.com` | `FOLDER_API_URL` | backend API | fe-common-apps 571, login 299, mfe 650 |
| `forms-api.brevo.com` | `FORMS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `header.brevo.com` | `API_URL`, `NOTIFICATIONS_READ`, `NOTIFICATIONS_URL=/navbar/notification` | backend API | fe-common-apps 571, login 299, mfe 650 |
| `help.brevo.com` | `HELP_SECTION_URL` | public site | fe-common-apps 571, login 299, mfe 650 |
| `inbound-webhooks-backend.brevo.com` | `INBOUND_WEBHOOKS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `inbox-backend-api.brevo.com` | `INBOX_BE_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `integration-events-api.brevo.com` | `INTEGRATION_EVENTS_API_URL` | backend API | fe-common-apps 571 |
| `integration-workflow-backend.brevo.com` | `N8N_INTEGRATIONS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `ip-management-api.brevo.com` | `IP_MANAGEMENT_API_URL=/api` | backend API | fe-common-apps 571, mfe 650 |
| `login.brevo.com` | `ACCOUNT_APP_LOGIN_URL` | fetched, see section 1 | fe-common-apps 571, mfe 650 |
| `loyalty-api.brevo.com` | `LOYALTY_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `mailbox-templates-api.brevo.com` | `SALES_MAILBOX_TEMPLATES_URL` | backend API | fe-common-apps 571, mfe 650 |
| `marketing-ai.brevo.com` | `MARKETING_AI_URL` | unclear | fe-common-apps 571, mfe 650 |
| `marketing-campaign-api.brevo.com` | `MARKETING_CAMPAIGN_API_URL` | backend API | fe-common-apps 571, login 299, mfe 650 |
| `marketing-common-api.brevo.com` | `MARKETING_COMMON_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `marketing-dashboard.brevo.com` | `MARKETING_DASHBOARD_API_URL`, `OUTBOUND_API_URL=/outbound/api` (only login 299) | backend API | fe-common-apps 571, login 299, mfe 650 |
| `marketing-notification.brevo.com` | `NOTIFICATIONS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `marketing-push-campaign.brevo.com` | `MARKETING_API_PUSH=/backend/api` | backend API | fe-common-apps 571, mfe 650 |
| `marketing-report-statistics.brevo.com` | `STATISTICS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `meetings-api.brevo.com` | `MEETINGS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `my.brevo.com` | `CAMPAIGN_FB_URL=/camp/lists/facebook`, `CAMPAIGN_SMS_URL=/camp/lists/sms`, `CAMPAIGN_URL=/camp/lists/classic`, `CONTACTS_URL=/users/list`, `MARKETING_URL` | fetched, see section 1 | fe-common-apps 571, login 299, mfe 650 |
| `notifications-banner-api.brevo.com` | `NOTIFICATION_BANNER_API_URL` | backend API | fe-common-apps 571, login 299, mfe 650 |
| `onboarding-api-v2.brevo.com` | `ONBOARDING_API_V2_URL` | backend API | fe-common-apps 571, mfe 650 |
| `onboarding-api.brevo.com` | `ONBOARDING_USAGE_API` | backend API | fe-common-apps 571, mfe 650 |
| `onboarding-backend-api.brevo.com` | `ONBOARDING_API` | backend API | fe-common-apps 571, login 299, mfe 650 |
| `onboarding.brevo.com` | `ONBOARDING_DOMAIN` | fetched, see section 1 | fe-common-apps 571, mfe 650 |
| `outbound-campaign-api.brevo.com` | `OUTBOUND_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `phone-management-api.brevo.com` | `PHONE_API_URL` | backend API | fe-common-apps 571, login 299, mfe 650 |
| `phone.brevo.com` | `PHONE_DIALER_URL=/dialer` | fetched, see section 1 | fe-common-apps 571, login 299, mfe 650 |
| `plugin.brevo.com` | `PLUGIN_INTEGRATIONS_API_URL=/integrations/api` | backend API | fe-common-apps 571, mfe 650 |
| `pricing-backend.brevo.com` | `PRICING_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `product-homepage.brevo.com` | `PRODUCT_HOMEPAGE_URL` | fetched, see section 1 | fe-common-apps 571, mfe 650 |
| `push-api.brevo.com` | `WONDER_PUSH_URL` | backend API | fe-common-apps 571, mfe 650 |
| `push-campaign-api.brevo.com` | `PUSH_CAMPAIGN_API_URL=/api` | backend API | fe-common-apps 571, login 299, mfe 650 |
| `referral-api.brevo.com` | `REFERRAL_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `reports.brevo.com` | `MARKETING_REPORTS_API_URL=/email/api`, `REPORTS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `scoring-engine-api-bff.brevo.com` | `SCORING_ENGINE_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `sdm-backend.brevo.com` | `SDM_BACKEND_API_URL=/api` | backend API | fe-common-apps 571, mfe 650 |
| `segments-api.brevo.com` | `SEGMENTS_API_URL=/segment` | backend API | fe-common-apps 571, mfe 650 |
| `sibautomation.com` | `PUSH_TRACKER_VERIFY_URL` | unclear | fe-common-apps 571, login 299, mfe 650 |
| `sidebar-backend.brevo.com` | `HEADER_ACCOUNT_URL=/sidebar/api`, `SIDEBAR_API_URL` | backend API | fe-common-apps 571, login 299, mfe 650 |
| `static.brevo.com` | `S3_STATIC_URL` | fetched, see section 1 | fe-common-apps 571, login 299, mfe 650 |
| `status.brevo.com` | `STATUS_URL` | public site | fe-common-apps 571, login 299, mfe 650 |
| `subaccount-common-apps.brevo.com` | `SUBACCOUNT_COMMON_APPS_URL` | front-end assets | fe-common-apps 571, mfe 650 |
| `tag-engine.brevo.com` | `TAG_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `transactional-app-backend-sms.brevo.com` | `TRANSACTIONAL_SMS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `transactional-app-backend.brevo.com` | `TRANSACTIONAL_EMAILS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `unified-campaign-creation.brevo.com` | `SMS_CAMPAIGN_API_URL=/marketing-sms`, `SMS_LISTING_API_URL=/sms-campaigns/api` | backend API | fe-common-apps 571, mfe 650 |
| `unified-ingestion-api-bff.brevo.com` | `UNIFIED_INGESTION_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `unified-knowledge-base.brevo.com` | `KNOWLEDGE_BASE_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `unified-objects-http.brevo.com` | `UNIFIED_OBJECTS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `unified-objects.brevo.com` | `UNIFIED_OBJECTS_APP_DOMAIN`, `UNIFIED_OBJECTS_FT_API_URL` | fetched, see section 1 | fe-common-apps 571, mfe 650 |
| `unified-reward-api.brevo.com` | `REWARD_LIBRARY_API_URL` | backend API | fe-common-apps 571 |
| `unified-templates.brevo.com` | `SMS_TEMPLATE_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `user-management-api.brevo.com` | `USER_MANAGEMENT_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `views-manager-service.brevo.com` | `OBJECT_VIEWS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `wallet-app.brevo.com` | `WALLET_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `wallet-campaign-api.brevo.com` | `WALLET_CAMPAIGN_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `webhooks-backend.brevo.com` | `WEBHOOKS_API_URL` | backend API | fe-common-apps 571, mfe 650 |
| `whatsapp-api.brevo.com` | `WHATSAPP_CAMPAIGN_API_URL=/whatsapp-campaign/api` | backend API | fe-common-apps 571, login 299, mfe 650 |
| `workflow-apis.brevo.com` | `AUTOMATION_API_URL=/v1` (only fe-common-apps 571, mfe 650), `AUTOMATION_WORKFLOW_URL` | backend API | fe-common-apps 571, login 299, mfe 650 |
| `www.brevo.com` | `CORPORATE_URL` | public site | fe-common-apps 571, login 299, mfe 650 |

## Appendix C. Other Brevo-owned production hosts seen only as string literals (7 hosts)

OBSERVED: the host is a URL literal in the listed raw file(s) and is not in appendix A, appendix B or among the
fetched hosts. NOT requested. Notes are INFERRED. Wildcard CSP entries are in section 2.

| host | seen in raw file | note (INFERRED) |
|---|---|---|
| `conversations-email-sync-api.51b.tech` | `conversations-app-root.hops.txt` | Email-sync backend of Conversations |
| `conversations-widget.brevo.com` | `conversations-app-root.hops.txt` | Visitor-side chat widget |
| `external-feeds-api.51b.tech` | `fe-common-apps__571.e79379fbe72793a318a0.js`, `mfe__spa-mfe.650.88e898e8acd1b26d74ce.js` | Value of `EXTERNAL_FEEDS_API_URL` in the old-brand config copy; the current production value is external-feeds-api.brevo.com |
| `fe-conversations-dashboard.brevo.com` | `conversations-app-root.body`, `conversations-app-root.hops.txt` | Static bundle host of the Conversations dashboard |
| `img.mailinblue.com` | `conversations-app-root.hops.txt` | Image / file hosting domain (CSP of conversations-app, section 2) |
| `metrics.brevo.com` | `account-app-root.body`, `account-app-sitemap.body`, `login-device-verification__6259.bf3005967ab65ebd390d.js`, `login-forgot-password.body`, `login-root.body`, `my-root.body` (+1 more) | First-party tag-manager loader (`/dt.js?id=...`), i.e. analytics, not product data |
| `step-up-auth.brevo.com` | `fe-account-security__9559.2b897a7c404a81d99838.js` | Step-up verification API used before sensitive actions (strings `verify`, `request/<method>`, `request/<method>/verify` in the same file) |

## Appendix D. Other environments shipped in the same bundles

OBSERVED: the same config objects carry the environments `local`, `production`, `pushowlProduction`, `pushowlStaging`, `staging`. None of these hosts was requested (one exception: the old-brand aliases app.sendinblue.com and
my.sendinblue.com in section 1). Full list: rows of endpoint-strings.tsv.

| family | hosts | examples |
|---|---|---|
| PushOwl `*.pushowl.io` / `*.pushowl.com` | 8 | `ai-tactician-orchestrator-staging.pushowl.io`, `ai-tactician-orchestrator.pushowl.io`, `api-staging.pushowl.com`, `api-staging.pushowl.io`, `api.pushowl.com`, `api.pushowl.io`, `dashboard-staging.pushowl.io`, `dashboard.pushowl.io` |
| local development | 2 | `app.51b.local`, `fe-common-apps.brevo.localhost` |
| old brand `*.sendinblue.com` | 31 | `account-app.sendinblue.com`, `account.sendinblue.com`, `app-sms.sendinblue.com`, `app-smtp.sendinblue.com`, `app.sendinblue.com`, `assets.sendinblue.com`, `automation.sendinblue.com`, `billing-v2.sendinblue.com` |
| staging `*-st-gke` / `*-st-rke` names | 9 | `account-old-st-gke.brevo.com`, `account-old-st-gke.sendinblue.com`, `app-sms-st-rke.sendinblue.com`, `app-st-gke.brevo.com`, `app-st-gke.sendinblue.com`, `automation-st-gke.brevo.com`, `automation-st-gke.sendinblue.com`, `my-st-gke.brevo.com` |
| staging `*.51b.dev` | 115 | `account-app.51b.dev`, `account-management-backend.51b.dev`, `account-staging.51b.dev`, `ai-assistant-backend.51b.dev`, `ai-onboarding-agent.51b.dev`, `ai-tactician-orchestrator.51b.dev`, `analytics-api-staging.51b.dev`, `app-automation-staging.51b.dev` |
| staging `*.brevo.dev` | 4 | `dp-functions-api.brevo.dev`, `events-timeline-http.brevo.dev`, `plugin-staging-api.brevo.dev`, `unified-objects.brevo.dev` |

## Appendix E. Bundles downloaded (40 files, 1426378 bytes) and what was skipped

Cap of the task: 40 files or 60 MB. The file cap was reached. All files are in `recon/app-surface/raw/`.

| file | source URL | bytes |
|---|---|---|
| `mfe__spa-mfe.app.adf54f8852481732c39c.js` | https://mfe.brevo.com/spa-mfe.app.adf54f8852481732c39c.js | 6391 |
| `mfe__spa-mfe.styles.baa40c8d733c4dfaf509.js` | https://mfe.brevo.com/spa-mfe.styles.baa40c8d733c4dfaf509.js | 5834 |
| `product-homepage__remoteEntryContainer.js` | https://product-homepage.brevo.com/remoteEntryContainer.js | 71742 |
| `mfe__spa-mfe.99.0e250fb09c7e5755c799.js` | https://mfe.brevo.com/spa-mfe.99.0e250fb09c7e5755c799.js | 81447 |
| `mfe__spa-mfe.422.f00fc66a18e26bab4230.js` | https://mfe.brevo.com/spa-mfe.422.f00fc66a18e26bab4230.js | 71383 |
| `mfe__spa-mfe.724.7b74359e2b659dbc7306.js` | https://mfe.brevo.com/spa-mfe.724.7b74359e2b659dbc7306.js | 10985 |
| `mfe__spa-mfe.650.88e898e8acd1b26d74ce.js` | https://mfe.brevo.com/spa-mfe.650.88e898e8acd1b26d74ce.js | 303913 |
| `mfe__spa-mfe.CommonBanner.08630a43aaa720982e09.js` | https://mfe.brevo.com/spa-mfe.CommonBanner.08630a43aaa720982e09.js | 772 |
| `login__webpack-69239d76f35dd81b.js` | https://login.brevo.com/_next/static/chunks/webpack-69239d76f35dd81b.js | 4789 |
| `login__main-app-c2c05eb460ec2d35.js` | https://login.brevo.com/_next/static/chunks/main-app-c2c05eb460ec2d35.js | 631 |
| `login__app_(login)_page-f46ff9edaac52e9d.js` | https://login.brevo.com/_next/static/chunks/app/(login)/page-f46ff9edaac52e9d.js | 6403 |
| `login__app_(login)_layout-545d94ea814f1ab1.js` | https://login.brevo.com/_next/static/chunks/app/(login)/layout-545d94ea814f1ab1.js | 11362 |
| `login__app_(shopify-login)_layout-108a32a31f16caa0.js` | https://login.brevo.com/_next/static/chunks/app/(shopify-login)/layout-108a32a31f16caa0.js | 769 |
| `login__257-19c038bbc9e80e70.js` | https://login.brevo.com/_next/static/chunks/257-19c038bbc9e80e70.js | 50686 |
| `login__814-d69ddfc6e5b96ac3.js` | https://login.brevo.com/_next/static/chunks/814-d69ddfc6e5b96ac3.js | 69454 |
| `login__702-7380f01994af3b33.js` | https://login.brevo.com/_next/static/chunks/702-7380f01994af3b33.js | 9597 |
| `login__648-6c7f3aaebf364312.js` | https://login.brevo.com/_next/static/chunks/648-6c7f3aaebf364312.js | 25325 |
| `login__753-9eba90842413a9f5.js` | https://login.brevo.com/_next/static/chunks/753-9eba90842413a9f5.js | 15056 |
| `login__299-e09e74da83ad70fe.js` | https://login.brevo.com/_next/static/chunks/299-e09e74da83ad70fe.js | 16431 |
| `login__868-43d662be3c48a667.js` | https://login.brevo.com/_next/static/chunks/868-43d662be3c48a667.js | 14735 |
| `login__430-b943909f51ae668b.js` | https://login.brevo.com/_next/static/chunks/430-b943909f51ae668b.js | 10802 |
| `login__83.19d0034973222fce.js` | https://login.brevo.com/_next/static/chunks/83.19d0034973222fce.js | 8280 |
| `assets__fingerprint.js` | https://assets.brevo.com/js/fingerprint.js | 946 |
| `login__app_(login)_forgot-password_page-2cb719b568cc264f.js` | https://login.brevo.com/_next/static/chunks/app/(login)/forgot-password/page-2cb719b568cc264f.js | 23818 |
| `fe-common-apps__commonAppsContainer.js` | https://fe-common-apps.brevo.com/commonAppsContainer.js | 8558 |
| `fe-common-apps__412.a4828150b9dded04cae2.js` | https://fe-common-apps.brevo.com/412.a4828150b9dded04cae2.js | 45668 |
| `fe-common-apps__220.d89398b80679e95c6b40.js` | https://fe-common-apps.brevo.com/220.d89398b80679e95c6b40.js | 22714 |
| `fe-common-apps__334.f2ee4bcfd5749c03b980.js` | https://fe-common-apps.brevo.com/334.f2ee4bcfd5749c03b980.js | 793 |
| `fe-common-apps__66.34a20e41e3903923bc54.js` | https://fe-common-apps.brevo.com/66.34a20e41e3903923bc54.js | 25623 |
| `fe-common-apps__872.13260b0acf312026c283.js` | https://fe-common-apps.brevo.com/872.13260b0acf312026c283.js | 39141 |
| `fe-common-apps__571.e79379fbe72793a318a0.js` | https://fe-common-apps.brevo.com/571.e79379fbe72793a318a0.js | 199730 |
| `fe-common-apps__127.c75f34f8cc329ec6f25d.js` | https://fe-common-apps.brevo.com/127.c75f34f8cc329ec6f25d.js | 794 |
| `fe-common-apps__448.a2181a031e4c78e5988b.js` | https://fe-common-apps.brevo.com/448.a2181a031e4c78e5988b.js | 136453 |
| `product-homepage__26877.ddd7619e1b7c7a187c01.js` | https://product-homepage.brevo.com/26877.ddd7619e1b7c7a187c01.js | 168 |
| `product-homepage__24710.ae759af4db577e127d84.js` | https://product-homepage.brevo.com/24710.ae759af4db577e127d84.js | 15365 |
| `login-device-verification__remoteEntryContainer.js` | https://login-device-verification.brevo.com/remoteEntryContainer.js | 15484 |
| `fe-account-security__remoteEntryContainer.js` | https://fe-account-security.brevo.com/remoteEntryContainer.js | 11481 |
| `login-device-verification__6259.bf3005967ab65ebd390d.js` | https://login-device-verification.brevo.com/6259.bf3005967ab65ebd390d.js | 19343 |
| `fe-account-security__9559.2b897a7c404a81d99838.js` | https://fe-account-security.brevo.com/9559.2b897a7c404a81d99838.js | 51441 |
| `account-management__remoteEntryContainer.js` | https://account-management.brevo.com/remoteEntryContainer.js | 12071 |

Skipped, part 1: chunk files named in a downloaded webpack runtime (OBSERVED chunk maps). "named chunks
skipped" are the human-readable chunk names from the same map.

| host | runtime file | chunks in map | downloaded | skipped | skipped chunk names / ids |
|---|---|---|---|---|---|
| account-management.brevo.com | `account-management__remoteEntryContainer.js` | 81 | 0 | 81 | `EmptyStateSvg`, `ErrorFallbackWrapper`, `NoSearchResultSvg`, `api-keys-wrapper`, `rbac-api-keys-list-page`, `smtp-keys-wrapper` |
| fe-account-security.brevo.com | `fe-account-security__remoteEntryContainer.js` | 82 | 1 | 81 | `BoilerPlate-Style.less`, `DevicesPage`, `ErrorBoundary`, `NotFoundPage`, `OAuthPage`, `SamlPage` |
| fe-common-apps.brevo.com | `fe-common-apps__commonAppsContainer.js` | 40 | 8 | 32 | `CommonHeader`, `EcommerceChecklistHost`, `ProjectMenu` |
| login-device-verification.brevo.com | `login-device-verification__remoteEntryContainer.js` | 271 | 1 | 270 | `css-design-tokens`, `new-css-design-tokens-brevo` |
| login.brevo.com | `login__webpack-69239d76f35dd81b.js` | 2 | 1 | 1 | ids 525 (`.a0ee4d19e8de12ef.js`) |
| mfe.brevo.com | `mfe__spa-mfe.app.adf54f8852481732c39c.js` | 9 | 5 | 4 | ids 473 (`.2ad301334af3d9e70cd4.js`), 540 (`.d8ee1bb71447948d4fec.js`), 914 (`.1d41667294b9ea25f7b6.js`), 961 (`.b1ca7b8fb8a85718ab3b.js`) |
| mfe.brevo.com | `mfe__spa-mfe.styles.baa40c8d733c4dfaf509.js` | 5 | 1 | 4 | ids 473 (`.2ad301334af3d9e70cd4.js`), 540 (`.d8ee1bb71447948d4fec.js`), 914 (`.1d41667294b9ea25f7b6.js`), 961 (`.b1ca7b8fb8a85718ab3b.js`) |
| product-homepage.brevo.com | `product-homepage__remoteEntryContainer.js` | 2032 | 2 | 2030 | `ActionModal element`, `AdStudioBanner`, `AddSalesWidgetBanner`, `Archive`, `ArrowRight`, `Arrows.svg`, `AttributionModal`, `AuraSettingsPage`, `BarChart2`, `Bell`, `BfcmBanner`, `Calendar`, `Check`, `CheckCircle`, `Clock`, `CompliancePage`, `ConnectedAccounts`, `ContactLimitBanner`, `CreateFolderModal`, `DeliverabilityPage`, `Dpa`, `DraggableCardsSection`, `EcommerceBanner`, `Edit`, `Edit3`, `Flag`, `Hash`, `HeaderActions`, `IfElseConditionBuilder`, `Lunch`, `Mail`, `ManageWidgetsInfoCard`, `ManageWidgetsModal`, `MeetingCardView`, `MessageCircle`, `MessageSquare`, `Midpoint`, `MobileWidgetsModal`, `NewPageHeader`, `NewProductHomePage`, `NotificationMessage`, `NotificationPage`, `OnboardingBanner`, `PageNotFound`, `Password` (+48 more) |

Skipped, part 2: script files referenced by a fetched HTML page and not downloaded.

| page | scripts | script URLs |
|---|---|---|
| https://login.brevo.com/ | 3 | `https://login.brevo.com/_next/static/chunks/fd9d1056-8d5bc2afc1aebb48.js`, `https://login.brevo.com/_next/static/chunks/30-6f9e1ddc5d81e3f7.js`, `https://login.brevo.com/_next/static/chunks/polyfills-42372ed130431b0a.js` |
| https://account-app.brevo.com/sitemap.xml | 3 | `https://account-app.brevo.com/account/js/header_and_navigation.46e6b03c.js`, `https://assets.brevo.com/component/toggletip/5406085ea5c8fe16554a.js`, `https://assets.brevo.com/component/collapsible/2e469b6f1e872f3d612a.js` |
| https://contacts.brevo.com/ | 4 | `https://designsystem.brevo.com/component/form/b52635e24233779f63d4.js`, `https://designsystem.brevo.com/component/collapsible/58296b92c26f91ae9e13.js`, `https://contacts.brevo.com/app.122d3b1b5f04f189900a.js`, `https://contacts.brevo.com/remoteEntryContainer.js` |
| https://conversations-app.brevo.com/ | 2 | `https://conversations-app.brevo.com/meteor_runtime_config.js?hash=8ec2aa37620010d07eea136f3d65868ca27b17ed`, `https://fe-conversations-dashboard.brevo.com/696a98e24b4ee85f593eaa35575ffe2949f2e8a7.js?meteor_js_resource=true` |
| https://corporate.brevo.com/ | 86 | `https://assets.brevo.com/component/collapsible/82648dd5ff25a104cd47.js`, `https://assets.brevo.com/component/form/d68c1bf1595ed0986646.js`, `https://assets.brevo.com/component/modal/a82282ebf5728ffd09a8.js`, `https://corporate.brevo.com/runtime.135be646aa73d87b4301.js`, `https://corporate.brevo.com/vendors-cdd60c62-cdd60c62.efd7e8bfbdfa6fcc0938.js`, `https://corporate.brevo.com/vendors-bcdc0885.6850aa201d8a6543bec5.js`, `https://corporate.brevo.com/vendors-36f32c25.e5d11c34157d16ce05ba.js`, `https://corporate.brevo.com/vendors-6020c476.1e80f4e71d6bf84adffe.js`, `https://corporate.brevo.com/vendors-e1a4531a.dfa4ffa6fd022e182cf2.js`, `https://corporate.brevo.com/vendors-0e47528f.0775e5065ae5f570c38d.js` (+76 more, see `raw/corporate-root.body`) |
| https://crm.brevo.com/ | 2 | `https://crm.brevo.com/app.70b622d30e259d279394.js`, `https://crm.brevo.com/remoteEntryContainer.js` |
| https://editor-beta.brevo.com/ | 28 | `https://cdnjs.cloudflare.com/ajax/libs/jquery/3.6.0/jquery.min.js`, `https://static.brevo.com/js/bootstrap-colorpicker.min.js`, `https://static.brevo.com/js/moment/moment.min.js`, `https://static.brevo.com/js/tether.min.js`, `https://static.brevo.com/js/angular/1.8.2/angular.min.js`, `https://static.brevo.com/js/angular-animate.min.js`, `https://static.brevo.com/js/angular-ui-router.min.js`, `https://static.brevo.com/js/angular-sanitize.min.js`, `https://static.brevo.com/js/dom-to-image.min.js`, `https://static.brevo.com/js/ui-bootstrap.js` (+18 more, see `raw/editor-beta-root.body`) |
| https://editor.brevo.com/ | 28 | `https://cdnjs.cloudflare.com/ajax/libs/jquery/3.6.0/jquery.min.js`, `https://static.brevo.com/js/bootstrap-colorpicker.min.js`, `https://static.brevo.com/js/moment/moment.min.js`, `https://static.brevo.com/js/tether.min.js`, `https://static.brevo.com/js/angular/1.8.2/angular.min.js`, `https://static.brevo.com/js/angular-animate.min.js`, `https://static.brevo.com/js/angular-ui-router.min.js`, `https://static.brevo.com/js/angular-sanitize.min.js`, `https://static.brevo.com/js/dom-to-image.min.js`, `https://static.brevo.com/js/ui-bootstrap.js` (+18 more, see `raw/editor-root.body`) |
| https://fe-common-apps.brevo.com/ | 1 | `https://fe-common-apps.brevo.com/app.a316801f65ab305ed788.js` |
| https://login.brevo.com/sitemap.xml | 7 | `https://login.brevo.com/_next/static/chunks/polyfills-42372ed130431b0a.js`, `https://login.brevo.com/_next/static/chunks/framework-56343d6ce4928a14.js`, `https://login.brevo.com/_next/static/chunks/main-b89a510139bee13d.js`, `https://login.brevo.com/_next/static/chunks/pages/_app-72b849fbd24ac258.js`, `https://login.brevo.com/_next/static/chunks/pages/404-6ddd49d5f74af0be.js`, `https://login.brevo.com/_next/static/-It9dmwPNVVwWBNxug8Ru/_buildManifest.js`, `https://login.brevo.com/_next/static/-It9dmwPNVVwWBNxug8Ru/_ssgManifest.js` |
| https://marketing-campaign.brevo.com/ | 2 | `https://marketing-campaign.brevo.com/app.08265256d7674e57fe7c.js`, `https://marketing-campaign.brevo.com/remoteEntryContainer.js` |
| https://onboarding.brevo.com/account/register | 4 | `https://assets.brevo.com/js/fingerprint.js?v=1.0`, `https://client-registry.mutinycdn.com/personalize/client/be2ac27218aa1a6d.js`, `https://onboarding.brevo.com/app.1aac3e22fd32cb371a3c.js`, `https://onboarding.brevo.com/remoteEntryContainer.js` |
| https://phone.brevo.com/ | 2 | `https://phone.brevo.com/44.b7f3cdcb8d1388898b02.js`, `https://phone.brevo.com/app.ea9abfa3627f91acd61c.js` |
| https://product-homepage.brevo.com/ | 1 | `https://product-homepage.brevo.com/app.8743273c84040d9152e9.js` |
| https://testbox.brevo.com/ | 2 | `https://accounts.google.com/gsi/client`, `https://testbox.brevo.com/assets/index-BW4iTNkU.js` |

Skipped, part 3: 75 micro-frontend hosts of appendix A from which no file was downloaded: `account-billing-frontend-v2.brevo.com`, `account-billing-frontend.brevo.com`, `app-store.brevo.com`, `apps-and-integrations.brevo.com`, `authorised-ips.brevo.com`, `branding-frontend.brevo.com`, `classic-editor.brevo.com`, `companies.brevo.com`, `contacts-details.brevo.com`, `contacts-import.brevo.com`, `contacts.brevo.com`, `content-library.brevo.com`, `crm-dashboard.brevo.com`, `crm.brevo.com`, `dashboard.brevo.com`, `deals-onboarding.brevo.com`, `ecommerce.brevo.com`, `editor-email.brevo.com`, `external-feeds.brevo.com`, `fe-advanced-analytics.brevo.com`, `fe-ai-sales-assistant.brevo.com`, `fe-calendar-sync.brevo.com`, `fe-challenge.brevo.com`, `fe-conversions.brevo.com`, `fe-deals-settings.brevo.com`, `fe-events-logs.brevo.com`, `fe-knowledge-base.brevo.com`, `fe-localization.brevo.com`, `fe-marketing-stats.brevo.com`, `fe-marketing-wallet.brevo.com`, `fe-meetings-dashboard-frontend.brevo.com`, `fe-onboarding-experience.brevo.com`, `fe-popup-campaign.brevo.com`, `fe-popup-editor.brevo.com`, `fe-push-settings.brevo.com`, `fe-referral.brevo.com`, `fe-scoring-engine.brevo.com`, `fe-tickets.brevo.com`, `fe-transactional-sms.brevo.com`, `fe-unified-ingestion-customer-app.brevo.com`, `fe-unified-rewards-engine.brevo.com`, `fe-wallet-settings.brevo.com`, `fe-wallet.brevo.com`, `finance.brevo.com`, `forms-popup.brevo.com`, `forms.brevo.com`, `import-export.brevo.com`, `inbound-webhooks.brevo.com`, `inbox.brevo.com`, `integration-microservice.brevo.com`, `integration-workflow.brevo.com`, `ip-management.brevo.com`, `landing-page.brevo.com`, `loyalty.brevo.com`, `marketing-campaign.brevo.com`, `marketing-push.brevo.com`, `marketing-reports.brevo.com`, `marketing-sms-reports.brevo.com`, `meetings.brevo.com`, `objects-details-frontend.brevo.com`, `objects-frontend.brevo.com`, `outbound-webhooks.brevo.com`, `phone-dashboard.brevo.com`, `push-campaign.brevo.com`, `sms-campaign.brevo.com`, `sms-compliance.brevo.com`, `social-tool.brevo.com`, `tasks.brevo.com`, `transactional-email.brevo.com`, `two-factor-authentication.brevo.com`, `unified-campaign-listing.brevo.com`, `unified-marketing.brevo.com`, `user-management.brevo.com`, `whatsapp-campaign.brevo.com`, `workflow.brevo.com`.
Also skipped: every CSS file, `https://assets.brevo.com/js/fingerprint-source.js`, `https://testbox.brevo.com/sdk.js`,
`https://metrics.brevo.com/dt.js` and Google's reCAPTCHA script (third-party or non-app code).

## Appendix F. Status and headers of every request recorded in `raw/*.hops.txt` (54 hops)

OBSERVED. Cookie VALUES were never stored. "CSP" is the `content-security-policy` response header.

| raw name | hop | GET | status | server | cf-ray | CSP | x-frame-options | set-cookie names | location |
|---|---|---|---|---|---|---|---|---|---|
| `account-app-robots` | 1 | https://account-app.brevo.com/robots.txt | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `account-app-root` | 1 | https://account-app.brevo.com/ | 302 | cloudflare | yes | none | none | `__cf_bm`, `country`, `tmpl_lang` | /account/logout |
| `account-app-root` | 2 | https://account-app.brevo.com/account/logout | 302 | cloudflare | yes | none | none | `__cf_bm`, `country`, `tmpl_lang` | https://account-app.brevo.com/account/login |
| `account-app-root` | 3 | https://account-app.brevo.com/account/login | 301 | cloudflare | yes | none | none | `__cf_bm` | https://login.brevo.com/ |
| `account-app-root` | 4 | https://login.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `account-app-sitemap` | 1 | https://account-app.brevo.com/sitemap.xml | 404 | cloudflare | yes | none | none | `__cf_bm` | - |
| `account-root` | 1 | https://account.brevo.com/ | 525 | cloudflare | yes | none | SAMEORIGIN | none | - |
| `app-public-robots` | 1 | https://app-public.brevo.com/robots.txt | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `app-robots` | 1 | https://app.brevo.com/robots.txt | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `app-root` | 1 | https://app.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `app-sitemap` | 1 | https://app.brevo.com/sitemap.xml | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `app-sms-root` | 1 | https://app-sms.brevo.com/ | 301 | cloudflare | yes | none | none | `__cf_bm` | https://app.brevo.com/transactional/sms/statistics |
| `app-sms-root` | 2 | https://app.brevo.com/transactional/sms/statistics | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `app-smtp-root` | 1 | https://app-smtp.brevo.com/ | 525 | cloudflare | yes | none | SAMEORIGIN | none | - |
| `assets-root` | 1 | https://assets.brevo.com/ | 403 | cloudflare | yes | none | none | `__cf_bm` | - |
| `automation-root` | 1 | https://automation.brevo.com/ | 301 | cloudflare | yes | none | none | `__cf_bm` | https://app.brevo.com/automation/automations |
| `automation-root` | 2 | https://app.brevo.com/automation/automations | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `billing-root` | 1 | https://billing.brevo.com/ | 404 | cloudflare | yes | none | none | `__cf_bm` | - |
| `billing-v2-root` | 1 | https://billing-v2.brevo.com/ | 404 | cloudflare | yes | none | none | `__cf_bm` | - |
| `contacts-root` | 1 | https://contacts.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `conversations-app-root` | 1 | https://conversations-app.brevo.com/ | 200 | cloudflare | yes | header, 2568 chars | none | `__cf_bm` | - |
| `corporate-root` | 1 | https://corporate.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `crm-root` | 1 | https://crm.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `designsystem-root` | 1 | https://designsystem.brevo.com/ | 403 | cloudflare | yes | none | none | `__cf_bm` | - |
| `editor-app-root` | 1 | https://editor-app.brevo.com/ | 404 | cloudflare | yes | none | none | `__cf_bm` | - |
| `editor-beta-root` | 1 | https://editor-beta.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `editor-root` | 1 | https://editor.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `fe-common-apps-root` | 1 | https://fe-common-apps.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `legacy-app-sendinblue-root` | 1 | https://app.sendinblue.com/ | 301 | cloudflare | yes | none | none | none | https://app.brevo.com/ |
| `legacy-my-sendinblue-root` | 1 | https://my.sendinblue.com/ | 301 | cloudflare | yes | none | none | none | https://my.brevo.com/ |
| `legacy-my-sendinblue-root` | 2 | https://my.brevo.com/ | 302 | cloudflare | yes | none | none | `__cf_bm`, `_pages_session`, `tmpl_lang` | https://account-app.brevo.com/account/logout |
| `login-forgot-password` | 1 | https://login.brevo.com/forgot-password | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `login-robots` | 1 | https://login.brevo.com/robots.txt | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `login-root` | 1 | https://login.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `login-sitemap` | 1 | https://login.brevo.com/sitemap.xml | 404 | cloudflare | yes | none | none | `__cf_bm` | - |
| `marketing-campaign-root` | 1 | https://marketing-campaign.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `mfe-robots` | 1 | https://mfe.brevo.com/robots.txt | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `mfe-root` | 1 | https://mfe.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `my-robots` | 1 | https://my.brevo.com/robots.txt | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `my-root` | 1 | https://my.brevo.com/ | 302 | cloudflare | yes | none | none | `__cf_bm`, `_pages_session`, `tmpl_lang` | https://account-app.brevo.com/account/logout |
| `my-root` | 2 | https://account-app.brevo.com/account/logout | 302 | cloudflare | yes | none | none | `__cf_bm`, `country`, `tmpl_lang` | https://account-app.brevo.com/account/login |
| `my-root` | 3 | https://account-app.brevo.com/account/login | 301 | cloudflare | yes | none | none | `__cf_bm` | https://login.brevo.com/ |
| `my-root` | 4 | https://login.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `my-sitemap` | 1 | https://my.brevo.com/sitemap.xml | 302 | cloudflare | yes | none | none | `__cf_bm`, `_pages_session`, `tmpl_lang` | https://account-app.brevo.com/account/logout |
| `my-sitemap` | 2 | https://account-app.brevo.com/account/logout | 302 | cloudflare | yes | none | none | `__cf_bm`, `country`, `tmpl_lang` | https://account-app.brevo.com/account/login |
| `my-sitemap` | 3 | https://account-app.brevo.com/account/login | 301 | cloudflare | yes | none | none | `__cf_bm` | https://login.brevo.com/ |
| `my-sitemap` | 4 | https://login.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `onboarding-register` | 1 | https://onboarding.brevo.com/account/register | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `onboarding-root` | 1 | https://onboarding.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `phone-root` | 1 | https://phone.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `product-homepage-root` | 1 | https://product-homepage.brevo.com/ | 200 | cloudflare | yes | none | none | `__cf_bm` | - |
| `static-root` | 1 | https://static.brevo.com/ | 403 | cloudflare | yes | none | none | `__cf_bm` | - |
| `testbox-root` | 1 | https://testbox.brevo.com/ | 200 | nginx | no | header, 154 chars | SAMEORIGIN | none | - |
| `unified-objects-root` | 1 | https://unified-objects.brevo.com/ | 404 | cloudflare | yes | none | none | `__cf_bm` | - |
