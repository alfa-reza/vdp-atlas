#!/usr/bin/env python3
"""Strict schema, enum, duplicate, URL, and canonical English text validator."""
from __future__ import annotations

import json
import pathlib
import re
import sys
from collections import Counter
from urllib.parse import urlparse

# The validator is normally run as `python3 scripts/validate.py`, which puts
# scripts/ on sys.path. Add it explicitly so local imports work from any cwd.
_SCRIPTS_DIR = str(pathlib.Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

from platforms import PLATFORM_DOMAINS, host_of_url, is_platform_host  # noqa: E402

_SCHEMA_PATH = pathlib.Path(__file__).resolve().parent.parent / "schema" / "independent.schema.json"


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
CC_RE = re.compile(r"^([A-Z]{2}|GLOBAL)$")


def has_dash_abuse(obj) -> bool:
    return "—" in json.dumps(obj, ensure_ascii=False)


def normalize_url_for_equality(url: str) -> str:
    """Normalize a URL for duplicate-field comparison.

    Scheme, a leading www., host case, default ports, and a trailing slash
    do not make two URLs distinct policy locations. Path case is preserved
    because URL paths can be case-sensitive.
    """
    parsed = urlparse(url.strip())
    host = (parsed.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    try:
        port = parsed.port
    except ValueError:
        port = -1
    if port in (80, 443):
        port = None
    netloc = host + (f":{port}" if port else "")
    path = parsed.path.rstrip("/")
    query = f"?{parsed.query}" if parsed.query else ""
    fragment = f"#{parsed.fragment}" if parsed.fragment else ""
    return f"{netloc}{path}{query}{fragment}"


def validate_all(data_dir: pathlib.Path) -> list[str]:
    data_dir = pathlib.Path(data_dir)
    errors: list[str] = []
    programs = []
    for pfile in sorted((data_dir / "independent").glob("*.json")):
        if pfile.stem != pfile.stem.lower():
            errors.append(f"{pfile.name}: independent shard filename must be lowercase")
        items = json.loads(pfile.read_text(encoding="utf-8"))
        for item in items:
            if item.get("country_code") != pfile.stem.upper():
                errors.append(f"{pfile.name}: country_code {item.get('country_code')!r} does not match filename")
        programs.extend(items)
    countries = json.loads((data_dir / "countries.json").read_text(encoding="utf-8"))
    dnt = json.loads((data_dir / "do-not-test.json").read_text(encoding="utf-8"))

    if has_dash_abuse(programs) or has_dash_abuse(countries) or has_dash_abuse(dnt):
        errors.append("Found forbidden em-dash character (—) in data/*.json")

    country_codes = set()
    for idx, c in enumerate(countries):
        cc = c.get("country_code", "")
        if not CC_RE.match(cc):
            errors.append(f"countries[{idx}]: invalid country_code {cc!r}")
        else:
            country_codes.add(cc)
        if not isinstance(c.get("slug"), str) or not c["slug"].strip():
            errors.append(f"countries[{cc or idx}]: missing slug")
        if not isinstance(c.get("name"), str) or not c["name"].strip():
            errors.append(f"countries[{cc or idx}]: missing canonical name")
        if "name_en" in c or "name_id" in c:
            errors.append(f"countries[{cc or idx}]: legacy name_en/name_id not allowed in canonical data/countries.json")

    seen_ids = set()
    seen_urls = set()
    for idx, p in enumerate(programs):
        pid = p.get("id", "")
        if not ID_RE.match(pid) or pid in seen_ids:
            errors.append(f"programs[{idx}]: invalid or duplicate id {pid!r}")
        seen_ids.add(pid)
        # Duplicate detection uses the full link set. A shared organization
        # homepage, policy, or reporting portal alone is not a unique
        # program identifier: related entries may legitimately share one.
        link_key = tuple(
            normalize_url_for_equality(p[field]) if p.get(field) else None
            for field in (
                "organization_url", "policy_url", "program_url",
                "contact_url", "securitytxt_url",
            )
        ) + ((p.get("contact_email") or "").strip().lower() or None,)
        if any(link_key) and link_key in seen_urls:
            errors.append(f"programs[{pid}]: duplicate program link set")
        seen_urls.add(link_key)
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
        for url_field in ("organization_url", "policy_url", "program_url", "contact_url", "securitytxt_url", "hall_of_fame_url", "pgp_key_url"):
            url_val = p.get(url_field)
            if not url_val:
                continue
            host = host_of_url(url_val)
            if not is_platform_host(host):
                continue
            if host and host.endswith("raw.githubusercontent.com") and url_field in ("policy_url", "program_url"):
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
                host_of_url(p.get("policy_url") or "") == host
                or host_of_url(p.get("program_url") or "") == host
            )
            if raw_ok:
                continue
            errors.append(f"programs[{pid}]: domains[] contains platform host {host}")
        for link_field in ("organization_url", "policy_url", "program_url"):
            link_u = p.get(link_field)
            if not link_u:
                continue
            link_host = host_of_url(link_u)
            if link_host and link_host.startswith("www."):
                link_host = link_host[4:]
            link_parts = link_host.split(".") if link_host else []
            if link_parts and link_parts[0].startswith("w"):
                for dom in p.get("domains") or []:
                    d_parts = (dom or "").strip().lower().split(".")
                    if (
                        len(d_parts) == len(link_parts)
                        and d_parts[1:] == link_parts[1:]
                        and d_parts[0] == link_parts[0][1:]
                    ):
                        errors.append(
                            f"programs[{pid}]: domain {dom!r} appears to be a w-truncated "
                            f"form of {link_field} host {link_host!r}"
                        )
        c_em = p.get("contact_email")
        if c_em and "@" in c_em:
            email_domain = c_em.rsplit("@", 1)[1].strip().lower()
            if is_platform_host(email_domain):
                errors.append(f"programs[{pid}]: contact_email domain is platform host {email_domain}")
        direct_links = (
            p.get("policy_url"), p.get("program_url"), p.get("contact_url"),
            p.get("securitytxt_url"), c_em, p.get("organization_url"),
        )
        if not any(direct_links):
            errors.append(
                f"programs[{pid}]: must provide a policy, program, contact, "
                "security.txt, or contact_email link"
            )
        program_u = p.get("program_url")
        for other_field in ("policy_url", "organization_url", "contact_url", "securitytxt_url"):
            other_u = p.get(other_field)
            if (
                isinstance(program_u, str) and isinstance(other_u, str)
                and program_u and other_u
                and normalize_url_for_equality(program_u)
                == normalize_url_for_equality(other_u)
            ):
                errors.append(
                    f"programs[{pid}]: program_url duplicates {other_field}; "
                    "keep only the more specific field"
                )
        for url_field in ("organization_url", "policy_url", "program_url", "contact_url", "securitytxt_url", "hall_of_fame_url", "pgp_key_url"):
            url_val = p.get(url_field)
            if url_val is None:
                continue
            valid_url = isinstance(url_val, str) and bool(URL_RE.match(url_val))
            if valid_url:
                parsed_url = urlparse(url_val)
                try:
                    _ = parsed_url.port
                except ValueError:
                    valid_url = False
                if not parsed_url.hostname:
                    valid_url = False
            if not valid_url:
                errors.append(f"programs[{pid}]: invalid {url_field} {url_val!r}")
        if not p.get("channels") or not set(p["channels"]).issubset(VALID_CHANNELS):
            errors.append(f"programs[{pid}]: invalid channels {p.get('channels')}")
        if p.get("safe_harbor") not in VALID_SAFE_HARBOR:
            errors.append(f"programs[{pid}]: invalid safe_harbor {p.get('safe_harbor')}")
        if not p.get("recognition") or not set(p["recognition"]).issubset(VALID_RECOGNITION):
            errors.append(f"programs[{pid}]: invalid recognition {p.get('recognition')}")
        if p.get("reward") not in VALID_REWARD:
            errors.append(f"programs[{pid}]: invalid reward {p.get('reward')}")
        if "reward_details" in p and p["reward_details"] is not None and not isinstance(p["reward_details"], str):
            errors.append(f"programs[{pid}]: reward_details must be a string or null")
        if not p.get("languages") or not all(LANG_RE.match(l) for l in p["languages"]):
            errors.append(f"programs[{pid}]: invalid languages {p.get('languages')}")
        restr = p.get("restriction")
        if restr is not None:
            if (
                not isinstance(restr, dict)
                or restr.get("type") not in VALID_RESTRICTION
                or not isinstance(restr.get("description"), str)
                or not restr["description"].strip()
                or bool(set(restr.keys()) - {"type", "description"})
            ):
                errors.append(f"programs[{pid}]: invalid restriction")
        if p.get("source") not in VALID_SOURCES:
            errors.append(f"programs[{pid}]: invalid source {p.get('source')}")
        if not isinstance(p.get("notes"), str):
            errors.append(f"programs[{pid}]: notes must be a canonical English string")

    seen_dnt = set()
    for idx, d in enumerate(dnt):
        did = d.get("id", "")
        if not ID_RE.match(did) or did in seen_dnt:
            errors.append(f"do-not-test[{idx}]: invalid or duplicate id {did!r}")
        seen_dnt.add(did)
        if d.get("category") not in VALID_DNT_CATS:
            errors.append(f"do-not-test[{did}]: invalid category {d.get('category')}")
        domains = d.get("domains")
        if not isinstance(domains, list) or any(
            not isinstance(host, str) or not re.fullmatch(
                r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)+", host
            ) or len(host) > 253 for host in domains
        ) or len(domains) != len(set(domains)):
            errors.append(f"do-not-test[{did}]: domains must be an explicit array of unique lowercase hostnames (empty if unknown)")
        if not URL_RE.match(d.get("source_url", "")):
            errors.append(f"do-not-test[{did}]: invalid source_url")
        if not DATE_RE.match(d.get("last_checked", "")):
            errors.append(f"do-not-test[{did}]: invalid last_checked")
        if not isinstance(d.get("summary"), str) or not d["summary"].strip():
            errors.append(f"do-not-test[{did}]: missing canonical summary")
        if "summary_en" in d or "summary_id" in d:
            errors.append(f"do-not-test[{did}]: legacy summary_en/summary_id not allowed in canonical data/do-not-test.json")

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
    for pfile in sorted((data_dir / "independent").glob("*.json")):
        progs.extend(json.loads(pfile.read_text(encoding="utf-8")))
    dnt = json.loads((data_dir / "do-not-test.json").read_text(encoding="utf-8"))
    print("OK! Zero validation errors.")
    print("  Total programs:", len(progs))
    print("  By program_type:", dict(Counter(p["program_type"] for p in progs)))
    print("  By category:", dict(Counter(p["category"] for p in progs)))
    print("  By source:", dict(Counter(p["source"] for p in progs)))
    print("  By safe_harbor:", dict(Counter(p["safe_harbor"] for p in progs)))
    print("  Do-not-test warnings:", len(dnt))
