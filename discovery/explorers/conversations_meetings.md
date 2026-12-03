# Conversations, meetings and phone (explorer notes)

Session y-conversations_meetings, 2026-12-03 01:03-01:30 UTC. 50 records: 28 replayed, 14 captured, 8 inferred. Records: catalog/private/conversations_meetings.json
(built by discovery/explorers/scratch-conversations_meetings/build.mjs).

## Meetings (meetings-api.brevo.com) - covered, mostly replayed
- Meetings was not activated: "Get started" ran the 3-step wizard (meeting type, calendar sync skipped, availability).
- Every call needs header `application_hash` (a constant from the app bundle, not a secret, same value in every
  capture) and the app also sends `query_from: meetings-dashboard-frontend`. Without them: 401. Both are in the templates.
- Bodies are form-encoded; nested values (questions, reminders, schedules) are JSON strings inside the form.
- create/update meeting type share `users/length/replace/` (POST create, PUT update with length_hash = full replace).
  Delete = PUT `users/length/remove/`, no confirmation in the UI. "Duplicate" is the create form prefilled.
- Booking a meeting is two public calls (the UI runs them from the meet.brevo.com iframe): `public/guests/` then
  `public/appointments/guest/` (booked_by_expert=1). Replayed with origin app.brevo.com, invitee = account owner's
  own address (sends invitation/cancellation emails to the owner only).
- `public/availability/` and `public/system/timezones/` return a JSON document serialized as a string.
- Default availability: PUT takes local times (day 0 = Monday); GET returns UTC.
- Redaction quirk: the recorder masks the guest `timezone` value ("America/Sao_Paulo") as «cookie:...».
- Not done: reschedule, add guests, recordings, unavailability / date-specific slots, reminder and legal-document
  settings, avatar/logo/favicon uploads, team pages (endpoints exist in catalog/inferred/static-conversations_meetings_phone.json).
- Plan-gated: "Remove Brevo branding" (switch disabled), round robin (plan features false).
- Forbidden, recorded inferred: Google/Outlook calendar connection (OAuth).

## Phone (phone-management-api.brevo.com) - plan-gated
- Page says "Available in the Sales Advanced module"; plan no_plan, can_use_phone false. "Add package" opens the
  billing pricing page (not touched further). Reads get_account and get_plan replayed (header query_from:
  phone-dashboard-frontend). Lines/history/report/buy number recorded inferred, plan-gated.
- Probe: list_phone_lines returned 200 [] and get_calls_report 200 zeros even on no plan; list_call_history 400 without params.

## Conversations (conversations-app.brevo.com) - Meteor app, DDP over websocket
- The inbox and settings make NO HTTP API calls: everything is Meteor DDP over SockJS
  (wss://conversations-app.brevo.com/sockjs/<n>/<id>/websocket): `sub` for reads (chatClients {box,sortDirection,limit},
  agents, savedReplies, counts, userData, host...) and `method` for writes. Login on the socket uses method `login`
  with methodName sibCookie and a jwtToken obtained from GET /sib-auth-jwt.
- bin/brevo only issues HTTP fetches, so these records are "captured" with request.method "DDP" and the DDP frame as
  body; they are not executable by bin/brevo. The public API covers part of it (conversations/messages, pushedMessages,
  agentOnlinePing, visitorGroup).
- The recorder keeps only the first 200 text frames per socket: reload the page to get a fresh socket before capturing.
- Captured over DDP: inbox views (sub chatClients box myopen/unassigned/open/all), open conversation (sub chatClient,
  getHistoryMessages, markClientAsRead, syncContactFromSib), statistics (reports.getChatsStats), preferences
  (updateHostSettings languages.<code>, replyNotifications.enable), widget appearance (updateHostSettings color),
  agent title (updateUserPreferences). Opening the widget setup fires startTrialIfEligible.
