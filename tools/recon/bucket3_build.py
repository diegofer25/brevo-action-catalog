#!/usr/bin/env python3
"""Build recon/help-center/features/bucket-3.json from the compact spec below.

    python3 -I tools/recon/bucket3_build.py

Spec grammar (one line each, fields separated by "|"):
    # <area>
    ## <capability> | <default ui_hint> | <default plan> | <default sources>
    <name> | <kind> | <public_api ids, comma> | <ui_hint> | <plan> | <sources, comma>
Empty action fields fall back to the capability default ("-" forces an empty ui_hint).
kind codes: r read, w write, d destructive, s sends_messages, b billing,
a account_security, i integration.
"""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HC = ROOT / "recon" / "help-center"
OUT = HC / "features" / "bucket-3.json"
KINDS = {"r": "read", "w": "write", "d": "destructive", "s": "sends_messages",
         "b": "billing", "a": "account_security", "i": "integration"}
SECTIONS = """20227058677394 18621458528658 202349469 360000496450 360000369744 360000396424
17453191060242 40176867596818 202246905 4405338978578 360004977699 360005642779
10180861471378 202146509 202150849 202171729""".split()

SPEC = r"""
# Enterprise admin
## Sub-organizations | Admin account homepage (corporate.brevo.com) | Enterprise | 20177109468946
List sub-organizations | r | getTheListOfAllTheSubAccountsOfTheMasterAccount | | | 9003097317138,20177076275346,20177109468946
View sub-organization details | r | getSubAccountDetails | | | 20177076275346,8999563717906
View Admin consumption overview | r | getTheDetailsOfRequestedMasterAccount | Admin homepage > Overview
Create a sub-organization | w | createANewSubAccountUnderAMasterAccount | Admin homepage > Add sub-organization > General settings > Continue (classic: dashboard > Add an account > Add) | | 8999563717906,20177109468946
Delete a sub-organization | d | deleteASubAccount | Manage sub-organization > General settings (https://corporate.brevo.com/sub-account/general-settings) > Delete sub-organization > type DELETE
Access a sub-organization from the Admin account | a | generateSsoTokenToAccessSubAccount | | | 9003097317138,20177076275346
Configure SMS credit threshold notification for a sub-organization | w | | Manage sub-organization > Notifications > Save
## Groups | https://corporate.brevo.com/groups | Enterprise | 8999563717906,20177109468946
List sub-organization groups | r | getSubAccountGroups
Create a group | w | createANewGroupOfSubAccounts | https://corporate.brevo.com/groups > + Create a group > Add
Edit a group | w | updateAGroupOfSubAccounts | https://corporate.brevo.com/groups > pen and sheet icon
Delete a group | d | deleteAGroup | https://corporate.brevo.com/groups > cross icon
Assign an admin user to a group | a
## Credits and limits | | Enterprise | 20177109468946,14168458923154
Allocate monthly credits to a sub-account | b | updateSubAccountPlan | Classic Admin dashboard > Update plan > Apply | | 8999563717906
Set consumption limitations for a sub-organization | b | updateSubAccountPlan | Manage sub-organization > Consumption limitations > Apply
Estimate SMS and WhatsApp credits | r | | Consumption limitations > Estimate credits
## Apps | | Enterprise | 11729786733586,20177115088274,20177109468946
Enable or disable apps for a sub-organization | w | enableDisableSubAccountApplicationS | Admin homepage > gear icon next to Apps activated (classic: dashboard > Manage my apps > Done)
## Users | https://corporate.brevo.com/organization/invited/users | Enterprise | 7722006087314,20177127347730,11729786733586,20177115088274
List Admin account users | r | getCorporateInvitedUsersList
Invite an admin user | a | inviteAdminUser | Users > Add a user > Admin user > groups > permissions > Send invitation
Invite a sub-organization user | a | | Users > Add a user > Sub-organization user > All access or Custom access > Confirm permissions > select sub-organizations > Send invitation
Resend a pending invitation | a | resendCancelAdminUserInvitation | Users > Invite again
Cancel a pending invitation | a | resendCancelAdminUserInvitation
Edit an admin user's permissions | a | changeAdminUserPermissions | Users > Admin users tab > Edit > Personalized access > Confirm
Revoke an admin user's access | a | revokeAnAdminUser | Users > Admin users tab > backward arrow
Edit a sub-organization user's permissions | a | | Users > Sub-organizations users tab > Edit permissions
Revoke a user's access to a sub-organization | a | | Users > Sub-organizations users tab > Revoke access
View a user's permissions | r | getCorporateUserPermission
## API keys | https://corporate.brevo.com/manage/api | Enterprise | 9978246405778,20177177554194
Generate an Admin account API key | a | | https://corporate.brevo.com/manage/api > Generate new API key > Generate (classic: profile > API > Create a new API key)
Delete an Admin account API key | a | | https://corporate.brevo.com/manage/api > select key > Delete API key > confirm
## Dedicated IPs and domains | | Enterprise | 10834606929810,22133255975186,20177150011410,22135465350290
View dedicated IPs and their assignments | r | listOfAllIPs | https://corporate.brevo.com/ip/assignment (classic: IP management tab)
Assign dedicated IPs to a sub-organization | w | associateAnIpToSubAccounts | IPs assignment > Assign (or homepage gear next to IPs assigned > Confirm)
Remove a dedicated IP from a sub-organization | w | dissociateAnIpToSubAccounts | https://corporate.brevo.com/ip/assignment
Add a domain from the Admin account | w | | IPs management > Domains (https://corporate.brevo.com/ip/domains) > Add a domain > Associate | | 20177150011410,22014587732882
Authenticate a domain from the Admin account | w | | https://corporate.brevo.com/ip/domains > Authenticate | | 20177150011410
Associate a subdomain with a dedicated IP | w | | https://corporate.brevo.com/ip/configuration > Associate a domain (classic: Settings > Senders, Domains, IPs > Dedicated IPs https://app.brevo.com/senders/ip/list)
Configure a dedicated IP | w | | IPs configuration > Edit configuration > simple or advanced
Verify dedicated IP DNS records | w | | IPs configuration > Verify and associate
Assign dedicated IPs to a sender | w | updateSender | Settings > Senders, Domains, IPs > Senders (https://app.brevo.com/senders/list) > Manage the pool of IPs > Save
## Authorized IPs | Security > Authorized IPs (https://corporate.brevo.com/manage/authorised-ips) | Enterprise | 31867208854674
View authorized IPs | r
Authorize IP addresses | a | | Authorized IPs > paste list or upload .csv/.txt (up to 1,000)
Enforce IP authorization for API keys | a
Enforce IP authorization for SMTP keys | a
Share authorized IPs with sub-organizations | a | | Authorized IPs > Share IP addresses > Start sharing
Stop sharing authorized IPs | a
Export authorized IPs as CSV | r
## SAML SSO | Admin: Security > SAML (https://corporate.brevo.com/saml/configure); account: Settings > Security > SAML (https://app.brevo.com/security/saml) | Professional | 32653812599058,32653848266258
Activate SAML authentication | a | | SAML > Allow SAML Authentication
Configure SAML SSO settings | a | | SAML > Metadata address, Sign-on URL, Entity ID, Email fieldname, User ID, Certificate > Save the settings
Verify SAML configuration | a | | SAML > Verify
Generate and download Brevo's SAML certificate and metadata | a | | | Enterprise
Force sub-organization users to log in with the master IDP | a | | | Enterprise
Add a user to SAML exempted users | a | | SAML > Fallback Access Control > Add > Save the settings
Remove a user from SAML exempted users | a | | SAML > Fallback Access Control > bin icon
## Billing | | Enterprise | 22853299659282
Add a payment method | b | | https://corporate.brevo.com/billing/payment-methods
Update billing information | b | | https://corporate.brevo.com/billing/billing-information
Add a tax number | b | | https://corporate.brevo.com/billing/billing-information
Set invoice email recipient | b | | https://corporate.brevo.com/billing/billing-information
View billing history and download invoices | r | | https://corporate.brevo.com/billing/invoices
Add a PO number to a pending invoice | b | | https://corporate.brevo.com/billing/invoices
View plan and overage limits | r | | https://corporate.brevo.com/billing/my-plan
Update an overage limit | b | | https://corporate.brevo.com/billing/my-plan > pen icon
## Sharing across sub-organizations | | Enterprise
Share an automation with sub-organizations | w | | Automations > Workflows (https://app.brevo.com/automation/automations) > three-dot > Share > Share automation | | 36426631085202
Complete incomplete steps of a received shared automation | w | | | | 36426631085202
Activate a received shared automation | w | updateWorkflowStatus | | | 36426631085202
Share an email template with sub-organizations | w | | Marketing > Templates > Email (https://app.brevo.com/templates/listing) > three-dot > Share > Share template | | 26108648027410
Review a shared template update | r | | Templates > View updates | | 26108648027410
Accept a shared template update as a detached local version | w | | | | 26108648027410
Accept a shared template update and overwrite | w | | | | 26108648027410
Share a saved section with sub-organizations | w | | Email editor > Content > Saved > three-dot > Share > Share section | | 33912221075986
Review and apply a saved section update | w | | Saved section > Review changes > Next > Update | | 33912221075986

# Customer Data Platform
## Legacy CDP setup | | Enterprise | 18621484869778,23950081516050
Create a data connection | i | | Connections (https://brevo.partner.octolis.cloud/connections)
Add a source to the source catalog | w | | Sources (https://brevo.partner.octolis.cloud/source-catalog) > Add a source
Configure source settings | w | | Source > record keys, relationships, columns, computed columns
Create a dataset | w | | Datasets (https://brevo.partner.octolis.cloud/datasets)
Configure dataset deduplication | w | | Datasets > Configuration (https://brevo.partner.octolis.cloud/datasets#configuration)
Map dataset columns to sources | w | | https://brevo.partner.octolis.cloud/datasets#sources
Apply normalization rules to a dataset | w
Add computed columns to a dataset | w
Create a sync from a dataset to a destination | i
Create a custom entity | w | | Settings > Entities > Add a custom entity > Save | | 18566819914514
Delete contacts manually from the CDP | d | | Settings > Contact deletion > Delete contacts manually > upload CSV > Next > Request deletion | | 33595658162194
## Data import connectors | https://app.brevo.com/app-store/manage-integrations | Enterprise | 32516224854802
Set up a data source integration | i | | Integrations (https://app.brevo.com/app-store) > Setup integration > name > credentials > Add integration (FTP, PostgreSQL, MongoDB, BigQuery, Snowflake)
Test an integration connection | i | | Integration setup > Test integration
Create an import source | i | | https://app.brevo.com/app-store/manage-integrations > Create source > object, file, update field, frequency > fields, formulas, mapping
List import sources and their status | r
Trigger an import manually | w
View import alerts and download error reports | r
Edit an import source | w
Delete an import source | d
## Scores and visible attributes | | unknown | 30841377605010
Change a score's calculation window | w | | Settings > Contacts > Scores (https://app.brevo.com/contact/settings/scores) | Professional
Choose attributes visible on contact details pages | w | | https://app.brevo.com/contact/settings/visible-attributes

# Analytics
## Dashboards and explorations | https://app.brevo.com/analytics | Professional | 20931843176082
View a default dashboard | r | | https://app.brevo.com/analytics (Admin: https://corporate.brevo.com/analytics/looks) | | 20931843176082,33456241984914
Filter dashboard data | r
Start an exploration | r | | Analytics > New > topic
Ask an AI-powered query | r
Save an exploration | w | | Analytics > File > Save (My documents or Hub)
Download explored data | r | | Exploration > Tab > Download
Share an exploration with users or groups | w | | Exploration > Share
Schedule a dashboard or chart delivery | s | | Analytics > File > Deliveries & Alerts > email, SFTP or webhook > Save
Create an alert on a dashboard or chart | s | | Analytics > File > Deliveries & Alerts
Test a delivery or alert | s | | Deliveries & Alerts > Test now
Edit a custom dashboard | w | | Dashboard > Edit > Publish
Delete a custom dashboard | d | | Dashboard > File > Move to trash
Download dashboard data | r | | Dashboard > File > Download > Create file
Download chart data | r | | Chart three-dot > Download
Explore from a chart | r | | Chart three-dot > Explore
## Conversions | Analytics > Conversions (https://app.brevo.com/conversions/listing) | Starter | 35522456867474
Set the attribution model | w | | Settings > Marketing > Conversions > Save settings
Set the revenue currency | w | | Settings > Marketing > Conversions > Save settings
Set custom attribution windows | w | | Settings > Marketing > Conversions > Save settings | Professional
Create a conversion metric | w | | Analytics > Conversions (https://app.brevo.com/conversions/listing) > Create metric
List conversion metrics | r
View a conversion metric's advanced statistics | r | | | Professional
Update a conversion metric | w
Delete a conversion metric | d
Export historical conversion data | r | | Analytics > Conversions > Download conversion data > Export as CSV > notifications > Download the file | | 33622733360146
## UTM parameters | Settings > UTM parameters (https://app.brevo.com/global/utms) | unknown | 209580405
Activate global UTM tracking | w | | Settings > UTM parameters > Activate UTM tracking
Edit a standard UTM parameter's default value | w | | Settings > UTM parameters > pen icon
Activate optional UTM parameters | w | | Settings > UTM parameters > utm_content, utm_term, utm_id toggles
Create a custom UTM parameter | w | | Settings > UTM parameters > + Add UTM parameter > name and values > Save | Professional
Override UTM tracking for an email template | w | updateSmtpTemplate | Template settings > Show advanced settings > Activate UTM tracking
Override UTM tracking for an automation email | w | | Send an email step > Additional settings > Edit > Activate UTM tracking > Save options
## Statistics and tracking settings | | unknown
View campaign statistics for a period | r | | Marketing > Statistics (https://my.brevo.com/camp/message/stats/sms) > timeframe > Show Statistics | | 208828089
Export campaign statistics for a period as CSV | r | | Marketing > Statistics > Show Statistics > Export (.csv file) | | 208828089
View global computed values on the dashboard | r | | https://my.brevo.com/dashboard | | 208714669
Add a global computed value | w | | Campaigns > Settings > Global Calculated Values > Configure (https://my.brevo.com/lists/global-computed-values) > + Add a new global computation value > OK | | 208714669,209558545
Edit a global computed value | w | | https://my.brevo.com/lists/global-computed-values > pen icon | | 208714669
Delete a global computed value | d | | https://my.brevo.com/lists/global-computed-values > cross icon | | 208714669
Exclude Apple MPP opens from campaign reports | w | | Settings > Campaigns > Default settings (https://my.brevo.com/advanced/config) > Default report settings > Save | | 4406537065618
Exclude bot activity from campaign reports | w | | Settings > Campaigns > Default settings (https://my.brevo.com/advanced/config) > Default report settings > Save | | 4406537065618
Include Apple MPP opens in segments | w | | Settings > Contacts (https://app.brevo.com/contact/settings) > Apple MPP opens in segments | | 4406537065618
Customize unengaged contact filters | w | | https://app.brevo.com/contact/settings/unengaged-segment | | 4406537065618
Activate anonymous email tracking for campaigns | w | | Settings > Default settings > Tracking (https://my.brevo.com/advanced/config) > Yes > Activate > Save | | 11643306229906
Activate anonymous email tracking for transactional emails | w | | Settings > Automations > Transactional emails > Tracking (https://app-smtp.brevo.com/advanced) > Yes > Save | | 11643306229906
Activate per-contact pixel tracking consent | w | | Settings > Contacts > Per-contact pixel tracking consent (https://app.brevo.com/contact/settings/pixel-tracking-consent) > Yes > default for unknown consent > Save | | 37114682102162
Download the carbon footprint report | r | | Account name > Carbon footprint (https://app.brevo.com/global/carbon-footprint) > Download your carbon report | | 18062005041298
Refresh carbon footprint info | r | | https://app.brevo.com/global/carbon-footprint > Refresh carbon footprint info | | 18062005041298

# Ad Studio
## Setup | https://app.brevo.com/ads | Ad Studio plan (billed separately) | 39772555732498
Add a product | w | | Ad Studio account dropdown > Your products > Create product > Fetch details or manual > Save
Create a brand kit | w | | Ad Studio > Brand kits > Create brand kit > Save
Generate an avatar | w | | Ad Studio > Avatars > New avatar
Rename an avatar | w
Attach a voice to an avatar | w
Clone a voice | w | | Ad Studio > Voice cloning > Clone new voice > Clone voice
## Ad Radar | https://app.brevo.com/ads | Ad Studio plan (billed separately) | 39772555732498
Browse, search and filter Ad Radar ads | r
View an Ad Radar ad | r
Bookmark an ad | w
View bookmarked ads | r
## Ads | https://app.brevo.com/ads | Ad Studio plan (billed separately) | 39772555732498
Create a static ad from scratch | w | | Ad Studio > New ad > Static ad > products > format > Create ad
Create a static ad from a reference ad | w | | Ad Radar ad > Clone for my product
Create a video ad from your own idea | w
Create a video ad from a shortcut | w
Turn a static ad into a video ad | w | | Ad > More options > Make video
View your ad library | r | | Ad Studio > Your library
Generate ad copy | w
Copy an ad link | r
Clone an ad | w
Edit a static ad image | w
Upscale an ad | w
Translate a video ad | w
Delete an ad | d
Download an ad | r
Share feedback on a generated ad | w
## Ad Studio billing | https://app.brevo.com/ads | Ad Studio plan (billed separately) | 39772555732498
Purchase an Ad Studio credit top-up pack | b
Upgrade the Ad Studio plan | b
Cancel the Ad Studio plan | b

# Account and settings
## General | | unknown | 33456241984914
View the Home dashboard | r | | https://app.brevo.com/
Submit a support ticket | w | | https://account-app.brevo.com/account/zendesk-support
View usage and plan | r | getAccount
Add channels or manage the subscription | b | | https://app.brevo.com/billing/account/plans/subscriptions
View billing history and invoices | r | | https://app.brevo.com/billing/account/plans/billing-history
View notifications and all activity | r | | https://app.brevo.com/notifications
Edit profile | w | | https://app.brevo.com/profile/information | | 33456241984914,360017299259
View the carbon footprint report | r | | Account name > Carbon footprint (https://app.brevo.com/global/carbon-footprint) | | 33456241984914,18062005041298
Switch account | a
Log out | a
Customize Contacts page columns | w
View SMTP and API keys page | a | | Settings > SMTP & API (https://app.brevo.com/settings/keys/smtp) | | 360019789080
View email sending status in the Deliverability center | r | | https://app.brevo.com/compliance | | 360017299259
Download an export file from notifications | r | getProcesses,getProcess | https://app.brevo.com/notifications | | 360000454424
Purchase the remove Brevo logo add-on | b | | | Starter | 209429285
## Localization | Settings > Localization (https://app.brevo.com/localization) | unknown | 36491306574866
View localization settings | r
Set up languages | w | | Settings > Localization > Set up languages > language attribute and default language > Continue
Add a translation language | w | | | Professional
Edit a language | w
Delete a language | d
## Tags | https://app.brevo.com/global/tags | Professional | 4593649769490
List tags | r
Create a tag | w | | https://app.brevo.com/global/tags > + Create tag > Save tag
Edit a tag | w
Delete a tag | d
Reorder tags | w
Create a tag group | w
Add a tag to a group | w | | https://app.brevo.com/global/tags > drag and drop
Delete a tag group | d
Assign tags to a campaign | w | | Campaign settings, or campaign listing three dots > Assign tag > Continue
Assign tags to multiple campaigns | w
Assign tags to an automation | w | | Automation editor top bar or automation listing
Remove a tag from a campaign or automation | w | | Tag cross icon
Filter campaigns by tags | r
Filter automations by tags | r
Filter contacts by campaign-tag interactions | r | | CRM > Contacts > Add filter
Add a classic tag to an email campaign | w | updateEmailCampaign | Campaign > Additional settings > Edit settings > Add a tag | unknown | 27526310646162
Create a segment filtering by email tag | w | | CRM > Contacts > Segments (https://app.brevo.com/contact/segment) > Create a segment > + Add a filter > Save as segment | unknown | 27526310646162
## Data feeds | Settings > Data management > Data feeds (https://app.brevo.com/external-feeds/listing) | unknown | 24603889506450
List data feeds | r | getAllExternalFeeds
Create a global data feed | i | createExternalFeed | Data feeds > Add data feed > name > URL > auth > Continue > preview > Save
Create a personalized data feed | i | createExternalFeed | | Professional
Preview feed data for a test contact | r | getExternalFeedByUUID
Edit a data feed | i | updateExternalFeed
Delete a data feed | d | deleteExternalFeed
## Sending cadence | Settings > Campaigns > Sending cadence (https://app.brevo.com/senders/sending-cadence) | unknown | 7428460876690
Enable the frequency cap | w | | Settings > Campaigns > Sending cadence > Save frequency cap
Include or exclude an automation email in the frequency cap | w | | Send an email action > Additional settings > Frequency cap > Save
Include or exclude an email campaign in the frequency cap | w | | Campaign Recipients step checkbox | Enterprise | 7428460876690,4413566705298
Enable email overload prevention | w | | https://app.brevo.com/senders/email-overload-prevention > Save period
Mark a classic automation email to be skipped under overload prevention | w | | -
View automation logs for skipped contacts | r | | Automations > Logs (https://automation.brevo.com/log/scenarios)
Enable a delay time between campaigns | w | | Settings > Campaigns > Default settings (https://my.brevo.com/advanced/config)
## Campaign default settings | Settings > Campaigns > Default settings (https://my.brevo.com/advanced/config) | unknown
Set the default Reply-to address | w | | | | 209429225
Change the campaign sending time zone | w | | | | 208699769
Enable the View in browser link by default | w | | Default settings > Yes > Save | | 5316043391122
Set the default footer for HTML and Simple editor campaigns | w | | Default settings > Default campaign settings > [DEFAULT_FOOTER] > Save | | 209553645
## Unsubscribe pages | Settings > Campaigns > Unsubscribe pages (https://app.brevo.com/campaign/pages/unsubscription) | unknown | 208772629
List unsubscribe pages | r
Create a custom unsubscribe page | w | | Unsubscribe pages > Create an unsubscription page > name > Next > design > settings > Done
Edit an unsubscribe page design | w
Set the unsubscribe survey language | w
Configure unsubscribe confirmation | w | | Unsubscribe page settings > redirect URL or message
View unsubscribe reasons in a campaign report | r | | Campaign report > Unsubscribes tab | | 208772629,19764406559506
View contacts for an unsubscribe reason | r | | Campaign report > Unsubscribes tab > View contacts
## Canva integration | https://app.brevo.com/app-store/app-info?id=87 | unknown | 33309707338002
Set up the Canva integration | i | | Integrations > Canva > Set up integration
Connect a Canva account | i | | Asset synchronization > Log in to Canva > Authorize > Save and activate
Deactivate the Canva integration | i | | My Integrations (https://app.brevo.com/app-store/manage-integrations)
Delete the Canva integration | d | | My Integrations (https://app.brevo.com/app-store/manage-integrations)

# Email campaigns
## Create and configure | Marketing > Campaigns (https://app.brevo.com/campaigns/listing/email) | unknown | 4413566705298
List email campaigns | r | getEmailCampaigns | | | 4413566705298,360016175440
Filter the campaign listing by status | r | getEmailCampaigns | Marketing > Campaigns > Email > status dropdown | | 4411394977810
Create an email campaign | w | createEmailCampaign | Marketing > Campaigns > Create campaign > Email > Regular > name > folder > Create campaign | | 4413566705298,360016175440
Set the campaign sender | w | updateEmailCampaign | Campaign > Select sender > Save
Set campaign recipients | w | updateEmailCampaign | Campaign > Recipients > lists, segments or up to 10 contacts > Save
Select consent groups to target | w | | Campaign > Recipients | Professional
Exclude unengaged contacts from a campaign | w | | Campaign > Recipients
Exclude lists, segments or contacts from a campaign | w | | Campaign > Recipients > Advanced options > Don't send to | | 4413566705298,15152720243730
Filter campaign recipients with conditions | w | | Campaign > Recipients > Advanced options > + Add a condition > Apply condition | | 15152720243730,4526670078610
Set subject line and preview text | w | updateEmailCampaign | Campaign > Subject
Personalize the Send To field | w | updateEmailCampaign | Campaign > Additional settings > Edit settings > Save | | 4413566705298,360001008200
Use a different Reply-to address for a campaign | w | updateEmailCampaign | Campaign > Additional settings > Edit settings > Save | | 4413566705298,209429225
Activate or override UTM tracking for a campaign | w | updateEmailCampaign | Campaign > Additional settings > Edit settings > Activate UTM tracking > Save | | 4413566705298,209580405
Ignore list custom settings | w | | Campaign > Additional settings > Edit settings > Save | | 4413566705298,12175602448274
Embed images in the email | w | updateEmailCampaign | Campaign > Additional settings > Edit settings > Save | Starter
Add an attachment to a campaign | w | updateEmailCampaign | Campaign > Additional settings > Edit settings > Save | | 4413566705298,11098615382802
Set a campaign expiration date | w | updateEmailCampaign | Campaign > Additional settings > Edit settings > Save | | 4413566705298,18062005041298
Use a custom unsubscribe page for a campaign | w | updateEmailCampaign | Campaign > Additional settings > Subscription > Use a custom unsubscribe page > Save | | 4413566705298,209553645
Use a profile update form for a campaign | w | updateEmailCampaign | Campaign > Additional settings > Subscription > Use an update profile form > Save | | 4413566705298,360003644360
Edit the default header or footer for a campaign | w | updateEmailCampaign | Campaign > Additional settings > Design > Edit default footer > Save | | 4413566705298,209553645
Enable or disable the mirror link for a campaign | w | updateEmailCampaign | Campaign > Additional settings > Edit settings > Save | | 4413566705298,5316043391122
## Schedule and send | Campaign > Schedule | unknown | 4413566705298
Send a campaign now | s | sendEmailCampaignNow
Schedule a campaign for later | s | updateEmailCampaign
Send a campaign at best time | s | updateEmailCampaign | Campaign > Schedule > Send at best time > date > Send at best time | Standard | 4413566705298,4887607089810
Send a campaign in batches | s | | | Professional
## Resend and manage | Marketing > Campaigns > Email (https://app.brevo.com/campaigns/listing/email) | unknown | 4411394977810
Duplicate an email campaign | w | | Campaign listing > More action > Duplicate > choose elements > Duplicate campaign | | 4411394977810,4526670078610
Send a sent campaign to new contacts | s | | Campaign listing > Sent > More action > Send to new contacts > Confirm | | 4411394977810,4526670078610
Resend a campaign to non-openers | s | | Campaign listing > three-dot > Resend campaign > date and time > optional new subject > Schedule resend | | 4411394977810,4526670078610
Resume a suspended campaign | s | | Campaign listing > Suspended > reload icon or More action > Resume campaign > Confirm
Archive email campaigns | w | updateCampaignStatus | Campaign listing > Sent, Suspended or Canceled > select > Archive > Confirm
Bulk-archive campaigns exceeding the limit | w | | Campaign listing > Archive all campaigns exceeding the limit
Edit links in a sent campaign | w | | Sent campaign three-dot > Edit links > check icon > Save (within 24 hours) | | 30213433225618
## A/B test | Marketing > Campaigns > Create campaign > A/B test | unknown | 4523165348626
Create an A/B test campaign | w | createEmailCampaign | Create an email campaign > A/B test tab > Create A/B campaign
Set subject lines A and B | w | updateEmailCampaign
Design A/B versions | w | | A/B campaign > Design > version A, version B or duplicate A to B
Define A/B split rules | w | updateEmailCampaign | A/B campaign > test group size, winner criteria, duration
View the A/B test report | r | getAbTestCampaignResult | Campaign report > A/B testing details | | 4523165348626,19764406559506
## Folders | Marketing > Campaigns or Templates listing | unknown | 14155432847250
Create a folder or sub-folder | w
Open a folder | r
Rename a folder | w
Move a folder into another folder | w
Delete a folder | d
Move campaigns or templates to a folder | w
Remove a campaign or template from a folder | w
## Multi-language campaigns | Campaign > Add languages | Professional | 34009382005138
Add languages to a campaign | w | | Campaign > Add languages > Manage languages > Save | | 34009382005138,4413566705298
Generate a translation with Aura | w | | Campaign language > Generate translation > confirm | | 34009382005138,11994642550674
Reset a translation | d
Customize additional settings per language | w
Deactivate multi-language for a campaign | d
Remove a language from a campaign | d
## Aura AI content | | unknown | 11994642550674
Generate a full email campaign with AI | w | | Marketing > Campaigns > Generate campaign with AI > prompt > Generate
Generate a subject line with AI | w | | Campaign > Subject > Write with AI
Generate or refine text with AI in the editor | w | | | | 11994642550674,31066128953746
Generate or refine SMS content with AI | w
## Preview and test | Preview & test (campaign page, editor or campaign listing) | unknown | 4741964626066
Preview an email as a contact | r | | Preview & test > Preview tab > Select a contact | | 4741964626066,9854758414098
Preview an email with transactional JSON data | r | | Preview & test | | 22933728350482
Generate inbox previews across email clients | r | | Preview & test > View in inbox > Generate previews | Starter
Send a test email to test recipients | s | sendTestEmail | Preview & test > Send test email > Recipients > Send test | | 4741964626066,9854758414098
Manage the test list | w | | Preview & test > Send test email > Manage test list (https://my.brevo.com/advanced/batlist)
## Share and export a campaign | Marketing > Campaigns > Email > More action | unknown
View the plain-text version of an email | r | | Design > ... > View the plain text version | | 360000486460
Edit the plain-text version of an email | w | | Plain text version > Edit > Save | | 360000486460
View the HTML code of an email | r | | Design > ... > View the HTML Code | | 360018421540
Create a social share preview for a sent campaign | w | | More action > Share on Social Media > Create preview | | 208824329
Update social share content | w | | | | 208824329
Copy the public share URL of a campaign | r | | | | 208824329
Share a campaign on Facebook or X | s | | More action > Share on Social Media | | 208824329
Get a share link for a sent campaign's design | r | getSharedTemplateUrl | More action > Share template > Copy | | 360005857519
Download a draft campaign as PDF | r | | Editor three-dot > Save as PDF | | 4495632336146,360016831820
Download a sent campaign as PDF | r | | More action > Download PDF | | 4495632336146
## Campaign report | Marketing > Emails (https://app.brevo.com/campaigns/listing/email) > report icon | unknown | 19764406559506
Open an email campaign report | r | getEmailCampaign | Campaign listing > report icon (or More action > Report)
View the report Overview tab | r | getEmailCampaign | Campaign report > Overview (performance, audience, timeline)
Select the report language for a multi-language campaign | r
View the Deliverability tab | r | getEmailCampaign | Campaign report > Deliverability
View deliverability breakdown by lists or domains | r | | Campaign report > Deliverability > Lists dropdown | Standard
View the Opens tab | r | getEmailCampaign | Campaign report > Opens
View opens by hour, distribution and breakdown | r | | Campaign report > Opens | Standard
View the Clicks tab | r | getEmailCampaign | Campaign report > Clicks
View the clicks heatmap, distribution and breakdown | r | | Campaign report > Clicks | Standard
View the Conversions tab | r | | Campaign report > Conversions
View the Revenue tab | r | | Campaign report > Revenue
View the Unsubscribes tab | r | getEmailCampaign | Campaign report > Unsubscribes
View contacts behind a report metric | r | | Campaign report > View contacts icon
Share a campaign report by email | s | sendReport | Campaign report > Share icon > recipients > message > Share
Download a campaign report as PDF | r | | Campaign report > Export report > Download PDF
Export a campaign report as CSV | r | emailExportRecipients | Campaign report > Export report > Export CSV > Contact, List or Domain > Export CSV | | 19764406559506,360000454424,208828089
Export a report section as CSV | r | | Campaign report > Export icon next to a section

# Email design editor
## Start a design | Campaign or template > Design | unknown | 360016831820,4413566705298
Start a design from one of your emails | w
Start a design from a pre-built template | w
Preview a pre-built template | r
Start a design from scratch with the Drag & Drop editor | w
Start a design from scratch with the Simple editor | w | | | | 31134190810898
Start a design from scratch with the HTML custom code editor | w | | | | 4672127581074
## Editor shell | Drag & Drop editor top bar | unknown | 360016831820
Rename an email design | w
View version history | r
Restore a previous version | w
Switch between desktop and mobile view | r
Save an email design | w | | Editor > Save or Save & quit
Save a design as a template | w | | Editor > More actions > Save as a template | | 360016831820,360019787120,4672127581074
Open developer mode | w | | Editor three-dot > Developer Mode | | 360013295520
Edit design YAML in developer mode | w | | Editor three-dot > Developer Mode | | 360013295520
## Sections | Editor > Content > Sections | unknown | 360016873319,17646293890834
Insert a pre-designed section | w
Customize section layout, spacing and background | w
Add, resize or delete a column | w | | | | 27609932197522
Duplicate a section | w
Move a section | w
Delete a section or block | d
Set mobile content orientation | w | | | | 360017383919
Enable full width on mobile | w | | | | 360017383919
Resize content for mobile | w | | | | 360017383919
## Saved sections | Editor > Content > Saved | unknown | 360016580440
Save a section for reuse | w | | Section > Save for reuse icon > name > Save
Insert a saved section | w
Edit a saved section independently | w
Edit a saved section across emails | w | | Saved section > Edit > Save & sync | Professional
View where a saved section is used | r
Rename a saved section | w
Delete a saved section | d
## Content blocks | Editor > Content > Blocks | unknown
Insert a Title or Text block | w | | | | 31066128953746
Configure text block alignment and spacing | w | | | | 31066128953746
Format text with the toolbar | w | | | | 31066128953746
Create a list in a text block | w | | | | 31066128953746
Add a link to text | w | | Text toolbar > Add link > Type > Save | | 31066128953746,30996856846610
Add an unsubscribe link pointing to a custom unsubscribe page | w | | Add link > Type: Unsubscribe link (global) > Use a custom page > Save | | 209553645
Add a link to a profile update form | w | | Button or text > Add link > Type: Link to contact's profile > Use an update profile form | | 360003644360,208689229
Add a revoke pixel tracking consent link | w | | Button > Link settings > Type of link > Revoke pixel tracking consent link | | 37114682102162
Add a double opt-in link to a button | w | | Button > Link settings > Type > Double opt-in link | | 360019540880
Insert a Button block | w | | | | 30996856846610
Customize a button | w | | | | 30996856846610
Insert an Image block | w | | Image block > drag-drop, content library, URL, variable or Use AI | | 30252419144978
Resize an image | w | | | | 30252419144978
Add alt text to an image | w | | | | 30252419144978
Add a link to an image | w | | | | 30252419144978,6632412983186
Add borders or rounded corners to an image | w | | | | 30252419144978
Edit an image in the image editor | w | | | | 30252419144978
Insert a Video block | w | | Video block > Video URL | | 208692209
Edit a video thumbnail and play button | w | | | | 208692209
Insert a Social block | w | | | | 15849761749266
Add social icons | w | | | | 15849761749266
Add a custom social icon | w | | | | 15849761749266
Customize social icon style | w | | | | 15849761749266
Insert a Navigation block | w | | | | 30254730443026
Create an anchor | w | | | | 30254730443026
Link text or an image to an anchor | w | | | | 30254730443026
Insert a Divider block | w | | | | 360016873319
Insert a Spacer block | w | | | | 360016873319
Insert a Logo block | w | | | | 360016831820
Insert an HTML block | w | | | | 31611992483346,6632412983186
Insert a Product block with manual selection | w | | | | 360021214299
Insert a Product block with dynamic display | w | | Product block > Dynamic display > product feed | Professional | 360021214299
Configure product block content, order and CTA label | w | | | | 360021214299
Edit the product list in a product block | w | | | | 360021214299
Set product block layout | w | | Product block > list or grid | | 360021214299
## Dynamic content and personalization | Drag & Drop editor | unknown
Insert a Dynamic content block bound to a data feed | w | | | | 9854758414098
Insert a Dynamic content block bound to event data | w | | | | 22933728350482
Insert a Dynamic content block bound to a custom data source | w | | | | 31611992483346,20932599276690
Set the number of items and index of a dynamic block | w | | | | 9854758414098
Enable repeatable content on a section | w | | Content visibility > + Add condition > Repeat for, Variable alias, Limit > Add conditions | | 360000591680
Insert a personalization variable | w | | Text, image URL, link, subject or preview text > variable picker > Value if empty | | 360001008200,9854758414098,24630251167250,22933728350482
Set content visibility conditions on a block or section | w | | Block or section > Content visibility > Add conditions | | 360000591660
## Style | Editor > Style tab | unknown | 360017636539
Set body width and color | w
Set email padding | w
Set background color or image | w
Toggle the View in Browser link in the design | w | | | | 360017636539,5316043391122
Set text styles | w
Set link styles | w
Set button styles | w
## Fonts | Editor > Style > Manage web fonts | unknown | 360017970099
Add Google fonts | w
Add a custom font | w | | Manage web fonts > Custom font tab > link > Add font
Set fallback fonts | w
Remove a Google font | w
Edit a custom font | w
Delete a custom font | d
## Brand library | Editor > Style > Setup brand | unknown | 7868807168274
Set up brand assets automatically | w | | Style > Setup brand > website URL > Fetch brand > Import brand assets
Set up brand assets manually | w | | Style > Setup brand > logo, colors, fonts, social links > Save & apply brand
Edit brand assets | w | | Style > Edit in brand library
Add a brand color from the color picker | w
## Content library | Editor > image picker > Content library | unknown | 4504463584786
Upload images to the content library | w | uploadImageToGallery | | | 4504463584786,30252419144978
Browse My files | r
Search stock and GIF images | r
Insert an image from the content library | w
Edit an image from the content library | w
Create an image | w | | Content library > Create image
View image details | r
Download an image | r
Rename an image | w
Move images to a folder | w
Delete images | d
Create an image folder | w
Rename an image folder | w
Delete an image folder with its images | d
Use a Canva design in an email | w | | Content library > Canva tab > Use design > Convert to JPG/PNG and insert | | 33309707338002
## Simple editor | Design > Simple editor | unknown | 31134190810898
Edit the HTML version in the Simple editor | w
Format text in the Simple editor | w
Add a link in the Simple editor | w | | Simple editor > Insert link icon (placeholders such as {{ mirror }}, {{ unsubscribe }}, {{ update_profile }}) | | 31134190810898,5316043391122,209553645,360003644360
Insert an image in the Simple editor | w
Insert a variable in the Simple editor | w
Insert a table in the Simple editor | w
## HTML editor | Design > HTML custom code editor | unknown | 4672127581074
Paste custom HTML code as the design | w | updateEmailCampaign,updateSmtpTemplate | | | 4672127581074,6632412983186

# Email templates
## Manage templates | Marketing > Templates > Email (https://app.brevo.com/templates/listing/email) | unknown | 360019787120
List email templates | r | getSmtpTemplates | | | 360019876839,360019787120
Create an email template | w | createSmtpTemplate | Templates > Create template > Email template
Rename a template | w | updateSmtpTemplate
Set the template sender | w | updateSmtpTemplate
Set template subject and preview text | w | updateSmtpTemplate
Configure template advanced settings | w | updateSmtpTemplate | Template > Show advanced settings (tag, folder, reply-to, To field, profile update form, tracking, attachment)
Save a template as inactive | w | updateSmtpTemplate | Template > Save > Save
Save and activate a template | w | updateSmtpTemplate
Edit a template | w | updateSmtpTemplate
Activate a template | w | updateSmtpTemplate | Templates > More action > Activate | | 360019787120,360019782260
Deactivate a template | w | updateSmtpTemplate | | | 360019787120,360019782260
Duplicate a template | w
Get a share link for a template | r | | Templates > More action > Share > Copy link | | 360005857519
Import a template from a shared URL | w | | Shared template page > Import this template > Save and Activate | | 360005857519
Create a campaign from a template | w | createEmailCampaign | Campaign > Design > Your templates > Use template
List automation messages | r | | https://app.brevo.com/automation/messages | | 360019789080
Create a custom double opt-in confirmation template | w | createSmtpTemplate | Templates > Create Template > Email template > Show advanced settings > Tag: optin > Double opt-in link button | | 360019540880
Edit the default double opt-in template | w | updateSmtpTemplate | Marketing > Templates (https://my.brevo.com/camp/lists/template) | | 360000454204,208771869
Personalize a form notification template | w | updateSmtpTemplate | Templates > Default template - Notification Template > Edit > save and activate | | 4406337619474

# Forms
## Sign-up forms | Marketing > Forms (https://app.brevo.com/contact/forms/subscription) | unknown | 208771869
List sign-up forms with submission counts | r
Create a full page or embedded sign-up form | w | | Marketing > Forms > Sign-up tab > Create sign-up form > Full page/embedded > name > Create form
Edit an existing sign-up form | w
Enable the Opt-in field on a sign-up form | w | | Form setup > Enable Opt-in field > Next | | 208771869,360000454204
Add Title, Text, Image or Divider blocks to a form | w | | Form builder > Build tab
Add an Attribute field to a form | w | | Form builder > Build tab > Attribute
Add a Single choice, Multiple choice or Checkbox field to a form | w | | Form builder > Build tab
Add a Multi-list subscription block to a form | w | | Form builder > Multi-list subscription > Select your lists > Apply > Save | | 360000545200,208771869,360000454204
Add a Consent groups block to a form | w | | Form builder > Build tab > Consent groups | Professional
Add Opt-in field and GDPR statement blocks to a form | w | | Form builder > Build tab | | 208771869,360000454204
Add a Captcha block to a form | i | | Form builder > Captcha > Captcha Type (reCAPTCHA v2, v3 or Cloudflare) > Site Key and Secret Key | | 360019551939,208771869
Add a Pixel tracking consent checkbox to a form | w | | Form builder > Build tab > Pixel tracking | | 37114682102162,208771869
Customize form design | w | | Form builder > Form design tab (text, writing direction, background, container, button, alerts, spacing) > Next
Preview a form in mobile view | r
Select the lists subscribers are added to | w | | Form > Lists step > Next | | 208771869,360000545200,360000454204
Set double confirmation for a form | w | | Form > Settings step > Double confirmation email > Select a template | | 208771869,360019540880,360000454204,208733449
Configure confirmation pages and final confirmation email | w | | Form > Settings step
Set simple confirmation for a form | w | | Form > Settings step > Simple confirmation email > Select a template
Set no confirmation for a form | w | | Form > Settings step > No confirmation email
Block sign-ups from free or disposable email addresses | w | | Form > Settings step > Show advanced settings > Block sign-ups | Standard
Hide a form after submission | w | | Form > Settings step > Show advanced settings > Completed form behavior
Configure form success and error messages | w | | Form > Messages step > Next
Copy a sign-up form URL | r | | Form > Share step
Preview a sign-up form page | r | | Form > Share step > Preview your form
Download a sign-up form QR code | r | | Form > Share step
Copy a sign-up form embed code | r | | Form > Share step > Iframe, HTML or Simple HTML
Save a sign-up form | w | | Form > Share step > Done
View form submission event logs | r | | Automations > Logs > Event logs (https://automation.brevo.com/log/events) > Forms | | 208771869,20791391306770,208733449
View double opt-in emails in transactional logs | r | getTransacEmailsList | https://app.brevo.com/transactional/email/logs | | 208733449
## Pop-up forms | Marketing > Forms (https://app.brevo.com/contact/forms/subscription) > Create sign-up form > Pop-up | Professional | 20791391306770
Add a website for pop-up forms | w | | Create sign-up form > Pop-up > Website > + Add website > Add website
Install Brevo Pop-ups setup files and verify | i | | Complete the set-up > installation option > Verify setup files
Verify the Brevo tracker for pop-ups | i | | Complete the set-up > Verify Brevo tracker
Create a pop-up sign-up form | w | | Create sign-up form > Pop-up > website > name > Create form
Design a pop-up form | w | | Create design > Form tab (Text, Input field, GDPR opt-in, GDPR declaration, Captcha) | | 20791391306770,360019551939
Design the pop-up sign-up confirmation | w | | Create design > Sign-up confirmation
Customize the pop-up window and background overlay | w | | Create design > Save and exit
Configure who sees a pop-up | w | | Pop-up configuration > Who > Save
Configure when a pop-up appears | w | | Pop-up configuration > When > Save
Configure where a pop-up appears | w | | Pop-up configuration > Where > Save
Configure pop-up consent management | w | | Pop-up configuration > Consent management > Save
Configure pop-up contact management | w | | Pop-up configuration > Contact management > Save
Activate a pop-up form | w | | Pop-up > Activate > Activate form
## Unsubscribe forms | Marketing > Forms > Unsubscribe (https://app.brevo.com/forms/unsubscription) | unknown | 360022160120
List unsubscribe forms | r
Create an unsubscribe form | w | | Unsubscribe > Create a new unsubscribe form > name > Next
Design an unsubscribe form | w
Manage unsubscribe form confirmation settings | w
Customize unsubscribe form state messages | w
Copy an unsubscribe form URL or embed code | r
Save an unsubscribe form | w | | Unsubscribe form > Done
## Profile update forms | Marketing > Forms > Profile update (https://app.brevo.com/contact/forms-app/update) | unknown | 360003644360
List profile update forms | r
Create a profile update form | w | | Profile update tab > Create profile update form > name > Next
Edit the default profile update form | w
Design a profile update form | w
Set the email field to read only | w
Manage profile update form confirmation settings | w | | Form > Settings step
Block temporary emails on a profile update form | w | | Form > Settings step > Show advanced settings > Temporary emails
Hide a profile update form after submission | w | | Form > Settings step > Show advanced settings > Completed form behavior
Configure profile update form messages | w

# Contacts
## Filters and bulk edits | CRM > Contacts (https://app.brevo.com/contact/list) | unknown
Filter contacts by link clicked in an email | r | | CRM > Contacts > Add filter > Marketing > Email > Link clicked in an email | | 360000454424
Add selected contacts to a new list | w | createList,addContactToList | Contacts > Select all > Add to a list(s) > Add a new list > Create > Add | | 360000454424
Filter contacts by soft or hard bounce | r | | CRM > Contacts > Add filter > Marketing > Email > Email classed as soft bounce or hard bounce | | 209435165
View bounce details in a contact's history | r | | Contact details > History > bounce event > Show details | | 209435165
Bulk-update the pixel tracking consent attribute | w | | Contacts > Select all contacts > More actions > Edit > PIXEL TRACKING CONSENT > Update | | 37114682102162

# Automations
## Workflows | Automations > Workflows (https://app.brevo.com/automation/automations) | unknown
Create an automation | w | createWorkflow | Automations > Workflows > Create an automation | | 14611647354002,27278282993682,4406337619474
Activate an automation | w | updateWorkflowStatus | Automation editor > Activate automation > Allow contact re-entry after exit > Activate automation | | 14611647354002,27278282993682
View automation statistics | r | getWorkflowMetrics | | | 14611647354002
Add a Form submitted trigger to an automation | w | | Automation editor > Triggers > Forms - Form submitted > select form > Save | | 27278282993682,4406337619474
Add contact filters to an automation trigger | w | | Trigger > Contact filters > Add filter > Add filters > Save | | 27278282993682
Add a Notify by email step to an automation | w | | Automation editor > Actions > Messaging - Notify by email > From, recipients, subject, content > Save | | 27278282993682,4406337619474
Test automation messages | s | | Automation editor > Test > Contact to test > Test messages | | 27278282993682
Set an automation email to send at best time | w | | Send an email action > Additional settings > Edit settings > Email sending time > At best time > Save options | | 4887607089810

# Sales CRM
## Deals | | unknown | 16896790383762
Create a deal | w | createADeal | Deals > Create deal > Create
Move a deal to another stage | w | updateADeal | Deals pipeline > drag and drop
View deal details | r | getADeal
"""


def slug(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def parse(spec):
    areas, area, cap, dflt = [], None, None, ("", "unknown", "")
    for raw in spec.strip().splitlines():
        line = raw.strip()
        if not line:
            continue
        f = [x.strip() for x in line.lstrip("# ").split("|")]
        if line.startswith("## "):
            f += [""] * (4 - len(f))
            dflt = (f[1], f[2] or "unknown", f[3])
            cap = {"capability": f[0], "actions": []}
            area["capabilities"].append(cap)
        elif line.startswith("# "):
            area = {"area": f[0], "capabilities": []}
            areas.append(area)
        else:
            f += [""] * (6 - len(f))
            name, kind, api, hint, plan, src = f[:6]
            cap["actions"].append({
                "id": ".".join(slug(x) for x in (area["area"], cap["capability"], name)),
                "name": name,
                "kind": KINDS[kind],
                "public_api": [a for a in api.split(",") if a],
                "ui_hint": "" if hint == "-" else (hint or dflt[0]),
                "plan_gated": plan or dflt[1],
                "sources": ["hc:" + s for s in (src or dflt[2]).split(",") if s],
            })
    return areas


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
