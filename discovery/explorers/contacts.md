# Contacts explorer notes

## Repairs (2026-12-03)

Inputs: verification/contacts.early.jsonl (one fail: contacts.cancel_import) and the fresh agent's usability notes. All edits are in catalog/private/contacts.json.

Fixed and re-run with new values:
- contacts.get_attribute_settings_token: the documented regex expected double quotes; the page writes `var attributeSettingToken = '<jwt>';`. Notes now carry a working `--out` + `node -e` recipe for the token, TRANS_ATTRIBUTES and CALC_ATTRIBUTES, plus a warning that one load returned the list-settings page instead (retry). Checked end to end: created transactional attribute ZZ_AGENT_CONTACTS_TID (ID) with an extracted token, saw it in TRANS_ATTRIBUTES, deleted it with a fresh token, TRANS_ATTRIBUTES back to []. The token input of the 5 legacy writes now points to the recipe.
- contacts.assign_contact_owner: assignee_id is a string; "" clears the owner, null gives 400. The user id comes from account.get_header_info account.id. Re-run on new contacts 38/39 (assigned, then cleared on 38, read with get_contact assignTo).
- contacts.list_contact_timeline_filters: organization_id is account.get_header_info organization.mysql_id. Re-run OK.
- contacts.configure_listing_columns (was inferred, body unknown): captured in the UI (c162978). The body is `{attributes: {<column key>: {order, show, dataType}}}`, the whole visible set, not an array of keys. Added the read contacts.get_listing_columns (GET /contact/backend/settings/get-attributes). Replay put back the LANDLINE_NUMBER column removed in the UI, and get_listing_columns confirmed it. Both are now replayed.

Notes and kind fixes (template unchanged):
- contacts.export_contacts: kind write -> sends_messages (send_email_notification is always true, so each run emails the signed-in user).
- contacts.count_contacts: server-side count cache per query; use search/filter rows for a fresh number.
- contacts.validate_paste_import: rowCount includes the header line.
- contacts.upload_import_file, contacts.start_paste_import: no read can show the staged process.
- contacts.get_import_export_status, contacts.list_contact_visited_pages: only seen empty, so the non-empty shape is unchecked.
- Bulk actions (bulk_update_attribute, bulk_blocklist_contacts, bulk_add_contacts_to_lists, bulk_delete_contacts, assign_contact_owner): no job id is returned, so poll contacts.get_contact.
- contacts.list_contact_attributes: leaves out transactional attributes (read them from TRANS_ATTRIBUTES).
- contacts.get_contact_transactional_senders: can be slow (over 120 s) when the session is shared.

Still captured:
- contacts.cancel_import: returns 202 {} for any id, including ids that never existed, and no read lists staged imports. Its effect cannot be confirmed.

Cleanup: test contacts 38/39 deleted with contacts.bulk_delete_contacts (get_contact then returned 404). The transactional attribute was deleted. The column setting is back to its original state.
