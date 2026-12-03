"""Merge the help-center feature buckets and the public API inventory into recon/feature-map.json.

Stdlib only. Run from anywhere:  python3 -I tools/recon/merge_feature_map.py
Reads   recon/help-center/features/*.json, recon/public-api/operations.jsonl
Writes  recon/feature-map.json, prints stats.
All judgment lives in the dict literals below; the code under them is mechanical.
"""
import collections
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FEATURES = os.path.join(ROOT, "recon", "help-center", "features")
OPS = os.path.join(ROOT, "recon", "public-api", "operations.jsonl")
OUT = os.path.join(ROOT, "recon", "feature-map.json")

# ---------------------------------------------------------------- judgment ---

# Canonical area list (output order before priority sort).
CANONICAL_AREAS = [
    "Contacts", "Email campaigns", "Email templates", "Email design editor", "Automations",
    "Forms", "Landing pages", "SMS campaigns", "WhatsApp", "Push & pop-ups", "Transactional",
    "Deliverability", "Sales CRM", "Conversations", "Meetings", "Phone", "Ecommerce", "Loyalty",
    "Wallet", "Payments", "Analytics", "Customer Data Platform", "Ad Studio", "Social media", "Integrations",
    "Account & settings", "Users, keys & security", "Billing & plans", "Enterprise admin",
    "Agency partner program",
]

# Bucket area spelling -> canonical area.
AREA_ALIASES = {
    "Account and settings": "Account & settings",  # bucket-3 spelling
    "Campaigns": "Account & settings",              # bucket-1 'Campaigns > Tags' = the global tag manager
    "Commerce": "Ecommerce",
}

# (canonical area, capability) -> other canonical area. Splits security/keys/users out of settings.
CAPABILITY_AREA = {
    ("Account & settings", c): "Users, keys & security"
    for c in ("API keys", "SMTP keys", "Authorized IPs", "Security", "Users and permissions",
              "User roles", "Partner user access")
}
CAPABILITY_AREA[("Account & settings", "Canva integration")] = "Integrations"

# (final area, capability) -> canonical capability name (near-identical names across buckets).
CAPABILITY_ALIASES = {
    ("Contacts", "Contact import updates"): "Contact import",
    ("Contacts", "Lists"): "Lists and folders",
    ("Contacts", "Contact listing"): "Contact directory",
    ("Contacts", "Filters and bulk edits"): "Bulk contact actions",
    ("Automations", "Automation workflows"): "Workflows",
    ("Automations", "Event logs"): "Logs",
    ("Email templates", "Templates"): "Manage templates",
    ("Account & settings", "Account closure"): "Account lifecycle",
}

