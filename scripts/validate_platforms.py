#!/usr/bin/env python3
"""Validator for platform datasets (data/platforms/*.json) and scope sidecars
(data/platforms/scopes/*.json).

Supports all active schema versions during migration:
- Compact schema (schema_version omitted or 1): single compact record shape
  for platforms that have not moved to a per-platform schema yet.
- Per-platform schema (schema_version: 2): shared platform-program or minimal external-reference
  core plus strict per-platform `platform_data` extensions
  (schema/platforms/<platform>.schema.json) and required scope asset sidecars
  (data/platforms/scopes/<platform>.json) for platform programs.
- Reconciled per-platform schema (schema_version: 3): expanded schemas for
  the initial five platforms (`hackerone-platform`, `hackerone-external`,
  `bugcrowd`, `intigriti`, `yeswehack`) after reconciling deferred structured
  fields from the raw-data audit; schema_version 2 remains accepted for
  those five datasets until production sync writes their updated payloads
  and sidecars.

Platform entries are synced automatically from vdp-atlas-scraper, not
hand-verified, so safe_harbor is never "explicit", country_code is a
domain-derived inference checked against data/countries.json, and
org_type is a domain-derived classification.

Implementation lives in the `platform_validators` package next to this file:
shared engine in `core.py`, one module per platform. This file is the
documented entry point (`python3 scripts/validate_platforms.py data`) and
re-exports the public names for existing importers.
"""
from __future__ import annotations

import json
import pathlib
import sys

# Support both invocation modes without touching sys.path: as a package
# module (`python3 -m scripts.validate_platforms`, __package__ == "scripts")
# use relative imports; as a plain script or top-level module, use absolute.
if __package__:
    from .platform_validators import YESWEHACK_ASSET_VALUES, core
    from .platform_validators.core import (
        BRIEF_URL_RE,
        COMPACT_ALLOWED,
        COMPACT_REQUIRED,
        COUNTRY_BASIS,
        DATE_RE,
        EXTERNAL_ALLOWED,
        EXTERNAL_PLATFORMS,
        EXTERNAL_REQUIRED,
        PLATFORM_ALLOWED,
        PLATFORM_REQUIRED,
        ID_RE,
        ISO_UTC_RE,
        ORG_TYPES,
        PER_PLATFORM_PLATFORMS,
        PLATFORMS,
        PLATFORM_DATA_RECONCILED_REQUIRED,
        PLATFORM_DATA_REQUIRED,
        RECONCILED_PLATFORMS,
        SAFE_HARBOR,
        SCOPE_ASSET_EXTRA_FIELDS,
        SCOPE_ASSET_RECONCILED_EXTRA_FIELDS,
        SCOPE_ASSET_RECONCILED_REQUIRED_EXTRA_FIELDS,
        SCOPE_ASSET_REQUIRED_EXTRA_FIELDS,
        SUBMISSION_STATE,
        URL_RE,
        _check_exact_keys,
        _is_nonempty_str,
        _is_num,
        _is_nullable_bool,
        _is_nullable_date,
        _is_nullable_int,
        _is_nullable_iso_utc,
        _is_nullable_nonneg_num,
        _is_nullable_num,
        _is_nullable_str,
        _is_nullable_url,
        _is_str_list,
        _validate_platform_data,
        _validate_platform_data_reconciled,
        _validate_scope_asset,
        _validate_scope_sidecars,
        validate_platforms,
    )
else:
    from platform_validators import YESWEHACK_ASSET_VALUES, core
    from platform_validators.core import (
        BRIEF_URL_RE,
        COMPACT_ALLOWED,
        COMPACT_REQUIRED,
        COUNTRY_BASIS,
        DATE_RE,
        EXTERNAL_ALLOWED,
        EXTERNAL_PLATFORMS,
        EXTERNAL_REQUIRED,
        PLATFORM_ALLOWED,
        PLATFORM_REQUIRED,
        ID_RE,
        ISO_UTC_RE,
        ORG_TYPES,
        PER_PLATFORM_PLATFORMS,
        PLATFORMS,
        PLATFORM_DATA_RECONCILED_REQUIRED,
        PLATFORM_DATA_REQUIRED,
        RECONCILED_PLATFORMS,
        SAFE_HARBOR,
        SCOPE_ASSET_EXTRA_FIELDS,
        SCOPE_ASSET_RECONCILED_EXTRA_FIELDS,
        SCOPE_ASSET_RECONCILED_REQUIRED_EXTRA_FIELDS,
        SCOPE_ASSET_REQUIRED_EXTRA_FIELDS,
        SUBMISSION_STATE,
        URL_RE,
        _check_exact_keys,
        _is_nonempty_str,
        _is_num,
        _is_nullable_bool,
        _is_nullable_date,
        _is_nullable_int,
        _is_nullable_iso_utc,
        _is_nullable_nonneg_num,
        _is_nullable_num,
        _is_nullable_str,
        _is_nullable_url,
        _is_str_list,
        _validate_platform_data,
        _validate_platform_data_reconciled,
        _validate_scope_asset,
        _validate_scope_sidecars,
        validate_platforms,
    )

__all__ = [
    "BRIEF_URL_RE", "COMPACT_ALLOWED", "COMPACT_REQUIRED", "COUNTRY_BASIS", "DATE_RE",
    "EXTERNAL_ALLOWED", "EXTERNAL_PLATFORMS", "EXTERNAL_REQUIRED", "PLATFORM_ALLOWED",
    "PLATFORM_REQUIRED", "ID_RE", "ISO_UTC_RE", "ORG_TYPES", "PER_PLATFORM_PLATFORMS",
    "PLATFORMS", "PLATFORM_DATA_RECONCILED_REQUIRED", "PLATFORM_DATA_REQUIRED",
    "RECONCILED_PLATFORMS", "SAFE_HARBOR", "SCOPE_ASSET_EXTRA_FIELDS",
    "SCOPE_ASSET_RECONCILED_EXTRA_FIELDS", "SCOPE_ASSET_RECONCILED_REQUIRED_EXTRA_FIELDS",
    "SCOPE_ASSET_REQUIRED_EXTRA_FIELDS", "SUBMISSION_STATE", "URL_RE",
    "YESWEHACK_ASSET_VALUES", "validate_platforms",
]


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
