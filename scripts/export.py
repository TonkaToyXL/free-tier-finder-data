#!/usr/bin/env python3
"""Regenerate data files, README table and CHANGELOG from the Free Tier Finder source data."""
import csv
import io
import json
import os
import re
import sys
from urllib.parse import parse_qs, urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://freetierfinder.com"
REF_KEYS = {"ref", "via", "aff", "affiliate", "referral", "fpr", "utm_source", "utm_medium", "utm_campaign", "partner", "coupon"}

FIELDS = ["name", "category", "what_you_get", "how_to_get_it", "requirements", "catch",
          "no_card_status", "official_source_url", "date_checked", "page_url"]
TOOL_FIELDS = FIELDS + ["limits_unpublished", "last_changed"]
PROMO_FIELDS = FIELDS + ["title", "expires"]


def slug(n):
    return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")


def official(url):
    if not isinstance(url, str):
        raise SystemExit("Expected an HTTPS URL with a hostname")
    try:
        parsed = urlparse(url)
    except ValueError:
        raise SystemExit("Invalid URL") from None
    if parsed.scheme != "https" or not parsed.hostname:
        raise SystemExit("Expected an HTTPS URL with a hostname")
    if parsed.username is not None or parsed.password is not None:
        raise SystemExit("URL with embedded credentials rejected")
    q = parse_qs(parsed.query, keep_blank_values=True)
    if any(k.lower() in REF_KEYS for k in q) or re.search(r"(affiliate|referral|/ref/|/go/)", url, re.I):
        raise SystemExit(f"Affiliate-like URL rejected: {url}")
    return url


def sanitize_csv_cell(value):
    if isinstance(value, str) and value.startswith(("=", "+", "-", "@", "\t", "\r")):
        return "'" + value
    return value


def render_csv(rows, fields):
    with io.StringIO(newline="") as output:
        writer = csv.DictWriter(output, fieldnames=fields)
        writer.writeheader()
        writer.writerows({key: sanitize_csv_cell(row[key]) for key in fields} for row in rows)
        return output.getvalue()


def export(src_dir, root_dir=ROOT):
    def load(name):
        with open(os.path.join(src_dir, name), encoding="utf-8") as source:
            return json.load(source)

    tools = [{
        "name": t["name"], "category": t["category"],
        "what_you_get": t.get("get") or t.get("free_tier_includes", ""),
        "how_to_get_it": t.get("how", ""), "requirements": t.get("requires", ""),
        "catch": t.get("catch", ""), "no_card_status": t.get("credit_card_required", ""),
        "official_source_url": official(t.get("facts_source") or t.get("pricing_url")),
        "date_checked": t.get("facts_checked") or t.get("last_verified", ""),
        "page_url": f"{SITE}/tool/{t.get('slug') or slug(t['name'])}",
        "limits_unpublished": bool(t.get("limits_unpublished")),
        "last_changed": t.get("data_changed") or t.get("facts_checked") or t.get("last_verified", ""),
    } for t in load("tools.json")]
    tools.sort(key=lambda r: (r["category"].lower(), r["name"].lower()))

    promos = [{
        "name": p["tool"], "category": p.get("type", ""),
        "what_you_get": p.get("get") or p.get("detail", ""),
        "how_to_get_it": p.get("how", ""), "requirements": p.get("requires", ""),
        "catch": p.get("catch", ""), "no_card_status": p.get("credit_card_required", "Not stated by vendor"),
        "official_source_url": official(p.get("facts_source") or p.get("source")),
        "date_checked": p.get("facts_checked") or p.get("verified", ""),
        "page_url": f"{SITE}/promo/{slug(p['tool'])}",
        "title": p.get("title", ""), "expires": p.get("expires", ""),
    } for p in load("promos.json")]
    promos.sort(key=lambda r: r["name"].lower())

    dropped = [{"name": d[0], "reason": d[1]} for d in load("dropped.json")]
    changes = load("changelog.json")
    with open(os.path.join(root_dir, "scripts", "README.template.md"), encoding="utf-8") as template:
        tpl = template.read()

    no_card = sum(1 for t in tools if t["no_card_status"].lower().startswith("no ("))
    latest = max(r["date_checked"] for r in tools + promos)

    # README table
    cats = {}
    for t in tools:
        cats.setdefault(t["category"], []).append(t)

    def esc(s):
        return s.replace("|", "\\|").replace("\n", " ")

    lines = []
    for c in sorted(cats, key=str.lower):
        lines += [f"### {c}", "", "| Tool | Free tier | Card required | Checked |", "| --- | --- | --- | --- |"]
        lines += [f"| [{esc(t['name'])}]({t['page_url']}) | {esc(t['what_you_get'])} | {esc(t['no_card_status'])} | {t['date_checked']} |" for t in cats[c]]
        lines.append("")
    lines += ["### Promos and startup credits", "", "| Offer | Type | Expires | Checked |", "| --- | --- | --- | --- |"]
    lines += [f"| [{esc(p['name'])}: {esc(p['title'])}]({p['page_url']}) | {esc(p['category'])} | {esc(p['expires'])} | {p['date_checked']} |" for p in promos]
    readme = (tpl.replace("{{TABLE}}", "\n".join(lines)).replace("{{TOOLS}}", str(len(tools)))
                 .replace("{{PROMOS}}", str(len(promos))).replace("{{DATE}}", latest)
                 .replace("{{BADGE_DATE}}", latest.replace("-", "--")))

    # CHANGELOG
    out = ["# Changelog", "", "Entry-level changes recorded at each recheck. Newest first.", "", f"## {latest}", "",
           f"- Dataset published: {len(tools)} tools, {len(promos)} promos, {len(dropped)} retired entries.", ""]
    out += ["### Entry updates", ""] + [f"- {k}: {esc(v)}" for k, v in changes.items()] + [""]

    outputs = {
        "data/tools.json": json.dumps(tools, indent=2, ensure_ascii=False) + "\n",
        "data/promos.json": json.dumps(promos, indent=2, ensure_ascii=False) + "\n",
        "data/dropped.json": json.dumps(dropped, indent=2, ensure_ascii=False) + "\n",
        "data/tools.csv": render_csv(tools, TOOL_FIELDS),
        "data/promos.csv": render_csv(promos, PROMO_FIELDS),
        "README.md": readme,
        "CHANGELOG.md": "\n".join(out),
    }
    os.makedirs(os.path.join(root_dir, "data"), exist_ok=True)
    for path, content in outputs.items():
        with open(os.path.join(root_dir, path), "w", encoding="utf-8", newline="") as output:
            output.write(content)
    print(f"no_card={no_card} tools={len(tools)} promos={len(promos)} dropped={len(dropped)} categories={len(cats)} latest={latest}")


if __name__ == "__main__":
    export(sys.argv[1] if len(sys.argv) > 1 else "/workspace/ftf5/data")