# Same action described twice under different capabilities or wording: duplicate id -> kept id.
# Picked by hand from a token-overlap scan of cross-bucket pairs; only pairs with the same verb, object and
# scope. Pairs that differ only in wording inside one (area, capability) are caught by the name dedupe instead.
MANUAL_MERGES = {
    "account_settings.api_keys.create_an_mcp_server_api_key": "account_settings.ai_assistant_and_mcp.create_an_mcp_server_api_key",
    "account_settings.api_keys.generate_api_key": "account_settings.api_keys.create_an_api_key",
    "account_settings.account_closure.permanently_close_the_brevo_account": "account_settings.account_lifecycle.close_account",
    "account_and_settings.general.download_an_export_file_from_notifications": "account_and_settings.notifications.download_export_file_from_notifications",
    "account_and_settings.general.view_the_home_dashboard": "account_settings.profile_and_preferences.view_the_home_page_dashboard",
    "account_and_settings.general.submit_a_support_ticket": "account_settings.support.open_a_support_ticket",
    "automations.ecommerce_automations.configure_price_drop_trigger": "automations.triggers.configure_price_drop_trigger_minimum_price_drop_audience_product_filters",
    "automations.automation_workflows.create_an_automation_workflow": "automations.workflows.create_an_automation",
    "automations.automation_workflows.activate_an_automation_workflow": "automations.workflows.activate_automation",
    "automations.automation_workflows.view_automation_statistics_and_logs": "automations.workflows.view_automation_statistics",
    "automations.workflows.test_automation_messages": "automations.testing.test_messages_of_automation_with_test_contact",
    "automations.workflows.add_exit_conditions_to_a_workflow": "automations.entry_and_exit_settings.add_exit_condition",
    "automations.workflows.add_a_form_submitted_trigger_to_an_automation": "automations.triggers.add_trigger_form_submitted",
    "automations.event_logs.view_event_logs": "automations.logs.view_and_filter_event_logs",
    "analytics.conversions.set_custom_attribution_windows": "analytics.conversions.set_custom_attribution_windows_per_channel",
    "analytics.conversions.view_a_conversion_metric_s_advanced_statistics": "analytics.conversions.view_advanced_statistics_of_conversion_metric",
    "commerce.ecommerce_dashboard.view_product_demand_report": "commerce.product_demand.view_product_demand_report_for_back_in_stock_alerts",
    "commerce.ecommerce_dashboard.view_the_ecommerce_analytics_dashboard": "commerce.ecommerce_dashboard.view_ecommerce_dashboard",
    "contacts.contact_settings.delete_calculated_value": "contacts.contact_attributes.delete_calculated_value",
    "contacts.contact_settings.list_calculated_values": "contacts.contact_attributes.list_calculated_values",
    "contacts.contact_listing.edit_listing_columns": "contacts.contact_directory.customize_and_reorder_attribute_columns_on_contacts_page",
    "contacts.contact_details.create_contact_transaction": "contacts.contact_directory.create_transaction_for_contact_manually",
    "contacts.contact_details.edit_contact_consent_groups": "contacts.subscription_status_and_blocklist.edit_contact_s_consent_groups",
    "contacts.attributes.create_contact_attribute": "contacts.contact_attributes.create_custom_contact_attribute",
    "contacts.whatsapp_and_sms_contact_data.copy_sms_numbers_to_the_whatsapp_attribute_for_selected_contacts": "contacts.bulk_actions.copy_sms_to_whatsapp",
    "email_campaigns.schedule_and_send.send_a_campaign_at_best_time": "email_campaigns.scheduling.schedule_send_at_best_time",
    "email_campaigns.share_and_export_a_campaign.view_the_html_code_of_an_email": "email_campaigns.email_content.view_campaign_html",
    "email_templates.templates.edit_an_email_template": "email_templates.manage_templates.edit_a_template",
    "email_templates.templates.save_and_activate_an_email_template": "email_templates.manage_templates.save_and_activate_a_template",
    "forms.sign_up_forms.add_a_pixel_tracking_consent_checkbox_to_a_form": "forms.form_fields.add_pixel_tracking_checkbox",
    "forms.sign_up_forms.get_a_sign_up_form_s_embed_code": "forms.sign_up_forms.copy_a_sign_up_form_embed_code",
    "sales_crm.contact_activities.delete_note": "sales_crm.notes.delete_note",
    "sales_crm.contact_activities.edit_note": "sales_crm.notes.edit_note",
    "sales_crm.deals.view_deal_details": "sales_crm.deals.view_deal_details_page",
    "transactional.transactional_settings.view_blocked_or_unsubscribed_transactional_contacts": "transactional.blocked_contacts_and_unsubscriptions.view_contacts_blocked_or_unsubscribed_from_transactional_emails",
    # Critic pass 2026-12-02: same screen described by two buckets.
    # Global tag manager (https://app.brevo.com/global/tags), hc:31940539754514 vs hc:4593649769490.
    "automations.tags.create_tag": "account_and_settings.tags.create_a_tag",
    "automations.tags.edit_tag_name_group_color": "account_and_settings.tags.edit_a_tag",
    "automations.tags.delete_tag": "account_and_settings.tags.delete_a_tag",
    "automations.tags.reorder_tags_or_move_tag_into_tag_group": "account_and_settings.tags.reorder_tags",
    "automations.tags.create_tag_group": "account_and_settings.tags.create_a_tag_group",
    "automations.tags.delete_tag_group_with_or_without_its_tags": "account_and_settings.tags.delete_a_tag_group",
    "automations.tags.assign_tags_to_automation": "account_and_settings.tags.assign_tags_to_an_automation",
    "automations.tags.remove_tag_from_automation": "account_and_settings.tags.remove_a_tag_from_a_campaign_or_automation",
    "automations.tags.filter_automations_by_tags": "account_and_settings.tags.filter_automations_by_tags",
    "campaigns.tags.remove_tag_from_campaign": "account_and_settings.tags.remove_a_tag_from_a_campaign_or_automation",
    # Shared views for contacts, deals and companies, hc:25889576395922 vs hc:32896470268050 (same article text).
    "sales_crm.views.create_view_for_contacts_deals_or_companies": "contacts.views.create_view",
    "sales_crm.views.save_changes_to_view_filters_columns_sorting": "contacts.views.save_view",
    "sales_crm.views.save_customized_view_as_new_view": "contacts.views.save_view",
    "sales_crm.views.open_or_close_view_tab": "contacts.views.toggle_view_tab",
    "sales_crm.views.rename_view": "contacts.views.rename_view",
    "sales_crm.views.delete_view": "contacts.views.delete_view",
    "email_campaigns.templates.create_email_template": "email_templates.manage_templates.create_an_email_template",
    "automations.sharing.share_automation_with_other_sub_organizations": "enterprise_admin.sharing_across_sub_organizations.share_an_automation_with_sub_organizations",
    "contacts.contact_settings.create_calculated_value_ai": "contacts.contact_attributes.create_calculated_value_with_ai_or_from_template",
    "contacts.contact_settings.create_calculated_value_template": "contacts.contact_attributes.create_calculated_value_with_ai_or_from_template",
    "customer_data_platform.scores_and_visible_attributes.change_a_score_s_calculation_window": "contacts.contact_attributes.change_calculation_window_of_score",
    # Data import sources (app-store/manage-integrations > Create source), hc:32889079225234 vs hc:32516224854802.
    "integrations.data_import_connectors.connect_an_ftp_server_or_database_source": "customer_data_platform.data_import_connectors.set_up_a_data_source_integration",
    "integrations.data_import_connectors.create_a_data_import_source": "customer_data_platform.data_import_connectors.create_an_import_source",
    "integrations.data_import_connectors.trigger_a_manual_import_of_a_data_source": "customer_data_platform.data_import_connectors.trigger_an_import_manually",
    "integrations.data_import_connectors.view_data_import_alerts_and_download_error_reports": "customer_data_platform.data_import_connectors.view_import_alerts_and_download_error_reports",
    "integrations.data_import_connectors.delete_a_data_import_source": "customer_data_platform.data_import_connectors.delete_an_import_source",
    "sales_crm.contact_activities.pin_note": "sales_crm.notes.pin_or_unpin_note",
    "account_and_settings.general.view_billing_history_and_invoices": "billing_plans.invoices.list_invoices_billing_history",
    "account_and_settings.general.view_notifications_and_all_activity": "account_settings.notifications.view_in_app_notifications",
    "integrations.ecommerce_plugins.enable_product_alerts": "integrations.store_plugin_settings.enable_back_in_stock_product_alerts_on_a_store",
}

