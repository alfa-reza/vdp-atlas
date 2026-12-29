#!/usr/bin/env python3
"""Fixture and schema-parity tests for scripts/validate_platforms.py."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import dataset  # noqa: E402
import validate_platforms as vp  # noqa: E402


def _write_json(path: pathlib.Path, obj: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")


def _build_valid_fixture_tree(data_dir: pathlib.Path) -> None:
    _write_json(data_dir / "countries.json", [{"country_code": "US"}, {"country_code": "FR"}])

    # Compact schema platform (unmigrated)
    _write_json(
        data_dir / "platforms" / "immunefi.json",
        {
            "platform": "immunefi",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "im-demo",
                    "platform": "immunefi",
                    "name": "Demo",
                    "program_url": "https://immunefi.com/bounty/demo/",
                    "website": None,
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": None,
                    "reward_max": 10000,
                    "reward_currency": "USD",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": None,
                    "submission_state": "open",
                    "managed": True,
                }
            ],
        },
    )

    # Per-platform: hackerone-hosted + sidecar
    _write_json(
        data_dir / "platforms" / "hackerone-hosted.json",
        {
            "schema_version": 2,
            "platform": "hackerone-hosted",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "h1-hosted-13",
                    "platform": "hackerone-hosted",
                    "name": "Security",
                    "program_url": "https://hackerone.com/security",
                    "website": "https://hackerone.com",
                    "country_code": "US",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": 500,
                    "reward_max": 25000,
                    "reward_currency": "USD",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": 1,
                    "submission_state": "open",
                    "managed": True,
                    "platform_data": {
                        "handle": "security",
                        "native_id": "13",
                        "team_state": "public_mode",
                        "triage_active": True,
                        "base_bounty": 500,
                        "bounty_table": [{"low": 500, "medium": 2500, "high": 7500, "critical": 25000}],
                    },
                }
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "hackerone-hosted.json",
        {
            "schema_version": 2,
            "platform": "hackerone-hosted",
            "synced_at": "2026-12-28",
            "scopes": {
                "h1-hosted-13": {
                    "in_scope": [{"target": "hackerone.com", "type": "url", "eligible_for_bounty": True}],
                    "out_of_scope": [{"target": "blog.hackerone.com", "type": "url", "eligible_for_bounty": False}],
                }
            },
        },
    )

    # Per-platform: hackerone-external (minimal, no sidecar)
    _write_json(
        data_dir / "platforms" / "hackerone-external.json",
        {
            "schema_version": 2,
            "platform": "hackerone-external",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "h1-ext-42",
                    "platform": "hackerone-external",
                    "name": "Acme Ext",
                    "program_url": "https://hackerone.com/acme-ext",
                    "website": "https://acme.example",
                    "policy_url": "https://acme.example/security",
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "platform_data": {
                        "team_handle": "acme-ext",
                        "team_id": "100",
                        "team_name": "Acme",
                        "external_program_id": "42",
                        "external_program_handle": "acme-ext",
                        "external_program_name": "Acme Ext",
                    },
                }
            ],
        },
    )

    # Per-platform: bugcrowd (1 full + 1 catalog fallback with null counts omitted from sidecar)
    _write_json(
        data_dir / "platforms" / "bugcrowd.json",
        {
            "schema_version": 2,
            "platform": "bugcrowd",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "bc-acme",
                    "platform": "bugcrowd",
                    "name": "Acme",
                    "program_url": "https://bugcrowd.com/engagements/acme",
                    "website": None,
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": 100,
                    "reward_max": 5000,
                    "reward_currency": "USD",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": 0,
                    "submission_state": "open",
                    "managed": True,
                    "platform_data": {
                        "slug": "acme",
                        "brief_url": "/engagements/acme",
                        "category": "bug_bounty",
                        "catalog_fallback": False,
                        "reward_ranges": [
                            {
                                "group_index": 0,
                                "group_id": "grp-uuid-1",
                                "group_name": "Web Apps",
                                "tiers": {"1": {"min": 3000, "max": 5000}},
                            }
                        ],
                    },
                },
                {
                    "id": "bc-fallback",
                    "platform": "bugcrowd",
                    "name": "Fallback Prog",
                    "program_url": "https://bugcrowd.com/engagements/fallback",
                    "website": None,
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": None,
                    "reward_min": None,
                    "reward_max": None,
                    "reward_currency": None,
                    "safe_harbor": "unknown",
                    "scope_in_count": None,
                    "scope_out_count": None,
                    "submission_state": None,
                    "managed": True,
                    "platform_data": {
                        "slug": "fallback",
                        "brief_url": "/engagements/fallback",
                        "category": "vdp",
                        "catalog_fallback": True,
                        "reward_ranges": [],
                    },
                },
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "bugcrowd.json",
        {
            "schema_version": 2,
            "platform": "bugcrowd",
            "synced_at": "2026-12-28",
            "scopes": {
                "bc-acme": {
                    "in_scope": [{"target": "acme.example", "type": "website", "group_index": 0}],
                    "out_of_scope": [],
                }
            },
        },
    )

    # Per-platform: intigriti + sidecar
    _write_json(
        data_dir / "platforms" / "intigriti.json",
        {
            "schema_version": 2,
            "platform": "intigriti",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "ig-acme-app",
                    "platform": "intigriti",
                    "name": "Acme App",
                    "program_url": "https://www.intigriti.com/programs/acme/app/detail",
                    "website": None,
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": 50,
                    "reward_max": 2000,
                    "reward_currency": "EUR",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": 0,
                    "submission_state": "open",
                    "managed": False,
                    "platform_data": {
                        "company_handle": "acme",
                        "handle": "app",
                        "native_id": "abc-123",
                        "status": "open",
                        "confidentiality_level": "public",
                        "tac_required": False,
                        "two_factor_required": False,
                        "min_bounty_currency": "EUR",
                        "scope_updated_at": "2023-11-14T22:13:20Z",
                    },
                }
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "intigriti.json",
        {
            "schema_version": 2,
            "platform": "intigriti",
            "synced_at": "2026-12-28",
            "scopes": {
                "ig-acme-app": {
                    "in_scope": [{"target": "app.acme.example", "type": "url", "bounty_tier": "Tier 1"}],
                    "out_of_scope": [],
                }
            },
        },
    )

    # Per-platform: yeswehack + sidecar
    _write_json(
        data_dir / "platforms" / "yeswehack.json",
        {
            "schema_version": 2,
            "platform": "yeswehack",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "ywh-acme",
                    "platform": "yeswehack",
                    "name": "Acme YWH",
                    "program_url": "https://yeswehack.com/programs/acme",
                    "website": None,
                    "country_code": "FR",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": 100,
                    "reward_max": 3000,
                    "reward_currency": "EUR",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": 0,
                    "submission_state": "open",
                    "managed": True,
                    "platform_data": {
                        "slug": "acme",
                        "business_unit_name": "Acme Corp",
                        "business_unit_slug": "acme-corp",
                        "business_unit_currency": "EUR",
                        "country": "FR",
                        "activity_area": "Tech",
                        "gift": False,
                        "hall_of_fame": True,
                        "last_update_at": "2026-12-28T10:00:00Z",
                    },
                }
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "yeswehack.json",
        {
            "schema_version": 2,
            "platform": "yeswehack",
            "synced_at": "2026-12-28",
            "scopes": {
                "ywh-acme": {
                    "in_scope": [{"target": "api.acme.fr", "type": "api"}],
                    "out_of_scope": [],
                }
            },
        },
    )


class TestValidatePlatforms(unittest.TestCase):
    def test_valid_mixed_compact_and_per_platform_with_sidecars(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            data_dir = root / "data"
            _build_valid_fixture_tree(data_dir)
            self.assertEqual([], vp.validate_platforms(data_dir))
            scopes = dataset.load_platform_scopes(root, "intigriti")
            self.assertIn("ig-acme-app", scopes)

    def test_missing_sidecar_file_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            _build_valid_fixture_tree(data_dir)
            (data_dir / "platforms" / "scopes" / "yeswehack.json").unlink()
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("missing required scope sidecar" in e and "yeswehack" in e for e in errs), errs)

    def test_missing_sidecar_entry_for_non_null_counts_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            _build_valid_fixture_tree(data_dir)
            _write_json(
                data_dir / "platforms" / "scopes" / "yeswehack.json",
                {"schema_version": 2, "platform": "yeswehack", "synced_at": "2026-12-28", "scopes": {}},
            )
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("missing scope entry for program ywh-acme" in e for e in errs), errs)

    def test_sidecar_synced_at_mismatch_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            _build_valid_fixture_tree(data_dir)
            sidecar_path = data_dir / "platforms" / "scopes" / "yeswehack.json"
            doc = json.loads(sidecar_path.read_text(encoding="utf-8"))
            doc["synced_at"] = "2026-12-27"
            _write_json(sidecar_path, doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("synced_at '2026-12-27' != primary '2026-12-28'" in e for e in errs), errs)

    def test_scope_count_mismatch_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            _build_valid_fixture_tree(data_dir)
            sidecar_path = data_dir / "platforms" / "scopes" / "hackerone-hosted.json"
            doc = json.loads(sidecar_path.read_text(encoding="utf-8"))
            doc["scopes"]["h1-hosted-13"]["in_scope"] = []
            _write_json(sidecar_path, doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("in_scope length 0 != scope_in_count 1" in e for e in errs), errs)

    def test_external_record_with_hosted_only_field_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            _build_valid_fixture_tree(data_dir)
            ext_path = data_dir / "platforms" / "hackerone-external.json"
            doc = json.loads(ext_path.read_text(encoding="utf-8"))
            doc["programs"][0]["managed"] = False
            _write_json(ext_path, doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("unexpected keys managed" in e for e in errs), errs)

    def test_sidecar_attached_to_compact_schema_platform_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            _build_valid_fixture_tree(data_dir)
            _write_json(
                data_dir / "platforms" / "scopes" / "immunefi.json",
                {
                    "schema_version": 2,
                    "platform": "immunefi",
                    "synced_at": "2026-12-28",
                    "scopes": {"im-demo": {"in_scope": [{"target": "demo.eth", "type": "web"}], "out_of_scope": []}},
                },
            )
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("only allowed for per-platform schema" in e for e in errs), errs)

    def test_null_scope_count_program_present_in_sidecar_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            _build_valid_fixture_tree(data_dir)
            sidecar_path = data_dir / "platforms" / "scopes" / "bugcrowd.json"
            doc = json.loads(sidecar_path.read_text(encoding="utf-8"))
            doc["scopes"]["bc-fallback"] = {"in_scope": [], "out_of_scope": []}
            _write_json(sidecar_path, doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("null scope counts and must be omitted" in e for e in errs), errs)

    def test_schema_files_match_validator_parity(self) -> None:
        schema_dir = REPO_ROOT / "schema" / "platforms"
        core = json.loads((schema_dir / "core.schema.json").read_text(encoding="utf-8"))
        defs = core["$defs"]
        # Ensure no unused dead defs remain in core.schema.json
        self.assertEqual(
            {"platform_enum", "synced_at", "url", "nullable_url", "hosted_core", "external_core"},
            set(defs.keys()),
        )
        self.assertEqual(set(vp.HOSTED_REQUIRED), set(defs["hosted_core"]["required"]))
        self.assertEqual(set(vp.HOSTED_ALLOWED), set(defs["hosted_core"]["properties"].keys()))
        self.assertEqual(set(vp.EXTERNAL_REQUIRED), set(defs["external_core"]["required"]))
        self.assertEqual(set(vp.EXTERNAL_ALLOWED), set(defs["external_core"]["properties"].keys()))

        # Per-platform schema files must match PER_PLATFORM_PLATFORMS and PLATFORM_DATA_REQUIRED
        schema_files = {
            p.name.removesuffix(".schema.json"): p
            for p in schema_dir.glob("*.schema.json")
            if p.name not in ("core.schema.json", "scopes.schema.json")
        }
        self.assertEqual(vp.PER_PLATFORM_PLATFORMS, set(schema_files.keys()))
        for plat, spath in schema_files.items():
            sdoc = json.loads(spath.read_text(encoding="utf-8"))
            pdata_schema = sdoc["properties"]["programs"]["items"]["properties"]["platform_data"]
            self.assertEqual(vp.PLATFORM_DATA_REQUIRED[plat], set(pdata_schema["required"]), plat)
            self.assertEqual(vp.PLATFORM_DATA_REQUIRED[plat], set(pdata_schema["properties"].keys()), plat)

        # Scope sidecar schema platform enum and asset defs must match validator rules
        scopes_schema = json.loads((schema_dir / "scopes.schema.json").read_text(encoding="utf-8"))
        hosted_per_platform = vp.PER_PLATFORM_PLATFORMS - vp.EXTERNAL_PLATFORMS
        self.assertEqual(hosted_per_platform, set(scopes_schema["properties"]["platform"]["enum"]))
        sdefs = scopes_schema["$defs"]
        self.assertEqual({"target", "type"}, set(sdefs["asset_base"]["properties"].keys()))
        self.assertEqual(
            {"target", "type"} | vp.SCOPE_ASSET_EXTRA_FIELDS["hackerone-hosted"],
            set(sdefs["asset_hackerone_hosted"]["properties"].keys()),
        )
        self.assertEqual(
            {"target", "type"} | vp.SCOPE_ASSET_EXTRA_FIELDS["bugcrowd"],
            set(sdefs["asset_bugcrowd"]["properties"].keys()),
        )
        self.assertEqual(
            {"target", "type"} | vp.SCOPE_ASSET_EXTRA_FIELDS["intigriti"],
            set(sdefs["asset_intigriti"]["properties"].keys()),
        )

        # Verify key regex patterns stay aligned with validate_platforms.py
        intigriti_schema = json.loads((schema_dir / "intigriti.schema.json").read_text(encoding="utf-8"))
        ig_sua = intigriti_schema["properties"]["programs"]["items"]["properties"]["platform_data"]["properties"]["scope_updated_at"]
        self.assertEqual(["string", "null"], ig_sua["type"])
        self.assertEqual(vp.ISO_UTC_RE.pattern, ig_sua["pattern"].replace("[0-9]", "\\d"))

        yeswehack_schema = json.loads((schema_dir / "yeswehack.schema.json").read_text(encoding="utf-8"))
        ywh_lua = yeswehack_schema["properties"]["programs"]["items"]["properties"]["platform_data"]["properties"]["last_update_at"]
        self.assertEqual(["string", "null"], ywh_lua["type"])
        self.assertEqual(vp.ISO_UTC_RE.pattern, ywh_lua["pattern"].replace("[0-9]", "\\d"))

        bugcrowd_schema = json.loads((schema_dir / "bugcrowd.schema.json").read_text(encoding="utf-8"))
        bc_burl = bugcrowd_schema["properties"]["programs"]["items"]["properties"]["platform_data"]["properties"]["brief_url"]
        self.assertEqual(vp.BRIEF_URL_RE.pattern, bc_burl["pattern"])


if __name__ == "__main__":
    unittest.main()
