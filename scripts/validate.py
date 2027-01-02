#!/usr/bin/env python3
"""Strict schema, enum, duplicate, URL, canonical EN, and locale overlay validator."""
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

import i18n  # noqa: E402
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
CC_RE = re.compile(r"^([A-Z]{2}|GLOBAL)$")
HASH_RE = re.compile(r"^[0-9a-f]{8}$")

_OVERLAY_TOP_KEYS = frozenset({"_meta", "entries", "_hashes"})
_META_KEYS_BASE = frozenset({"lang", "schema_version", "generated_at", "updated_at"})
_META_KEYS_SH = _META_KEYS_BASE | {"country_code"}
_META_KEYS_UI = _META_KEYS_BASE | {"native_name", "english_name"}
_VALID_SH_LOCALE_FIELDS = frozenset(i18n.SELF_HOSTED_FIELDS)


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
    for pfile in sorted((data_dir / "self-hosted").glob("*.json")):
        if pfile.stem != pfile.stem.lower():
            errors.append(f"{pfile.name}: self-hosted shard filename must be lowercase")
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
        if "domains" in d:
            domains = d["domains"]
            if not isinstance(domains, list) or any(
                not isinstance(host, str) or not re.fullmatch(
                    r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)+", host
                ) or len(host) > 253 for host in domains
            ) or len(domains) != len(set(domains)):
                errors.append(f"do-not-test[{did}]: domains must be unique lowercase hostnames")
        if not URL_RE.match(d.get("source_url", "")):
            errors.append(f"do-not-test[{did}]: invalid source_url")
        if not DATE_RE.match(d.get("last_checked", "")):
            errors.append(f"do-not-test[{did}]: invalid last_checked")
        if not isinstance(d.get("summary"), str) or not d["summary"].strip():
            errors.append(f"do-not-test[{did}]: missing canonical summary")
        if "summary_en" in d or "summary_id" in d:
            errors.append(f"do-not-test[{did}]: legacy summary_en/summary_id not allowed in canonical data/do-not-test.json")

    return errors


def _validate_meta(
    meta: object,
    expected_lang: str,
    rel: str,
    *,
    allowed_keys: frozenset[str],
    expected_cc: str | None = None,
) -> list[str]:
    errs: list[str] = []
    if not isinstance(meta, dict):
        return [f"{rel}: _meta must be an object"]
    extra = set(meta.keys()) - allowed_keys
    if extra:
        errs.append(f"{rel}: _meta has unknown key(s) {sorted(extra)}")
    if meta.get("lang") != expected_lang:
        errs.append(f"{rel}: _meta.lang {meta.get('lang')!r} != expected {expected_lang!r}")
    if meta.get("schema_version") != i18n.LOCALE_SCHEMA_VERSION:
        errs.append(
            f"{rel}: _meta.schema_version {meta.get('schema_version')!r} != {i18n.LOCALE_SCHEMA_VERSION!r}"
        )
    if expected_cc is not None and "country_code" in meta and meta.get("country_code") != expected_cc:
        errs.append(f"{rel}: _meta.country_code {meta.get('country_code')!r} != shard {expected_cc!r}")
    return errs


def _validate_ui_tree(node: object, rel: str, prefix: str = "") -> tuple[list[str], dict[str, str]]:
    """Validate ui.json node recursively and return (errors, {dot_path: 'str'|'dict'})."""
    errs: list[str] = []
    shape: dict[str, str] = {}
    if not isinstance(node, dict):
        return [f"{rel}: {prefix or 'root'} must be an object"], shape
    for k, v in node.items():
        if prefix == "" and k == "_meta":
            continue
        path = f"{prefix}.{k}" if prefix else k
        if isinstance(v, str):
            shape[path] = "str"
            if v.strip() == "":
                errs.append(f"{rel}: empty UI string at {path!r}")
        elif isinstance(v, dict):
            shape[path] = "dict"
            sub_errs, sub_shape = _validate_ui_tree(v, rel, path)
            errs.extend(sub_errs)
            shape.update(sub_shape)
        else:
            errs.append(f"{rel}: UI value at {path!r} must be a string or object, got {type(v).__name__}")
    return errs, shape