# Critic pass: kind fixes keyed by FINAL id (applied after merging and after the API-only append).
# Appended API actions get their kind from the HTTP method, which mislabels sends, money and security calls.
KIND_OVERRIDES = {
    **{i: "sends_messages" for i in (
        "transactional.transactional_email.api_send_transac_email",            # POST /smtp/email
        "transactional.transactional_sms.api_send_transac_sms",                # POST /transactionalSMS/sms
        "transactional.transactional_sms.api_send_async_transactional_sms",    # POST /transactionalSMS/send
        "email_templates.manage_templates.api_send_test_template",             # POST /smtp/templates/{id}/sendTest
        "whatsapp.transactional_whatsapp.api_send_whatsapp_message",           # POST /whatsapp/sendMessage
        "conversations.conversations_api.api_send_an_automated_message_to_a_visitor",  # POST /conversations/pushedMessages
        "contacts.contacts_api.api_create_doi_contact",                         # sends the double opt-in email
        "automations.workflows.save_and_activate_a_workflow",                   # same as activate_automation (already sends_messages)
        "enterprise_admin.sharing_across_sub_organizations.activate_a_received_shared_automation",
        "deliverability.paused_campaigns.resume_campaigns",                     # resumes sending
        "deliverability.deliverability_center.contact_deliverability_specialists",  # message to Brevo staff
        "deliverability.dedicated_ips.request_warmup_restart",                  # message to Brevo staff
    )},
    **{i: "account_security" for i in (
        "account_settings.api_keys.delete_an_api_key",
        "account_settings.smtp_keys.delete_an_smtp_key",
        "account_settings.user_roles.delete_a_user_role",
        "account_settings.users_and_permissions.delete_a_rejected_user",
        "enterprise_admin.master_account_api.api_generate_sso_token_to_access_admin_account",
        "enterprise_admin.master_account_api.api_create_an_api_key_for_a_sub_account",
    )},
    "enterprise_admin.master_account_api.api_update_sub_accounts_plan": "billing",
    "transactional.transactional_email.api_delete_hardbounces": "destructive",  # POST that deletes
}

