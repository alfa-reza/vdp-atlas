#!/usr/bin/env python3
"""Validator for platform datasets (data/platforms/*.json) and scope sidecars
(data/platforms/scopes/*.json).

Supports both schemas during migration:
- Compact schema (schema_version omitted or 1): single compact record shape
  for platforms that have not moved to a per-platform schema yet.
- Per-platform schema (schema_version: 2): shared hosted or minimal external
  core plus strict per-platform `platform_data` extensions
  (schema/platforms/<platform>.schema.json) and required scope asset sidecars
  (data/platforms/scopes/<platform>.json) for hosted platforms.

Platform entries are synced automatically from vdp-atlas-scraper, not
hand-verified, so safe_harbor is never "explicit", country_code is a
domain-derived inference checked against data/countries.json, and
org_type is a domain-derived classification.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

PLATFORMS = {
    "hackerone-hosted", "hackerone-external", "bugcrowd", "intigriti",
    "yeswehack", "immunefi", "bugbountych", "gobugfree", "whitehub",
    "bugbase", "hackenproof", "bugbop", "standoff365", "issuehunt",
    "redstorm", "secuna",
}
EXTERNAL_PLATFORMS = {"hackerone-external"}
PER_PLATFORM_PLATFORMS = {
    "hackerone-hosted",
    "hackerone-external",
    "bugcrowd",
    "intigriti",
    "yeswehack",
}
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

HOSTED_REQUIRED = COMPACT_REQUIRED + ["platform_data"]
HOSTED_ALLOWED = set(HOSTED_REQUIRED)

EXTERNAL_REQUIRED = [
    "id", "platform", "name", "program_url", "website",
    "country_code", "country_basis", "org_type", "platform_data",
]
EXTERNAL_ALLOWED = set(EXTERNAL_REQUIRED) | {
    "policy_url", "disclosure_url", "contact_email",
}

PLATFORM_DATA_REQUIRED: dict[str, set[str]] = {
    "hackerone-hosted": {"handle", "native_id", "team_state", "triage_active", "base_bounty", "bounty_table"},
    "hackerone-external": {
        "team_handle", "team_id", "team_name",
        "external_program_id", "external_program_handle", "external_program_name",
    },
    "bugcrowd": {"slug", "brief_url", "category", "catalog_fallback", "reward_ranges"},
    "intigriti": {
        "company_handle", "handle", "native_id", "status",
        "confidentiality_level", "tac_required", "two_factor_required",
        "min_bounty_currency", "scope_updated_at",
    },
    "yeswehack": {
        "slug", "business_unit_name", "business_unit_slug",
        "business_unit_currency", "country", "activity_area",
        "gift", "hall_of_fame", "last_update_at",
    },
}

SCOPE_ASSET_EXTRA_FIELDS: dict[str, set[str]] = {
    "hackerone-hosted": {"eligible_for_bounty"},
    "bugcrowd": {"group_index"},
    "intigriti": {"bounty_tier"},
}

URL_RE = re.compile(r"^https?://[^\s]+$")
BRIEF_URL_RE = re.compile(r"^(/|https?://)[^\s]+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ISO_UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
ID_RE = re.compile(r"^[a-z0-9-]+$")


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


def _check_exact_keys(obj: dict, required: set[str], where: str, errors: list[str]) -> bool:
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


def _validate_platform_data(platform: str, pdata: object, where: str, errors: list[str]) -> None:
    if not isinstance(pdata, dict):
        errors.append(f"{where}: platform_data must be an object")
        return

    req = PLATFORM_DATA_REQUIRED[platform]
    _check_exact_keys(pdata, req, f"{where}.platform_data", errors)

    if platform == "hackerone-hosted":
        if not _is_nonempty_str(pdata.get("handle")):
            errors.append(f"{where}.platform_data: handle must be non-empty string")
        if not _is_nullable_str(pdata.get("native_id")):
            errors.append(f"{where}.platform_data: native_id must be string or null")
        if not _is_nullable_str(pdata.get("team_state")):
            errors.append(f"{where}.platform_data: team_state must be string or null")
        if not _is_nullable_bool(pdata.get("triage_active")):
            errors.append(f"{where}.platform_data: triage_active must be boolean or null")
        if not _is_nullable_num(pdata.get("base_bounty")):
            errors.append(f"{where}.platform_data: base_bounty must be number or null")
        btable = pdata.get("bounty_table")
        if not isinstance(btable, list):
            errors.append(f"{where}.platform_data: bounty_table must be a list")
        else:
            tier_keys = {"low", "medium", "high", "critical"}
            for j, row in enumerate(btable):
                rwhere = f"{where}.platform_data.bounty_table[{j}]"
                if not isinstance(row, dict):
                    errors.append(f"{rwhere}: row must be an object")
                    continue
                _check_exact_keys(row, tier_keys, rwhere, errors)
                for tk in tier_keys:
                    if not _is_nullable_num(row.get(tk)):
                        errors.append(f"{rwhere}.{tk}: must be number or null")

    elif platform == "hackerone-external":
        for k in req:
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")

    elif platform == "bugcrowd":
        if not _is_nonempty_str(pdata.get("slug")):
            errors.append(f"{where}.platform_data: slug must be non-empty string")
        burl = pdata.get("brief_url")
        if not isinstance(burl, str) or not BRIEF_URL_RE.match(burl):
            errors.append(f"{where}.platform_data: brief_url must be a relative path or http(s) URL")
        cat = pdata.get("category")
        if cat is not None and cat not in {"bug_bounty", "vdp"}:
            errors.append(f"{where}.platform_data: invalid category {cat!r}")
        if not isinstance(pdata.get("catalog_fallback"), bool):
            errors.append(f"{where}.platform_data: catalog_fallback must be boolean")
        rr = pdata.get("reward_ranges")
        if not isinstance(rr, list):
            errors.append(f"{where}.platform_data: reward_ranges must be a list")
        else:
            for j, grp in enumerate(rr):
                gwhere = f"{where}.platform_data.reward_ranges[{j}]"
                if not isinstance(grp, dict):
                    errors.append(f"{gwhere}: must be an object")
                    continue
                _check_exact_keys(grp, {"group_index", "group_id", "group_name", "tiers"}, gwhere, errors)
                gidx = grp.get("group_index")
                if type(gidx) is not int or gidx < 0:
                    errors.append(f"{gwhere}.group_index: must be non-negative integer")
                if not _is_nullable_str(grp.get("group_id")):
                    errors.append(f"{gwhere}.group_id: must be string or null")
                if not _is_nullable_str(grp.get("group_name")):
                    errors.append(f"{gwhere}.group_name: must be string or null")
                tiers = grp.get("tiers")
                if not isinstance(tiers, dict):
                    errors.append(f"{gwhere}.tiers: must be an object")
                else:
                    for tname, tval in tiers.items():
                        twhere = f"{gwhere}.tiers[{tname!r}]"
                        if not isinstance(tval, dict):
                            errors.append(f"{twhere}: must be an object")
                            continue
                        _check_exact_keys(tval, {"min", "max"}, twhere, errors)
                        if not _is_nullable_num(tval.get("min")) or not _is_nullable_num(tval.get("max")):
                            errors.append(f"{twhere}: min/max must be number or null")

    elif platform == "intigriti":
        if not _is_nonempty_str(pdata.get("company_handle")):
            errors.append(f"{where}.platform_data: company_handle must be non-empty string")
        if not _is_nonempty_str(pdata.get("handle")):
            errors.append(f"{where}.platform_data: handle must be non-empty string")
        for k in ("native_id", "status", "confidentiality_level", "min_bounty_currency"):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        for k in ("tac_required", "two_factor_required"):
            if not _is_nullable_bool(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be boolean or null")
        sua = pdata.get("scope_updated_at")
        if sua is not None and (not isinstance(sua, str) or not ISO_UTC_RE.match(sua)):
            errors.append(
                f"{where}.platform_data.scope_updated_at: must be UTC ISO-8601 string (YYYY-MM-DDTHH:MM:SSZ) or null"
            )

    elif platform == "yeswehack":
        if not _is_nonempty_str(pdata.get("slug")):
            errors.append(f"{where}.platform_data: slug must be non-empty string")
        for k in ("business_unit_name", "business_unit_slug", "business_unit_currency", "country", "activity_area"):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        for k in ("gift", "hall_of_fame"):
            if not _is_nullable_bool(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be boolean or null")
        lua = pdata.get("last_update_at")
        if lua is not None and (not isinstance(lua, str) or not ISO_UTC_RE.match(lua)):
            errors.append(
                f"{where}.platform_data.last_update_at: must be UTC ISO-8601 string (YYYY-MM-DDTHH:MM:SSZ) or null"
            )


def _validate_scope_asset(platform: str, asset: object, where: str, errors: list[str]) -> None:
    if not isinstance(asset, dict):
        errors.append(f"{where}: asset must be an object")
        return
    allowed = {"target", "type"} | SCOPE_ASSET_EXTRA_FIELDS.get(platform, set())
    extra = sorted(set(asset.keys()) - allowed)
    if extra:
        errors.append(f"{where}: unexpected asset keys {', '.join(extra)}")
    if not _is_nonempty_str(asset.get("target")):
        errors.append(f"{where}: target must be non-empty string")
    if not _is_nonempty_str(asset.get("type")):
        errors.append(f"{where}: type must be non-empty string")
    if platform == "hackerone-hosted" and "eligible_for_bounty" in asset:
        if not _is_nullable_bool(asset.get("eligible_for_bounty")):
            errors.append(f"{where}: eligible_for_bounty must be boolean or null")
    if platform == "bugcrowd" and "group_index" in asset:
        gidx = asset.get("group_index")
        if gidx is not None and (type(gidx) is not int or gidx < 0):
            errors.append(f"{where}: group_index must be non-negative integer or null")
    if platform == "intigriti" and "bounty_tier" in asset:
        if not _is_nullable_str(asset.get("bounty_tier")):
            errors.append(f"{where}: bounty_tier must be string or null")


def _validate_scope_sidecars(
    plat_dir: pathlib.Path,
    platform_meta: dict[str, dict],
    errors: list[str],
) -> None:
    scopes_dir = plat_dir / "scopes"
    seen_sidecars: set[str] = set()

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
            if meta["schema_version"] != 2:
                errors.append(
                    f"scopes/{sfile.name}: scope sidecar is only allowed for per-platform schema (schema_version: 2)"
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
            if doc.get("schema_version") != 2:
                errors.append(f"scopes/{sfile.name}: schema_version must be 2")
            if doc.get("platform") != platform:
                errors.append(f"scopes/{sfile.name}: top-level platform {doc.get('platform')!r} != {platform!r}")
            sidecar_synced_at = str(doc.get("synced_at", ""))
            if not DATE_RE.match(sidecar_synced_at):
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
                        _validate_scope_asset(platform, asset, f"{ewhere}.in_scope[{idx}]", errors)
                    if prog.get("scope_in_count") is not None and len(in_list) != prog["scope_in_count"]:
                        errors.append(
                            f"{ewhere}: in_scope length {len(in_list)} != scope_in_count {prog['scope_in_count']}"
                        )
                if not isinstance(out_list, list):
                    errors.append(f"{ewhere}.out_of_scope: must be a list")
                else:
                    for idx, asset in enumerate(out_list):
                        _validate_scope_asset(platform, asset, f"{ewhere}.out_of_scope[{idx}]", errors)
                    if prog.get("scope_out_count") is not None and len(out_list) != prog["scope_out_count"]:
                        errors.append(
                            f"{ewhere}: out_of_scope length {len(out_list)} != scope_out_count {prog['scope_out_count']}"
                        )

            for pid, prog in progs.items():
                if prog.get("scope_in_count") is not None or prog.get("scope_out_count") is not None:
                    if pid not in scopes_map:
                        errors.append(
                            f"scopes/{sfile.name}: missing scope entry for program {pid}"
                        )

    # Every hosted platform using the per-platform schema must have a scope sidecar file.
    for platform, meta in sorted(platform_meta.items()):
        if meta["schema_version"] == 2 and platform not in EXTERNAL_PLATFORMS:
            if platform not in seen_sidecars:
                errors.append(f"{platform}.json: missing required scope sidecar data/platforms/scopes/{platform}.json")


def validate_platforms(data_dir: pathlib.Path) -> list[str]:
    errors: list[str] = []
    plat_dir = data_dir / "platforms"
    if not plat_dir.is_dir():
        return errors

    countries_file = data_dir / "countries.json"
    valid_countries = {"GLOBAL"}
    if countries_file.is_file():
        valid_countries.update(
            c["country_code"] for c in json.loads(countries_file.read_text(encoding="utf-8"))
        )

    seen_ids: dict[str, str] = {}
    platform_meta: dict[str, dict] = {}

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
        if type(schema_version) is not int or schema_version not in (1, 2):
            errors.append(f"{pfile.name}: unsupported schema_version {schema_version!r}")
            continue
        if schema_version == 2 and platform not in PER_PLATFORM_PLATFORMS:
            errors.append(f"{pfile.name}: per-platform schema is not yet defined for {platform}")
            continue

        top_allowed = {"platform", "synced_at", "programs", "schema_version"}
        extra_top = sorted(set(doc.keys()) - top_allowed)
        if extra_top:
            errors.append(f"{pfile.name}: unexpected top-level keys {', '.join(extra_top)}")
        if doc.get("platform") != platform:
            errors.append(f"{pfile.name}: top-level platform {doc.get('platform')!r} != {platform!r}")
        synced_at = str(doc.get("synced_at", ""))
        if not DATE_RE.match(synced_at):
            errors.append(f"{pfile.name}: bad synced_at")
        entries = doc.get("programs")
        if not isinstance(entries, list):
            errors.append(f"{pfile.name}: programs must be a list")
            continue

        is_external_per_platform = schema_version == 2 and platform in EXTERNAL_PLATFORMS
        if schema_version == 1:
            required_keys = COMPACT_REQUIRED
            allowed_keys = COMPACT_ALLOWED
        elif is_external_per_platform:
            required_keys = EXTERNAL_REQUIRED
            allowed_keys = EXTERNAL_ALLOWED
        else:
            required_keys = HOSTED_REQUIRED
            allowed_keys = HOSTED_ALLOWED

        plat_progs: dict[str, dict] = {}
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

    _validate_scope_sidecars(plat_dir, platform_meta, errors)
    return errors


def main() -> int:
    data_dir = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("data")
    errors = validate_platforms(data_dir)
    if errors:
        print(f"platform validation failed: {len(errors)} error(s)")
        for e in errors[:50]:
            print(" -", e)
        return 1
    total = 0
    plat_dir = data_dir / "platforms"
    if plat_dir.is_dir():
        for pfile in sorted(plat_dir.glob("*.json")):
            doc = json.loads(pfile.read_text(encoding="utf-8"))
            total += len(doc.get("programs", []))
    print(f"platform validation OK: {total} platform programs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
