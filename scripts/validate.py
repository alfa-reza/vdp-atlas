#!/usr/bin/env python3
"""Strict schema, enum, duplicate, URL, and EN/ID completeness validator."""
import json
import pathlib
import re
import sys
from collections import Counter

# The validator is normally run as `python3 scripts/validate.py`, which puts
# scripts/ on sys.path. Add it explicitly so `from platforms import ...` works
# from any working directory.
_SCRIPTS_DIR = str(pathlib.Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

from platforms import PLATFORM_DOMAINS, host_of_url, is_platform_host  # noqa: E402

_SCHEMA_PATH = pathlib.Path(__file__).resolve().parent.parent / "schema" / "self-hosted.schema.json"


def _load_schema_enums(schema_path: pathlib.Path = _SCHEMA_PATH) -> dict[str, tuple[str, ...]]:
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    props = schema["items"]["properties"]
    return {
        "category": tuple(props["category"]["enum"]),
        "program_type": tuple(props["program_type"]["enum"]),
        "channels": tuple(props["channels"]["items"]["enum"]),
        "safe_harbor": tuple(props["safe_harbor"]["enum"]),
        "recognition": tuple(props["recognition"]["items"]["enum"]),
        "reward": tuple(props["reward"]["enum"]),
        "restriction_type": tuple(props["restriction"]["properties"]["type"]["enum"]),
        "source": tuple(props["source"]["enum"]),
    }


_ENUMS = _load_schema_enums()
VALID_CATEGORIES = frozenset(_ENUMS["category"])
VALID_PROGRAM_TYPES = frozenset(_ENUMS["program_type"])
VALID_CHANNELS = frozenset(_ENUMS["channels"])
VALID_SAFE_HARBOR = frozenset(_ENUMS["safe_harbor"])
VALID_RECOGNITION = frozenset(_ENUMS["recognition"])
VALID_REWARD = frozenset(_ENUMS["reward"])
VALID_RESTRICTION = frozenset(_ENUMS["restriction_type"])
VALID_SOURCES = frozenset(_ENUMS["source"])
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
    programs = []
    for pfile in sorted((data_dir / "self-hosted").glob("*.json")):
        items = json.loads(pfile.read_text(encoding="utf-8"))
        for item in items:
            if item.get("country_code") != pfile.stem.upper():
                errors.append(f"{pfile.name}: country_code {item.get('country_code')!r} does not match filename")
        programs.extend(items)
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
        ptype = p.get("program_type")
        if ptype not in VALID_PROGRAM_TYPES:
            if ptype is None:
                errors.append(f"programs[{pid}]: missing program_type (required: active|passive)")
            else:
                errors.append(f"programs[{pid}]: invalid program_type {ptype!r}")
        if ptype == "passive" and p.get("featured_beginner"):
            errors.append(f"programs[{pid}]: passive program cannot be featured_beginner")
        for url_field in ("official_url", "policy_url", "contact_url", "securitytxt_url", "hall_of_fame_url", "pgp_key_url"):
            url_val = p.get(url_field)
            if not url_val:
                continue
            host = host_of_url(url_val)
            if not is_platform_host(host):
                continue
            if host and host.endswith("raw.githubusercontent.com") and url_field in ("official_url", "policy_url"):
                continue
            errors.append(f"programs[{pid}]: {url_field} points at platform host {host} ({url_val})")
        for dom in p.get("domains") or []:
            host = (dom or "").strip().lower()
            # Shared-SaaS tenant subdomains (Zendesk/Medium/Gitbook help
            # centres) are third-party infrastructure, not the organisation's
            # own domain; recording them would put the SaaS provider's host
            # in domains.txt as a scan target. help.medium.com is Medium's
            # own disclosure host and stays allowed.
            if host not in ("help.medium.com",) and any(
                host == suf or host.endswith("." + suf)
                for suf in ("zendesk.com", "gitbook.io", "medium.com")
            ):
                errors.append(
                    f"programs[{pid}]: domains[] contains third-party SaaS tenant host {host}; "
                    "use the organisation's own domain or leave domains empty"
                )
            if not is_platform_host(host):
                continue
            # raw.githubusercontent.com is tolerated only for the two open-source
            # entries whose official/policy URL is a raw security policy file.
            raw_ok = host.endswith("raw.githubusercontent.com") and (
                host_of_url(p.get("official_url") or "") == host
                or host_of_url(p.get("policy_url") or "") == host
            )
            if raw_ok:
                continue
            errors.append(f"programs[{pid}]: domains[] contains platform host {host}")
        if off_u:
            off_host = host_of_url(off_u)
            if off_host and off_host.startswith("www."):
                off_host = off_host[4:]
            off_parts = off_host.split(".") if off_host else []
            if off_parts and off_parts[0].startswith("w"):
                for dom in p.get("domains") or []:
                    d_parts = (dom or "").strip().lower().split(".")
                    if (
                        len(d_parts) == len(off_parts)
                        and d_parts[1:] == off_parts[1:]
                        and d_parts[0] == off_parts[0][1:]
                    ):
                        errors.append(
                            f"programs[{pid}]: domain {dom!r} appears to be a w-truncated "
                            f"form of official_url host {off_host!r}"
                        )
        c_em = p.get("contact_email")
        if c_em and "@" in c_em:
            email_domain = c_em.rsplit("@", 1)[1].strip().lower()
            if is_platform_host(email_domain):
                errors.append(f"programs[{pid}]: contact_email domain is platform host {email_domain}")
        off_u = p.get("official_url")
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
        if p.get("source") not in VALID_SOURCES:
            errors.append(f"programs[{pid}]: invalid source {p.get('source')}")
        notes = p.get("notes", {})
        if not isinstance(notes.get("en"), str) or not isinstance(notes.get("id"), str):
            errors.append(f"programs[{pid}]: notes must have en and id strings")
        if p.get("featured_beginner"):
            if p.get("safe_harbor") != "explicit":
                errors.append(f"programs[{pid}]: featured_beginner must have explicit safe_harbor")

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
    progs = []
    for pfile in sorted((data_dir / "self-hosted").glob("*.json")):
        progs.extend(json.loads(pfile.read_text(encoding="utf-8")))
    dnt = json.loads((data_dir / "do-not-test.json").read_text(encoding="utf-8"))
    print("OK! Zero validation errors.")
    print("  Total programs:", len(progs))
    print("  By program_type:", dict(Counter(p["program_type"] for p in progs)))
    print("  By category:", dict(Counter(p["category"] for p in progs)))
    print("  By source:", dict(Counter(p["source"] for p in progs)))
    print("  By safe_harbor:", dict(Counter(p["safe_harbor"] for p in progs)))
    print("  Featured beginner:", sum(1 for p in progs if p.get("featured_beginner")))
    print("  Do-not-test warnings:", len(dnt))
