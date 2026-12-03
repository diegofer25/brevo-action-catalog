#!/usr/bin/env python3
"""Build recon/help-center/features/bucket-5.json (Partner programs, Plugins & Integrations, Transactional).

    python3 -I tools/recon/bucket5_build.py

Spec grammar and kind codes: see bucket3_build.py (its parser is reused).
Scope rule: only steps performed in the Brevo UI (incl. Brevo-hosted OAuth consent pages).
Steps done purely inside third-party admin panels are not actions; those articles only
count when they send the user to a Brevo screen (e.g. API key page).
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # ponytail: reuse bucket3 parser
from bucket3_build import parse  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
HC = ROOT / "recon" / "help-center"
OUT = HC / "features" / "bucket-5.json"
SECTIONS = """16487770044818 360005627460 35029916998290 360000895839 12998202260754 360000936879
360000936859 12997766617362 12998662800786 12997912427538 360000905360 12998016830738 360000905340
202220745 202220225 12998341636882 360000905300 18475072919442 18475134773778 18474945889042
18474758075922 202414965 360005786100 202159829 13414090396306""".split()

SPEC = r"""
# Account & settings
## API keys | Settings > SMTP & API > API Keys & MCP (https://app.brevo.com/settings/keys/api) | unknown | 209467485,40159485019794
Create an API key | a | | Settings > SMTP & API > API Keys & MCP > Generate API key > verification code > Verify > Key name, Expiry (7 days to 1 year or none), Access Restricted (per-resource None/Read/Read-write/All) or Full > copy key > I've saved my key | | 209467485,40159485019794,40158285046930,40158277171474,115000764784,209580465,360001406919,19856665029906,360001320100,360000056090,115000217184,212560045,212559965,360002266539,360002273540,360002277440,360001670179,360001375220,115000433809,360000452880,208849249,9065554084754,360003414459,31152397119890
Create an MCP server API key | a | | API Keys & MCP > Generate API key > (Copy your key now page) activate Create MCP server API key > copy MCP key > I've saved my key | | 209467485,40159485019794,35030003354130
List API keys | r | | API Keys & MCP page (name + last digits, MCP label, permissions, status, expires on, last used on) | | 209467485,40159485019794,40154654965778,40154686262546
Edit an API key | a | | API Keys & MCP > three-dots > Edit API key > verification code > Verify > change name, expiry, access/permissions > Save changes | | 209467485,40159485019794,40158285046930,40158277171474,40154654965778,40154686262546
Deactivate an API key | a | | API Keys & MCP > three-dots > Deactivate API key
Reactivate an API key | a | | API Keys & MCP > three-dots > Activate API key | | 209467485,40159485019794,40154654965778,40154686262546
Delete an API key | d | | API Keys & MCP > three-dots > Delete API key | | 209467485,40159485019794,40154654965778,40154686262546
## SMTP keys | Settings > SMTP & API > SMTP tab (https://app.brevo.com/settings/keys/smtp) | unknown | 7959631848850
View SMTP login and SMTP keys | r | | SMTP & API > SMTP tab (Login field, last digits of each key) | | 7959631848850,7924908994450,115000188150,211863865,360001406919
Generate an SMTP key | a | | SMTP tab > Generate a new SMTP key > verification code > Verify > name, variant (Standard 64 chars or Short 15 chars), expiry > Generate > OK
Deactivate an SMTP key | a | | SMTP tab > select key > Deactivate SMTP key > Deactivate
Reactivate an SMTP key | a | | SMTP tab > select key > Activate SMTP key > Activate
Delete an SMTP key | d | | SMTP tab > select key > Delete SMTP key > Delete
## Authorized IPs | Authorized IPs (https://app.brevo.com/security/authorised_ips) | unknown | 40154654965778,40154686262546
Authorize a new IP address for API and SMTP calls | a | | "Verify a new IP" security email or Authorized IPs page | | 40154654965778,40154686262546,31152397119890
Deny an unrecognized IP address | a | | "Verify a new IP" security email > deny
## Partner user access | Settings > Users > Partner user tab (https://account-app.brevo.com/account/user) | unknown | 4402408941714
Invite a partner user to manage the account | a | | Settings > Users > Partner user tab > Add a user
Edit a partner user's permissions | a | | Partner user tab > partner email > Access to all features or Custom access > Confirm permissions
Enable account access for the partner's team members | a | | Settings > Clients & Users (https://app.brevo.com/user/client) > Partner user tab > Access for partner user's team members > Enable access > Enable access | | 360021519719
Disable account access for the partner's team members | a | | Settings > Clients & Users > Partner user tab > Access for partner user's team members | | 360021519719
## Notifications | Notifications (https://app.brevo.com/notifications) | unknown | 13293291251730
View in-app notifications | r | | Notifications page (e.g. integration sync completed)

