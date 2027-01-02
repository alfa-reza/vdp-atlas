"""Shared validation engine for platform datasets.

Per-platform modules (one file per platform in this package) declare their
required ``platform_data`` keys and field groups; this module owns the
helpers, the shared record checks, and the scope-sidecar validation.

Adding a field to a platform: edit that platform's module here plus its
schema in ``schema/platforms/``. Adding a platform: add one module and
register it in ``platform_validators/__init__.py``.
"""
from __future__ import annotations

import datetime
import json
import pathlib
import re
from functools import lru_cache

URL_RE = re.compile(r"^https?://[^\s]+$")
BRIEF_URL_RE = re.compile(r"^(/|https?://)[^\s]+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ISO_UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
ID_RE = re.compile(r"^[a-z0-9-]+$")

SAFE_HARBOR = {"stated", "partial", "unknown"}
COUNTRY_BASIS = {"domain", "platform"}
ORG_TYPES = {"government", "education", "unknown"}
SUBMISSION_STATE = {"open", "paused", "closed", "invite_only"}

COMPACT_REQUIRED = [
    "id", "platform", "name", "program_url", "website", "country_code",
    "country_basis", "org_type", "offers_bounties", "reward_min",
    "reward_max", "reward_currency", "safe_harbor", "scope_in_count",
    "scope_out_count", "submission_state", "managed",
]
COMPACT_ALLOWED = set(COMPACT_REQUIRED) | {"policy_url", "disclosure_url", "contact_email"}
PLATFORM_REQUIRED = COMPACT_REQUIRED + ["platform_data"]
PLATFORM_ALLOWED = set(PLATFORM_REQUIRED)
EXTERNAL_REQUIRED = [
    "id", "platform", "name", "program_url", "website",
    "country_code", "country_basis", "org_type", "platform_data",
]
EXTERNAL_ALLOWED = set(EXTERNAL_REQUIRED) | {"policy_url", "disclosure_url", "contact_email"}

# Populated by platform_validators/__init__.py from the per-platform modules.
REGISTRY: dict = {}
PLATFORMS: set = set()
PER_PLATFORM_PLATFORMS: set = set()
RECONCILED_PLATFORMS: set = set()
EXTERNAL_PLATFORMS: set = {"hackerone-external"}
PLATFORM_DATA_REQUIRED: dict = {}
PLATFORM_DATA_RECONCILED_REQUIRED: dict = {}
SCOPE_ASSET_EXTRA_FIELDS: dict = {}
SCOPE_ASSET_REQUIRED_EXTRA_FIELDS: dict = {}
SCOPE_ASSET_RECONCILED_EXTRA_FIELDS: dict = {}
SCOPE_ASSET_RECONCILED_REQUIRED_EXTRA_FIELDS: dict = {}


def _is_num(val: object) -> bool:
    return not isinstance(val, bool) and isinstance(val, (int, float))


def _is_nonempty_str(val: object) -> bool:
    return isinstance(val, str) and bool(val.strip())


def _is_nullable_str(val: object) -> bool:
    return val is None or isinstance(val, str)


def _is_nullable_bool(val: object) -> bool:
    return val is None or isinstance(val, bool)


def _is_nullable_num(val: object) -> bool:
    return val is None or _is_num(val)


def _is_str_list(val: object) -> bool:
    return isinstance(val, list) and all(isinstance(x, str) for x in val)


def _is_nullable_nonneg_num(val: object) -> bool:
    return val is None or (_is_num(val) and val >= 0)


def _is_nullable_int(val: object, min_value: int | None = None) -> bool:
    if val is None:
        return True
    if type(val) is not int:
        return False
    return min_value is None or val >= min_value


@lru_cache(maxsize=8192)
def _is_real_date(val: str) -> bool:
    # Reject impossible calendar values (e.g. 2026-02-30) that DATE_RE accepts.
    try:
        datetime.date(int(val[0:4]), int(val[5:7]), int(val[8:10]))
    except ValueError:
        return False
    return True


@lru_cache(maxsize=8192)
def _is_real_iso_utc(val: str) -> bool:
    # Reject impossible values such as 2026-02-30T99:99:99Z.
    try:
        datetime.datetime(int(val[0:4]), int(val[5:7]), int(val[8:10]),
                          int(val[11:13]), int(val[14:16]), int(val[17:19]))
    except ValueError:
        return False
    return True


def _is_nullable_iso_utc(val: object) -> bool:
    return val is None or (isinstance(val, str) and bool(ISO_UTC_RE.match(val)) and _is_real_iso_utc(val))


def _is_nullable_date(val: object) -> bool:
    return val is None or (isinstance(val, str) and bool(DATE_RE.match(val)) and _is_real_date(val))


def _is_nullable_url(val: object) -> bool:
    return val is None or (isinstance(val, str) and bool(URL_RE.match(val)))


def _check_exact_keys(obj: dict, required: set, where: str, errors: list) -> bool:
    ok = True
    missing = sorted(required - set(obj.keys()))
    extra = sorted(set(obj.keys()) - required)
    if missing:
        errors.append(f"{where}: missing keys {', '.join(missing)}")
        ok = False
    if extra:
        errors.append(f"{where}: unexpected keys {', '.join(extra)}")
        ok = False
    return ok


# Field-group kinds: (predicate, message suffix). ``check_fields`` walks these.
_GROUPS = [
    ("nonempty", _is_nonempty_str, "must be non-empty string"),
    ("strings", _is_nullable_str, "must be string or null"),
    ("bools", _is_nullable_bool, "must be boolean or null"),
    ("nums", _is_nullable_num, "must be number or null"),
    ("ints", lambda v: _is_nullable_int(v), "must be integer or null"),
    ("nonneg_ints", lambda v: _is_nullable_int(v, min_value=0), "must be non-negative integer or null"),
    ("nonneg_nums", _is_nullable_nonneg_num, "must be non-negative number or null"),
    ("dates", _is_nullable_date, "must be YYYY-MM-DD or null"),
    ("urls", _is_nullable_url, "must be http(s) URL or null"),
    ("str_lists", _is_str_list, "must be a list of strings"),
]


def check_fields(obj: dict, loc: str, errors: list, *, colon: bool = False,
                 iso_short: bool = False, url_label: str | None = None, **groups) -> None:
    """Check field groups on one object, e.g. strings=[...], bools=[...].

    Dot style: ``{loc}.{field}: must be ...``; colon style (legacy):
    ``{loc}: {field} must be ...``.
    """
    iso_msg = ("must be UTC ISO-8601 string or null" if iso_short
               else "must be UTC ISO-8601 string (YYYY-MM-DDTHH:MM:SSZ) or null")
    kinds = _GROUPS + [("isos", _is_nullable_iso_utc, iso_msg)]
    for name, pred, suffix in kinds:
        if name == "urls" and url_label:
            suffix = f"must be {url_label} or null"
        for k in groups.get(name, ()):
            if not pred(obj.get(k)):
                errors.append(f"{loc}: {k} {suffix}" if colon else f"{loc}.{k}: {suffix}")


def check_present(obj: dict, where: str, errors: list, *, nullable_str_lists=(), **groups) -> None:
    """check_fields restricted to keys present in a scope asset (colon messages)."""
    present = {name: [k for k in keys if k in obj] for name, keys in groups.items()}
    check_fields(obj, where, errors, colon=True, iso_short=True, **present)
    for k in nullable_str_lists:
        if k in obj and obj.get(k) is not None and not _is_str_list(obj.get(k)):
            errors.append(f"{where}: {k} must be a list of strings or null")


def nullable_obj(val: object, loc: str, errors: list, keys: set | None = None) -> dict | None:
    """Return val if it is a dict (or None); append error otherwise."""
    if val is None:
        return None
    if not isinstance(val, dict):
        errors.append(f"{loc}: must be object or null")
        return None
    if keys is not None:
        _check_exact_keys(val, keys, loc, errors)
    return val


def rows(val: object, loc: str, errors: list, keys: set, *, list_msg=None, row_msg="must be an object", **groups) -> None:
    """Validate a list of exact-key row objects with field groups."""
    if not isinstance(val, list):
        errors.append(list_msg or f"{loc}: must be a list")
        return
    for j, row in enumerate(val):
        rloc = f"{loc}[{j}]"
        if not isinstance(row, dict):
            errors.append(f"{rloc}: {row_msg}")
            continue
        _check_exact_keys(row, keys, rloc, errors)
        check_fields(row, rloc, errors, **groups)


def dict_rows(val: object, loc: str, errors: list, keys: set, **groups) -> None:
    """Validate a map of name -> exact-key row objects with field groups."""
    if not isinstance(val, dict):
        errors.append(f"{loc}: must be an object")
        return
    for name, row in val.items():
        rloc = f"{loc}[{name!r}]"
        if not isinstance(row, dict):
            errors.append(f"{rloc}: must be an object")
            continue
        _check_exact_keys(row, keys, rloc, errors)
        check_fields(row, rloc, errors, **groups)


def check_pair(row: dict, loc: str, errors: list, a: str, b: str) -> None:
    if not _is_nullable_num(row.get(a)) or not _is_nullable_num(row.get(b)):
        errors.append(f"{loc}: {a}/{b} must be number or null")


def _validate_platform_data(platform: str, pdata: object, where: str, errors: list) -> None:
    if not isinstance(pdata, dict):
        errors.append(f"{where}: platform_data must be an object")
        return
    _check_exact_keys(pdata, PLATFORM_DATA_REQUIRED[platform], f"{where}.platform_data", errors)
    REGISTRY[platform].check_v2(pdata, where, errors)


def _validate_platform_data_reconciled(platform: str, pdata: object, where: str, errors: list) -> None:
    if not isinstance(pdata, dict):
        errors.append(f"{where}: platform_data must be an object")
        return
    _check_exact_keys(pdata, PLATFORM_DATA_RECONCILED_REQUIRED[platform], f"{where}.platform_data", errors)
    REGISTRY[platform].check_v3(pdata, where, errors)


def _validate_scope_asset(platform: str, asset: object, where: str, errors: list,
                          schema_version: int = 2) -> None:
    if not isinstance(asset, dict):
        errors.append(f"{where}: asset must be an object")
        return
    if schema_version == 3 and platform in SCOPE_ASSET_RECONCILED_EXTRA_FIELDS:
        extra_fields = SCOPE_ASSET_RECONCILED_EXTRA_FIELDS[platform]
        required_extra = SCOPE_ASSET_RECONCILED_REQUIRED_EXTRA_FIELDS[platform]
    else:
        extra_fields = SCOPE_ASSET_EXTRA_FIELDS.get(platform, set())
        required_extra = SCOPE_ASSET_REQUIRED_EXTRA_FIELDS.get(platform, set())
    allowed = {"target", "type"} | extra_fields
    extra = sorted(set(asset.keys()) - allowed)
    if extra:
        errors.append(f"{where}: unexpected asset keys {', '.join(extra)}")
    missing = sorted(required_extra - set(asset.keys()))
    if missing:
        errors.append(f"{where}: missing asset keys {', '.join(missing)}")
    if not _is_nonempty_str(asset.get("target")):
        errors.append(f"{where}: target must be non-empty string")
    if not _is_nonempty_str(asset.get("type")):
        errors.append(f"{where}: type must be non-empty string")
    check_asset = getattr(REGISTRY.get(platform), "check_asset", None)
    if check_asset is not None:
        check_asset(asset, where, errors, schema_version)


def _validate_scope_sidecars(plat_dir: pathlib.Path, platform_meta: dict, errors: list) -> None:
    scopes_dir = plat_dir / "scopes"
    seen_sidecars: set = set()
    if scopes_dir.is_dir():
        for sfile in sorted(scopes_dir.glob("*.json")):
            platform = sfile.stem
            seen_sidecars.add(platform)
            if platform not in PLATFORMS:
                errors.append(f"scopes/{sfile.name}: unknown platform sidecar file")
                continue
            if platform in EXTERNAL_PLATFORMS:
                errors.append(f"scopes/{sfile.name}: external platform must not have scope sidecar")
                continue
            meta = platform_meta.get(platform)
            if meta is None:
                errors.append(f"scopes/{sfile.name}: missing primary data/platforms/{platform}.json")
                continue
            if meta["schema_version"] not in (2, 3):
                errors.append(
                    f"scopes/{sfile.name}: scope sidecar is only allowed for per-platform schema (schema_version: 2 or 3)"
                )
                continue
            try:
                doc = json.loads(sfile.read_text(encoding="utf-8"))
            except json.JSONDecodeError as e:
                errors.append(f"scopes/{sfile.name}: invalid JSON: {e}")
                continue
            if not isinstance(doc, dict):
                errors.append(f"scopes/{sfile.name}: top level must be an object")
                continue
            _check_exact_keys(doc, {"schema_version", "platform", "synced_at", "scopes"}, f"scopes/{sfile.name}", errors)
            sidecar_sv = doc.get("schema_version")
            if type(sidecar_sv) is not int or sidecar_sv not in (2, 3):
                errors.append(f"scopes/{sfile.name}: schema_version must be 2 or 3")
            elif sidecar_sv != meta["schema_version"]:
                errors.append(
                    f"scopes/{sfile.name}: schema_version {sidecar_sv!r} != primary {meta['schema_version']!r}"
                )
            if doc.get("platform") != platform:
                errors.append(f"scopes/{sfile.name}: top-level platform {doc.get('platform')!r} != {platform!r}")
            sidecar_synced_at = str(doc.get("synced_at", ""))
            if not DATE_RE.match(sidecar_synced_at) or not _is_real_date(sidecar_synced_at):
                errors.append(f"scopes/{sfile.name}: bad synced_at")
            elif sidecar_synced_at != meta["synced_at"]:
                errors.append(
                    f"scopes/{sfile.name}: synced_at {sidecar_synced_at!r} != primary {meta['synced_at']!r}"
                )
            scopes_map = doc.get("scopes")
            if not isinstance(scopes_map, dict):
                errors.append(f"scopes/{sfile.name}: scopes must be an object")
                continue
            progs = meta["programs"]
            for pid, entry in scopes_map.items():
                ewhere = f"scopes/{sfile.name}[{pid}]"
                if not isinstance(pid, str) or not ID_RE.match(pid):
                    errors.append(f"{ewhere}: bad program id")
                    continue
                prog = progs.get(pid)
                if prog is None:
                    errors.append(f"{ewhere}: program id not found in {platform}.json")
                    continue
                if prog.get("scope_in_count") is None and prog.get("scope_out_count") is None:
                    errors.append(
                        f"{ewhere}: program has null scope counts and must be omitted from scope sidecar"
                    )
                    continue
                if not isinstance(entry, dict):
                    errors.append(f"{ewhere}: scope entry must be an object")
                    continue
                _check_exact_keys(entry, {"in_scope", "out_of_scope"}, ewhere, errors)
                in_list = entry.get("in_scope")
                out_list = entry.get("out_of_scope")
                if not isinstance(in_list, list):
                    errors.append(f"{ewhere}.in_scope: must be a list")
                else:
                    for idx, asset in enumerate(in_list):
                        _validate_scope_asset(
                            platform, asset, f"{ewhere}.in_scope[{idx}]", errors,
                            schema_version=meta["schema_version"],
                        )
                    if prog.get("scope_in_count") is not None and len(in_list) != prog["scope_in_count"]:
                        errors.append(
                            f"{ewhere}: in_scope length {len(in_list)} != scope_in_count {prog['scope_in_count']}"
                        )
                if not isinstance(out_list, list):
                    errors.append(f"{ewhere}.out_of_scope: must be a list")
                else:
                    for idx, asset in enumerate(out_list):
                        _validate_scope_asset(
                            platform, asset, f"{ewhere}.out_of_scope[{idx}]", errors,
                            schema_version=meta["schema_version"],
                        )
                    if prog.get("scope_out_count") is not None and len(out_list) != prog["scope_out_count"]:
                        errors.append(
                            f"{ewhere}: out_of_scope length {len(out_list)} != scope_out_count {prog['scope_out_count']}"
                        )
            for pid, prog in progs.items():
                if prog.get("scope_in_count") is not None or prog.get("scope_out_count") is not None:
                    if pid not in scopes_map:
                        errors.append(f"scopes/{sfile.name}: missing scope entry for program {pid}")
    for platform, meta in sorted(platform_meta.items()):
        if meta["schema_version"] in (2, 3) and platform not in EXTERNAL_PLATFORMS:
            if platform not in seen_sidecars:
                errors.append(f"{platform}.json: missing required scope sidecar data/platforms/scopes/{platform}.json")


def validate_platforms(data_dir: pathlib.Path) -> list:
    errors: list = []
    plat_dir = data_dir / "platforms"
    if not plat_dir.is_dir():
        return errors
    countries_file = data_dir / "countries.json"
    valid_countries = {"GLOBAL"}
    if countries_file.is_file():
        valid_countries.update(
            c["country_code"] for c in json.loads(countries_file.read_text(encoding="utf-8"))
        )
    seen_ids: dict = {}
    platform_meta: dict = {}
    for pfile in sorted(plat_dir.glob("*.json")):
        platform = pfile.stem
        if platform not in PLATFORMS:
            errors.append(f"{pfile.name}: unknown platform file")
            continue
        try:
            doc = json.loads(pfile.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"{pfile.name}: invalid JSON: {e}")
            continue
        if not isinstance(doc, dict):
            errors.append(f"{pfile.name}: top level must be an object")
            continue
        schema_version = doc.get("schema_version", 1)
        if type(schema_version) is not int or schema_version not in (1, 2, 3):
            errors.append(f"{pfile.name}: unsupported schema_version {schema_version!r}")
            continue
        if schema_version == 2 and platform not in PER_PLATFORM_PLATFORMS:
            errors.append(f"{pfile.name}: per-platform schema is not yet defined for {platform}")
            continue
        if schema_version == 3 and platform not in RECONCILED_PLATFORMS:
            errors.append(f"{pfile.name}: schema_version 3 is not defined for {platform}")
            continue
        top_allowed = {"platform", "synced_at", "programs", "schema_version"}
        extra_top = sorted(set(doc.keys()) - top_allowed)
        if extra_top:
            errors.append(f"{pfile.name}: unexpected top-level keys {', '.join(extra_top)}")
        if doc.get("platform") != platform:
            errors.append(f"{pfile.name}: top-level platform {doc.get('platform')!r} != {platform!r}")
        synced_at = str(doc.get("synced_at", ""))
        if not DATE_RE.match(synced_at) or not _is_real_date(synced_at):
            errors.append(f"{pfile.name}: bad synced_at")
        entries = doc.get("programs")
        if not isinstance(entries, list):
            errors.append(f"{pfile.name}: programs must be a list")
            continue
        is_external_per_platform = schema_version in (2, 3) and platform in EXTERNAL_PLATFORMS
        if schema_version == 1:
            required_keys, allowed_keys = COMPACT_REQUIRED, COMPACT_ALLOWED
        elif is_external_per_platform:
            required_keys, allowed_keys = EXTERNAL_REQUIRED, EXTERNAL_ALLOWED
        else:
            required_keys, allowed_keys = PLATFORM_REQUIRED, PLATFORM_ALLOWED
        plat_progs: dict = {}
        platform_meta[platform] = {
            "schema_version": schema_version,
            "synced_at": synced_at,
            "programs": plat_progs,
        }
        for i, e in enumerate(entries):
            where = f"{pfile.name}[{i}]"
            if not isinstance(e, dict):
                errors.append(f"{where}: entry must be an object")
                continue
            for key in required_keys:
                if key not in e:
                    errors.append(f"{where}: missing {key}")
            extra_keys = sorted(set(e.keys()) - allowed_keys)
            if extra_keys:
                errors.append(f"{where}: unexpected keys {', '.join(extra_keys)}")
            eid = e.get("id", "")
            if not isinstance(eid, str) or not ID_RE.match(eid):
                errors.append(f"{where}: bad id {eid!r}")
            elif eid in seen_ids:
                errors.append(f"{where}: duplicate id {eid} (also {seen_ids[eid]})")
            else:
                seen_ids[eid] = where
                plat_progs[eid] = e
            if e.get("platform") != platform:
                errors.append(f"{where}: platform {e.get('platform')!r} != file {platform!r}")
            if not isinstance(e.get("name"), str) or not e["name"].strip():
                errors.append(f"{where}: empty name")
            if not URL_RE.match(str(e.get("program_url", ""))):
                errors.append(f"{where}: bad program_url")
            for url_field in ("website", "policy_url", "disclosure_url"):
                uval = e.get(url_field)
                if uval is not None and not URL_RE.match(str(uval)):
                    errors.append(f"{where}: bad {url_field}")
            email = e.get("contact_email")
            if email is not None and (not isinstance(email, str) or not email.strip()):
                errors.append(f"{where}: bad contact_email")
            cc = str(e.get("country_code", ""))
            if cc not in valid_countries:
                errors.append(f"{where}: invalid country_code {cc!r}")
            if e.get("country_basis") not in COUNTRY_BASIS:
                errors.append(f"{where}: bad country_basis")
            if e.get("org_type") not in ORG_TYPES:
                errors.append(f"{where}: bad org_type")
            if not is_external_per_platform:
                if e.get("safe_harbor") not in SAFE_HARBOR:
                    errors.append(f"{where}: bad safe_harbor")
                sub_state = e.get("submission_state")
                if sub_state is not None and sub_state not in SUBMISSION_STATE:
                    errors.append(f"{where}: bad submission_state")
                offers = e.get("offers_bounties")
                if offers is not None and not isinstance(offers, bool):
                    errors.append(f"{where}: offers_bounties must be boolean or null")
                if not isinstance(e.get("managed"), bool):
                    errors.append(f"{where}: managed must be boolean")
                for field in ("scope_in_count", "scope_out_count"):
                    v = e.get(field)
                    if v is not None and (type(v) is not int or v < 0):
                        errors.append(f"{where}: {field} must be non-negative integer or null")
                for field in ("reward_min", "reward_max"):
                    v = e.get(field)
                    if v is not None and not _is_num(v):
                        errors.append(f"{where}: {field} must be number or null")
                rmin, rmax = e.get("reward_min"), e.get("reward_max")
                if _is_num(rmin) and _is_num(rmax) and rmin > rmax:
                    errors.append(f"{where}: reward_min > reward_max")
            if schema_version == 2:
                _validate_platform_data(platform, e.get("platform_data"), where, errors)
            elif schema_version == 3:
                _validate_platform_data_reconciled(platform, e.get("platform_data"), where, errors)
    _validate_scope_sidecars(plat_dir, platform_meta, errors)
    return errors