def _canonical_field_present(prog: dict, field_name: str) -> bool:
    if field_name == "notes":
        val = prog.get("notes")
        return isinstance(val, str) and val.strip() != ""
    if field_name == "reward_details":
        val = prog.get("reward_details")
        return isinstance(val, str) and val.strip() != ""
    if field_name == "restriction":
        val = prog.get("restriction")
        return isinstance(val, dict) and isinstance(val.get("description"), str) and val["description"].strip() != ""
    return False


def validate_locales(root: pathlib.Path, warnings: list[str] | None = None) -> list[str]:
    """Validate all locales/<lang>/ files against canonical data/ and locales/en/ui.json.

    Structural errors, invalid _meta, shard country_code misalignment, empty
    string values, translations without a recorded source hash, forbidden
    em-dashes, and ui.json key parity mismatches fail validation.

    Orphan or moved translations (a program, country, or field removed or
    moved in data/ without a matching locales/ edit) are warnings, not
    errors: English-only data PRs must never be blocked on translations.
    They are reported here and by scripts/i18n_sync.py --check, and cleaned
    up with --reconcile-moves / --prune-orphans. Missing, stale, or
    same-as-en translations are likewise not errors here.
    """
    if warnings is None:
        warnings = []
    root = pathlib.Path(root)
    locales_dir = root / "locales"
    if not locales_dir.is_dir():
        return []

    data_dir = root / "data"
    errors: list[str] = []

    countries = json.loads((data_dir / "countries.json").read_text(encoding="utf-8"))
    country_codes = {c["country_code"] for c in countries if isinstance(c.get("country_code"), str)}

    dnt = json.loads((data_dir / "do-not-test.json").read_text(encoding="utf-8"))
    dnt_ids = {d["id"] for d in dnt if isinstance(d.get("id"), str)}

    programs_by_cc: dict[str, dict[str, dict]] = {}
    program_cc_by_id: dict[str, str] = {}
    for pfile in sorted((data_dir / "self-hosted").glob("*.json")):
        cc = pfile.stem.upper()
        items = json.loads(pfile.read_text(encoding="utf-8"))
        cc_map: dict[str, dict] = {}
        for item in items:
            pid = item.get("id")
            if isinstance(pid, str):
                cc_map[pid] = item
                program_cc_by_id[pid] = cc
        programs_by_cc[cc] = cc_map

    # Load base EN ui.json shape for key parity comparison across non-base locales.
    en_ui_shape: dict[str, str] | None = None
    en_ui_path = locales_dir / i18n.BASE_LANG / "ui.json"
    if en_ui_path.is_file():
        try:
            en_ui_doc = json.loads(en_ui_path.read_text(encoding="utf-8"))
            en_rel = f"locales/{i18n.BASE_LANG}/ui.json"
            if has_dash_abuse(en_ui_doc):
                errors.append(f"{en_rel}: found forbidden em-dash character (—)")
            errors.extend(_validate_meta(en_ui_doc.get("_meta"), i18n.BASE_LANG, en_rel, allowed_keys=_META_KEYS_UI))
            ui_errs, en_ui_shape = _validate_ui_tree(en_ui_doc, en_rel)
            errors.extend(ui_errs)
        except Exception as exc:
            errors.append(f"locales/{i18n.BASE_LANG}/ui.json: invalid JSON ({exc})")

    for child in sorted(locales_dir.iterdir()):
        if child.is_dir() and (child.name == "all" or not i18n.LANG_RE.fullmatch(child.name)):
            errors.append(f"locales/{child.name}: invalid locale directory name")
    langs = i18n.list_locales(root)
    if len({lang.lower() for lang in langs}) != len(langs):
        errors.append("Locale codes must be distinct ignoring case (SQLite identifiers are case-insensitive)")

    for lang in langs:
        child = locales_dir / lang
        allowed_children = (
            {"ui.json"}
            if lang == i18n.BASE_LANG
            else {"ui.json", "countries.json", "do-not-test.json", "self-hosted", "README.md", "GUIDE.md"}
        )
        for stray in sorted(child.iterdir()):
            if stray.name not in allowed_children:
                errors.append(
                    f"locales/{lang}/{stray.name}: unexpected file in locale directory "
                    f"(allowed: {sorted(allowed_children)})"
                )

        # Validate ui.json (non-base; base EN already validated above)
        ui_path = child / "ui.json"
        if lang != i18n.BASE_LANG and ui_path.is_file():
            rel = f"locales/{lang}/ui.json"
            try:
                ui_doc = json.loads(ui_path.read_text(encoding="utf-8"))
            except Exception as exc:
                errors.append(f"{rel}: invalid JSON ({exc})")
                ui_doc = None
            if isinstance(ui_doc, dict):
                if has_dash_abuse(ui_doc):
                    errors.append(f"{rel}: found forbidden em-dash character (—)")
                errors.extend(_validate_meta(ui_doc.get("_meta"), lang, rel, allowed_keys=_META_KEYS_UI))
                ui_errs, lang_ui_shape = _validate_ui_tree(ui_doc, rel)
                errors.extend(ui_errs)
                if en_ui_shape is not None:
                    missing_keys = sorted(set(en_ui_shape.keys()) - set(lang_ui_shape.keys()))
                    extra_keys = sorted(set(lang_ui_shape.keys()) - set(en_ui_shape.keys()))
                    if missing_keys:
                        errors.append(f"{rel}: missing ui.json key(s) vs en: {missing_keys}")
                    if extra_keys:
                        errors.append(f"{rel}: extra ui.json key(s) not in en: {extra_keys}")
                    for k in sorted(set(en_ui_shape.keys()) & set(lang_ui_shape.keys())):
                        if en_ui_shape[k] != lang_ui_shape[k]:
                            errors.append(
                                f"{rel}: ui.json type mismatch at {k!r} "
                                f"(expected {en_ui_shape[k]}, got {lang_ui_shape[k]})"
                            )
            elif ui_doc is not None:
                errors.append(f"{rel}: root must be a JSON object")

        if lang == i18n.BASE_LANG:
            continue

        # Validate countries.json overlay
        c_path = child / "countries.json"
        if c_path.is_file():
            rel = f"locales/{lang}/countries.json"
            try:
                doc = json.loads(c_path.read_text(encoding="utf-8"))
            except Exception as exc:
                errors.append(f"{rel}: invalid JSON ({exc})")
                doc = None
            if isinstance(doc, dict):
                if has_dash_abuse(doc):
                    errors.append(f"{rel}: found forbidden em-dash character (—)")
                if set(doc.keys()) != _OVERLAY_TOP_KEYS:
                    errors.append(f"{rel}: top-level keys must be {sorted(_OVERLAY_TOP_KEYS)}, got {sorted(doc.keys())}")
                errors.extend(_validate_meta(doc.get("_meta"), lang, rel, allowed_keys=_META_KEYS_BASE))
                entries = doc.get("entries")
                hashes = doc.get("_hashes")
                if not isinstance(entries, dict):
                    errors.append(f"{rel}: entries must be an object")
                else:
                    for cc, val in entries.items():
                        if cc not in country_codes:
                            warnings.append(f"{rel}: orphan country_code {cc!r} in entries")
                        if not isinstance(val, str) or val.strip() == "":
                            errors.append(f"{rel}: entries[{cc!r}] must be a non-empty string")
                        elif cc in country_codes and isinstance(hashes, dict) and cc not in hashes:
                            errors.append(
                                f"{rel}: entries[{cc!r}] has no _hashes entry; "
                                "run scripts/i18n_sync.py --update-hashes"
                            )
                if not isinstance(hashes, dict):
                    errors.append(f"{rel}: _hashes must be an object")
                else:
                    for cc, hval in hashes.items():
                        if cc not in country_codes:
                            warnings.append(f"{rel}: orphan country_code {cc!r} in _hashes")
                        elif isinstance(entries, dict) and cc not in entries:
                            warnings.append(f"{rel}: _hashes[{cc!r}] has no matching translation")
                        if not isinstance(hval, str) or not HASH_RE.match(hval):
                            errors.append(f"{rel}: _hashes[{cc!r}] invalid hash {hval!r}")
            elif doc is not None:
                errors.append(f"{rel}: root must be a JSON object")

        # Validate do-not-test.json overlay
        d_path = child / "do-not-test.json"
        if d_path.is_file():
            rel = f"locales/{lang}/do-not-test.json"
            try:
                doc = json.loads(d_path.read_text(encoding="utf-8"))
            except Exception as exc:
                errors.append(f"{rel}: invalid JSON ({exc})")
                doc = None
            if isinstance(doc, dict):
                if has_dash_abuse(doc):
                    errors.append(f"{rel}: found forbidden em-dash character (—)")
                if set(doc.keys()) != _OVERLAY_TOP_KEYS:
                    errors.append(f"{rel}: top-level keys must be {sorted(_OVERLAY_TOP_KEYS)}, got {sorted(doc.keys())}")
                errors.extend(_validate_meta(doc.get("_meta"), lang, rel, allowed_keys=_META_KEYS_BASE))
                entries = doc.get("entries")
                hashes = doc.get("_hashes")
                if not isinstance(entries, dict):
                    errors.append(f"{rel}: entries must be an object")
                else:
                    for did, val in entries.items():
                        if did not in dnt_ids:
                            warnings.append(f"{rel}: orphan do-not-test id {did!r} in entries")
                        if not isinstance(val, str) or val.strip() == "":
                            errors.append(f"{rel}: entries[{did!r}] must be a non-empty string")
                        elif did in dnt_ids and isinstance(hashes, dict) and did not in hashes:
                            errors.append(
                                f"{rel}: entries[{did!r}] has no _hashes entry; "
                                "run scripts/i18n_sync.py --update-hashes"
                            )
                if not isinstance(hashes, dict):
                    errors.append(f"{rel}: _hashes must be an object")
                else:
                    for did, hval in hashes.items():
                        if did not in dnt_ids:
                            warnings.append(f"{rel}: orphan do-not-test id {did!r} in _hashes")
                        elif isinstance(entries, dict) and did not in entries:
                            warnings.append(f"{rel}: _hashes[{did!r}] has no matching translation")
                        if not isinstance(hval, str) or not HASH_RE.match(hval):
                            errors.append(f"{rel}: _hashes[{did!r}] invalid hash {hval!r}")
            elif doc is not None:
                errors.append(f"{rel}: root must be a JSON object")

        # Validate self-hosted/*.json shards
        sh_dir = child / "self-hosted"
        if sh_dir.is_dir():
            for shard in sorted(sh_dir.glob("*.json")):
                rel = f"locales/{lang}/self-hosted/{shard.name}"
                if shard.stem != shard.stem.lower():
                    errors.append(f"{rel}: shard filename must be lowercase")
                    continue
                cc = shard.stem.upper()
                if not CC_RE.match(cc) or cc not in country_codes:
                    errors.append(f"{rel}: shard filename country_code {cc!r} not in canonical data/countries.json")
                    continue
                try:
                    doc = json.loads(shard.read_text(encoding="utf-8"))
                except Exception as exc:
                    errors.append(f"{rel}: invalid JSON ({exc})")
                    continue
                if not isinstance(doc, dict):
                    errors.append(f"{rel}: root must be a JSON object")
                    continue
                if has_dash_abuse(doc):
                    errors.append(f"{rel}: found forbidden em-dash character (—)")
                if set(doc.keys()) != _OVERLAY_TOP_KEYS:
                    errors.append(f"{rel}: top-level keys must be {sorted(_OVERLAY_TOP_KEYS)}, got {sorted(doc.keys())}")
                errors.extend(
                    _validate_meta(doc.get("_meta"), lang, rel, allowed_keys=_META_KEYS_SH, expected_cc=cc)
                )
                shard_progs = programs_by_cc.get(cc, {})
                entries = doc.get("entries")
                hashes = doc.get("_hashes")
                if not isinstance(entries, dict):
                    errors.append(f"{rel}: entries must be an object")
                else:
                    for pid, fields in entries.items():
                        if pid not in shard_progs:
                            actual_cc = program_cc_by_id.get(pid)
                            if actual_cc:
                                warnings.append(
                                    f"{rel}: entry {pid!r} belongs to country_code {actual_cc!r}, not {cc!r}"
                                )
                            else:
                                warnings.append(f"{rel}: orphan program id {pid!r} in entries")
                            continue
                        if not isinstance(fields, dict) or not fields:
                            errors.append(f"{rel}: entries[{pid!r}] must be a non-empty object")
                            continue
                        prog = shard_progs[pid]
                        pid_hashes = hashes.get(pid) if isinstance(hashes, dict) else None
                        for fname, fval in fields.items():
                            if fname not in _VALID_SH_LOCALE_FIELDS:
                                errors.append(f"{rel}: entries[{pid!r}] has unknown field {fname!r}")
                                continue
                            if not isinstance(fval, str) or fval.strip() == "":
                                errors.append(f"{rel}: entries[{pid!r}].{fname} must be a non-empty string")
                            if not _canonical_field_present(prog, fname):
                                warnings.append(
                                    f"{rel}: entries[{pid!r}].{fname} is orphan (canonical field is empty/null)"
                                )
                            elif not isinstance(pid_hashes, dict) or fname not in pid_hashes:
                                errors.append(
                                    f"{rel}: entries[{pid!r}].{fname} has no _hashes entry; "
                                    "run scripts/i18n_sync.py --update-hashes"
                                )
                if not isinstance(hashes, dict):
                    errors.append(f"{rel}: _hashes must be an object")
                else:
                    for pid, fhashes in hashes.items():
                        if pid not in shard_progs:
                            actual_cc = program_cc_by_id.get(pid)
                            if actual_cc:
                                warnings.append(
                                    f"{rel}: _hashes[{pid!r}] belongs to country_code {actual_cc!r}, not {cc!r}"
                                )
                            else:
                                warnings.append(f"{rel}: orphan program id {pid!r} in _hashes")
                            continue
                        if not isinstance(fhashes, dict) or not fhashes:
                            errors.append(f"{rel}: _hashes[{pid!r}] must be a non-empty object")
                            continue
                        prog = shard_progs[pid]
                        pid_entries = entries.get(pid) if isinstance(entries, dict) else None
                        for fname, hval in fhashes.items():
                            if fname not in _VALID_SH_LOCALE_FIELDS:
                                errors.append(f"{rel}: _hashes[{pid!r}] has unknown field {fname!r}")
                                continue
                            if not isinstance(hval, str) or not HASH_RE.match(hval):
                                errors.append(f"{rel}: _hashes[{pid!r}].{fname} invalid hash {hval!r}")
                            if not _canonical_field_present(prog, fname):
                                warnings.append(
                                    f"{rel}: _hashes[{pid!r}].{fname} is orphan (canonical field is empty/null)"
                                )
                            elif not isinstance(pid_entries, dict) or fname not in pid_entries:
                                warnings.append(
                                    f"{rel}: _hashes[{pid!r}].{fname} has no matching translation"
                                )

    return errors