# Critic pass: public_api replacements keyed by FINAL id (applied before the API-only append, so an
# operation removed here gets its own appended action).
API_OVERRIDES = {
    # createProductAlert subscribes one contact to a product alert; it does not switch on the store widget.
    "integrations.store_plugin_settings.enable_back_in_stock_product_alerts_on_a_store": [],
    # activateTheECommerceApp moved to critic action ecommerce.ecommerce_settings.activate_ecommerce_app.
    "integrations.ecommerce_plugins.activate_shopware_ecommerce_dashboard": [],
    # The API's "Create and Send a WhatsApp campaign" takes scheduledAt, i.e. it also schedules.
    "whatsapp.whatsapp_campaigns.schedule_a_whatsapp_campaign": ["createWhatsAppCampaign"],
}

# Source prefixes: hc:<article id>, oas:<operationId>, url:<public page fetched with GET>,
# str:<literal seen in a downloaded bundle, listed in recon/app-surface/endpoint-strings.tsv>.
SOURCE_PREFIXES = ("hc:", "oas:", "url:", "str:")

KINDS = ["billing", "account_security", "sends_messages", "destructive", "integration", "write", "read"]  # merge precedence, first wins

PLAN_ALIASES = {
    "Sales Essentials package": "Sales Essentials", "Sales Essential": "Sales Essentials",
    "Sales Advanced package": "Sales Advanced",
}
PLANS = {"no", "unknown", "legacy Free", "Starter", "Standard", "Professional", "Enterprise",
         "Sales Essentials", "Sales Advanced", "Ad Studio plan (billed separately)"}
FREE_PLANS = {"no", "unknown"}  # 'unknown' = no gate named in the article; counted as free unless AREA_GATE says otherwise

# Gate used for priority when an action says 'unknown'. Source: freePlanLimits in
# recon/constraints-and-prior-art.md (https://www.brevo.com/pricing/see-all-features/). Not written into plan_gated.
AREA_GATE = {
    "Landing pages": "Standard", "WhatsApp": "Professional", "Wallet": "Enterprise", "Loyalty": "Enterprise",
    "Enterprise admin": "Enterprise", "Push & pop-ups": "Starter", "Phone": "Sales Advanced",
    "Customer Data Platform": "Enterprise", "Ad Studio": "Ad Studio plan (billed separately)",
}

# Public API tag -> (area, capability, plan_gated) for operations no help-center action references.
TAG_AREA = {
    "Account": ("Account & settings", "Account", "unknown"),
    "Master account": ("Enterprise admin", "Master account API", "Enterprise"),
    "User": ("Users, keys & security", "Users and permissions", "unknown"),
    "Senders": ("Deliverability", "Senders", "unknown"),
    "Domains": ("Deliverability", "Domains", "unknown"),
    "Webhooks": ("Integrations", "Webhooks", "unknown"),
    "External Feeds": ("Account & settings", "Data feeds", "unknown"),
    "Process": ("Contacts", "Background processes", "unknown"),
    "Contacts": ("Contacts", "Contacts API", "unknown"),
    "ConsentGroups": ("Contacts", "Consent groups", "unknown"),
    "Custom Objects": ("Contacts", "Custom objects", "Enterprise"),
    "Event": ("Automations", "Events", "unknown"),
    "Automation": ("Automations", "Workflows", "unknown"),
    "Email Campaigns": ("Email campaigns", "Create and configure", "unknown"),
    "SMS Campaigns": ("SMS campaigns", "SMS campaigns", "unknown"),
    "WhatsApp Campaigns": ("WhatsApp", "WhatsApp campaigns", "Professional"),
    "Transactional WhatsApp": ("WhatsApp", "Transactional WhatsApp", "Professional"),
    "Transactional emails": ("Transactional", "Transactional email", "unknown"),
    "Inbound Parsing": ("Transactional", "Inbound parsing", "unknown"),
    "Transactional SMS": ("Transactional", "Transactional SMS", "unknown"),
    "SMS Templates": ("Transactional", "Transactional SMS", "unknown"),
    "Deals": ("Sales CRM", "Deals", "unknown"), "deals": ("Sales CRM", "Sales data customization", "unknown"),
    "Companies": ("Sales CRM", "Companies", "unknown"), "companies": ("Sales CRM", "Sales data customization", "unknown"),
    "Tasks": ("Sales CRM", "Tasks", "unknown"), "Files": ("Sales CRM", "Files", "unknown"), "Notes": ("Sales CRM", "Notes", "unknown"),
    "Conversations": ("Conversations", "Conversations API", "unknown"),
    "Ecommerce": ("Ecommerce", "Products, categories and orders", "unknown"),
    "Coupons": ("Ecommerce", "Coupon collections", "Professional"),
    "Payments": ("Payments", "Payment requests", "unknown"),
    "Balance": ("Loyalty", "Balances", "Enterprise"), "Program": ("Loyalty", "Loyalty programs", "Enterprise"),
    "Reward": ("Loyalty", "Rewards", "Enterprise"), "Tier": ("Loyalty", "Tiers", "Enterprise"),
    "Wallet": ("Wallet", "Wallet passes", "Enterprise"),
}
# Path prefix overrides (checked first, longest prefix wins).
PATH_AREA = {
    "/smtp/templates": ("Email templates", "Manage templates", "unknown"),
    "/smtp/template/": ("Email templates", "Manage templates", "unknown"),
    "/smtp/blockedDomains": ("Transactional", "Transactional settings", "unknown"),
    "/organization/roles": ("Users, keys & security", "User roles", "Enterprise"),
    "/webhooks/export": ("Integrations", "Webhooks", "Enterprise"),
    "/ecommerce/attribution": ("Analytics", "Conversions", "unknown"),
}

