# Templates, media and brand (templates_content)

Catalog: catalog/private/templates_content.json, 93 records (71 replayed, 1 captured, 21 inferred). Account is on the Free plan.

## Hosts
- unified-templates.brevo.com: template create/update/get, shared-template import
- email-campaigns-backend.brevo.com/email-template/api: list, activate/deactivate, duplicate, delete, share link, summary
- editor-api.brevo.com: HTML store, D&D design (newsletters/{id}), preview, inbox preview, send test, fonts, blocks/saved sections, gallery designs
- folder-engine.brevo.com (folders), tag-engine.brevo.com (tags), content-library-api.brevo.com (media; origin content-library.brevo.com)
- branding-api.brevo.com (brand kit), marketing-common-api.brevo.com (UTM), marketing-campaign-api.brevo.com (gallery), external-feeds-api.brevo.com (feeds)

## Coverage
- Templates: list/search, create, rename/update, get, HTML save, D&D design get/save (autosave), duplicate, activate/deactivate, delete (bulk via ?template_ids=1,2), preview, inbox previews, test send to the owner, share link plus import from share token, save design as template, gallery templates.
- Media: list, folders (create/rename/delete), upload, import from URL, rename/move, delete, space usage, settings, Pexels stock search, AI image generate/edit.
- Brand kit: get/save brand, website, social icons, Google fonts, custom fonts (parse CSS, add, delete).
- UTM: get settings, toggle tracking, edit standard parameters.

## Plan-gated (inferred, not executed)
- Template folders (create, link, unlink): needs an upgrade. Endpoints come from the app JS; the create URL is a guess.
- Tags (create, rename, delete, sort, move, assign): Professional per the help center. The UI only shows "Upgrade plan".
- Template AI translation: upgrade dialog. The URL is a guess.
- Custom UTM parameters: upgrade dialog.
- Data feeds (all CRUD and preview): Enterprise. external-feeds-api answers 403 "only available to customers with an Enterprise plan". get_feeds_permission works.

## Not executed / limits
- No Upgrade buttons, no "Save and apply" of the brand to campaigns, no edits to the test-email list.
- "Fetch brand from website" is no longer offered once a brand exists, so that call was not seen.
- upload_media_file stays "captured": bin/brevo builds the multipart Blob without a MIME type, and the API answers 400 (mime). The same request from the tab with Blob type image/png returned 200. This needs a type on the executor's files map.

## Surprises
- list_templates returns 400 without page_number and paging_limit.
- save_brand font role must be "headings" or "paragraph".
- get_template_tags entity_ids must be strings.
- Pexels per_page returns 400 for 5 or 10 and 200 for 20 or 40.
- update_utm_parameter rejects a parameter whose values are all empty, so the earlier values cannot be cleared through the API.
- Media rename responses always report folderPath "/". In the move UI, a stale newName undoes an earlier rename.
- The template share token changes on every call.
- Default templates 1 to 4 are created lazily on first list.
- Inbox preview works on Free even though the status flag says false.
- The D&D editor autosaves (PUT newsletters/{id}?source=reactDnD) right after it loads. design.content is null until then.
- The same id space is used for campaigns and templates in editor-api (/campaign/{id}, /newsletters/{id}).
- Media space usage did not drop after deletes.
- Cloudflare "Um momento" (429) appeared twice after direct gotos to the editor. Both cleared on their own after a short wait, with no interaction.

## Left behind (could not be removed or cleaned only partially)
- UTM: utm_content templateValue "[TEMPLATE_ID]" and utm_term campaignValue "zz-agent", both disabled. Tracking is off.
- Brand reset to empty colors, logo, links and fonts. The "fetched" flag stays true.
- Two test emails in the owner's inbox (UI send and replay).
- All zz-agent-templates_content-* templates, media files/folders and fonts were deleted (checked by search after deleting).

## Repairs (2026-12-03, after the fresh-agent verification)
Inputs: the one `fail` in verification/templates_content.early.jsonl (no templates_content.jsonl yet) and the 14 usability notes of the verifier. No UI pass was needed; every change was replayed with bin/brevo and new zz-agent-templates_content-fix* objects, all deleted afterwards.
- upload_media_file: still broken. The executor sends the file part with no MIME type and the endpoint answers 400; notes now start with "NOT EXECUTABLE from the catalog" and point to import_media_file_from_url. Status stays captured.
- create_template: removed the ignored `content` input (literal "" kept in the body). sender_id must be a number: replay with 1 -> 201 (id 48), with "1" -> 400 "cannot unmarshal string into sender_id int64". Inputs now say to convert list_senders' string unique_id. The pointers to templates_content.list_senders / list_profile_forms are valid (both records exist), now with output names.
- update_template: same sender_id and pointer fixes; replayed on template 48 (rename + preview) and confirmed with get_template.
- get_template: notes explain the ~4 KB `preheader` padding (confirmed 3915 chars for preview "pv") and how to filter it.
- list_templates: notes say created_at/last_modified are UTC+1 without timezone (created 01:59:52 when UTC was 01:00).
- send_test_template: notes say how to confirm delivery (api.get_email_event_report).
- set_brand_website: side effect documented and confirmed (https://example.com -> branding.name Example, domain https://example.com; "" clears both). get_brand gains brand_name and domain outputs.
- set_google_fonts / delete_web_font / list_web_fonts: Google fonts have id null; removal only through set_google_fonts (confirmed: Lora added, then {fonts:[]} removed it).
- list_media_files: the verifier thought the leading slash had to be stripped; both forms return the same files (checked), so the input description now says so. rename_media_file no longer exposes the misleading folderPath output.
- get_media_space_usage: description says not to use it to confirm deletions.
- get_inbox_preview_status / generate_inbox_previews / get_inbox_previews: notes give a done signal (client list stops growing) and say the status flag is not a gate.
- get_utm_settings: notes about the observed hang and retrying.
- list_tags, list_template_folders, get_template_folder_assignment: notes say Free-plan results are always empty, so no outputs are mapped.
- search_stock_images: notes say to use --full / --out for the big response.
