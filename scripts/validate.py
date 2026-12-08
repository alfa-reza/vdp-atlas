#!/usr/bin/env python3
"""Strict schema, enum, duplicate, URL, and EN/ID completeness validator."""
import json
import pathlib
import re
import sys
from collections import Counter

VALID_CATEGORIES = {
    "national_government",
    "subnational_government",
    "company",
    "university",
    "open_source",
    "passive_channel",
}
VALID_CHANNELS = {
    "email", "form", "portal", "hackerone", "bugcrowd", "intigriti",
    "yeswehack", "hackenproof", "security_txt", "cert", "other", "unknown"
}
VALID_SAFE_HARBOR = {"explicit", "partial", "none", "unknown"}
VALID_RECOGNITION = {
    "hall_of_fame", "thanks", "letter", "certificate", "cve",
    "leaderboard", "swag", "discretionary", "none", "unknown"
}
VALID_REWARD = {"none", "token", "discretionary", "paid", "unknown"}
VALID_VSTATUS = {"human_verified", "ai_checked", "needs_live_check", "external_dataset", "unverified"}
VALID_RESTRICTION = {"local_only", "students_staff", "invite_only", "id_required", "permission_first", "other"}
VALID_SOURCES = {"worldwide-vdp", "diodb", "public-bugbounty-programs", "merged"}
VALID_DNT_CATS = {
    "testing_prohibited", "no_safe_harbor", "active_incident",
    "invite_only", "vendor_default", "closed_channel", "policy_conflict"
}

URL_RE = re.compile(r"^https?://[^\s]+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ID_RE = re.compile(r"^[a-z0-9-]+$")
LANG_RE = re.compile(r"^([A-Z]{2,3}|unknown)$")


def has_dash_abuse(obj) -> bool:
    return "—" in json.dumps(obj, ensure_ascii=False)


def validate_all(data_dir: pathlib.Path) -> list[str]:
    errors: list[str] = []
    programs = json.loads((data_dir / "programs.json").read_text(encoding="utf-8"))
    countries = json.loads((data_dir / "countries.json").read_text(encoding="utf-8"))
    dnt = json.loads((data_dir / "do-not-test.json").read_text(encoding="utf-8"))

    if has_dash_abuse(programs) or has_dash_abuse(countries) or has_dash_abuse(dnt):
        errors.append("Found forbidden em-dash character (—) in data/*.json")

    country_codes = {c["country_code"] for c in countries}
    for idx, c in enumerate(countries):
        if not re.match(r"^([A-Z]{2}|GLOBAL)$", c.get("country_code", "")):
            errors.append(f"countries[{idx}]: invalid country_code {c.get('country_code')}")

    seen_ids = set()
    seen_urls = set()
    for idx, p in enumerate(programs):
        pid = p.get("id", "")
        if not ID_RE.match(pid) or pid in seen_ids:
            errors.append(f"programs[{idx}]: invalid or duplicate id {pid!r}")
        seen_ids.add(pid)
        off_u = p.get("official_url")
        if off_u:
            norm_u = re.sub(r"^https?://(www\.)?", "", off_u.strip().lower()).rstrip("/")
            if norm_u in seen_urls:
                errors.append(f"programs[{pid}]: duplicate official_url {off_u!r}")
            seen_urls.add(norm_u)
        if p.get("country_code") not in country_codes:
            errors.append(f"programs[{pid}]: unknown country_code {p.get('country_code')}")
        if p.get("category") not in VALID_CATEGORIES:
            errors.append(f"programs[{pid}]: invalid category {p.get('category')}")
        off_u = p.get("official_url")
        c_em = p.get("contact_email")
        if off_u is not None:
            if not URL_RE.match(off_u):
                errors.append(f"programs[{pid}]: invalid official_url {off_u!r}")
        elif not c_em:
            errors.append(f"programs[{pid}]: must provide either official_url or contact_email")
        if not p.get("channels") or not set(p["channels"]).issubset(VALID_CHANNELS):
            errors.append(f"programs[{pid}]: invalid channels {p.get('channels')}")
        if p.get("safe_harbor") not in VALID_SAFE_HARBOR:
            errors.append(f"programs[{pid}]: invalid safe_harbor {p.get('safe_harbor')}")
        if not p.get("recognition") or not set(p["recognition"]).issubset(VALID_RECOGNITION):
            errors.append(f"programs[{pid}]: invalid recognition {p.get('recognition')}")
        if p.get("reward") not in VALID_REWARD:
            errors.append(f"programs[{pid}]: invalid reward {p.get('reward')}")
        if not p.get("languages") or not all(LANG_RE.match(l) for l in p["languages"]):
            errors.append(f"programs[{pid}]: invalid languages {p.get('languages')}")
        restr = p.get("restriction")
        if restr is not None:
            if restr.get("type") not in VALID_RESTRICTION or not restr.get("en") or not restr.get("id"):
                errors.append(f"programs[{pid}]: invalid restriction")
        ver = p.get("verification", {})
        if ver.get("status") not in VALID_VSTATUS or not DATE_RE.match(ver.get("last_checked", "")):
            errors.append(f"programs[{pid}]: invalid verification {ver}")
        if p.get("source") not in VALID_SOURCES:
            errors.append(f"programs[{pid}]: invalid source {p.get('source')}")
        notes = p.get("notes", {})
        if not isinstance(notes.get("en"), str) or not isinstance(notes.get("id"), str):
            errors.append(f"programs[{pid}]: notes must have en and id strings")
        if p.get("featured_beginner"):
            if p.get("safe_harbor") != "explicit" or ver.get("status") not in ("human_verified", "ai_checked"):
                errors.append(f"programs[{pid}]: featured_beginner must have explicit safe_harbor and verified/ai_checked status")

    seen_dnt = set()
    for idx, d in enumerate(dnt):
        did = d.get("id", "")
        if not ID_RE.match(did) or did in seen_dnt:
            errors.append(f"do-not-test[{idx}]: invalid or duplicate id {did!r}")
        seen_dnt.add(did)
        if d.get("category") not in VALID_DNT_CATS:
            errors.append(f"do-not-test[{did}]: invalid category {d.get('category')}")
        if not URL_RE.match(d.get("source_url", "")):
            errors.append(f"do-not-test[{did}]: invalid source_url")
        if not DATE_RE.match(d.get("last_checked", "")):
            errors.append(f"do-not-test[{did}]: invalid last_checked")
        if not d.get("summary_en") or not d.get("summary_id"):
            errors.append(f"do-not-test[{did}]: missing en/id summary")

    return errors


if __name__ == "__main__":
    data_dir = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("data")
    errs = validate_all(data_dir)
    if errs:
        print(f"FAILED with {len(errs)} error(s):")
        for e in errs[:30]:
            print(" -", e)
        sys.exit(1)
    progs = json.loads((data_dir / "programs.json").read_text(encoding="utf-8"))
    dnt = json.loads((data_dir / "do-not-test.json").read_text(encoding="utf-8"))
    print("OK! Zero validation errors.")
    print("  Total programs:", len(progs))
    print("  By source:", dict(Counter(p["source"] for p in progs)))
    print("  By safe_harbor:", dict(Counter(p["safe_harbor"] for p in progs)))
    print("  By verification:", dict(Counter(p["verification"]["status"] for p in progs)))
    print("  Featured beginner:", sum(1 for p in progs if p.get("featured_beginner")))
    print("  Do-not-test warnings:", len(dnt))