- Plan-gated (Sales Essentials / Sales Advanced): saved replies, agent groups (create buttons lead to the Sales
  package pricing page). Not visited for lack of time: AI chatbot, actions/targeted chats, chatbot scenarios, contact
  form, assignment rules, ticket attributes, conversation profile, availability, notifications, channel pages
  (email, Facebook, Instagram, WhatsApp, SMS: integrations, view only), visitors list subscription (no frame seen).
- Did not write in the one existing conversation (Welcome Bot, not ours): no reply/comment/assign/close captured.
- /stats is a 404; statistics live at /reports/satisfaction.

## Tooling surprises
- captures/log.jsonl passed 512 MB during the run: `npm run cap -- since/show/grep` now crash with ERR_STRING_TOO_LONG
  (readFileSync in tools/lib.ts readLog). I read the log tail instead (scratch ws.sh). Needs a streaming reader.
- Ids use the product prefixes meetings./phone./conversations. (same as catalog/inferred/static-conversations_meetings_phone.json).

## Objects left behind
- Meetings is now activated (onboarding finished), booking page account-owner live with no meeting types.
- 2 meeting guests (owner's address) and 2 canceled meetings (zz-agent names) remain: there is no delete for them.
- Phone organization record created by visiting the Phone page (GET /auth).
- All settings changed were restored (availability, booking window 28 days, page description, widget colour,
  agent title, languages, transcripts). All zz-agent meeting types deleted.

## Repairs (2026-12-03, fix-conversations_meetings)

The fresh agent could not run 14 Conversations records (list_conversations, get_conversation, get_conversation_history, mark_conversation_read, get_chat_stats, get_settings, list_agents, list_saved_replies, get_inbox_counts, update_support_languages, update_widget_color, set_visitor_reply_emails, update_agent_profile, start_trial_if_eligible). They all fail the same way: they are Meteor DDP frames on `wss://conversations-app.brevo.com/websocket`, and `bin/brevo` sends one HTTP fetch per run.

- **Is there an HTTP path?** I checked two:
  - Captured HTTP on conversations-app: only `sib-auth-jwt`, the `feApi/*` loader/token calls and page loads, so none of them returns this data.
  - The public API: it only has agent messages, pushed messages, online ping and visitor group, so none of these 14 has a public equivalent.
- **SockJS XHR fallback:** I tested it through `bin/brevo` with a scratch catalog (`POST /sockjs/<n>/<session>/xhr`, then `xhr_send`). The open works, but the load balancer is not sticky: 2 of 3 `xhr_send` calls returned 404 from another instance. It is not usable.
- **Frames checked over a real websocket:** I ran the frames from a page script in my own conversations-app tab (`connect`, then `login` with `methodName sibCookie` and the `sib-auth-jwt` token, then the record's frame).
  - All reads answered `ready`/`result`: host, agents, savedReplies, counts, chatClients myopen/unassigned/open, chatClient, getHistoryMessages, reports.getChatsStats.
  - `markClientAsRead` worked.
  - Settings writes sent with the current values (no change) returned `result`: color, languages.en, `replyNotifications.enable` with true.
  - `updateUserPreferences` set a zz-agent title, `list_agents` showed it, and then it was cleared.
  - `startTrialIfEligible` was not re-run because it changes the plan state.
- **Template fix:** `chatClients` with `box: "all"` is refused with `Match failed [400]` (even though the UI sent it once), so I removed "all" from the enum.
- **Records:** every record now has notes that say:
  - where its output documents arrive (collection and fields);
  - which action provides each id (`client_id`/`updated_at_ms` from `list_conversations`, `user_id` from `list_agents`);
  - the exact connect, login and frame steps for a DDP or websocket runner.

  The status stays "captured" because `bin/brevo` cannot replay them. Making them executable needs a DDP transport in `tools/brevo.ts` (open the websocket inside an `execTab` page, connect, login, send, collect until ready/result), which was outside this repair's edit scope.
