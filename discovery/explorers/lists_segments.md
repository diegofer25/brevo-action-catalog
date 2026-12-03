# Lists, folders and segments: explorer notes

Catalog: catalog/private/lists_segments.json, 52 actions (45 replayed, 4 captured, 3 inferred).
Session x-lists_segments; the recorder restarted mid-run (r4 -> r5), so my page id changed from r4p7 to r5p12.

## Covered
- List folders: list, create, rename, delete (with its lists), dependency check (contacts-api-v2 /lists/*).
- Static lists: list/search/sort/paginate, create, rename, duplicate (copies contacts), move to folder,
  delete, recalculate counts, grouped picker, lists+segments overview, contact count, list contacts.
- List membership (contacts-api /contact/backend/actions/list): ADD_TO_LIST, MOVE_TO_LIST,
  DELETE_FROM_LIST, DELETE_FROM_ALL_LIST. "Add to a new list" = lists/create + ADD_TO_LIST.
- Export the contacts of a list (contact/backend/actions/export); the CSV link shows up in notifications.
- Segments (segments-api /segment/*): list (category, search_text), create, rename, edit conditions,
  duplicate, move, delete, refresh/get counts, preview count. Segment folders: list, create, rename, delete.
  Editor helper reads: filter fields, event types, event property values, associations, owners, campaigns, settings.
- Legacy list settings on my.brevo.com: per-list campaign defaults (from name/reply-to/header/footer/description),
  "remove this list's contacts from other lists", "remove from this list contacts that are in other lists",
  list details.
- Unengaged contacts definition: read replayed; change/restore only inferred (see below).

## Not done, and why
- Split a segment into lists: plan-gated (Professional upsell dialog). Endpoint POST segments-api /segment/split
  comes from the JS bundle; body unknown -> inferred.
- Change / restore the unengaged contacts definition: observed, not executed. It is one account-wide setting that
  campaigns of other areas use. Endpoints (POST and PUT /segment/unengaged) come from the JS bundle -> inferred.
- "Import contacts into the list" (row menu) opens the contacts import flow: left to the contacts area.
- Segment templates (engaged, unengaged, new subscribers...) only prefill the editor; saving them is create_segment.

## Surprises
- The recorder did not log request bodies for contacts-api-v2 calls (fetch from an about:blank iframe). I read them
  with an in-page fetch/XHR wrapper on my own tab. Later calls on segments-api were logged normally.
- Legacy my.brevo.com POSTs need a per-page-load anti-CSRF JWT in the form field "token". It comes from JS globals in the
  page HTML (addListToken for lists/processrequest LISTNOTIFY; usersProcessRequestToken for users/processrequest
  DELUSEROTHER/DELUSERTHIS). The value changes on every load but is not tied to a list.
- bin/brevo cannot run my.brevo.com actions: its exec tab opens https://my.brevo.com/, which redirects to
  app.brevo.com, and the cross-origin fetch fails ("Failed to fetch"). Those 4 actions stay "captured"; each was
  replayed by an in-page fetch from a my.brevo.com/lists/settings page and the effect was checked.
  That one failing bin/brevo try left an extra exec tab on app.brevo.com, which I did not close because it is not my tab.
- DELETE_FROM_ALL_LIST: the UI sends every list id of the account in unlink_list_ids, including other agents' lists.
  The template takes all_list_ids as an input.
- /segment/paginated_count returns {cache_ready:false,count:0} until a /segment/query with the same fe_query
  has run, so count_list_contacts uses /segment/count.
- /segment/listing needs both page and limit (422 without them). Its search parameter is search_text, not search_key.
- Contact counts and list membership update asynchronously ("Process dispatched successfully"). Wait a few seconds.
- The Contacts page filter state is shared between tabs. Another agent's JOB_TITLE filter was active there, so I
  did my contact selections in the segment editor and list views instead.
- The export page's "Remember my preferences" PUT changes the shared export preferences. I turned it off for my
  export and then put the previous values back (saveExportSettings true, sendEmailNotification true).

## Left behind
- No folders, lists, segments, segment folders or contacts with the zz-agent-lists_segments- prefix remain. All
  were deleted through the catalog's delete actions, and the 3 test contacts through api.delete_contact.
- Two export CSVs (each with one zz-agent contact) are in Brevo export storage and notifications. There is no
  delete action for them.

## Repairs (2026-12-03)
Inputs: 4 "fail" lines in verification/lists_segments.early.jsonl (none in verification/lists_segments.jsonl) and the fresh
agent's usability notes. Fixtures (folder 42, lists 43/44, contacts 36/37, all zz-agent-lists_segments-fix*/fx*) were deleted
afterwards with lists_segments.delete_folder and api.delete_contact.

- Legacy my.brevo.com actions now run from bin/brevo: request.origin is a my.brevo.com page URL, which the executor now
  accepts. Replayed through bin/brevo with new values and confirmed:
  - get_list_details: returns campaign.0 (fromName, replyTo, header, footer, description) once set, so it is the JSON read
    that confirms update_list_settings. New named outputs: name, folder_id, campaign.
  - get_list_settings_page: the token provider. HTML; tokens are `var addListToken = '...'` and
    `var usersProcessRequestToken = '...'` (single quotes). Exact regex and a shell recipe are in its notes. 2 of ~8 calls
    returned another legacy page (contact attributes) without tokens while other agents used legacy pages: retry.
    The current campaign values are NOT in this HTML (filled by script), contrary to the old note.
  - update_list_settings: all form fields now required (the form overwrites every field), each input says where its
    current value comes from (get_list_details). Bad token = 200 {status:KO} with ok:true.
  - remove_list_contacts_from_other_lists / remove_contacts_in_other_lists_from_list: replayed with --yes on own lists,
    effect checked with api.get_contact_info listIds 8 s later.
- Usability notes fixed in records: count_list_contacts cache lag (description); async membership writes (add/move/remove,
  remove from all): no job id, wait 8-10 s, confirm with get_contact_info or list_list_contacts; export_list_contacts: no job
  id, notifications do not name the list, ids always required ([] with is_all_selected); list_lists: folder_id is now an
  integer like everywhere else, page explained (page index sent as offset), null data on no match in the description;
  segment folder ids flagged as 24-hex strings; dependency checks and event property values: only empty answers observed.
- recalculate_list_counts downgraded to "captured": its effect cannot be confirmed by any read.
- Not record defects, left as is: executor slowness with a shared browser, two verifiers sharing one prefix.
