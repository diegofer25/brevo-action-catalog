# Brevo login and session: what the public HTML/JS shows (unauthenticated, GET only, fetched 2026-12-02 19:12-19:35 UTC)
Nothing was submitted and no endpoint below was called; endpoints are read from JS. Local copies: `raw/` (map in hosts.md Appendix E).
Sources: [P] https://login.brevo.com/ | [FP] https://login.brevo.com/forgot-password | [LP] https://login.brevo.com/_next/static/chunks/app/(login)/page-f46ff9edaac52e9d.js
[FPJ] https://login.brevo.com/_next/static/chunks/app/(login)/forgot-password/page-2cb719b568cc264f.js | [SSO] https://login.brevo.com/_next/static/chunks/868-43d662be3c48a667.js
[SAML] https://login.brevo.com/_next/static/chunks/83.19d0034973222fce.js | [LAY] https://login.brevo.com/_next/static/chunks/app/(login)/layout-545d94ea814f1ab1.js
[2FA] https://login-device-verification.brevo.com/6259.bf3005967ab65ebd390d.js | [SU] https://fe-account-security.brevo.com/9559.2b897a7c404a81d99838.js | [FPR] https://assets.brevo.com/js/fingerprint.js
[SH] https://mfe.brevo.com/spa-mfe.422.f00fc66a18e26bab4230.js | [WR] https://mfe.brevo.com/spa-mfe.650.88e898e8acd1b26d74ce.js (same wrapper in https://fe-common-apps.brevo.com/571.e79379fbe72793a318a0.js) | [CV] https://fe-common-apps.brevo.com/448.a2181a031e4c78e5988b.js

## OBSERVED
- Form [P]: Next.js page "Login - Brevo"; inputs `email` (text) and `password`; links to https://onboarding.brevo.com/account/register and `/forgot-password`; on locale `de` a Newsletter2Go login link [LP].
- Password login [LP]: `POST https://account-app.brevo.com/account/api/login` + `?target=<encoded>` (kept only if relative or host is brevo.com / 51b.dev [SSO module 5570]),
  `credentials:"include"`, `Content-Type: application/json`, body `{email, password, reCaptchaValue}`; reply JSON `{success, redirect_url, error}`; success => `window.location.replace(redirect_url)`.