# Priority rules, applied in order.
P2_KINDS = {"billing", "account_security"}
P2_AREAS = {"Billing & plans", "Enterprise admin", "Ad Studio", "Payments", "Agency partner program"}  # money, admin consoles, membership
# account closure, card termination, messages to Brevo staff, carrier/regulator submissions
P2_NAME = re.compile(r"close the brevo account|terminate a card|support ticket|\b(request|resubmit|complete missing)\b.*sender id", re.I)
P1_KINDS = {"sends_messages", "integration"}
P1_AREAS = {"Deliverability", "Integrations", "Users, keys & security"}  # DNS, verified senders, third-party accounts, secrets on screen
P1_NAME = re.compile(r"\b(send|resend|publish|schedule|launch)\b", re.I)

STOP = {"a", "an", "the", "to", "of", "for", "in", "on", "your", "or", "and", "with", "from", "by", "as", "its", "it", "into", "at"}

# ------------------------------------------------------------------- code ---


def norm_name(s):
    s = re.sub(r"\(.*?\)", " ", s.lower())
    toks = [t for t in re.sub(r"[^a-z0-9]+", " ", s).split() if t not in STOP]
    return " ".join(t[:-1] if len(t) > 3 and t.endswith("s") else t for t in toks)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def snake(op_id):
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", "_", op_id).lower()


def effective_gate(area, a):
    return AREA_GATE.get(area, "unknown") if a["plan_gated"] == "unknown" else a["plan_gated"]


def priority(area, a):
    if a["kind"] in P2_KINDS or area in P2_AREAS or P2_NAME.search(a["name"]) or effective_gate(area, a) not in FREE_PLANS:
        return "P2"
    if a["kind"] in P1_KINDS or area in P1_AREAS or P1_NAME.search(a["name"]):
        return "P1"
    return "P0"


def merge_into(keep, dup, stats):
    for f in ("public_api", "sources"):
        keep[f] += [x for x in dup[f] if x not in keep[f]]
    if dup["ui_hint"] and dup["ui_hint"] not in keep["ui_hint"]:
        keep["ui_hint"] = (keep["ui_hint"] + " || " + dup["ui_hint"]).strip(" |")
    keep["kind"] = min(keep["kind"], dup["kind"], key=KINDS.index)
    if keep["plan_gated"] == "unknown":
        keep["plan_gated"] = dup["plan_gated"]
    elif dup["plan_gated"] not in ("unknown", keep["plan_gated"]):
        stats["planConflicts"].append(f'{keep["id"]}: {keep["plan_gated"]} vs {dup["plan_gated"]}')


