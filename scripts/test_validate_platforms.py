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
        data_dir / "platforms" / "bugbase.json",
        {
            "platform": "bugbase",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "bb-demo",
                    "platform": "bugbase",
                    "name": "Demo",
                    "program_url": "https://bugbase.ai/programs/demo",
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

    # Per-platform: immunefi + sidecar
    _write_json(
        data_dir / "platforms" / "immunefi.json",
        {
            "schema_version": 2,
            "platform": "immunefi",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "im-demo",
                    "platform": "immunefi",
                    "name": "Demo",
                    "program_url": "https://immunefi.com/bug-bounty/demo/information/",
                    "website": "https://demo.example",
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": None,
                    "reward_max": 50000,
                    "reward_currency": "USD",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": None,
                    "submission_state": "open",
                    "managed": True,
                    "platform_data": {
                        "slug": "demo",
                        "launch_date": "2024-01-01T00:00:00Z",
                        "end_date": None,
                        "updated_date": "2026-12-28T10:00:00Z",
                        "paused_at": None,
                        "evaluation_end_date": None,
                        "kyc": False,
                        "invite_only": False,
                        "is_paused": False,
                        "hide_assets_in_scope": None,
                        "ecosystem": ["ETH"],
                        "product_type": ["DEX"],
                        "program_type": ["Smart Contract"],
                        "project_type": ["Defi"],
                        "rewards_token": "USDC",
                        "github_url": "https://github.com/demo/contracts",
                        "language": ["Solidity"],
                        "features": ["Payout Flow"],
                        "immunefi_standard": True,
                        "responsible_publication_category": "category_3",
                        "ten_percent_economic_rule": True,
                        "rewards": [
                            {
                                "severity": "critical",
                                "asset_type": "smart_contract",
                                "reward_model": "up_to",
                                "min_reward": None,
                                "max_reward": 50000,
                                "fixed_reward": None,
                                "other_impact_max_reward": None,
                                "reward_calculation_percentage": 10,
                                "poc_required": True,
                                "primacy": None,
                                "level": None,
                                "payout": None,
                            }
                        ],
                    },
                }
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "immunefi.json",
        {
            "schema_version": 2,
            "platform": "immunefi",
            "synced_at": "2026-12-28",
            "scopes": {
                "im-demo": {
                    "in_scope": [
                        {
                            "target": "https://etherscan.io/address/0xabc",
                            "type": "smart_contract",
                            "is_primacy_of_impact": True,
                        }
                    ],
                    "out_of_scope": [],
                }
            },
        },
    )

    # Per-platform: hackenproof + sidecar
    _write_json(
        data_dir / "platforms" / "hackenproof.json",
        {
            "schema_version": 2,
            "platform": "hackenproof",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "hp-demo",
                    "platform": "hackenproof",
                    "name": "HP Demo",
                    "program_url": "https://hackenproof.com/programs/demo",
                    "website": "https://demo.example",
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": 100,
                    "reward_max": 10000,
                    "reward_currency": "USD",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": 1,
                    "submission_state": "open",
                    "managed": True,
                    "platform_data": {
                        "slug": "demo",
                        "company_slug": "demo-co",
                        "company_name": "Demo Co",
                        "program_type": None,
                        "private": False,
                        "managed_by_company_name": "HackenProof",
                        "kyc_required": False,
                        "kyc_required_for_payment": False,
                        "poc_required": True,
                        "dual_defence": False,
                        "submission_cost": 1,
                        "min_reputation_points": 100,
                        "start_date": "2026-01-01",
                        "end_date": None,
                        "published_date": "2026-01-01",
                        "updated_at": "2026-12-01",
                        "unending_program": True,
                        "total_rewards": 5000,
                        "rewards": {
                            "low_min": 100,
                            "low_max": 500,
                            "medium_min": 500,
                            "medium_max": 2000,
                            "high_min": 2000,
                            "high_max": 5000,
                            "critical_min": 5000,
                            "critical_max": 10000,
                        },
                        "sla": {
                            "first_response": 3,
                            "resolution_time": 14,
                            "time_to_reward": 7,
                            "time_to_triage": 3,
                        },
                        "labels": {
                            "types": ["Web"],
                            "languages": ["Solidity"],
                            "platforms": [],
                            "project_types": ["DeFi"],
                        },
                        "repo_url": None,
                        "pool_url": "https://github.com/demo/pool",
                        "final_report_url": None,
                        "submitted_reports": 10,
                        "valid_reports_count": 3,
                        "views_count": 1200,
                    },
                }
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "hackenproof.json",
        {
            "schema_version": 2,
            "platform": "hackenproof",
            "synced_at": "2026-12-28",
            "scopes": {
                "hp-demo": {
                    "in_scope": [{"target": "https://app.demo.example", "type": "Web", "criticality": "Critical"}],
                    "out_of_scope": [{"target": "https://docs.demo.example", "type": "Web", "criticality": "None"}],
                }
            },
        },
    )

    # Per-platform: standoff365 (1 full + 1 confirmation-gated omitted from sidecar)
    _write_json(
        data_dir / "platforms" / "standoff365.json",
        {
            "schema_version": 2,
            "platform": "standoff365",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "standoff365-1",
                    "platform": "standoff365",
                    "name": "Standoff Demo",
                    "program_url": "https://bugbounty.standoff365.com/en-US/programs/demo",
                    "website": None,
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": 5000,
                    "reward_max": 100000,
                    "reward_currency": "RUB",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": 0,
                    "submission_state": "open",
                    "managed": True,
                    "platform_data": {
                        "slug": "demo",
                        "native_id": 1,
                        "terms": "only_vuln",
                        "reward_kind": "money",
                        "visibility": "public",
                        "with_confirmation": False,
                        "needs_confirmation": False,
                        "only_max_payment": False,
                        "reward_tiers": {
                            "none": {"min": 0, "max": 0},
                            "low": {"min": 5000, "max": 10000},
                            "medium": {"min": 10000, "max": 30000},
                            "high": {"min": 30000, "max": 60000},
                            "critical": {"min": 60000, "max": 100000},
                        },
                        "vendor": {
                            "id": 10,
                            "name": "Demo Vendor",
                            "short_name": "demo",
                            "status": "active",
                            "partner_name": None,
                            "partner_id": 1,
                        },
                        "allowed_countries": [643],
                        "age_restriction": 18,
                        "kyc_required": False,
                        "standoff_triage": True,
                        "triage_type": "full",
                        "published_at": "2024-01-01T00:00:00Z",
                        "finished_at": None,
                        "archived_at": None,
                        "rating": {"status": "visible", "value": 4.9},
                        "statistics": {
                            "reports_accepted": 5,
                            "reports_total": 12,
                            "reports_in_progress": None,
                            "last_accepted_report_date": "2026-12-01T12:00:00Z",
                            "avg_first_response_seconds": 3600.5,
                            "avg_decision_seconds": 86400.0,
                            "avg_reward_assignment_seconds": None,
                            "rewards": {
                                "rub": {
                                    "min": 5000,
                                    "max": 100000,
                                    "total_bounties": 250000,
                                    "average_bounty": 50000,
                                    "sum_last_period": 100000,
                                }
                            },
                        },
                    },
                },
                {
                    "id": "standoff365-2",
                    "platform": "standoff365",
                    "name": "Standoff Gated",
                    "program_url": "https://bugbounty.standoff365.com/en-US/programs/gated",
                    "website": None,
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": None,
                    "reward_max": 50000,
                    "reward_currency": "RUB",
                    "safe_harbor": "unknown",
                    "scope_in_count": None,
                    "scope_out_count": None,
                    "submission_state": "invite_only",
                    "managed": False,
                    "platform_data": {
                        "slug": "gated",
                        "native_id": 2,
                        "terms": "only_vuln",
                        "reward_kind": "money",
                        "visibility": "public",
                        "with_confirmation": True,
                        "needs_confirmation": True,
                        "only_max_payment": True,
                        "reward_tiers": None,
                        "vendor": None,
                        "allowed_countries": [],
                        "age_restriction": 0,
                        "kyc_required": None,
                        "standoff_triage": False,
                        "triage_type": "no",
                        "published_at": None,
                        "finished_at": None,
                        "archived_at": None,
                        "rating": None,
                        "statistics": None,
                    },
                },
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "standoff365.json",
        {
            "schema_version": 2,
            "platform": "standoff365",
            "synced_at": "2026-12-28",
            "scopes": {
                "standoff365-1": {
                    "in_scope": [{"target": "demo.example", "type": "Domain", "severity": "critical"}],
                    "out_of_scope": [],
                }
            },
        },
    )

    # Per-platform: issuehunt (1 with scope + 1 empty scope omitted from sidecar)
    _write_json(
        data_dir / "platforms" / "issuehunt.json",
        {
            "schema_version": 2,
            "platform": "issuehunt",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "issuehunt-1111",
                    "platform": "issuehunt",
                    "name": "Demo Org - Bug Bounty",
                    "program_url": "https://issuehunt.io/programs/demo",
                    "website": None,
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": 5000,
                    "reward_max": 30000,
                    "reward_currency": "JPY",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": None,
                    "submission_state": "open",
                    "managed": False,
                    "platform_data": {
                        "slug": "demo",
                        "native_id": "1111",
                        "organization_id": "org-1",
                        "organization_name": "Demo Org",
                        "organization_bounty_approved": True,
                        "program_type": "bounty",
                        "visibility": "public",
                        "activated": True,
                        "frozen": False,
                        "first_activated_at": "2023-07-06T08:47:16Z",
                        "cvss_version": "v3.1",
                        "reply_speed": 86400,
                        "new_reports_count": 0,
                        "credit_system": None,
                        "rewards": {
                            "criticality_rewards": {
                                "low": {"from": 0, "to": 5000},
                                "high": {"from": 5000, "to": 30000},
                            },
                            "vrts": [],
                        },
                        "scope_groups": [
                            {
                                "id": "sg-1",
                                "types": ["domain"],
                                "identifier": "app.demo.example",
                                "scopes": [{"id": "s-1", "criticality": "flex", "vrt_id": None}],
                            }
                        ],
                    },
                },
                {
                    "id": "issuehunt-2222",
                    "platform": "issuehunt",
                    "name": "Demo Empty VDP",
                    "program_url": "https://issuehunt.io/programs/demo-empty",
                    "website": None,
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": False,
                    "reward_min": None,
                    "reward_max": None,
                    "reward_currency": None,
                    "safe_harbor": "unknown",
                    "scope_in_count": None,
                    "scope_out_count": None,
                    "submission_state": "invite_only",
                    "managed": False,
                    "platform_data": {
                        "slug": "demo-empty",
                        "native_id": "2222",
                        "organization_id": "org-2",
                        "organization_name": "Demo Empty",
                        "organization_bounty_approved": False,
                        "program_type": "vdp",
                        "visibility": "application",
                        "activated": True,
                        "frozen": False,
                        "first_activated_at": None,
                        "cvss_version": "v4",
                        "reply_speed": None,
                        "new_reports_count": 0,
                        "credit_system": None,
                        "rewards": None,
                        "scope_groups": [],
                    },
                },
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "issuehunt.json",
        {
            "schema_version": 2,
            "platform": "issuehunt",
            "synced_at": "2026-12-28",
            "scopes": {
                "issuehunt-1111": {
                    "in_scope": [{"target": "app.demo.example", "type": "domain", "scope_group_id": "sg-1"}],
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
                data_dir / "platforms" / "scopes" / "bugbase.json",
                {
                    "schema_version": 2,
                    "platform": "bugbase",
                    "synced_at": "2026-12-28",
                    "scopes": {"bb-demo": {"in_scope": [{"target": "demo.example", "type": "web"}], "out_of_scope": []}},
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
        self.assertEqual(
            {"target", "type"} | vp.SCOPE_ASSET_EXTRA_FIELDS["immunefi"],
            set(sdefs["asset_immunefi"]["properties"].keys()),
        )
        self.assertEqual(
            {"target", "type"} | vp.SCOPE_ASSET_EXTRA_FIELDS["hackenproof"],
            set(sdefs["asset_hackenproof"]["properties"].keys()),
        )
        self.assertEqual(
            {"target", "type"} | vp.SCOPE_ASSET_EXTRA_FIELDS["standoff365"],
            set(sdefs["asset_standoff365"]["properties"].keys()),
        )
        self.assertEqual(
            {"target", "type"} | vp.SCOPE_ASSET_EXTRA_FIELDS["issuehunt"],
            set(sdefs["asset_issuehunt"]["properties"].keys()),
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

        immunefi_schema = json.loads((schema_dir / "immunefi.schema.json").read_text(encoding="utf-8"))
        im_pdata = immunefi_schema["properties"]["programs"]["items"]["properties"]["platform_data"]["properties"]
        for k in ("launch_date", "end_date", "updated_date", "paused_at", "evaluation_end_date"):
            self.assertEqual(vp.ISO_UTC_RE.pattern, im_pdata[k]["pattern"].replace("[0-9]", "\\d"), k)

        hackenproof_schema = json.loads((schema_dir / "hackenproof.schema.json").read_text(encoding="utf-8"))
        hp_pdata = hackenproof_schema["properties"]["programs"]["items"]["properties"]["platform_data"]["properties"]
        for k in ("start_date", "end_date", "published_date", "updated_at"):
            self.assertEqual(vp.DATE_RE.pattern, hp_pdata[k]["pattern"].replace("[0-9]", "\\d"), k)

        standoff_schema = json.loads((schema_dir / "standoff365.schema.json").read_text(encoding="utf-8"))
        so_pdata = standoff_schema["properties"]["programs"]["items"]["properties"]["platform_data"]["properties"]
        for k in ("published_at", "finished_at", "archived_at"):
            self.assertEqual(vp.ISO_UTC_RE.pattern, so_pdata[k]["pattern"].replace("[0-9]", "\\d"), k)

        issuehunt_schema = json.loads((schema_dir / "issuehunt.schema.json").read_text(encoding="utf-8"))
        ih_pdata = issuehunt_schema["properties"]["programs"]["items"]["properties"]["platform_data"]["properties"]
        self.assertEqual(vp.ISO_UTC_RE.pattern, ih_pdata["first_activated_at"]["pattern"].replace("[0-9]", "\\d"))

    def test_batch1_invalid_payloads_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            _build_valid_fixture_tree(data_dir)

            # Immunefi: extra unexpected key (e.g. primary_payment_wallet) rejected
            im_path = data_dir / "platforms" / "immunefi.json"
            im_doc = json.loads(im_path.read_text(encoding="utf-8"))
            im_doc["programs"][0]["platform_data"]["primary_payment_wallet"] = "EVM"
            _write_json(im_path, im_doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("unexpected keys primary_payment_wallet" in e for e in errs), errs)

            # HackenProof: non-date string in published_date rejected
            _build_valid_fixture_tree(data_dir)
            hp_path = data_dir / "platforms" / "hackenproof.json"
            hp_doc = json.loads(hp_path.read_text(encoding="utf-8"))
            hp_doc["programs"][0]["platform_data"]["published_date"] = "09 Dec 2026"
            _write_json(hp_path, hp_doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("published_date" in e for e in errs), errs)

            # Standoff365: confirmation-gated program with null counts must not appear in sidecar
            _build_valid_fixture_tree(data_dir)
            so_scopes_path = data_dir / "platforms" / "scopes" / "standoff365.json"
            so_scopes = json.loads(so_scopes_path.read_text(encoding="utf-8"))
            so_scopes["scopes"]["standoff365-2"] = {"in_scope": [], "out_of_scope": []}
            _write_json(so_scopes_path, so_scopes)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("standoff365-2" in e and "null scope counts" in e for e in errs), errs)

            # IssueHunt: unexpected extra field on scope asset rejected
            _build_valid_fixture_tree(data_dir)
            ih_scopes_path = data_dir / "platforms" / "scopes" / "issuehunt.json"
            ih_scopes = json.loads(ih_scopes_path.read_text(encoding="utf-8"))
            ih_scopes["scopes"]["issuehunt-1111"]["in_scope"][0]["criticality"] = "high"
            _write_json(ih_scopes_path, ih_scopes)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("unexpected asset keys criticality" in e for e in errs), errs)


if __name__ == "__main__":
    unittest.main()