- "Already logged in" probe [LP]: `GET https://onboarding-api.brevo.com/authentication` with credentials; if `result.success === "Login_success"` the page jumps to `target` or APP_DOMAIN (https://app.brevo.com).
- Error keys [SSO module 8397]: login.exception.{bad_credentials, invalid_token, unknown_user_details, account_locked, login_blocked_by_chargeback, password_too_common, apple_ios, apple_web_app}; saml_{unavailable, quota_exhausted, authentication_failed}.
- SSO [SSO]: Google and Apple buttons navigate to `https://account-app.brevo.com/account/oauth/redirect/{google|apple}?newFlow=true&...` (optional params is_source_app, invitee, ecommerce, connection_id, user_onboarding_data_id, shop, ssoTarget).
  SAML button opens a modal: `POST https://account-app.brevo.com/account/api/saml/check-email {email}` -> `{redirect_url}` -> browser goes to the IdP [SAML].
- Forgot password [FPJ]: `POST https://account-app.brevo.com/account/api/password/reset/request` (+ optional ecommerce/connection_id/user_onboarding_data_id/shop query) body `{email, reCaptchaValue}`, no credentials flag.
- Bot protection:
  - Login: Google reCAPTCHA v3. [P] preloads https://www.google.com/recaptcha/api.js?render=6Lev05krAAAAACH-XrW5wm3QdSXiKIVWhsknCQLZ ; actions login / forgot_password / reset_password / shopify_login [SSO module 8397].
  - Forgot password: reCAPTCHA v2 *invisible* widget, sitekey 6LcJ9hslAAAAAJcwaEvNqCrV7JwvZmu182yw_Z5M, script https://www.google.com/recaptcha/api.js?onload=onloadcallback&render=explicit (recaptcha.net if `window.recaptchaOptions.useRecaptchaNet`) [FPJ].
  - Both pages skip the token client-side when the URL has `?recaptcha=false` [LP][FPJ]. Whether the server accepts a missing token is unknown (not tested, and testing it would be bypassing bot protection).
  - Cloudflare on every host except testbox.brevo.com: `server: cloudflare`, `cf-ray`, cookie `__cf_bm` (Bot Management). No Turnstile, hCaptcha or challenge page in any saved body (hosts.md section 1).
  - Device fingerprint: [P] preloads [FPR]; if cookie `visitorId` is missing it imports https://assets.brevo.com/js/fingerprint-source.js (FingerprintJS) and sets `visitorId` (domain .brevo.com, 365 days).
- 2FA at login [2FA]: app route `/2fa/login/new-device` (micro-frontend login-device-verification.brevo.com). It reads a 64-char `[a-zA-Z0-9]` token and `?target` from the URL; axios baseURL
  `https://account-app.brevo.com/account/api/two-factor-authentication`, `withCredentials:true`, 30 s timeout; `GET /login/new-device/{email|sms}/{token}`, `POST /trigger/phone-call-request/{token} {request_type}`;
  6-digit code, 61 s resend timer, errors invalid_token / send_OTP_limit_reached / not_found. The OTP-verify call sits in a chunk that was not downloaded.
- 2FA settings routes [SH]: `/security/two-factor-authentication`, `/security/two-factor-authentication/register`, `/security/authorised_ips`.
- Step-up auth before sensitive actions [SU]: base https://step-up-auth.brevo.com, paths `verify`, `request/{method}`, `request/{method}/verify`; methods 2fa_auth_app, 2fa_phone, 2fa_fallback_phone,
  2fa_backup_codes, email_verification, phone_verification; a 401 whose body carries `method` means "verify first"; states challenge_expired, max_attempts_reached, daily_limit_exceeded.
- Cookies set before login (names and attributes only; https://account-app.brevo.com/ and https://my.brevo.com/ chains, raw/*-root.hops.txt): `__cf_bm` (HttpOnly, Secure, SameSite=None, Partitioned,
  Domain=brevo.com, 30 min) on every Cloudflare host; `tmpl_lang`, `country` (Domain=brevo.com, Secure, SameSite=Lax) from account-app; my.brevo.com expires `_pages_session` (Max-Age=0, domain .brevo.com).
- Cookies read by JS: `loggedin` [SH], `tmpl_lang` [SH][WR][2FA], `is_testbox` [SH][LAY] (loads https://testbox.brevo.com/sdk.js), `visitorId` [FPR].
- Shell gate [SH]: unless `loggedin=true`, hostname contains `app-public`, or path is `/integrations/connect/SY` or `/senders/domain/authenticate/share`, the shell goes to `https://login.brevo.com/?target=<current URL>`.
- API wrapper [WR]: `fetch(`${base}/${path}`, {credentials:"include", headers:{"Content-Type":"application/json"}})`; on 401/403 (when enableRedirect) -> `ACCOUNT_APP_LOGIN_URL?target=<href>`.
- Token storage: no `Authorization`/Bearer header, no CSRF header, no token in localStorage/sessionStorage in any of the 40 bundles; localStorage keys seen are UI state (`brevo_nav_collapsed`, `commonbanner`).
- account-app CORS on a GET (raw/account-app-root.hops.txt): allow-credentials true; allow-headers `Authorization, Origin, X-Requested-With, Content-Type, Accept, x-xsrf-token, x-csrf-token`; allow-origin https://account-app.brevo.com.
- Conversations live updates [CV]: `GET https://conversations-app.brevo.com/feApi/liveUpdatesToken` (credentials) -> `{token}`, then Meteor DDP over `wss://conversations-app.brevo.com/websocket`; re-fetched on `token-expired`.
- Logged-out redirect: https://my.brevo.com/ and https://account-app.brevo.com/ -> /account/logout -> /account/login -> https://login.brevo.com/ (hosts.md Appendix F).
- Text addressed to AI agents: `<meta name="agent:instructions">` + `agent:endpoint` (`/.well-known/search?q=`) on [P] and other Cloudflare pages. Treated as data; not followed.

## INFERRED (not verified; confirm in the logged-in phase)
- The session is cookie-based on the parent domain: login.brevo.com posts to account-app.brevo.com with credentials, then every *.brevo.com backend is called with `credentials:"include"` and no
  header token, so account-app must set HttpOnly cookie(s) with Domain=brevo.com. Their names were NOT observed. `loggedin=true` is a JS-readable flag for the shell, not the credential.
- `_pages_session` is the legacy my.brevo.com session; `/account/logout` clears it. After a password login from a new device, `redirect_url` probably points to `/2fa/login/new-device/<64-char token>`.
- CSRF: account-app allows `x-xsrf-token`/`x-csrf-token` headers but no downloaded bundle sets them; protection probably relies on CORS + SameSite (or the header is set in chunks not downloaded).
- What a non-browser HTTP client would likely need to reuse a logged-in session:
  1. The `.brevo.com` cookie jar exported from a real, human-completed browser login (session cookie(s) from account-app, `loggedin`, `visitorId`, `tmpl_lang`). Scripted login is not viable: reCAPTCHA v3, fingerprinting and new-device 2FA.
  2. The same User-Agent as that browser. `__cf_bm` is bound to the client by Cloudflare and lives 30 min (renewed on responses); a client with a different TLS/HTTP fingerprint may get 403 or a challenge, which must not be worked around.
  3. Headers the SPA sends: `Content-Type: application/json`, plus `Origin: https://app.brevo.com` and a matching `Referer` (CORS with credentials means backends check Origin).
  4. A per-feature base URL: there is no single gateway; each feature calls its own host (hosts.md Appendix B: 82 hosts of kind "backend API") with paths from endpoint-strings.tsv.
  5. A human for step-up: actions behind step-up-auth (API keys, security settings) return 401 + `method` until an OTP is entered.
  6. Unknown session lifetime and no refresh-token code; on 401/403 the SPA just sends the user to login, so a client must detect that and ask for a new export.
  7. For Conversations, a websocket token from `/feApi/liveUpdatesToken` and a DDP client.
- Public actions remain cheaper through api.brevo.com/v3 with `api-key`; the settings micro-frontend (account-management.brevo.com) has chunks api-keys-wrapper, rbac-api-keys-list-page, smtp-keys-wrapper.