def main():
    ops = [json.loads(l) for l in open(OPS, encoding="utf-8")]
    op_by_id = {o["operationId"]: o for o in ops if o["operationId"]}
    files = sorted(glob.glob(os.path.join(FEATURES, "*.json")))
    errors, stats = [], {"planConflicts": []}
    actions, by_id, by_name = [], {}, {}  # actions: list of (area, capability, action)
    merged_id = merged_name = raw = critic = 0
    raw_ids = set()

    entries = []
    for path in files:
        for area_obj in json.load(open(path, encoding="utf-8")):
            area0 = AREA_ALIASES.get(area_obj["area"], area_obj["area"])
            for cap_obj in area_obj["capabilities"]:
                area = CAPABILITY_AREA.get((area0, cap_obj["capability"]), area0)
                cap = CAPABILITY_ALIASES.get((area, cap_obj["capability"]), cap_obj["capability"])
                if area not in CANONICAL_AREAS:
                    errors.append(f"{path}: unknown area {area_obj['area']!r}")
                entries += [(path, area, cap, a) for a in cap_obj["actions"]]
    # MANUAL_MERGES duplicates go last so the kept copy decides placement (stable sort keeps file order otherwise).
    for path, area, cap, a in sorted(entries, key=lambda e: e[3]["id"] in MANUAL_MERGES):
        raw += 1
        raw_ids.add(a["id"])
        a = dict(a, public_api=list(a["public_api"]), sources=list(a["sources"]))
        a["plan_gated"] = PLAN_ALIASES.get(a["plan_gated"], a["plan_gated"])
        a["id"] = MANUAL_MERGES.get(a["id"], a["id"])
        if a["kind"] not in KINDS:
            errors.append(f"{a['id']}: bad kind {a['kind']!r}")
        if a["plan_gated"] not in PLANS:
            errors.append(f"{a['id']}: bad plan_gated {a['plan_gated']!r}")
        errors += [f"{a['id']}: unknown operationId {p}" for p in a["public_api"] if p not in op_by_id]
        errors += [f"{a['id']}: bad source {s}" for s in a["sources"] if not s.startswith(SOURCE_PREFIXES)]
        critic += path.endswith("critic-additions.json")
        key = (area, cap, norm_name(a["name"]))
        if a["id"] in by_id:
            merge_into(by_id[a["id"]], a, stats); merged_id += 1
        elif key in by_name:
            merge_into(by_name[key], a, stats); merged_name += 1
        else:
            by_id[a["id"]] = by_name[key] = a
            actions.append((area, cap, a))

    errors += [f"MANUAL_MERGES id not in buckets: {i}" for kv in MANUAL_MERGES.items() for i in kv if i not in raw_ids]
    for i, ops_ in API_OVERRIDES.items():
        if i not in by_id:
            errors.append(f"API_OVERRIDES id not found: {i}")
        else:
            errors += [f"{i}: unknown operationId {p}" for p in ops_ if p not in op_by_id]
            by_id[i]["public_api"] = list(ops_)

    # Append one action per public operation that no help-center action references.
    referenced = {p for _, _, a in actions for p in a["public_api"]}
    appended = 0
    for o in ops:
        if o["operationId"] in referenced:
            continue
        ref = o["operationId"] or f'{o["method"]} {o["path"]}'  # 2 spec operations have no operationId
        hit = [v for p, v in PATH_AREA.items() if o["path"].startswith(p)]
        area, cap, gate = hit[0] if hit else TAG_AREA[o["tags"][0]]
        a = {
            "id": f"{slug(area)}.{slug(cap)}.api_{snake(o['operationId']) if o['operationId'] else slug(ref)}",
            "name": o["summary"],
            "kind": {"GET": "read", "DELETE": "destructive"}.get(o["method"], "write"),
            "public_api": [o["operationId"]] if o["operationId"] else [],
            "ui_hint": f'(no help-center article; public API only: {o["method"]} {o["path"]})',
            "plan_gated": gate,
            "sources": [f"oas:{ref}"],
        }
        if a["id"] in by_id:
            errors.append(f"appended id collision {a['id']}")
        by_id[a["id"]] = a
        actions.append((area, cap, a))
        appended += 1

    for i, k in KIND_OVERRIDES.items():
        if i not in by_id or k not in KINDS:
            errors.append(f"KIND_OVERRIDES bad entry: {i} -> {k}")
        else:
            by_id[i]["kind"] = k

    if errors:
        sys.exit("ERRORS:\n" + "\n".join(errors))

    # Self-check: unique ids, every public operation covered, enums valid.
    ids = [a["id"] for _, _, a in actions]
    assert len(ids) == len(set(ids)), "duplicate ids"
    covered = {p for _, _, a in actions for p in a["public_api"]} | {s[4:] for _, _, a in actions for s in a["sources"] if s.startswith("oas:")}
    assert all((o["operationId"] or f'{o["method"]} {o["path"]}') in covered for o in ops), "uncovered operation"

    # Build output.
    tree = collections.OrderedDict((ar, collections.OrderedDict()) for ar in CANONICAL_AREAS)
    by_area = {}
    for area, cap, a in actions:
        a["priority"] = priority(area, a)
        tree[area].setdefault(cap, []).append({k: a[k] for k in ("id", "name", "kind", "public_api", "ui_hint", "plan_gated", "sources", "priority")})
        s = by_area.setdefault(area, collections.Counter())
        s["actions"] += 1; s[a["priority"]] += 1
        s["withPublicApi"] += bool(a["public_api"])
        s["apiOnly"] += a["sources"][0].startswith("oas:")
        s["planGated"] += effective_gate(area, a) not in FREE_PLANS
    for area, s in by_area.items():
        s["capabilities"] = len(tree[area])
        s["priority"] = max(("P0", "P1", "P2"), key=lambda p: (s[p], -int(p[1])))  # majority, ties to the lower number
    order = sorted((ar for ar in CANONICAL_AREAS if tree[ar]), key=lambda ar: (by_area[ar]["priority"], -by_area[ar]["actions"]))

    allx = [a for _, _, a in actions]
    pri = collections.Counter(a["priority"] for a in allx)
    out_stats = {
        "inputs": [os.path.relpath(p, ROOT) for p in files] + [os.path.relpath(OPS, ROOT)],
        "rawHelpCenterActions": raw, "mergedById": merged_id, "mergedByAreaCapabilityName": merged_name,
        "helpCenterActions": len(allx) - appended, "apiOnlyActionsAppended": appended,
        "actions": len(allx), "areas": len(order), "capabilities": sum(len(tree[ar]) for ar in order),
        "withPublicApi": sum(bool(a["public_api"]) for a in allx),
        "uiOnly": sum(not a["public_api"] and not a["sources"][0].startswith("oas:") for a in allx),
        "planGated": sum(s["planGated"] for s in by_area.values()),
        "publicOperations": len(ops), "publicOperationsReferencedByHelpCenter": len(ops) - appended,
        "byPriority": dict(sorted(pri.items())),
        "byKind": dict(collections.Counter(a["kind"] for a in allx).most_common()),
        "byPlanGated": dict(collections.Counter(a["plan_gated"] for a in allx).most_common()),
        "byArea": {ar: dict(by_area[ar]) for ar in order},
        "planConflicts": stats["planConflicts"],
        "rules": "priority: P2 if kind in billing/account_security, area in Billing & plans/Enterprise admin/Ad Studio/Payments/"
                 "Agency partner program, account closure/card termination/support ticket/Sender ID registration, or a paid gate (plan_gated, or AREA_GATE when unknown); "
                 "else P1 if kind sends_messages/integration, area Deliverability/Integrations/Users, keys & security, or name says send/resend/publish/"
                 "schedule/launch; else P0. plan_gated 'unknown' means the article names no gate. "
                 "sources: hc:<id> = help.brevo.com/hc/en-us/articles/<id>; oas:<operationId> = api.brevo.com/v3/swagger_definition_v3.yml; "
                 "url:<page> = public page fetched by GET; str:<literal> = string in a public app bundle (recon/app-surface/endpoint-strings.tsv). "
                 "KIND_OVERRIDES / API_OVERRIDES in merge_feature_map.py are critic-pass corrections.",
        "criticAdditionsRaw": critic,
    }
    doc = {"stats": out_stats, "areas": [
        {"area": ar, "capabilities": [{"capability": c, "actions": acts} for c, acts in tree[ar].items()]} for ar in order]}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=1, ensure_ascii=False)
        fh.write("\n")

    print(json.dumps({k: v for k, v in out_stats.items() if k not in ("byArea", "rules", "inputs")}, indent=1))
    print(f"{'area':26} pri  acts caps api  apiOnly gated  P0  P1  P2")
    for ar in order:
        s = by_area[ar]
        print(f"{ar:26} {s['priority']}  {s['actions']:4} {s['capabilities']:4} {s['withPublicApi']:4} {s['apiOnly']:7} {s['planGated']:5} {s['P0']:3} {s['P1']:3} {s['P2']:3}")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