# Agency partner program
## Client accounts | Settings > Clients & Users > My clients (https://app.brevo.com/user/client) | unknown | 360021519719
Invite a client account as an agency partner | a | | My clients > Invite a client > existing account: client email; new account: client details
List partner clients with status | r | | My clients (Pending, Lead, Customer, First payment date) | | 360021519719,360021519599
View a client's commission eligibility | r | | My clients > Eligibility tab
Switch to a client account | a | | Account name > Switch account (https://account-app.brevo.com/account/session/organization) > select client account

# Integrations
## App Store | Account name > Integrations (https://app.brevo.com/app-store) | unknown
Browse the integrations App Store | r | | Account name > Integrations > search | | 13293291251730,33309724343698,24645462216466,32889079225234,6450055635602
View an integration's App Store page | r | | https://app.brevo.com/app-store/app-info?id=<id> | | 209580465,13293291251730,9239781157010,12053235015698,10285672223378,20300159834898,20011845981970,35609817973394,36605414985874,33309724343698
## My integrations | Account name > Integrations > My Integrations (https://app.brevo.com/app-store/manage-integrations) | unknown | 10526321707410
List my integrations | r | | | | 10526321707410,360006902259,9239781157010,360013905799,360013130059
Rename an integration | w | | My Integrations > three dots > Edit settings > Edit Name > Confirm
Edit an integration's setup | w | | My Integrations > three dots > Edit settings > change steps > Update | | 10526321707410,4416367769106
View an integration's sync details | r | | My Integrations > three dots > Sync details | | 10526321707410,360013145780,209579245,39049954788754
Sync an integration now | w | | My Integrations > three dots > Sync details > Sync now | | 10526321707410,13293291251730,10285672223378,209579245,39049954788754
Re-sync one data type of a store integration | w | | Sync details > reload icon next to Customers (or other data type) > optional Preserve contacts' existing subscription statuses > Sync now | | 209579245,39049954788754
Download an integration's sync error report | r | | Sync details > Download the error report | | 209579245,39049954788754
Deactivate an integration | w | | My Integrations > toggle > Yes, deactivate it | | 10526321707410,13293291251730,10285672223378,33309724343698,35609817973394
Reactivate an integration | w | | My Integrations > toggle on
Delete an integration | d | | My Integrations > three dots > Delete > Yes, delete | | 10526321707410,13293291251730,10285672223378,33309724343698,360000037219
Save an integration setup as a draft | w | | last setup step > Save and keep inactive (or Save settings but activate app later) | | 360006902259,9239781157010,360013905799,360013130059,360006115039,360006114579,12603188661522,12053235015698,360006908480,360006893520,13293291251730
## Contact sync integrations | Account name > Integrations (https://app.brevo.com/app-store) > app > Set up integration (or Create integration) > connect account > map attributes > select or create list > sync frequency > consent > Save and activate | unknown
Set up the HubSpot contact sync | i | | HubSpot (https://app.brevo.com/app-store/app-info?id=72) > Set up integration > Contact synchronization > Log in to HubSpot Contacts > lists or all contacts > Map attributes > list > Set frequency > consent > Save | | 13293291251730
Set up the HubSpot email activity sync | i | | HubSpot integration > Email activity synchronization > turn on syncing of events and stats > Log in to HubSpot Bidirectional > Save and activate (creates a webhook) | | 13293291251730
Set up the HubSpot company sync | i | | HubSpot integration > Company synchronization > turn on > Log in to HubSpot > Map attributes > Set frequency > Save and activate | | 13293291251730
Set up the HubSpot deal sync | i | | HubSpot integration > Deal synchronization > turn on > Log in to HubSpot > Map pipelines and continue > Map attributes > Set frequency > Save and activate | | 13293291251730
Set up the Pipedrive contact import | i | | Integrations > Pipedrive > Create integration > Connect your account > consent > Map Attributes > list > Save and activate | | 360006902259
Set up the Google Contacts sync | i | | Google Contacts (https://app.brevo.com/app-store/app-info?id=4) > Set up integration > Connect your account > Map Attributes > list > Set frequency > consent > Save settings and activate app | | 9239781157010
Set up the ActiveCampaign contact import | i | | | | 360006115039
Set up the Constant Contact contact import | i | | | | 360006114579
Set up the Klaviyo contact sync | i | | Klaviyo (https://app.brevo.com/app-store/app-info?id=69) > Set up integration > ... > Save settings and activate app | | 12053235015698
Set up the Mailchimp contact sync | i | | Mailchimp (https://app.brevo.com/app-store/app-info?id=5) > Set up integration > connect > Mailchimp list > map > list > Set frequency > consent > Save | | 10285672223378
Set up the Mailjet contact import | i | | | | 12603188661522
Set up the Typeform contact import | i | | | | 360006908480
Set up the SurveyMonkey contact sync | i | | Integrations > SurveyMonkey Contacts > name > Create Integration > Connect Your Account > list > map > Brevo list > Save and Activate | | 360006893520
Set up the Yotpo reviewers sync | i | | Integrations > Yotpo > Create integration > Add an account (App key, Secret key) > Proceed > map > list > Save and activate | | 4978425320210
Set up the Zendesk contacts integration | i | | Integrations > Zendesk contacts > Create integration > Connect your account > Proceed > list > Save and activate | | 6450055635602
Set up the Mixpanel cohort sync | i | | Integrations > Mixpanel > name > Create integration > Add an account (URL, service account username/secret) > Proceed > project ID > map > list > Save and activate > copy webhook URL > Finish | | 4416367769106
Set up the LinkedIn Leads sync | i | | LinkedIn Leads (https://app.brevo.com/app-store/app-info?id=278) > Set up integration > connect LinkedIn > Ads account > map Lead Gen form fields > Save and activate | | 36605414985874
Set up the FTP contacts import | i | | Integrations > FTP contacts > Create integration > Quick connect > folder and file > map (optional Contact Blocklisting) > list > import frequency > Save and Activate now | | 360013905799
## Data import connectors | Account name > Integrations (https://app.brevo.com/app-store) | Enterprise | 32889079225234
Connect an FTP server or database source | i | | Integrations > FTP Server, PostgreSQL, MongoDB, BigQuery or Snowflake > Setup integration > name > Continue > Test integration > Add integration
Create a data import source | i | | My integrations (https://app.brevo.com/app-store/manage-integrations) > Create source > File to sync, Field to check for updates > Fields to sync > Add formula or Add field > attribute mapping > Continue
View a data import source's settings and last import | r
Trigger a manual import of a data source | w
View data import alerts and download error reports | r
Delete a data import source | d
## Ads audience integrations | | unknown
Set up the Google Ads segment sync | i | | Google Ads (https://app.brevo.com/app-store/app-info?id=85) > Set up integration > connect Google Ads account > Brevo segment to Google Ads audience (or Create new audience) > sync frequency > consent > sync | no | 20300159834898
Set up the Meta Ads segment sync | i | | Meta Ads (https://app.brevo.com/app-store/app-info?id=84) > Set up integration > connect Meta > Business Portfolio > segment to Meta audience (or Create new audience) > map properties > frequency > consent > begin synchronization | | 20011845981970
Set up the Meta lead ads sync | i | | Meta Ads integration > connect Meta > Meta lead form to Brevo attributes (Add lead form) > Save and activate | | 20011845981970
Set up the TikTok Ads segment sync | i | | TikTok Ads (https://app.brevo.com/app-store/app-info?id=203) > Set up integration > name > connect TikTok Ads > business portfolio > Sync Brevo segments with TikTok audiences > map > frequency > activate | | 35609817973394
## Content integrations | | unknown
Set up the Canva asset sync | i | | Integrations > Canva (https://app.brevo.com/app-store/app-info?id=87) > Set up integration > Asset synchronization > Log in to Canva > Authorize > Save and activate | | 33309724343698
Set up an RSS campaign integration | s | | Integrations > RSS campaign > Create Integration > Load RSS feed > email design (RSS Default Template or own template) > recipients list > campaign settings > schedule (daily, weekly, monthly) > Save and activate | | 360013130059
## AI assistant connectors | | no
Authorize the Brevo connector for Claude | i | | started in Claude (Customize > Connectors > Brevo) > Brevo login > review permissions > Authorize | no | 35030032898194
Authorize the Brevo plugin for ChatGPT | i | | started in ChatGPT (Plugins > Browse plugins > Brevo > Install plugin > Sign in with Brevo) > Authorize | no | 38787797249554
## Webhooks | Account name > Integrations > Webhooks (https://app.brevo.com/app-store/webhooks) | unknown
List webhooks | r | getWebhooks | Webhooks tab > Outbound webhooks or Inbound webhook option | | 27824932835474,24645462216466,360007666479
Create an outbound webhook | i | createWebhook | Webhooks > Add webhook > Outbound webhook > Add webhook > URL, authentication, + Add an object (headers) > sending strategy > event category and events > Activate webhook (classic: Settings > Webhooks https://my.brevo.com/advanced/webhook > Add a new webhook > events > Save) | | 27824932835474,360007666479
Send a test request for an outbound webhook event | i | | outbound webhook setup > three dots next to event > Send test request (classic: Actions > Send a test) | | 27824932835474,360007666479
View outbound webhook delivery statistics | r | | Webhooks > Outbound webhooks tab > webhook | | 27824932835474
Configure outbound webhook alerts | w | | outbound webhook > Alert configuration > activate alerts > Save | | 27824932835474
Deactivate an outbound webhook | w | | Webhooks > Outbound webhook > toggle off | | 27824932835474
Reactivate an outbound webhook | w | | Webhooks > Outbound webhook > toggle on | | 27824932835474
Delete an outbound webhook | d | deleteWebhook | Webhooks > Outbound webhook > bin icon > Delete webhook | | 27824932835474
Create an inbound webhook | i | | Webhooks > Add webhook > Inbound webhook > Add webhook > name > HTTP method (POST, GET, PUT, PATCH), Require authentication > send test request > Reload > select payload > + Add action (Create event or Create or update contact) > map attributes > Activate webhook > Activate webhook | | 24645462216466
Regenerate an inbound webhook's authentication token | a | | inbound webhook setup > refresh icon next to token | | 24645462216466
View inbound webhook logs | r | | Webhooks > Inbound webhook > webhook name | | 24645462216466
Deactivate an inbound webhook | w | | Webhooks > Inbound webhook > toggle off | | 24645462216466
Reactivate an inbound webhook | w | | Webhooks > Inbound webhook > toggle on | | 24645462216466
Delete an inbound webhook | d | | Webhooks > Inbound webhook > bin icon > Delete webhook | | 24645462216466
## Store plugin settings | Account name > Integrations > My integrations (https://app.brevo.com/app-store/manage-integrations) > plugin > three-dot > Edit settings | unknown
Authorize a store or CMS plugin connection | i | | plugin admin > Connect > Brevo page Allow access > Activate | | 360013145780,115001123645,39016979906578,360016848499,360013198139,360000037219,18528615685906,5882652579858
Complete the WooCommerce guided setup | i | | after connecting: status for existing contacts > Continue > customer import mode > Start import > Set email permissions (or Skip for now) > Save and finish | | 39016979906578
Open a store plugin's settings | r | | | | 360000037219,360013145780,115001123645,209579245,360016848499
Configure store contact synchronization | w | | Plugin settings > Contact Synchronization > Sync your store contacts to Brevo > list or group assignment, Import contacts as subscribed, sync subscription state, auto-assign or Map attributes > Save | | 360000037219,360013145780,115001123645,209579245,360016848499
Configure the opt-in checkbox at checkout | w | | Plugin settings > Contact Synchronization > Display opt-in checkbox at checkout > Save | | 209579245,115001123645
Configure store subscription confirmation emails | w | | Plugin settings > Subscription Confirmation > Use Brevo subscription confirmation > double or simple > templates, confirmation page URL, final confirmation email > Save | | 360000037219,360013145780,115001123645,209579245,360016848499
Enable store eCommerce data sync | w | | Plugin settings > Ecommerce Attribute Synchronization > enable > Confirm | | 360000037219,360013145780,115001123645,209579245
Enable store behavior tracking | w | | Plugin settings > Behavior tracking > Allow Brevo to track visitor actions (page visits, cart actions) > Save | | 360000037219,115001123645,360016848499,360013145780
Enable Brevo SMTP for store transactional emails | w | | Plugin settings > SMTP for transactional mailing > Use Brevo to send your store's transactional emails (WooCommerce: select events and Brevo templates) > Save | | 360000037219,360013145780,115001123645,209579245,209840305
Configure store order and shipment SMS notifications | w | | Plugin settings > SMS Options > Use Brevo SMS Options > special characters, events, sender, message > Save | | 360000037219,209579245
Send a test SMS from store SMS options | s | | Plugin settings > SMS Options > phone number > Send | | 209579245
Enable back-in-stock product alerts on a store | w | | Plugin settings > Product Alerts > Allow customers to subscribe to alerts for out-of-stock products > Save | Starter | 360013145780,115001123645,209579245
Link a loyalty program to a PrestaShop store | w | | Plugin settings > Loyalty Program > select program > Save (cannot be changed later) | Enterprise | 115001123645

# Automations
## Brevo tracker | Settings > Automations > Brevo tracker (https://automation.brevo.com/parameters) | unknown | 209465705,360021301540,360021327119
Enable visitor identification and tracking | w | | Brevo tracker > Enable Identify and track visitors > select first-party or third-party cookies | | 360021301540,360021327119
Get the Brevo tracker code | r | | Brevo tracker > JS Tracker or Google Tag Manager option > copy code | | 360021301540,360021327119,209465705,360000452880
Verify the Brevo tracker installation | r | | Brevo tracker > (Plugins) > Verify | | 360021327019,360021301540,360021327119,18528615685906,5882652579858
## Event logs | Automations > Logs > Event logs (https://app.brevo.com/event-logs) | unknown
View event logs | r | | | | 17327042425746,209465705,19856665029906,360003414459,9065554084754,360013145780,115001123645,39016979906578,360001375220
Filter event logs by event type | r | | Event logs > All events dropdown > select events (e.g. Track Events) > search (e.g. sf_ events) | | 19856665029906,360003414459
View an event's details | r | | Event logs > click log > Show all event details | | 19856665029906
## Workflows | Automations > Workflows (https://app.brevo.com/automation/automations) | unknown
Create a Detailed Abandoned Cart workflow from a template | w | createWorkflow | + CREATE A NEW WORKFLOW > Detailed Abandoned Cart > Send an email step: select template > DONE | | 360004172899
Create a Product Purchase workflow from a template | w | createWorkflow | + CREATE A NEW WORKFLOW > Product Purchase > Custom Event (Track Event) > template > event data which triggered the workflow > FINISH > DONE | | 360004172939
Create a custom workflow | w | createWorkflow | + CREATE A NEW WORKFLOW > Custom Workflow | | 360002339980
Add an entry point to a workflow | w | | canvas > + > entry point (e.g. custom event) > OK | | 360002339980,27685521851538
Add a delay step to a workflow | w | | canvas > + > Conditions > Add a delay > OK | | 360002339980
Add a Send email step to a workflow | w | | canvas > + > Send email > select active template > OK | | 360002339980,360004172899,360004172939
Add exit conditions to a workflow | w | | Add new conditions > Exit the workflow > Website Activity > Another event happens > Custom Event (e.g. cart_deleted, order_completed) | | 360002339980
Add a Call a webhook step to an automation | w | | new editor: Call a webhook step > URL, authentication (None, Basic, Token), Add object (headers), Additional settings > Save; classic editor: + > Call a webhook > URL, send contact properties > OK | | 27685521851538
Save and activate a workflow | w | updateWorkflowStatus | DONE (classic) or Activate | | 360002339980,360004172899,360004172939,27685521851538

# Email templates
## Templates | Marketing > Templates > Email (https://app.brevo.com/templates/listing/email) | unknown
Create an email template | w | createSmtpTemplate | Marketing > Templates > Create template (or New Template) > Email template > Add content | | 209840305,360004172899,360004172939,360001848379
Edit an email template | w | updateSmtpTemplate | Marketing > Templates > Email > template > edit (e.g. default double opt-in confirmation) | | 360013145780,115001123645,360016848499,39049954788754
Add a tag to an email template | w | updateSmtpTemplate | template setup > Show Advanced Options > Tag | | 11040843388818
Add an attachment to an email template | w | updateSmtpTemplate | template setup > Show Advanced Options > Select a file (max 4MB, max 99 recipients) | | 4402811730962
Enable a dynamic list on a template design block | w | | Drag & Drop Editor > block > pencil icon > Enable the dynamic list (or Repeatable content) | | 360004172899,360004172939,360001848379,360016993299
Insert a personalization variable with filters | w | | editor > select variable > Advanced settings tab (or type {{ variable and filters }}) | | 4405381108626,4402386448530,360004172899,360004172939,360001848379,209840305
Customize the RSS default template | w | | Marketing > Templates > RSS Default Template > edit design or key names (params.feed, item) | | 360016993299
Save and activate an email template | w | updateSmtpTemplate | Save & Quit > Save > Save and activate | | 209840305,360004172899,360004172939,360001848379

# Email campaigns
## Email editor | | unknown
Insert a Canva design from the content library | w | | email editor > Image block > Select an image (or Replace) > Canva folder > Use design > Convert to JPG/PNG and insert (or Edit in Canva > Refresh list) | | 33309724343698
Insert third-party HTML code into an email design | w | | email editor > HTML block (or text block Source Code) > paste code (e.g. NiftyImages image tag, Nosto widget) > Save | | 212559845,211246409

# Contacts
## Contacts and lists | CRM > Contacts (https://app.brevo.com/contact/list) | unknown
Import contacts from a CSV file | w | importContacts | CRM > Contacts > Import contacts | | 211247429
View the contacts of a list | r | getContactsFromList | CRM > Contacts > Lists (https://app.brevo.com/contact/list-listing) > folder > list | | 19856665029906,13293291251730,9239781157010,360006902259,6450055635602,4978425320210,360014912879,360016848499
Filter contacts by an attribute value | r | | CRM > Contacts > Load a list or a segment > Add filter > Contact attributes > attribute (e.g. SF_ENTITY_TYPE) | | 19856665029906
Filter contacts by a loyalty condition | r | | CRM > Contacts > Add filters > Loyalty > condition (e.g. Balance value updated) | Enterprise | 360014912879
View a contact's details and event history | r | getContactInfo | CRM > Contacts > contact (Information, Overview, History) | | 19856665029906,17327042425746,360003414459
## Segments | CRM > Contacts > Segments (https://app.brevo.com/contact/segment) | unknown
Create a segment of contacts by transactional email tag | w | | Segments > Create a segment > + Add a filter > Email > event > Transactional email > Email tag > Is exactly > tags > Save as segment | | 11040843388818

# Commerce
## eCommerce dashboard | Commerce > E-commerce (https://app.brevo.com/ecommerce) | unknown
View the eCommerce analytics dashboard | r | | Commerce > E-commerce (or plugin settings > View Ecommerce Analytics) | | 360003414459,360000037219,360013145780,115001123645,209579245,39016979906578
Refresh the eCommerce dashboard data | r | | eCommerce dashboard > arrow icon | | 360003414459
View synced products, categories and orders | r | getProducts,getCategories,getOrders | | | 360003414459,39016979906578

# Forms
## Sign-up forms | Marketing > Forms > Sign-up (https://app.brevo.com/contact/forms/subscription) | unknown
Get a sign-up form's embed code | r | | Sign-up forms > open form > Share step > copy Iframe or HTML code | | 209580625,209580945

# Sales CRM
## PandaDoc documents | CRM > Deals, Contacts or Companies > record > PandaDoc widget | Sales Essential | 31152397119890
Create a PandaDoc document from a Brevo record | w | | record > PandaDoc widget > + Document > template > Brevo record > recipients (optional signing order) > Continue
Send a PandaDoc document for signature | s | | PandaDoc document > review > Send document (or Share link > Create links) > Finish
View PandaDoc document statuses on a record | r | | record details > PandaDoc widget (Draft, Sent, Viewed, Completed)

# Conversations
## Chat widget | Settings > Inbox > Chat widget (https://conversations-app.brevo.com/settings/integrations/widget) | unknown
Install the chat widget on a website with the Brevo tracker | w | | Settings > Inbox > Chat widget (Set up > Install chat widget) > Add the chat widget to your website(s) | | 18528615685906,5882652579858,208849249,360013145780,209579245

# Transactional
## Real time and statistics | | unknown
View real-time transactional activity | r | | Transactional > Real time (https://app.brevo.com/transactional/email/real-time): last 30 minutes, per minute, per second | | 208858829
View transactional email statistics | r | getAggregatedSmtpReport,getSmtpReport | Transactional > Statistics (https://app.brevo.com/transactional/email/statistics) | | 208858829,360021509380,7924908994450
Filter transactional statistics by period, sender and tag | r | | Transactional > Statistics > period, sender, tag | | 208858829,360021509380
Show transactional metrics on the homepage | w | | Homepage > Show transactional emails on the home page | | 208858829
View email credits and plan usage | r | getAccount | Transactional > Real time > Usage and plan | | 115000188150,360021917460
## Logs | Transactional > Logs (https://app-smtp.brevo.com/log) | unknown | 360021533839,208858829
View transactional logs | r | getEmailEventReport | | | 360021533839,208858829,115000188150
Filter transactional logs | r | getEmailEventReport | Logs > recipient, recipient domain, message ID, subject, keyword, period > More filters (event, sender, tag) > Apply | | 360021533839,208858829,11040843388818
Export transactional logs as CSV | r | | Logs > optional filters > Download CSV (max 200,000 entries) | | 360021533839,19317424653586
View a transactional log's details and email preview | r | getTransacEmailContent | Logs > eye icon (Details, History, Clicked links, preview)
Resend a transactional email | s | | Logs > eye icon > resend
Delete a transactional log | d | deleteAnSmtpTransactionalLog | Logs > eye icon > delete (processed within 72 hours)
Delete a transactional email preview | d | | Logs > eye icon > delete preview | | 4415743225746
## Transactional settings | Settings > Transactional emails (https://app.brevo.com/transactional/email/settings) | unknown
Block a domain from receiving transactional emails | w | blockNewDomain | Settings > Transactional emails > Blocked domains (https://app.brevo.com/transactional/email/settings/blocked-domains) > Add a new domain > Save | | 9777425254674
View blocked domains | r | getBlockedDomains | Settings > Transactional emails > Blocked domains | | 9777425254674,115000188150
View blocked or unsubscribed transactional contacts | r | getTransacBlockedContacts | Blocked or Unsubscribed contacts (https://app.brevo.com/transactional/email/settings/blocked-contacts) | | 208858829,115000188150
Unblock a transactional contact | w | unblockOrResubscribeATransactionalContact | Blocked or Unsubscribed contacts > unblock | | 208858829
Configure transactional log and preview retention rules | w | | Settings > Transactional emails > Retention rules (https://app-smtp.sendinblue.com/retention-logs) > all senders or selected senders + months (1-24) > keep previews or never store | | 4415743225746,19317424653586
Use a dedicated IP for transactional emails | w | | Settings > Senders, Domains, IPs > Dedicated IPs (https://app.brevo.com/senders/ip/list) > three-dot (More) > Use this IP for transactional emails | | 360021917460,115000188150
"""


def main():
    areas = parse(SPEC)
    actions = [a for ar in areas for c in ar["capabilities"] for a in c["actions"]]

    ops = {json.loads(l)["operationId"] for l in (ROOT / "recon/public-api/operations.jsonl").open()}
    arts = [json.loads(l) for l in (HC / "articles.jsonl").open()]
    slice_ids = {str(a["id"]) for a in arts if str(a["section_id"]) in SECTIONS}
    cited = {s[3:] for a in actions for s in a["sources"]}

    dup = [i for i, n in Counter(a["id"] for a in actions).items() if n > 1]
    assert not dup, "duplicate ids: %s" % dup
    bad_api = sorted({o for a in actions for o in a["public_api"]} - ops)
    assert not bad_api, "unknown operationIds: %s" % bad_api
    assert all(a["sources"] for a in actions), [a["id"] for a in actions if not a["sources"]]
    outside = sorted(cited - slice_ids)
    assert not outside, "sources outside the slice: %s" % outside

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(areas, indent=1, ensure_ascii=False) + "\n")
    json.loads(OUT.read_text())  # parses

    skipped = sorted(slice_ids - cited)
    print(json.dumps({
        "file": str(OUT), "actionCount": len(actions),
        "areas": [{"area": ar["area"], "capabilities": len(ar["capabilities"]),
                   "actions": sum(len(c["actions"]) for c in ar["capabilities"])} for ar in areas],
        "kinds": Counter(a["kind"] for a in actions),
        "withApi": sum(1 for a in actions if a["public_api"]),
        "sliceArticles": len(slice_ids), "skippedArticles": len(skipped), "skipped": skipped,
    }, indent=1))


if __name__ == "__main__":
    main()