if __name__ == "__main__":
    data_dir = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("data")
    root = data_dir.resolve().parent
    errs = validate_all(data_dir)
    locale_warnings: list[str] = []
    errs.extend(validate_locales(root, locale_warnings))
    if locale_warnings:
        print(f"WARNING: {len(locale_warnings)} orphan/moved translation(s) "
              "(non-blocking; clean up with scripts/i18n_sync.py --reconcile-moves --prune-orphans):")
        for w in locale_warnings[:30]:
            print(" -", w)
        if len(locale_warnings) > 30:
            print(f" - ... and {len(locale_warnings) - 30} more")
    if errs:
        print(f"FAILED with {len(errs)} error(s):")
        for e in errs[:30]:
            print(" -", e)
        sys.exit(1)
    progs = []
    for pfile in sorted((data_dir / "self-hosted").glob("*.json")):
        progs.extend(json.loads(pfile.read_text(encoding="utf-8")))
    dnt = json.loads((data_dir / "do-not-test.json").read_text(encoding="utf-8"))
    locales = i18n.list_locales(root, include_base=True)
    print("OK! Zero validation errors.")
    print("  Total programs:", len(progs))
    print("  By program_type:", dict(Counter(p["program_type"] for p in progs)))
    print("  By category:", dict(Counter(p["category"] for p in progs)))
    print("  By source:", dict(Counter(p["source"] for p in progs)))
    print("  By safe_harbor:", dict(Counter(p["safe_harbor"] for p in progs)))
    print("  Do-not-test warnings:", len(dnt))
    print("  Locales validated:", locales)
