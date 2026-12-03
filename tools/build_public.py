"""Public half of the catalog: one action per operation of Brevo's OpenAPI spec.

    uv run --with pyyaml python -I tools/build_public.py

Reads recon/public-api/raw/swagger_definition_v3.yml (re-download: see recon/public-api/SOURCE.txt)
and recon/public-api/operations.jsonl (operationIds backfilled from the docs site), writes
catalog/public/api.json. Inputs are path + query parameters plus one `body` object whose schema is
the operation's request body with $refs resolved, so nothing the spec allows is lost.
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "recon/public-api/raw/swagger_definition_v3.yml"
OPS = ROOT / "recon/public-api/operations.jsonl"
OUT = ROOT / "catalog/public/api.json"

# tag -> catalog area (same area names the private explorers use)
AREA = {
    "Contacts": "Contacts", "ConsentGroups": "Contacts", "Custom Objects": "Sales CRM",
    "Email Campaigns": "Email campaigns", "SMS Campaigns": "SMS, WhatsApp and push",
    "WhatsApp Campaigns": "SMS, WhatsApp and push", "SMS Templates": "SMS, WhatsApp and push",
    "Transactional emails": "Transactional email and developer settings",
    "Transactional SMS": "SMS, WhatsApp and push", "Transactional WhatsApp": "SMS, WhatsApp and push",
    "Webhooks": "Transactional email and developer settings", "Inbound Parsing": "Transactional email and developer settings",
    "Process": "Transactional email and developer settings", "Event": "Contacts",
    "Deals": "Sales CRM", "deals": "Sales CRM", "Companies": "Sales CRM", "companies": "Sales CRM",
    "Tasks": "Sales CRM", "Notes": "Sales CRM", "Files": "Sales CRM",
    "Conversations": "Conversations, meetings and phone", "Automation": "Automations",
    "Ecommerce": "Ecommerce, payments, loyalty, analytics", "Coupons": "Ecommerce, payments, loyalty, analytics",
    "Payments": "Ecommerce, payments, loyalty, analytics", "Wallet": "Ecommerce, payments, loyalty, analytics",
    "Balance": "Ecommerce, payments, loyalty, analytics", "Program": "Ecommerce, payments, loyalty, analytics",
    "Tier": "Ecommerce, payments, loyalty, analytics", "Reward": "Ecommerce, payments, loyalty, analytics",
    "External Feeds": "Templates, media and brand",
    "Account": "Account and settings", "User": "Account and settings", "Senders": "Account and settings",
    "Domains": "Account and settings", "Master account": "Account and settings",
}
# plan gates from the pricing matrix (recon/constraints-and-prior-art.md, section B(ii))
GATE = {
    "Master account": "plan-gated: Enterprise plan (sub-accounts)",
    "Balance": "plan-gated: Enterprise plan (loyalty)", "Program": "plan-gated: Enterprise plan (loyalty)",
    "Tier": "plan-gated: Enterprise plan (loyalty)", "Reward": "plan-gated: Enterprise plan (loyalty)", "Wallet": "plan-gated: Enterprise plan (wallet)",
    "WhatsApp Campaigns": "plan-gated: Professional plan + WhatsApp Business setup",
    "Transactional WhatsApp": "plan-gated: Professional plan + WhatsApp Business setup",
    "Inbound Parsing": "plan-gated: Professional plan", "Custom Objects": "plan-gated: Professional plan",
    # observed by the fresh-agent verification run on a Free account, 2026-12-02
    "External Feeds": "plan-gated: Enterprise plan (403 permission_denied on the Free plan, observed)",
    "ConsentGroups": "needs the consent-groups feature switched on (403 CONSENT_GROUP_NOT_ENABLED otherwise, observed)",
    "Ecommerce": "needs the eCommerce app activated in the account (403 otherwise, observed)",
}
# behaviour the spec does not tell, found by the fresh-agent verification runs (verification/public-*.jsonl)
QUIRKS = {
    "api.get_webhooks": "returns 400 document_not_found, not an empty list, when the account has no webhook of that type",
    "api.patch_crm_attributes_id": "{id} must be the attribute's internalName; the id returned by create answers 404 here (delete accepts it)",
    "api.update_campaign_status": "a draft campaign rejects archive and suspended (400 invalid status for draft campaign); replicate works on drafts",
    "api.update_sms_campaign_status": "a draft campaign rejects archive and suspended (400 invalid status for draft campaign)",
    "api.post_preview_smtp_email_templates": "a template that uses contact.* attributes needs body.email of an existing contact (400 Contact not found otherwise)",
    "api.get_all_deals": "observed 400 'Invalid owner attribute' on an account whose CRM owner attribute was never initialised",
    "api.get_all_tasks": "observed 400 'Invalid owner attribute' on an account whose CRM owner attribute was never initialised",
    "api.import_companies_creation_and_updation": "mapping keys: link_entities, unlink_entities, update_existing_records, unset_empty_attributes (booleans); the response key is process_id",
    "api.import_deals_creation_and_updation": "mapping keys: link_entities, unlink_entities, update_existing_records, unset_empty_attributes (booleans); the response key is process_id; confirm with the private crm.list_deals when api.get_all_deals fails",
    "api.download_a_file": "through this executor the response is the file content itself, not a temporary URL",
    "api.get_l_p_list": "answers 200 with no items while the Loyalty app is inactive; writes answer 401 'Loyalty application is inactive'",
}
# response fields the spec names differently or leaves out (same source)
OUTPUT_FIX = {
    "api.import_companies_creation_and_updation": {"process_id": "process_id"},
    "api.import_deals_creation_and_updation": {"process_id": "process_id"},
    "api.create_a_company_deal_attribute": {"id": "id", "internalName": "internalName"},
}
SENDS = re.compile(r"/smtp/email$|sendNow|sendTest|/sendReport|/transactionalSMS/sms|/whatsapp/sendMessage|/payments/requests$|/conversations/messages$|/conversations/pushedMessages$")
KEEP = {"type", "properties", "required", "items", "enum", "description", "example", "format", "oneOf", "anyOf", "allOf", "additionalProperties", "default", "minimum", "maximum", "nullable"}


def strip_html(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def snake(s):
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"(?<!^)(?=[A-Z])", "_", s).lower()).strip("_")


def resolve(node, spec, depth=0, seen=()):
    """Inline $refs (cycle-safe, depth-limited) and keep only fields an agent needs."""
    if isinstance(node, list):
        return [resolve(x, spec, depth, seen) for x in node]
    if not isinstance(node, dict):
        return node
    if "$ref" in node:
        ref = node["$ref"]
        if ref in seen or depth > 6:
            return {"type": "object", "description": f"(recursive {ref.split('/')[-1]})"}
        target = spec
        for part in ref.lstrip("#/").split("/"):
            target = target[part]
        return resolve(target, spec, depth + 1, seen + (ref,))
    out = {}
    for k, v in node.items():
        if k not in KEEP:
            continue
        if k == "description":
            v = strip_html(v)[:300]
        elif k == "properties":
            v = {p: resolve(s, spec, depth + 1, seen) for p, s in v.items()}
        elif isinstance(v, (dict, list)):
            v = resolve(v, spec, depth + 1, seen)
        out[k] = v
    return out


def main():
    spec = yaml.safe_load(SPEC.read_text())
    ops = [json.loads(line) for line in OPS.read_text().splitlines() if line.strip()]
    actions, ids = [], set()
    for o in ops:
        method, path = o["method"].lower(), o["path"]
        op = spec["paths"][path][method]
        params = [resolve(p, spec) if "$ref" in p else p for p in op.get("parameters", []) + spec["paths"][path].get("parameters", [])]
        params = [p if "in" in p else resolve(p, spec) for p in params]
        op_id = o["operationId"] or snake(f"{method} {path.replace('{', '').replace('}', '')}")
        tag = (o["tags"] or ["Other"])[0]
        aid = f"api.{snake(op_id)}"
        n = 2
        while aid in ids:
            aid, n = f"api.{snake(op_id)}_{n}", n + 1
        ids.add(aid)

        props, required, query = {}, [], {}
        for p in params:
            if p.get("in") not in ("path", "query"):
                continue
            schema = resolve(p.get("schema", {}), spec)
            props[p["name"]] = {**schema, "description": strip_html(p.get("description", ""))[:300]}
            if p.get("in") == "path" or p.get("required"):
                required.append(p["name"])
            if p.get("in") == "query":
                query[p["name"]] = "{{%s}}" % p["name"]
        body = multipart = None
        rb = op.get("requestBody")
        if rb:
            rb = resolve(rb, spec) if "$ref" in rb else rb
            content = rb.get("content", {})
            media = content.get("application/json") or next(iter(content.values()), {})
            schema = resolve(media.get("schema", {}), spec)
            if "application/json" not in content and "multipart/form-data" in content:
                # file upload: every form field becomes an input; a binary field takes a local file path
                multipart = {"body": {}, "files": {}}
                for k, v in (schema.get("properties") or {}).items():
                    binary = v.get("format") == "binary"
                    props[k] = {"type": "string", "description": "local file path. " + v.get("description", "")} if binary else v
                    multipart["files" if binary else "body"][k] = k if binary else "{{%s}}" % k
                required += sorted(set(schema.get("required") or []) | set(multipart["files"]))
            else:
                props["body"] = {**schema, "description": "JSON request body"}
                if rb.get("required"):
                    required.append("body")
                body = "{{body}}"

        success = next((r for c, r in op.get("responses", {}).items() if str(c).startswith("2")), {})
        if "$ref" in success:  # shared response object: follow the pointer as is (resolve() would drop "content")
            for part in success["$ref"].lstrip("#/").split("/"):
                success = spec[part] if success.get("$ref") else success[part]
        rschema = resolve(((success.get("content") or {}).get("application/json") or {}).get("schema", {}), spec)
        # named outputs of a write: every top-level field of the 2xx body (id, processId, ...), so agents can chain
        output = {k: k for k in (rschema.get("properties") or {})} if method != "get" else None

        kind = "read" if method == "get" else "destructive" if method == "delete" else "write"
        if SENDS.search(path) and method != "get":
            kind = "sends_messages"
        notes = []
        if tag in GATE:
            notes.append(GATE[tag])
        if o.get("deprecated"):
            notes.append("deprecated in the spec")
        if aid in QUIRKS:
            notes.append(QUIRKS[aid])

        request = {"transport": "public_api", "method": method.upper(), "url": path}
        if query:
            request["query"] = query
        if body:
            request["body"] = body
        if multipart:
            request.update(bodyType="multipart", **multipart)
        a = {
            "id": aid,
            "name": o["summary"] or op_id,
            "area": AREA.get(tag, tag),
            "description": strip_html(op.get("description", ""))[:400] or o["summary"],
            "kind": kind,
            "visibility": "public",
            "inputs": {"type": "object", "properties": props, "required": required},
            "request": request,
            "status": "documented",
            "public_equivalent": op_id,
            "evidence": {"spec": f"swagger_definition_v3.yml {method.upper()} {path}", "tag": tag},
        }
        output = OUTPUT_FIX.get(aid, output)
        if output:
            a["output"] = output
        if notes:
            a["notes"] = "; ".join(notes)
        actions.append(a)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(actions, indent=1, ensure_ascii=False))
    kinds = {}
    for a in actions:
        kinds[a["kind"]] = kinds.get(a["kind"], 0) + 1
    print(f"{len(actions)} public actions -> {OUT.relative_to(ROOT)}  {kinds}  {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    sys.exit(main())
