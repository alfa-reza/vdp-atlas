#!/usr/bin/env python3
"""Validator for the compact platform dataset (data/platforms/*.json).

Platform entries are synced automatically from vdp-atlas-scraper, not
hand-verified, so safe_harbor is never "explicit", country_code is a
domain-derived inference checked against data/countries.json, and
org_type is a domain-derived classification.
"""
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
SAFE_HARBOR = {"stated", "partial", "unknown"}
COUNTRY_BASIS = {"domain", "platform"}
ORG_TYPES = {"government", "education", "unknown"}
SUBMISSION_STATE = {"open", "paused", "closed", "invite_only"}
REQUIRED = [
    "id", "platform", "name", "program_url", "website", "country_code",
    "country_basis", "org_type", "offers_bounties", "reward_min",
    "reward_max", "reward_currency", "safe_harbor", "scope_in_count",
    "scope_out_count", "submission_state", "managed",
]
URL_RE = re.compile(r"^https?://[^\s]+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ID_RE = re.compile(r"^[a-z0-9-]+$")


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
        if doc.get("platform") != platform:
            errors.append(f"{pfile.name}: top-level platform {doc.get('platform')!r} != {platform!r}")
        if not DATE_RE.match(str(doc.get("synced_at", ""))):
            errors.append(f"{pfile.name}: bad synced_at")
        entries = doc.get("programs")
        if not isinstance(entries, list):
            errors.append(f"{pfile.name}: programs must be a list")
            continue

        for i, e in enumerate(entries):
            where = f"{pfile.name}[{i}]"
            if not isinstance(e, dict):
                errors.append(f"{where}: entry must be an object")
                continue
            for key in REQUIRED:
                if key not in e:
                    errors.append(f"{where}: missing {key}")
            eid = e.get("id", "")
            if not isinstance(eid, str) or not ID_RE.match(eid):
                errors.append(f"{where}: bad id {eid!r}")
            elif eid in seen_ids:
                errors.append(f"{where}: duplicate id {eid} (also {seen_ids[eid]})")
            else:
                seen_ids[eid] = where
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
                if v is not None and (isinstance(v, bool) or not isinstance(v, (int, float))):
                    errors.append(f"{where}: {field} must be number or null")
            rmin, rmax = e.get("reward_min"), e.get("reward_max")
            if isinstance(rmin, (int, float)) and isinstance(rmax, (int, float)) and rmin > rmax:
                errors.append(f"{where}: reward_min > reward_max")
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
