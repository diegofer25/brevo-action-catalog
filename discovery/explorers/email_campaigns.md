
## Repairs (2026-12-02)

Inputs: the 3 `fail` lines of verification/email_campaigns.early.jsonl and the fresh agent's usability notes. Re-checked with bin/brevo on a new draft (id 45, `zz-agent-email_campaigns-fix-1`, deleted at the end with delete_campaigns -> get_campaign 404).

- **download_campaign_pdf, download_report_pdf** -> status `captured`, notes start with "NOT EXECUTABLE from the catalog": the endpoints work (200, valid PDF on the wire) but bin/brevo decodes every body as text, so the PDF bytes are lost and `--out` writes a JSON wrapper. Executor defect, outside this file. Also documented: drafts return 400 `invalid_campaign_action` (re-checked on draft 45).
- **send_test_email** -> status `captured`: no read in the catalog shows a campaign test send; the false "remaining_email_pd went 300 -> 298" claim was removed. The 200 `result.email_sent` echo is the only signal.
- **list_campaigns**: `pageNumber` is required by the server (400 "missing pageNumber parameter" without it; the old note said defaults applied), now a required input. Items carry `name`, not `camp_name`. The default listing excludes archived campaigns (status=archive shows them).
- **get_campaign_count**: archived campaigns are not counted (0 while 5 are archived).
- **get_campaign**: subject is null on a fresh draft; status stays "Draft" for suspended/archived campaigns (campaign 7). Added output `archived`; notes point to list_campaigns for status.
- **get_social_share**: drafts return 400 "You cannot Share this campaign on social media." (draft 45).
- **validate_campaign**: is_valid is true with 0 recipients; a draft without subject returns 400 subject_field_empty (draft 45).
- **schedule_campaign / create_campaign / list_campaigns**: added a lifecycle note (draft -> validate -> schedule -> suspend -> mark_as_sent / archive; delete only drafts) and how to test schedule/resend without emailing anyone (an empty list you own).
- **update_settings**: all 13 inputs now required (omitted keys reset the setting) and the notes map each one to its get_campaign field. Replayed on draft 45 with all inputs -> 204, get_campaign showed every value.
- **delete_campaigns**: inputs say drafts only; notes say sent/suspended can only be archived, and to delete drafts in their own batch. Replayed on draft 45. Not re-tested: a mixed batch with a non-draft id (would have meant deleting campaign 7, refused).
- **list_recent_recipients**: returns `records:null` here even after update_recipients and schedules; documented as not a confirmation read.
- **get_editor_account**: notes warn the body holds sessionId, phone and email; use `.extracted` only.
- **update_recipients, resend_to_non_openers**: the example list id 4 is marked illustrative; use a list you own.
- 22 no-input reads lacked `inputs`: added an empty object schema.

Out of scope for this file: executor binary handling and its serialized/slow calls; account.get_header_info returning an auth_token and contacts.list_contact_activities needing an email in the URL (other areas).
