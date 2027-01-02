#!/usr/bin/env python3
"""Fixture and schema-parity tests for scripts/validate_platforms.py."""
from __future__ import annotations

import json
import pathlib
import subprocess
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
    _write_json(
        data_dir / "countries.json",
        [
            {"country_code": "US"},
            {"country_code": "FR"},
            {"country_code": "CH"},
            {"country_code": "ID"},
            {"country_code": "VN"},
        ],
    )

    # Per-platform: hackerone-platform + sidecar
    _write_json(
        data_dir / "platforms" / "hackerone-platform.json",
        {
            "schema_version": 2,
            "platform": "hackerone-platform",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "h1-platform-13",
                    "platform": "hackerone-platform",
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
        data_dir / "platforms" / "scopes" / "hackerone-platform.json",
        {
            "schema_version": 2,
            "platform": "hackerone-platform",
            "synced_at": "2026-12-28",
            "scopes": {
                "h1-platform-13": {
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
                        "eligibility_criteria": ["kyc_verified"],
                        "poc_per_type_and_severity": ["smart_contract:critical"],
                        "primary_payment_wallet": "EVM",
                        "logo_url": "https://cdn.example/demo.png",
                        "audits": [
                            {
                                "id": "audit-1",
                                "url": "https://auditor.example/report",
                                "auditor": "Demo Auditor",
                                "date": "2026-01-15T00:00:00Z",
                            }
                        ],
                        "known_issues": [
                            {
                                "id": 7,
                                "link": "https://demo.example/known/7",
                                "description": "Known rounding issue",
                                "last_updated_at": "2026-12-01T00:00:00Z",
                                "related_impact_in_scope": "smart_contract",
                            }
                        ],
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
                            "id": "asset-1",
                            "added_at": "2024-01-01T00:00:00Z",
                            "revision": 3,
                            "description": "Core vault contract",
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
                        "company_twitter_link": "https://twitter.com/demo",
                        "company_telegram_link": None,
                        "company_discord_link": "https://discord.gg/demo",
                        "company_linkedin_link": None,
                        "company_contact_us_link": "https://demo.example/contact",
                        "company_bounty_programs_count": 2,
                        "company_vdp_programs_count": 1,
                        "company_submissions": 40,
                        "company_tvl": 1000000.5,
                        "company_max_bounty": 10000,
                        "company_kyc": True,
                        "company_created_at": "2020-05-01",
                        "company_last_program_published_at": "2026-01-01",
                        "program_type": None,
                        "state": "active",
                        "status_name": "Active",
                        "audit_program": False,
                        "deposit": True,
                        "new_program": False,
                        "program_of_the_week": True,
                        "hai_reward": 25.5,
                        "hacker_ranks_count": 12,
                        "logo_url": "https://cdn.example/hp-demo.png",
                        "focus_area": "DeFi",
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
                    "in_scope": [
                        {
                            "target": "https://app.demo.example",
                            "type": "Web",
                            "criticality": "Critical",
                            "id": "scope-1",
                            "position": 1,
                            "target_description": "Main application",
                        }
                    ],
                    "out_of_scope": [
                        {
                            "target": "https://docs.demo.example",
                            "type": "Web",
                            "criticality": "None",
                            "id": None,
                            "position": None,
                            "target_description": None,
                        }
                    ],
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
                            "created": "2023-01-01T00:00:00Z",
                            "last_modified": "2026-12-01T00:00:00Z",
                            "published_at": "2024-01-01T00:00:00Z",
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
                        "first_response_target_seconds": 86400,
                        "decision_target_seconds": 604800,
                        "payout_target_seconds": 2592000,
                        "reports_forbidden": False,
                        "has_triagers": True,
                        "finished": False,
                        "with_contract": True,
                        "can_share_rewards": True,
                        "duplicate_rules": False,
                        "enable_vpn": True,
                        "triage_enabled": True,
                        "needs_kyc": False,
                        "personal_entrepreneurs_allowed": True,
                        "is_external_partner_program": False,
                        "created_at": "2023-12-01T00:00:00Z",
                        "updated_at": "2026-12-01T00:00:00Z",
                        "contract_type": "standard",
                        "participation_format": "open",
                        "participants_count": 120,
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
                        "first_response_target_seconds": None,
                        "decision_target_seconds": None,
                        "payout_target_seconds": None,
                        "reports_forbidden": None,
                        "has_triagers": None,
                        "finished": None,
                        "with_contract": None,
                        "can_share_rewards": None,
                        "duplicate_rules": None,
                        "enable_vpn": None,
                        "triage_enabled": None,
                        "needs_kyc": None,
                        "personal_entrepreneurs_allowed": None,
                        "is_external_partner_program": None,
                        "created_at": None,
                        "updated_at": None,
                        "contract_type": None,
                        "participation_format": None,
                        "participants_count": None,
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
                    "in_scope": [
                        {
                            "target": "demo.example",
                            "type": "Domain",
                            "severity": "critical",
                            "id": 101,
                            "app_type_id": 2,
                        }
                    ],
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
                        "organization_icon": "https://cdn.example/org.png",
                        "languages": ["en", "ja"],
                        "test_forms": [{"id": "form-1", "title": "Web form"}],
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
                                "description": "Demo Access Control",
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
                        "organization_icon": None,
                        "languages": [],
                        "test_forms": [],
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

    # Per-platform: bugbase (1 with resolved scope + 1 with unresolved asset refs omitted from sidecar)
    _write_json(
        data_dir / "platforms" / "bugbase.json",
        {
            "schema_version": 2,
            "platform": "bugbase",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "bb-demo",
                    "platform": "bugbase",
                    "name": "Demo BugBase",
                    "program_url": "https://bugbase.ai/programs/demo",
                    "website": "https://demo.example",
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": 100,
                    "reward_max": 500,
                    "reward_currency": "USD",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": 1,
                    "submission_state": "open",
                    "managed": True,
                    "platform_data": {
                        "native_id": "6233757ccab0b23f48677544",
                        "username": "demo",
                        "program_type": "bugbounty",
                        "is_private": False,
                        "is_managed": True,
                        "is_visible": True,
                        "is_accepting_bugs": True,
                        "is_accepting_drafts": True,
                        "is_blacklisted": False,
                        "non_target": False,
                        "campaign_active": False,
                        "labels": ["managed"],
                        "created_at": "2022-03-17T17:53:00Z",
                        "public_currency": "USD",
                        "min_bounty": 100,
                        "max_bounty": 500,
                        "avg_bounty": 212.5,
                        "bounty_vals": {"low": 0, "medium": 100, "high": 250, "critical": 500},
                        "additional_data": {"allowCollab": ["false"]},
                        "require_whitelist": ["asset-1"],
                        "active_campaigns": [],
                        "vault_enabled": [],
                        "vpn_enabled": ["asset-1"],
                        "logo_url": "https://cdn.example/bb-demo.png",
                        "scope_groups": [
                            {
                                "id": "sg-in",
                                "group_name": "In Scope Targets",
                                "is_in_scope": True,
                                "group_labels": [],
                                "rewards": ["bounty"],
                                "display": "value",
                                "asset_count": 1,
                                "bounty_vals": {"low": 0, "medium": 100, "high": 250, "critical": 500},
                                "bounty_range": {
                                    "low": {"lower": 0, "upper": 0},
                                    "medium": {"lower": 100, "upper": 100},
                                    "high": {"lower": 250, "upper": 250},
                                    "critical": {"lower": 500, "upper": 500},
                                },
                            },
                            {
                                "id": "sg-out",
                                "group_name": "Out Of Scope Targets",
                                "is_in_scope": False,
                                "group_labels": [],
                                "rewards": [],
                                "display": "value",
                                "asset_count": 1,
                                "bounty_vals": None,
                                "bounty_range": None,
                            },
                        ],
                    },
                },
                {
                    "id": "bb-unresolved",
                    "platform": "bugbase",
                    "name": "Demo Unresolved",
                    "program_url": "https://bugbase.ai/programs/unresolved",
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
                    "submission_state": "paused",
                    "managed": False,
                    "platform_data": {
                        "native_id": "6233757ccab0b23f48677545",
                        "username": "unresolved",
                        "program_type": "vdp",
                        "is_private": False,
                        "is_managed": False,
                        "is_visible": True,
                        "is_accepting_bugs": False,
                        "is_accepting_drafts": None,
                        "is_blacklisted": None,
                        "non_target": None,
                        "campaign_active": False,
                        "labels": ["upcoming"],
                        "created_at": None,
                        "public_currency": None,
                        "min_bounty": 0,
                        "max_bounty": 0,
                        "avg_bounty": 0,
                        "bounty_vals": None,
                        "additional_data": {},
                        "require_whitelist": [],
                        "active_campaigns": [],
                        "vault_enabled": [],
                        "vpn_enabled": [],
                        "logo_url": None,
                        "scope_groups": [
                            {
                                "id": "sg-miss",
                                "group_name": "Targets",
                                "is_in_scope": True,
                                "group_labels": [],
                                "rewards": [],
                                "display": None,
                                "asset_count": 2,
                                "bounty_vals": None,
                                "bounty_range": None,
                            }
                        ],
                    },
                },
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "bugbase.json",
        {
            "schema_version": 2,
            "platform": "bugbase",
            "synced_at": "2026-12-28",
            "scopes": {
                "bb-demo": {
                    "in_scope": [
                        {
                            "target": "https://demo.example",
                            "type": "web",
                            "scope_group_id": "sg-in",
                            "asset_name": "Demo Web",
                            "labels": ["web"],
                            "status": "active",
                            "updated_at": "2026-12-01T00:00:00Z",
                            "resolved_bugs_count": 4,
                            "resolved_bugs_percentage": 80.0,
                            "total_submissions": 5,
                            "whitelist_requirements": ["kyc"],
                            "custom_whitelist_description": None,
                        }
                    ],
                    "out_of_scope": [
                        {
                            "target": "https://admin.demo.example",
                            "type": "web",
                            "scope_group_id": "sg-out",
                            "asset_name": None,
                            "labels": [],
                            "status": None,
                            "updated_at": None,
                            "resolved_bugs_count": None,
                            "resolved_bugs_percentage": None,
                            "total_submissions": None,
                            "whitelist_requirements": None,
                            "custom_whitelist_description": None,
                        }
                    ],
                }
            },
        },
    )

    # Per-platform: bugbountych (no public structured scope assets; empty sidecar map)
    _write_json(
        data_dir / "platforms" / "bugbountych.json",
        {
            "schema_version": 2,
            "platform": "bugbountych",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "bbch-00000000-0000-0000-0000-000000000001",
                    "platform": "bugbountych",
                    "name": "Demo VDP",
                    "program_url": "https://app.signalfisher.com/public/engagement/list",
                    "website": None,
                    "country_code": "GLOBAL",
                    "country_basis": "platform",
                    "org_type": "unknown",
                    "offers_bounties": False,
                    "reward_min": None,
                    "reward_max": None,
                    "reward_currency": None,
                    "safe_harbor": "unknown",
                    "scope_in_count": None,
                    "scope_out_count": None,
                    "submission_state": "open",
                    "managed": True,
                    "platform_data": {
                        "native_id": "00000000-0000-0000-0000-000000000001",
                        "organization_name": "Demo Org",
                        "state": 1,
                        "type": 10,
                        "start_date_time": "2025-03-07T07:53:00Z",
                        "end_date_time": None,
                        "scopes_count": 0,
                    },
                },
                {
                    "id": "bbch-00000000-0000-0000-0000-000000000002",
                    "platform": "bugbountych",
                    "name": "Demo Bug Bounty",
                    "program_url": "https://app.signalfisher.com/public/engagement/list",
                    "website": None,
                    "country_code": "GLOBAL",
                    "country_basis": "platform",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": None,
                    "reward_max": None,
                    "reward_currency": None,
                    "safe_harbor": "unknown",
                    "scope_in_count": None,
                    "scope_out_count": None,
                    "submission_state": "open",
                    "managed": True,
                    "platform_data": {
                        "native_id": "00000000-0000-0000-0000-000000000002",
                        "organization_name": "Demo Gov",
                        "state": 1,
                        "type": 0,
                        "start_date_time": "2025-12-08T06:01:00Z",
                        "end_date_time": None,
                        "scopes_count": None,
                    },
                },
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "bugbountych.json",
        {
            "schema_version": 2,
            "platform": "bugbountych",
            "synced_at": "2026-12-28",
            "scopes": {},
        },
    )

    # Per-platform: gobugfree (with label/description and non-HTTP out-of-scope target)
    _write_json(
        data_dir / "platforms" / "gobugfree.json",
        {
            "schema_version": 2,
            "platform": "gobugfree",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "gbf-acme-main",
                    "platform": "gobugfree",
                    "name": "Acme Switzerland",
                    "program_url": "https://app.gobugfree.com/public/engagements/acme/main",
                    "website": "https://acme.ch",
                    "country_code": "CH",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": 100,
                    "reward_max": 3000,
                    "reward_currency": "CHF",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": 1,
                    "submission_state": "open",
                    "managed": True,
                    "platform_data": {
                        "engagement_path": "acme/main",
                        "company_slug": "acme",
                        "program_slug": "main",
                        "company_name": "Acme",
                        "status": "Active",
                        "program_type": "Bug Bounty",
                        "visibility": "Public",
                        "verification_level": "identity",
                        "verification_label": "Requires: ID verification",
                        "assets_in_scope_stat": 1,
                        "max_bounty_label": "CHF 3,000",
                        "bounty_currency": "CHF",
                        "bounty_table": [
                            {
                                "severity": "Critical",
                                "cvss_range": "9.0 - 10.0",
                                "reward_min": 2000,
                                "reward_max": 3000,
                                "reward_currency": "CHF",
                                "reward_label": "CHF 2,000 - 3,000",
                            },
                            {
                                "severity": "Low",
                                "cvss_range": "0.1 - 3.9",
                                "reward_min": 100,
                                "reward_max": 500,
                                "reward_currency": "CHF",
                                "reward_label": "CHF 100 - 500",
                            },
                        ],
                        "scope_groups": [
                            {"name": "In Scope", "is_in_scope": True, "asset_count": 1},
                            {"name": "Not in scope", "is_in_scope": False, "asset_count": 1},
                        ],
                    },
                }
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "gobugfree.json",
        {
            "schema_version": 2,
            "platform": "gobugfree",
            "synced_at": "2026-12-28",
            "scopes": {
                "gbf-acme-main": {
                    "in_scope": [
                        {
                            "target": "https://acme.ch",
                            "type": "web",
                            "label": "Web",
                            "description": "Main customer portal",
                        }
                    ],
                    "out_of_scope": [
                        {
                            "target": "Third-party services",
                            "type": "other",
                            "label": None,
                            "description": None,
                        }
                    ],
                }
            },
        },
    )

    # Per-platform: bugbop
    _write_json(
        data_dir / "platforms" / "bugbop.json",
        {
            "schema_version": 2,
            "platform": "bugbop",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "bugbop-1a81a23b-23b2-4112-b37e-741ba53d5424",
                    "platform": "bugbop",
                    "name": "Demo Bugbop",
                    "program_url": "https://bugbop.com/programs/1a81a23b-23b2-4112-b37e-741ba53d5424",
                    "website": "https://demo.example",
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": 0,
                    "reward_max": 1200,
                    "reward_currency": "USD",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": 1,
                    "submission_state": "open",
                    "managed": False,
                    "platform_data": {
                        "native_id": "1a81a23b-23b2-4112-b37e-741ba53d5424",
                        "access_label": "Public",
                        "submission_cta": "report_bug",
                        "bounty_label": "$0 - $1200",
                        "bounty_status": "cash",
                        "bounties_paid_label": "6 (avg: $82)",
                        "bounties_paid_count": 6,
                        "bounties_paid_avg": 82,
                        "bounties_paid_currency": "USD",
                    },
                }
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "bugbop.json",
        {
            "schema_version": 2,
            "platform": "bugbop",
            "synced_at": "2026-12-28",
            "scopes": {
                "bugbop-1a81a23b-23b2-4112-b37e-741ba53d5424": {
                    "in_scope": [{"target": "https://demo.example", "type": "web"}],
                    "out_of_scope": [{"target": "Third-party vendors", "type": "other"}],
                }
            },
        },
    )

    # Per-platform: whitehub
    _write_json(
        data_dir / "platforms" / "whitehub.json",
        {
            "schema_version": 2,
            "platform": "whitehub",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "wh-demo",
                    "platform": "whitehub",
                    "name": "Demo WhiteHub",
                    "program_url": "https://whitehub.net/programs/demo",
                    "website": "https://demo.example",
                    "country_code": "VN",
                    "country_basis": "platform",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": 50,
                    "reward_max": 100,
                    "reward_currency": "USD",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": 0,
                    "submission_state": "open",
                    "managed": True,
                    "platform_data": {
                        "slug": "demo",
                        "company_name": "Demo Corp",
                        "visibility": "Public",
                        "status_label": None,
                        "managed_by_whitehub": True,
                        "reward_range_label": "Points - 100 USD",
                        "accepted_reports": 10,
                        "rewarded_reports": 2,
                        "listing_position": 1,
                        "listing_name": "Demo WhiteHub",
                        "listing_url": "https://whitehub.net/en/programs/demo",
                        "language": "en",
                        "logo_url": "https://s.cystack.net/org/demo/logo.png",
                        "reward_tiers": [
                            {
                                "severity": "Critical",
                                "points": 4,
                                "reward_min": 50,
                                "reward_max": 100,
                                "currency": "USD",
                            }
                        ],
                    },
                }
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "whitehub.json",
        {
            "schema_version": 2,
            "platform": "whitehub",
            "synced_at": "2026-12-28",
            "scopes": {
                "wh-demo": {
                    "in_scope": [
                        {
                            "target": "https://demo.example",
                            "type": "web",
                            "name": "Web App",
                            "type_label": "Website",
                        }
                    ],
                    "out_of_scope": [],
                }
            },
        },
    )

    # Per-platform: redstorm
    _write_json(
        data_dir / "platforms" / "redstorm.json",
        {
            "schema_version": 2,
            "platform": "redstorm",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "rs-rswebapppltf",
                    "platform": "redstorm",
                    "name": "Bug Bounty RedStorm Web Application",
                    "program_url": "https://www.redstorm.io/program/rswebapppltf",
                    "website": "https://www.redstorm.io",
                    "country_code": "ID",
                    "country_basis": "platform",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": 0,
                    "reward_max": 2000000,
                    "reward_currency": "IDR",
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": 0,
                    "submission_state": "open",
                    "managed": True,
                    "platform_data": {
                        "slug": "rswebapppltf",
                        "company_name": "RedStorm Information Security",
                        "managed_by": "Managed by RedStorm",
                        "logo_url": "https://www.redstorm.io/customer/program/rswebapppltf/logo/v2",
                        "reward_range_label": "Rp0 - Rp2.000.000",
                        "reward_tiers": [
                            {
                                "severity": "P1",
                                "label": "Critical",
                                "points": 100,
                                "reward_amount": 2000000,
                                "currency": "IDR",
                                "raw_reward": "IDR 2,000,000 (+Points +T-Shirt)",
                            }
                        ],
                    },
                }
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "redstorm.json",
        {
            "schema_version": 2,
            "platform": "redstorm",
            "synced_at": "2026-12-28",
            "scopes": {
                "rs-rswebapppltf": {
                    "in_scope": [{"target": "https://www.redstorm.io", "type": "web"}],
                    "out_of_scope": [],
                }
            },
        },
    )

    # Per-platform: secuna (1 without detail scope list + 1 with scope domains)
    _write_json(
        data_dir / "platforms" / "secuna.json",
        {
            "schema_version": 2,
            "platform": "secuna",
            "synced_at": "2026-12-28",
            "programs": [
                {
                    "id": "sec-2e0268bb",
                    "platform": "secuna",
                    "name": "Demo Secuna",
                    "program_url": "https://platform.secuna.io/programs/2e0268bb-33c6-4fca-968c-06eec165e372",
                    "website": None,
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": True,
                    "reward_min": 10,
                    "reward_max": 5000,
                    "reward_currency": "USD",
                    "safe_harbor": "unknown",
                    "scope_in_count": None,
                    "scope_out_count": None,
                    "submission_state": "open",
                    "managed": False,
                    "platform_data": {
                        "native_id": "2e0268bb-33c6-4fca-968c-06eec165e372",
                        "status": "Active",
                        "program_type_badge": "Secuna Hunt",
                        "visibility": "Public Program",
                        "protected": False,
                        "access_label": "Open to All",
                        "launched_at": "2025-08-14",
                        "launched_at_raw": "Aug 14, 2025 12:00 AM",
                        "last_updated_at": None,
                        "bounty_range_label": "$10 - $5000",
                        "asset_types": ["Android", "iOS", "Custom Web App"],
                        "total_reports_resolved": 4,
                        "hunters_joined": 334,
                        "hunters_participating": 29,
                        "reward_tiers": [
                            {
                                "severity": "Critical",
                                "cvss_range": "9.0 - 10.0",
                                "reward_amount": 5000,
                                "currency": "USD",
                            }
                        ],
                    },
                },
                {
                    "id": "sec-11111111",
                    "platform": "secuna",
                    "name": "Demo Secuna Scoped",
                    "program_url": "https://platform.secuna.io/programs/11111111-1111-4111-8111-111111111111",
                    "website": "https://app.example.com",
                    "country_code": "GLOBAL",
                    "country_basis": "domain",
                    "org_type": "unknown",
                    "offers_bounties": False,
                    "reward_min": None,
                    "reward_max": None,
                    "reward_currency": None,
                    "safe_harbor": "unknown",
                    "scope_in_count": 1,
                    "scope_out_count": 1,
                    "submission_state": "invite_only",
                    "managed": False,
                    "platform_data": {
                        "native_id": "11111111-1111-4111-8111-111111111111",
                        "status": "Active",
                        "program_type_badge": "Secuna Response",
                        "visibility": "Protected Program",
                        "protected": True,
                        "access_label": "Eligibility Rules Apply",
                        "launched_at": "2024-09-27",
                        "launched_at_raw": "Sep 27, 2024 8:16 AM",
                        "last_updated_at": "2026-01-15",
                        "bounty_range_label": None,
                        "asset_types": ["CMS"],
                        "total_reports_resolved": 0,
                        "hunters_joined": 5,
                        "hunters_participating": 1,
                        "reward_tiers": [],
                    },
                },
            ],
        },
    )
    _write_json(
        data_dir / "platforms" / "scopes" / "secuna.json",
        {
            "schema_version": 2,
            "platform": "secuna",
            "synced_at": "2026-12-28",
            "scopes": {
                "sec-11111111": {
                    "in_scope": [{"target": "app.example.com", "type": "domain"}],
                    "out_of_scope": [{"target": "legacy.example.com", "type": "domain"}],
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
            # Replace one platform with compact format to verify transition acceptance.
            (data_dir / "platforms" / "scopes" / "bugbop.json").unlink()
            _write_json(
                data_dir / "platforms" / "bugbop.json",
                {
                    "platform": "bugbop",
                    "synced_at": "2026-12-28",
                    "programs": [
                        {
                            "id": "bugbop-demo",
                            "platform": "bugbop",
                            "name": "Demo",
                            "program_url": "https://bugbop.com/programs/demo",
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
            self.assertEqual([], vp.validate_platforms(data_dir))
            scopes = dataset.load_platform_scopes(root, "intigriti")
            self.assertIn("ig-acme-app", scopes)

    def test_all_platforms_valid_with_per_platform_schemas(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            data_dir = root / "data"
            _build_valid_fixture_tree(data_dir)
            self.assertEqual([], vp.validate_platforms(data_dir))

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
            sidecar_path = data_dir / "platforms" / "scopes" / "hackerone-platform.json"
            doc = json.loads(sidecar_path.read_text(encoding="utf-8"))
            doc["scopes"]["h1-platform-13"]["in_scope"] = []
            _write_json(sidecar_path, doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("in_scope length 0 != scope_in_count 1" in e for e in errs), errs)

    def test_external_record_with_platform_only_field_rejected(self) -> None:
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
                data_dir / "platforms" / "bugbop.json",
                {
                    "platform": "bugbop",
                    "synced_at": "2026-12-28",
                    "programs": [
                        {
                            "id": "bugbop-demo",
                            "platform": "bugbop",
                            "name": "Demo",
                            "program_url": "https://bugbop.com/programs/demo",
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
            _write_json(
                data_dir / "platforms" / "scopes" / "bugbop.json",
                {
                    "schema_version": 2,
                    "platform": "bugbop",
                    "synced_at": "2026-12-28",
                    "scopes": {"bugbop-demo": {"in_scope": [{"target": "demo.example", "type": "web"}], "out_of_scope": []}},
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
            {"platform_enum", "synced_at", "url", "nullable_url", "platform_core", "external_core"},
            set(defs.keys()),
        )
        self.assertEqual(set(vp.PLATFORM_REQUIRED), set(defs["platform_core"]["required"]))
        self.assertEqual(set(vp.PLATFORM_ALLOWED), set(defs["platform_core"]["properties"].keys()))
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
            expected_sv = 3 if plat in vp.RECONCILED_PLATFORMS else 2
            self.assertEqual(expected_sv, sdoc["properties"]["schema_version"]["const"], plat)
            expected_keys = (
                vp.PLATFORM_DATA_RECONCILED_REQUIRED[plat]
                if plat in vp.RECONCILED_PLATFORMS
                else vp.PLATFORM_DATA_REQUIRED[plat]
            )
            self.assertEqual(expected_keys, set(pdata_schema["required"]), plat)
            self.assertEqual(expected_keys, set(pdata_schema["properties"].keys()), plat)

        # Scope sidecar schema platform enum and asset defs must match validator rules
        scopes_schema = json.loads((schema_dir / "scopes.schema.json").read_text(encoding="utf-8"))
        non_external_per_platform = vp.PER_PLATFORM_PLATFORMS - vp.EXTERNAL_PLATFORMS
        self.assertEqual([2, 3], scopes_schema["properties"]["schema_version"]["enum"])
        self.assertEqual(non_external_per_platform, set(scopes_schema["properties"]["platform"]["enum"]))
        sdefs = scopes_schema["$defs"]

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

        bugbase_schema = json.loads((schema_dir / "bugbase.schema.json").read_text(encoding="utf-8"))
        bb_pdata = bugbase_schema["properties"]["programs"]["items"]["properties"]["platform_data"]["properties"]
        self.assertEqual(vp.ISO_UTC_RE.pattern, bb_pdata["created_at"]["pattern"].replace("[0-9]", "\\d"))

        bugbountych_schema = json.loads((schema_dir / "bugbountych.schema.json").read_text(encoding="utf-8"))
        bbch_pdata = bugbountych_schema["properties"]["programs"]["items"]["properties"]["platform_data"]["properties"]
        for k in ("start_date_time", "end_date_time"):
            self.assertEqual(vp.ISO_UTC_RE.pattern, bbch_pdata[k]["pattern"].replace("[0-9]", "\\d"), k)

        secuna_schema = json.loads((schema_dir / "secuna.schema.json").read_text(encoding="utf-8"))
        sec_pdata = secuna_schema["properties"]["programs"]["items"]["properties"]["platform_data"]["properties"]
        for k in ("launched_at", "last_updated_at"):
            self.assertEqual(vp.DATE_RE.pattern, sec_pdata[k]["pattern"].replace("[0-9]", "\\d"), k)

        # Nested object parity: every nested object in a per-platform schema
        # must carry exact keys (required == properties, no additional
        # properties) and the field types the validator enforces.
        NS = (["string", "null"], None)
        NB = (["boolean", "null"], None)
        NN = (["number", "null"], None)
        NI = (["integer", "null"], None)
        NI0 = (["integer", "null"], 0)
        NN0 = (["number", "null"], 0)
        SL = ("str_list", None)
        URL = ("nullable_url", None)
        ISO = ("iso_utc", None)
        DATE = ("date", None)

        def resolve(node, doc):
            while isinstance(node, dict) and "$ref" in node:
                ref = node["$ref"]
                if ref.startswith("#/$defs/"):
                    node = doc["$defs"][ref.removeprefix("#/$defs/")]
                else:
                    break
            return node

        def unwrap(node, doc):
            node = resolve(node, doc)
            if "oneOf" in node:
                branches = [b for b in node["oneOf"] if b.get("type") != "null"]
                assert len(branches) == 1, node
                node = resolve(branches[0], doc)
            if node.get("type") == "array":
                node = resolve(node["items"], doc)
            if isinstance(node.get("additionalProperties"), dict):
                node = resolve(node["additionalProperties"], doc)
            return node

        def check_types(props, expected, where):
            for key, (kind, minimum) in expected.items():
                node = props[key]
                label = f"{where}.{key}"
                if kind == "nullable_url":
                    self.assertEqual(
                        "core.schema.json#/$defs/nullable_url", node.get("$ref"), label
                    )
                elif kind == "str_list":
                    self.assertEqual("array", node.get("type"), label)
                    self.assertEqual("string", node["items"].get("type"), label)
                elif kind == "nullable_str_list":
                    branches = node["oneOf"]
                    self.assertIn({"type": "null"}, branches, label)
                    arr = [b for b in branches if b.get("type") == "array"]
                    self.assertEqual(1, len(arr), label)
                    self.assertEqual("string", arr[0]["items"].get("type"), label)
                elif kind in ("iso_utc", "date"):
                    self.assertEqual(["string", "null"], node.get("type"), label)
                    pattern = vp.ISO_UTC_RE.pattern if kind == "iso_utc" else vp.DATE_RE.pattern
                    self.assertEqual(pattern, node["pattern"].replace("[0-9]", "\\d"), label)
                elif kind == "nullable_ref":
                    if "$ref" in node:
                        self.assertTrue(node["$ref"].startswith("#/$defs/"), label)
                    else:
                        branches = node["oneOf"]
                        self.assertIn({"type": "null"}, branches, label)
                        self.assertEqual(2, len(branches), label)
                elif kind == "nonempty_str":
                    self.assertEqual("string", node.get("type"), label)
                    self.assertEqual(1, node.get("minLength"), label)
                elif kind == "int_min":
                    self.assertEqual("integer", node.get("type"), label)
                    self.assertEqual(minimum, node.get("minimum"), label)
                else:
                    self.assertEqual(kind, node.get("type"), label)
                    self.assertEqual(minimum, node.get("minimum"), label)

        schema_docs = {
            plat: json.loads(path.read_text(encoding="utf-8"))
            for plat, path in schema_files.items()
        }

        def check_nested(plat, path, expected):
            doc = schema_docs[plat]
            node = doc["properties"]["programs"]["items"]["properties"]["platform_data"]
            for segment in path:
                node = unwrap(node["properties"][segment], doc)
            where = f"{plat}.platform_data.{'.'.join(path)}"
            self.assertEqual(set(expected), set(node["required"]), where)
            self.assertEqual(set(expected), set(node["properties"].keys()), where)
            self.assertIs(False, node.get("additionalProperties"), where)
            check_types(node["properties"], expected, where)

        tier_nums = {k: NN for k in ("low", "medium", "high", "critical")}
        h1_tier_nums = {
            "id": NS,
            **{
                k: NN for k in (
                    "low_minimum", "low", "medium_minimum", "medium",
                    "high_minimum", "high", "critical_minimum", "critical",
                )
            },
        }
        check_nested("hackerone-platform", ("bounty_table",), h1_tier_nums)
        check_nested(
            "bugcrowd",
            ("reward_summary",),
            {k: NS for k in ("summary", "min_reward", "max_reward", "hint", "compensation_summary")},
        )
        check_nested(
            "bugcrowd",
            ("reward_ranges",),
            {"group_index": ("int_min", 0), "group_id": NS, "group_name": NS, "tiers": ("object", None)},
        )
        check_nested("bugcrowd", ("reward_ranges", "tiers"), {"min": NN, "max": NN})
        check_nested("intigriti", ("average_payout",), {"value": NN, "currency": NS})
        check_nested("intigriti", ("total_payout",), {"value": NN, "currency": NS})
        check_nested(
            "intigriti",
            ("testing_requirements",),
            {"automated_tooling": NI0, "intigriti_me": NB, "request_header": NS, "user_agent": NS},
        )
        check_nested(
            "intigriti",
            ("bounty_tables",),
            {"bounty_tier_id": NI, "bounty_tier": NS, "currency": NS, "ranges": ("array", None)},
        )
        check_nested(
            "intigriti",
            ("bounty_tables", "ranges"),
            {"min_score": NN, "max_score": NN, "min_bounty": NN, "max_bounty": NN, "currency": NS},
        )
        check_nested(
            "yeswehack",
            ("stats",),
            {
                "average_first_time_response": NN0, "average_reward": NN0,
                "max_reward": NN0, "total_reports": NI0,
                "total_reports_current_month": NI0,
                "total_reports_last24_hours": NI0,
                "total_reports_last7_days": NI0,
            },
        )
        check_nested(
            "yeswehack",
            ("reward_grid",),
            {k: ("nullable_ref", None) for k in ("default", "very_low", "low", "medium", "high", "critical")},
        )
        for rk in ("default", "very_low", "low", "medium", "high", "critical"):
            check_nested(
                "yeswehack",
                ("reward_grid", rk),
                {k: NN for k in ("bounty_low", "bounty_medium", "bounty_high", "bounty_critical")},
            )
        check_nested(
            "immunefi",
            ("rewards",),
            {
                "severity": NS, "asset_type": NS, "reward_model": NS,
                "min_reward": NN, "max_reward": NN, "fixed_reward": NN,
                "other_impact_max_reward": NN,
                "reward_calculation_percentage": NN, "poc_required": NB,
                "primacy": NS, "level": NS, "payout": NS,
            },
        )
        check_nested(
            "immunefi", ("audits",),
            {"id": NS, "url": URL, "auditor": NS, "date": ISO},
        )
        check_nested(
            "immunefi",
            ("known_issues",),
            {
                "id": NI, "link": URL, "description": NS,
                "last_updated_at": ISO, "related_impact_in_scope": NS,
            },
        )
        check_nested(
            "hackenproof",
            ("rewards",),
            {f"{tier}_{bound}": NN for tier in ("low", "medium", "high", "critical") for bound in ("min", "max")},
        )
        check_nested(
            "hackenproof",
            ("sla",),
            {k: NI for k in ("first_response", "resolution_time", "time_to_reward", "time_to_triage")},
        )
        check_nested(
            "hackenproof",
            ("labels",),
            {k: SL for k in ("types", "languages", "platforms", "project_types")},
        )
        check_nested(
            "standoff365",
            ("reward_tiers",),
            {k: ("nullable_ref", None) for k in ("none", "low", "medium", "high", "critical")},
        )
        for tier in ("none", "low", "medium", "high", "critical"):
            check_nested("standoff365", ("reward_tiers", tier), {"min": NN, "max": NN})
        check_nested(
            "standoff365",
            ("vendor",),
            {
                "id": NI, "name": NS, "short_name": NS, "status": NS,
                "partner_name": NS, "partner_id": NI, "created": ISO,
                "last_modified": ISO, "published_at": ISO,
            },
        )
        check_nested("standoff365", ("rating",), {"status": NS, "value": NN})
        check_nested(
            "standoff365",
            ("statistics",),
            {
                "reports_accepted": NI0, "reports_total": NI0,
                "reports_in_progress": NI0, "last_accepted_report_date": ISO,
                "avg_first_response_seconds": NN, "avg_decision_seconds": NN,
                "avg_reward_assignment_seconds": NN, "rewards": ("object", None),
            },
        )
        check_nested(
            "standoff365",
            ("statistics", "rewards"),
            {k: NN for k in ("min", "max", "total_bounties", "average_bounty", "sum_last_period")},
        )
        check_nested(
            "issuehunt",
            ("rewards",),
            {"criticality_rewards": ("object", None), "vrts": ("array", None)},
        )
        check_nested(
            "issuehunt", ("rewards", "criticality_rewards"), {"from": NN, "to": NN}
        )
        check_nested(
            "issuehunt",
            ("rewards", "vrts"),
            {"criticality": NS, "from": NN, "to": NN},
        )
        check_nested(
            "issuehunt",
            ("scope_groups",),
            {
                "id": NS, "types": SL, "identifier": NS,
                "description": NS, "scopes": ("array", None),
            },
        )
        check_nested(
            "issuehunt",
            ("scope_groups", "scopes"),
            {"id": NS, "criticality": NS, "vrt_id": NS},
        )
        check_nested("issuehunt", ("test_forms",), {"id": NS, "title": NS})
        check_nested("bugbase", ("bounty_vals",), tier_nums)
        check_nested(
            "bugbase",
            ("scope_groups",),
            {
                "id": NS, "group_name": NS, "is_in_scope": NB,
                "group_labels": SL, "rewards": SL, "display": NS,
                "asset_count": ("int_min", 0),
                "bounty_vals": ("nullable_ref", None),
                "bounty_range": ("nullable_ref", None),
            },
        )
        check_nested("bugbase", ("scope_groups", "bounty_vals"), tier_nums)
        check_nested(
            "bugbase",
            ("scope_groups", "bounty_range"),
            {k: ("nullable_ref", None) for k in ("low", "medium", "high", "critical")},
        )
        for tier in ("low", "medium", "high", "critical"):
            check_nested(
                "bugbase", ("scope_groups", "bounty_range", tier),
                {"lower": NN, "upper": NN},
            )
        check_nested(
            "gobugfree",
            ("bounty_table",),
            {
                "severity": ("nonempty_str", None), "cvss_range": NS,
                "reward_min": NN, "reward_max": NN, "reward_currency": NS,
                "reward_label": NS,
            },
        )
        check_nested(
            "gobugfree",
            ("scope_groups",),
            {
                "name": ("nonempty_str", None), "is_in_scope": NB,
                "asset_count": ("int_min", 0),
            },
        )
        check_nested(
            "whitehub",
            ("reward_tiers",),
            {
                "severity": ("nonempty_str", None), "points": NN,
                "reward_min": NN, "reward_max": NN, "currency": NS,
            },
        )
        check_nested(
            "redstorm",
            ("reward_tiers",),
            {
                "severity": ("nonempty_str", None), "label": NS,
                "points": NI0, "reward_amount": NN, "currency": NS,
                "raw_reward": NS,
            },
        )
        check_nested(
            "secuna",
            ("reward_tiers",),
            {
                "severity": ("nonempty_str", None), "cvss_range": NS,
                "reward_amount": NN, "currency": NS,
            },
        )

        # Scope asset definitions: exact keys and types per platform. Assets
        # on platforms in SCOPE_ASSET_REQUIRED_EXTRA_FIELDS always carry
        # every extra key; other platforms keep extra keys optional.
        asset_types = {
            "target": ("nonempty_str", None),
            "type": ("nonempty_str", None),
            "eligible_for_bounty": NB,
            "group_index": NI0,
            "bounty_tier": NS,
            "is_primacy_of_impact": NB,
            "id": NS,
            "added_at": ISO,
            "revision": NI0,
            "description": NS,
            "criticality": NS,
            "position": NI,
            "target_description": NS,
            "severity": NS,
            "app_type_id": NI,
            "scope_group_id": NS,
            "asset_name": NS,
            "labels": SL,
            "status": NS,
            "updated_at": ISO,
            "resolved_bugs_count": NI0,
            "resolved_bugs_percentage": NN0,
            "total_submissions": NI0,
            "whitelist_requirements": ("nullable_str_list", None),
            "custom_whitelist_description": NS,
            "label": NS,
            "name": NS,
            "type_label": NS,
            "max_severity": NS,
            "confidentiality_requirement": NS,
            "integrity_requirement": NS,
            "availability_requirement": NS,
            "created_at": ISO,
            "uri": NS,
            "ip_address": NS,
            "tags": SL,
            "company_asset_id": NS,
            "required_skills": SL,
            "source": URL,
            "scope_type_name": NS,
            "asset_value": NS,
        }
        # Standoff365 asset ids are integers, unlike the string ids above.
        asset_types_by_platform = {"standoff365": {"id": NI}}
        expected_asset_extras = dict(vp.SCOPE_ASSET_EXTRA_FIELDS)
        expected_asset_extras.update(vp.SCOPE_ASSET_RECONCILED_EXTRA_FIELDS)
        expected_asset_required = dict(vp.SCOPE_ASSET_REQUIRED_EXTRA_FIELDS)
        expected_asset_required.update(vp.SCOPE_ASSET_RECONCILED_REQUIRED_EXTRA_FIELDS)
        for plat, extras in expected_asset_extras.items():
            def_name = "asset_" + plat.replace("-", "_")
            node = sdefs[def_name]
            expected_keys = {"target", "type"} | extras
            self.assertEqual(expected_keys, set(node["properties"].keys()), def_name)
            required = {"target", "type"} | expected_asset_required.get(plat, set())
            self.assertEqual(required, set(node["required"]), def_name)
            self.assertIs(False, node.get("additionalProperties"), def_name)
            expected_types = {k: asset_types[k] for k in expected_keys}
            expected_types.update(asset_types_by_platform.get(plat, {}))
            check_types(node["properties"], expected_types, def_name)
        ywh_asset_val = sdefs["asset_yeswehack"]["properties"]["asset_value"]
        self.assertEqual(vp.YESWEHACK_ASSET_VALUES | {None}, set(ywh_asset_val["enum"]))
        base_node = sdefs["asset_base"]
        self.assertEqual({"target", "type"}, set(base_node["required"]))
        self.assertIs(False, base_node.get("additionalProperties"))
        check_types(
            base_node["properties"],
            {"target": ("nonempty_str", None), "type": ("nonempty_str", None)},
            "asset_base",
        )

        # WhiteHub asset type stays a free string; known values are
        # documented in the schema description instead of an enum.
        whitehub_type = sdefs["asset_whitehub"]["properties"]["type"]
        self.assertNotIn("enum", whitehub_type)
        for value in (
            "web", "mobile", "domain", "android", "ios", "desktop",
            "source_code", "api", "other",
        ):
            self.assertIn(value, whitehub_type["description"])

        # New top-level platform_data field types and patterns.
        def pdata_props(plat):
            doc = schema_docs[plat]
            return doc["properties"]["programs"]["items"]["properties"]["platform_data"]["properties"]

        check_types(
            pdata_props("immunefi"),
            {
                "eligibility_criteria": SL,
                "poc_per_type_and_severity": SL,
                "primary_payment_wallet": NS,
                "logo_url": URL,
            },
            "immunefi.platform_data",
        )
        check_types(
            pdata_props("issuehunt"),
            {"organization_icon": URL, "languages": SL},
            "issuehunt.platform_data",
        )
        check_types(
            pdata_props("hackenproof"),
            {
                "company_twitter_link": URL, "company_telegram_link": URL,
                "company_discord_link": URL, "company_linkedin_link": URL,
                "company_contact_us_link": URL,
                "company_bounty_programs_count": NI0,
                "company_vdp_programs_count": NI0,
                "company_submissions": NI0, "company_tvl": NN,
                "company_max_bounty": NN, "company_kyc": NB,
                "company_created_at": DATE,
                "company_last_program_published_at": DATE,
                "state": NS, "status_name": NS, "audit_program": NB,
                "deposit": NB, "new_program": NB,
                "program_of_the_week": NB, "hai_reward": NN,
                "hacker_ranks_count": NI0, "logo_url": URL,
                "focus_area": NS,
            },
            "hackenproof.platform_data",
        )
        check_types(
            pdata_props("standoff365"),
            {
                "first_response_target_seconds": NI0,
                "decision_target_seconds": NI0,
                "payout_target_seconds": NI0, "reports_forbidden": NB,
                "has_triagers": NB, "finished": NB, "with_contract": NB,
                "can_share_rewards": NB, "duplicate_rules": NB,
                "enable_vpn": NB, "triage_enabled": NB, "needs_kyc": NB,
                "personal_entrepreneurs_allowed": NB,
                "is_external_partner_program": NB, "created_at": ISO,
                "updated_at": ISO, "contract_type": NS,
                "participation_format": NS, "participants_count": NI0,
            },
            "standoff365.platform_data",
        )
        check_types(
            pdata_props("bugbase"),
            {
                "require_whitelist": SL, "active_campaigns": SL,
                "vault_enabled": SL, "vpn_enabled": SL, "logo_url": URL,
            },
            "bugbase.platform_data",
        )

        check_types(
            pdata_props("hackerone-platform"),
            {
                "currency": NS, "started_accepting_at": ISO, "launched_at": ISO,
                "response_efficiency_percentage": NI0, "response_efficiency_indicator": NS,
                "resolved_report_count": NI0, "allows_bounty_splitting": NB,
                "allows_private_disclosure": NB, "offers_swag": NB,
                "top_bounty_lower_amount": NN, "top_bounty_upper_amount": NN,
                "minimum_bounty_table_value": NN, "maximum_bounty_table_value": NN,
                "bounty_table_use_range": NB, "bounty_table_updated_at": ISO,
                "logo_url": URL,
            },
            "hackerone-platform.platform_data",
        )
        check_types(
            pdata_props("hackerone-external"),
            {"offers_rewards": NB, "thanks_url": URL, "logo_url": URL},
            "hackerone-external.platform_data",
        )
        check_types(
            pdata_props("bugcrowd"),
            {
                "brief_id": NS, "engagement_id": NS, "bounty_id": NS,
                "engagement_code": NS, "starts_at": ISO, "ends_at": ISO,
                "collaboration_enabled": NB, "safe_harbor_label": NS,
                "industry_name": NS, "industry_tag_id": NS, "is_demo": NB,
                "scope_rank": NI0, "service_level": NS,
                "engagement_type_label": NS, "engagement_type_icon": NS,
                "access_status": NS, "logo_url": URL, "participation": NS,
                "crowd_selection_strategy": NS,
            },
            "bugcrowd.platform_data",
        )
        check_types(
            pdata_props("intigriti"),
            {
                "company_name": NS, "company_sustainable": NB,
                "industry": NS, "industry_name": NS, "program_type": NS,
                "created_at": ISO, "last_submission_at": ISO,
                "last_updated_at": ISO, "scope_updated_at": ISO,
                "allow_collaboration": NB, "skip_triage": NB,
                "award_rep": NB, "has_updates": NB,
                "accepted_submission_count": NI0, "submission_count": NI0,
            },
            "intigriti.platform_data",
        )
        check_types(
            pdata_props("yeswehack"),
            {
                "bounty": NB, "vdp": NB, "program_type": NS,
                "last_update_at": ISO, "average_first_response_time": NN0,
                "supported_languages": SL, "hunter_audience": NS,
                "report_collaboration_active": NB, "report_count_per_scope": NB,
                "report_submission_cost": NI0, "scopes_count": NI0,
                "systemic_issue_rule_enabled": NB, "leakage_rule_enabled": NB,
                "user_agent": NS, "qualifying_vulnerabilities": SL,
                "non_qualifying_vulnerabilities": SL, "logo_url": URL,
            },
            "yeswehack.platform_data",
        )

        self.assertEqual(vp.PLATFORMS, vp.PER_PLATFORM_PLATFORMS)

    def test_batch1_invalid_payloads_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            _build_valid_fixture_tree(data_dir)

            # Immunefi: primary_payment_wallet is a valid structured field
            # (the fixture carries "EVM"); a non-string value is rejected.
            im_path = data_dir / "platforms" / "immunefi.json"
            im_doc = json.loads(im_path.read_text(encoding="utf-8"))
            self.assertEqual(
                "EVM", im_doc["programs"][0]["platform_data"]["primary_payment_wallet"]
            )
            im_doc["programs"][0]["platform_data"]["primary_payment_wallet"] = 5
            _write_json(im_path, im_doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("primary_payment_wallet" in e for e in errs), errs)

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

    def test_bugbase_and_bugbountych_invalid_payloads_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            _build_valid_fixture_tree(data_dir)

            # BugBase: unexpected policy prose key rejected
            bb_path = data_dir / "platforms" / "bugbase.json"
            bb_doc = json.loads(bb_path.read_text(encoding="utf-8"))
            bb_doc["programs"][0]["platform_data"]["program_policy"] = "prose"
            _write_json(bb_path, bb_doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("unexpected keys program_policy" in e for e in errs), errs)

            # BugBase: invalid created_at format rejected
            _build_valid_fixture_tree(data_dir)
            bb_doc = json.loads(bb_path.read_text(encoding="utf-8"))
            bb_doc["programs"][0]["platform_data"]["created_at"] = "2022-03-17T17:53:00.742Z"
            _write_json(bb_path, bb_doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("created_at" in e for e in errs), errs)

            # BugBase: unresolved-scope program with null counts must not appear in sidecar
            _build_valid_fixture_tree(data_dir)
            bb_scopes_path = data_dir / "platforms" / "scopes" / "bugbase.json"
            bb_scopes = json.loads(bb_scopes_path.read_text(encoding="utf-8"))
            bb_scopes["scopes"]["bb-unresolved"] = {"in_scope": [], "out_of_scope": []}
            _write_json(bb_scopes_path, bb_scopes)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("bb-unresolved" in e and "null scope counts" in e for e in errs), errs)

            # Bug Bounty CH: sidecar entry for null-count program rejected
            _build_valid_fixture_tree(data_dir)
            bbch_scopes_path = data_dir / "platforms" / "scopes" / "bugbountych.json"
            bbch_scopes = json.loads(bbch_scopes_path.read_text(encoding="utf-8"))
            bbch_scopes["scopes"]["bbch-00000000-0000-0000-0000-000000000001"] = {"in_scope": [], "out_of_scope": []}
            _write_json(bbch_scopes_path, bbch_scopes)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("null scope counts" in e for e in errs), errs)

            # Bug Bounty CH: non-integer state rejected
            _build_valid_fixture_tree(data_dir)
            bbch_path = data_dir / "platforms" / "bugbountych.json"
            bbch_doc = json.loads(bbch_path.read_text(encoding="utf-8"))
            bbch_doc["programs"][0]["platform_data"]["state"] = "open"
            _write_json(bbch_path, bbch_doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("platform_data.state" in e for e in errs), errs)

    def test_final_batch_invalid_payloads_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            _build_valid_fixture_tree(data_dir)

            # GoBugfree: unexpected asset extra key rejected
            gbf_scopes_path = data_dir / "platforms" / "scopes" / "gobugfree.json"
            gbf_scopes = json.loads(gbf_scopes_path.read_text(encoding="utf-8"))
            gbf_scopes["scopes"]["gbf-acme-main"]["in_scope"][0]["criticality"] = "high"
            _write_json(gbf_scopes_path, gbf_scopes)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("unexpected asset keys criticality" in e for e in errs), errs)

            # Bugbop: negative bounties_paid_count rejected
            _build_valid_fixture_tree(data_dir)
            bb_path = data_dir / "platforms" / "bugbop.json"
            bb_doc = json.loads(bb_path.read_text(encoding="utf-8"))
            bb_doc["programs"][0]["platform_data"]["bounties_paid_count"] = -1
            _write_json(bb_path, bb_doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("bounties_paid_count" in e for e in errs), errs)

            # WhiteHub: invalid listing_position (0) rejected
            _build_valid_fixture_tree(data_dir)
            wh_path = data_dir / "platforms" / "whitehub.json"
            wh_doc = json.loads(wh_path.read_text(encoding="utf-8"))
            wh_doc["programs"][0]["platform_data"]["listing_position"] = 0
            _write_json(wh_path, wh_doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("listing_position" in e for e in errs), errs)

            # RedStorm: unexpected key inside reward_tiers row rejected
            _build_valid_fixture_tree(data_dir)
            rs_path = data_dir / "platforms" / "redstorm.json"
            rs_doc = json.loads(rs_path.read_text(encoding="utf-8"))
            rs_doc["programs"][0]["platform_data"]["reward_tiers"][0]["extra"] = "bad"
            _write_json(rs_path, rs_doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("unexpected keys extra" in e for e in errs), errs)

            # Secuna: invalid launched_at format rejected
            _build_valid_fixture_tree(data_dir)
            sec_path = data_dir / "platforms" / "secuna.json"
            sec_doc = json.loads(sec_path.read_text(encoding="utf-8"))
            sec_doc["programs"][0]["platform_data"]["launched_at"] = "Aug 14, 2025"
            _write_json(sec_path, sec_doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("launched_at" in e for e in errs), errs)

            # Secuna: null-count program present in sidecar rejected
            _build_valid_fixture_tree(data_dir)
            sec_scopes_path = data_dir / "platforms" / "scopes" / "secuna.json"
            sec_scopes = json.loads(sec_scopes_path.read_text(encoding="utf-8"))
            sec_scopes["scopes"]["sec-2e0268bb"] = {"in_scope": [], "out_of_scope": []}
            _write_json(sec_scopes_path, sec_scopes)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("sec-2e0268bb" in e and "null scope counts" in e for e in errs), errs)

    def test_structured_metadata_fields_invalid_payloads_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"

            def load(rel: str) -> tuple[pathlib.Path, dict]:
                path = data_dir / "platforms" / rel
                return path, json.loads(path.read_text(encoding="utf-8"))

            def pdata(rel: str) -> tuple[pathlib.Path, dict, dict]:
                path, doc = load(rel)
                return path, doc, doc["programs"][0]["platform_data"]

            def asset(rel: str, pid: str) -> tuple[pathlib.Path, dict, dict]:
                path, doc = load(rel)
                return path, doc, doc["scopes"][pid]["in_scope"][0]

            def assert_rejected(mutate, needle: str) -> None:
                _build_valid_fixture_tree(data_dir)
                mutate()
                errs = vp.validate_platforms(data_dir)
                self.assertTrue(any(needle in e for e in errs), (needle, errs))

            def set_pdata(rel: str, key: str, value: object):
                def mutate() -> None:
                    path, doc, data = pdata(rel)
                    data[key] = value
                    _write_json(path, doc)

                return mutate

            def set_nested(rel: str, keys: list, value: object):
                def mutate() -> None:
                    path, doc, data = pdata(rel)
                    node = data
                    for key in keys[:-1]:
                        node = node[key]
                    node[keys[-1]] = value
                    _write_json(path, doc)

                return mutate

            def del_nested(rel: str, keys: list):
                def mutate() -> None:
                    path, doc, data = pdata(rel)
                    node = data
                    for key in keys[:-1]:
                        node = node[key]
                    del node[keys[-1]]
                    _write_json(path, doc)

                return mutate

            def set_asset(rel: str, pid: str, key: str, value: object):
                def mutate() -> None:
                    path, doc, entry = asset(rel, pid)
                    entry[key] = value
                    _write_json(path, doc)

                return mutate

            def del_asset(rel: str, pid: str, key: str):
                def mutate() -> None:
                    path, doc, entry = asset(rel, pid)
                    del entry[key]
                    _write_json(path, doc)

                return mutate

            cases = [
                # Immunefi platform_data and nested rows
                (set_pdata("immunefi.json", "eligibility_criteria", "kyc"), "eligibility_criteria"),
                (set_pdata("immunefi.json", "poc_per_type_and_severity", [1]), "poc_per_type_and_severity"),
                (set_pdata("immunefi.json", "primary_payment_wallet", 5), "primary_payment_wallet"),
                (set_pdata("immunefi.json", "logo_url", "not a url"), "logo_url"),
                (set_nested("immunefi.json", ["audits", 0, "date"], "2026-01-15"), "audits[0].date"),
                (set_nested("immunefi.json", ["audits", 0, "url"], "notaurl"), "audits[0].url"),
                (set_nested("immunefi.json", ["audits", 0, "extra"], "x"), "unexpected keys extra"),
                (set_nested("immunefi.json", ["known_issues", 0, "id"], "7"), "known_issues[0].id"),
                (set_nested("immunefi.json", ["known_issues", 0, "last_updated_at"], "2026-12-01"), "last_updated_at"),
                (del_nested("immunefi.json", ["known_issues", 0, "link"]), "missing keys link"),
                # Immunefi scope asset
                (set_asset("scopes/immunefi.json", "im-demo", "revision", -1), "revision"),
                (set_asset("scopes/immunefi.json", "im-demo", "added_at", "2024-01-01"), "added_at"),
                (set_asset("scopes/immunefi.json", "im-demo", "id", 1), "id must be string or null"),
                (del_asset("scopes/immunefi.json", "im-demo", "description"), "missing asset keys description"),
                # IssueHunt
                (set_pdata("issuehunt.json", "organization_icon", "notaurl"), "organization_icon"),
                (set_pdata("issuehunt.json", "languages", [1]), "languages"),
                (set_nested("issuehunt.json", ["test_forms", 0, "extra"], "x"), "unexpected keys extra"),
                (set_nested("issuehunt.json", ["test_forms", 0, "title"], 3), "test_forms[0].title"),
                (set_nested("issuehunt.json", ["scope_groups", 0, "description"], 5), "description"),
                (del_nested("issuehunt.json", ["scope_groups", 0, "description"]), "missing keys description"),
                # HackenProof company and program fields
                (set_pdata("hackenproof.json", "company_twitter_link", "notaurl"), "company_twitter_link"),
                (set_pdata("hackenproof.json", "company_submissions", -1), "company_submissions"),
                (set_pdata("hackenproof.json", "company_bounty_programs_count", 1.5), "company_bounty_programs_count"),
                (set_pdata("hackenproof.json", "company_tvl", "100"), "company_tvl"),
                (set_pdata("hackenproof.json", "company_kyc", "yes"), "company_kyc"),
                (set_pdata("hackenproof.json", "company_created_at", "2020-05-01T00:00:00Z"), "company_created_at"),
                (set_pdata("hackenproof.json", "company_last_program_published_at", "Jan 2026"), "company_last_program_published_at"),
                (set_pdata("hackenproof.json", "state", 1), "platform_data.state"),
                (set_pdata("hackenproof.json", "status_name", True), "status_name"),
                (set_pdata("hackenproof.json", "audit_program", "x"), "audit_program"),
                (set_pdata("hackenproof.json", "deposit", 0), "platform_data.deposit"),
                (set_pdata("hackenproof.json", "hai_reward", "25"), "hai_reward"),
                (set_pdata("hackenproof.json", "hacker_ranks_count", -1), "hacker_ranks_count"),
                (set_pdata("hackenproof.json", "logo_url", "notaurl"), "logo_url"),
                (set_pdata("hackenproof.json", "focus_area", 3), "focus_area"),
                (set_asset("scopes/hackenproof.json", "hp-demo", "position", "1"), "position"),
                (set_asset("scopes/hackenproof.json", "hp-demo", "target_description", 3), "target_description"),
                (del_asset("scopes/hackenproof.json", "hp-demo", "id"), "missing asset keys id"),
                # Standoff365 targets, flags, vendor, asset
                (set_pdata("standoff365.json", "first_response_target_seconds", -5), "first_response_target_seconds"),
                (set_pdata("standoff365.json", "decision_target_seconds", 1.5), "decision_target_seconds"),
                (set_pdata("standoff365.json", "payout_target_seconds", "30d"), "payout_target_seconds"),
                (set_pdata("standoff365.json", "reports_forbidden", "x"), "reports_forbidden"),
                (set_pdata("standoff365.json", "needs_kyc", 1), "needs_kyc"),
                (set_pdata("standoff365.json", "created_at", "2023-12-01"), "created_at"),
                (set_pdata("standoff365.json", "updated_at", "2026-12-01 00:00:00"), "updated_at"),
                (set_pdata("standoff365.json", "contract_type", 1), "contract_type"),
                (set_pdata("standoff365.json", "participation_format", []), "participation_format"),
                (set_pdata("standoff365.json", "participants_count", -1), "participants_count"),
                (set_nested("standoff365.json", ["vendor", "created"], "2023-01-01"), "vendor.created"),
                (set_nested("standoff365.json", ["vendor", "last_modified"], 5), "vendor.last_modified"),
                (del_nested("standoff365.json", ["vendor", "published_at"]), "missing keys published_at"),
                (set_asset("scopes/standoff365.json", "standoff365-1", "id", "101"), "id must be integer or null"),
                (set_asset("scopes/standoff365.json", "standoff365-1", "app_type_id", 1.5), "app_type_id"),
                (del_asset("scopes/standoff365.json", "standoff365-1", "app_type_id"), "missing asset keys app_type_id"),
                # BugBase program lists and asset metadata
                (set_pdata("bugbase.json", "require_whitelist", "asset-1"), "require_whitelist"),
                (set_pdata("bugbase.json", "active_campaigns", [1]), "active_campaigns"),
                (set_pdata("bugbase.json", "vault_enabled", True), "vault_enabled"),
                (set_pdata("bugbase.json", "vpn_enabled", [None]), "vpn_enabled"),
                (set_pdata("bugbase.json", "logo_url", "notaurl"), "logo_url"),
                (set_asset("scopes/bugbase.json", "bb-demo", "labels", "web"), "labels must be a list of strings"),
                (set_asset("scopes/bugbase.json", "bb-demo", "updated_at", "2026-12-01"), "updated_at"),
                (set_asset("scopes/bugbase.json", "bb-demo", "resolved_bugs_count", -1), "resolved_bugs_count"),
                (set_asset("scopes/bugbase.json", "bb-demo", "resolved_bugs_percentage", -0.5), "resolved_bugs_percentage"),
                (set_asset("scopes/bugbase.json", "bb-demo", "total_submissions", "5"), "total_submissions"),
                (set_asset("scopes/bugbase.json", "bb-demo", "whitelist_requirements", "kyc"), "whitelist_requirements"),
                (set_asset("scopes/bugbase.json", "bb-demo", "custom_whitelist_description", 3), "custom_whitelist_description"),
                (del_asset("scopes/bugbase.json", "bb-demo", "asset_name"), "missing asset keys asset_name"),
            ]
            for mutate, needle in cases:
                with self.subTest(needle=needle):
                    assert_rejected(mutate, needle)

            # WhiteHub asset type is a free string: known values beyond the
            # original web/mobile/domain set stay valid.
            for asset_type in ("android", "ios", "desktop", "source_code", "other", "api"):
                with self.subTest(asset_type=asset_type):
                    _build_valid_fixture_tree(data_dir)
                    path, doc, entry = asset("scopes/whitehub.json", "wh-demo")
                    entry["type"] = asset_type
                    _write_json(path, doc)
                    self.assertEqual([], vp.validate_platforms(data_dir))



    def test_impossible_calendar_dates_rejected(self) -> None:
        # DATE_RE/ISO_UTC_RE accept 2026-02-30 syntactically; the validator
        # must also reject impossible calendar values.
        cases = [
            ("platforms/hackenproof.json", lambda pd: pd.__setitem__("published_date", "2026-02-30"), "published_date"),
            ("platforms/intigriti.json", lambda pd: pd.__setitem__("scope_updated_at", "2026-02-30T99:99:99Z"), "scope_updated_at"),
            ("platforms/immunefi.json", lambda pd: pd.__setitem__("launch_date", "2026-02-30T00:00:00Z"), "launch_date"),
            ("platforms/secuna.json", lambda pd: pd.__setitem__("launched_at", "2026-02-30"), "launched_at"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            for rel, mutate, needle in cases:
                with self.subTest(needle=needle):
                    _build_valid_fixture_tree(data_dir)
                    path = data_dir / rel
                    doc = json.loads(path.read_text(encoding="utf-8"))
                    mutate(doc["programs"][0]["platform_data"])
                    _write_json(path, doc)
                    errs = vp.validate_platforms(data_dir)
                    self.assertTrue(any(needle in e for e in errs), (needle, errs))
            with self.subTest(needle="bad synced_at"):
                _build_valid_fixture_tree(data_dir)
                path = data_dir / "platforms" / "bugbop.json"
                doc = json.loads(path.read_text(encoding="utf-8"))
                doc["synced_at"] = "2026-02-30"
                _write_json(path, doc)
                errs = vp.validate_platforms(data_dir)
                self.assertTrue(any("bad synced_at" in e for e in errs), errs)

    def test_malformed_enum_values_rejected_not_crash(self) -> None:
        # Deliberate change: list/dict enum values used to raise TypeError
        # on main; they now produce normal validation errors.
        cases = [
            ("platforms/bugcrowd.json", "category", [1], "invalid category"),
            ("platforms/bugcrowd.json", "category", {"x": 1}, "invalid category"),
            ("platforms/issuehunt.json", "program_type", [1], "program_type"),
            ("platforms/issuehunt.json", "program_type", {"x": 1}, "program_type"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            for rel, key, value, needle in cases:
                with self.subTest(rel=rel, key=key, value=value):
                    _build_valid_fixture_tree(data_dir)
                    path = data_dir / rel
                    doc = json.loads(path.read_text(encoding="utf-8"))
                    doc["programs"][0]["platform_data"][key] = value
                    _write_json(path, doc)
                    errs = vp.validate_platforms(data_dir)
                    self.assertTrue(any(needle in e for e in errs), (needle, errs))

    def test_sidecar_impossible_synced_at_rejected(self) -> None:
        # Same impossible date in primary and sidecar, so a synced_at
        # mismatch alone cannot satisfy this assertion.
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            _build_valid_fixture_tree(data_dir)
            for rel in ("platforms/bugbop.json", "platforms/scopes/bugbop.json"):
                path = data_dir / rel
                doc = json.loads(path.read_text(encoding="utf-8"))
                doc["synced_at"] = "2026-02-30"
                _write_json(path, doc)
            errs = vp.validate_platforms(data_dir)
            self.assertTrue(any("scopes/bugbop.json: bad synced_at" in e for e in errs), errs)

    def test_package_and_script_import_modes(self) -> None:
        # Both `python3 -m scripts.validate_platforms` and importing the
        # module as scripts.validate_platforms must work from the repo root.
        proc = subprocess.run(
            [sys.executable, "-c",
             "from scripts.validate_platforms import validate_platforms, SAFE_HARBOR; print('import-ok')"],
            cwd=REPO_ROOT, capture_output=True, text=True, timeout=60,
        )
        self.assertEqual(0, proc.returncode, proc.stderr)
        self.assertIn("import-ok", proc.stdout)
        with tempfile.TemporaryDirectory() as tmp:
            proc = subprocess.run(
                [sys.executable, "-m", "scripts.validate_platforms", tmp],
                cwd=REPO_ROOT, capture_output=True, text=True, timeout=60,
            )
            self.assertEqual(0, proc.returncode, proc.stderr)
            self.assertIn("platform validation OK: 0", proc.stdout)

    def test_initial_five_reconciled_valid_and_invalid_payloads(self) -> None:
        def build_reconciled_tree(data_dir: pathlib.Path) -> None:
            _build_valid_fixture_tree(data_dir)
            _write_json(
                data_dir / "platforms" / "hackerone-platform.json",
                {
                    "schema_version": 3,
                    "platform": "hackerone-platform",
                    "synced_at": "2026-12-30",
                    "programs": [
                        {
                            "id": "h1-platform-42",
                            "platform": "hackerone-platform",
                            "name": "Example Corp",
                            "program_url": "https://hackerone.com/example",
                            "website": "https://example.com",
                            "country_code": "US",
                            "country_basis": "domain",
                            "org_type": "unknown",
                            "offers_bounties": True,
                            "reward_min": 100,
                            "reward_max": 10000,
                            "reward_currency": "USD",
                            "safe_harbor": "unknown",
                            "scope_in_count": 1,
                            "scope_out_count": 0,
                            "submission_state": "open",
                            "managed": True,
                            "platform_data": {
                                "handle": "example",
                                "native_id": "42",
                                "team_state": "public_mode",
                                "triage_active": True,
                                "base_bounty": 100,
                                "currency": "USD",
                                "started_accepting_at": "2026-01-01T00:00:00Z",
                                "launched_at": "2026-01-02T00:00:00Z",
                                "response_efficiency_percentage": 95,
                                "response_efficiency_indicator": "ok",
                                "resolved_report_count": 12,
                                "allows_bounty_splitting": True,
                                "allows_private_disclosure": False,
                                "offers_swag": False,
                                "top_bounty_lower_amount": 4000,
                                "top_bounty_upper_amount": 10000,
                                "minimum_bounty_table_value": 100,
                                "maximum_bounty_table_value": 10000,
                                "bounty_table_use_range": True,
                                "bounty_table_updated_at": "2026-06-01T00:00:00Z",
                                "logo_url": "https://profile-photos.hackerone-user-content.com/logo.png",
                                "bounty_table": [
                                    {
                                        "id": "19163",
                                        "low_minimum": 100,
                                        "low": 250,
                                        "medium_minimum": 300,
                                        "medium": 1000,
                                        "high_minimum": 1500,
                                        "high": 4000,
                                        "critical_minimum": 5000,
                                        "critical": 10000,
                                    }
                                ],
                            },
                        }
                    ],
                },
            )
            _write_json(
                data_dir / "platforms" / "scopes" / "hackerone-platform.json",
                {
                    "schema_version": 3,
                    "platform": "hackerone-platform",
                    "synced_at": "2026-12-30",
                    "scopes": {
                        "h1-platform-42": {
                            "in_scope": [
                                {
                                    "target": "example.com",
                                    "type": "url",
                                    "eligible_for_bounty": True,
                                    "id": "1043828",
                                    "max_severity": "critical",
                                    "confidentiality_requirement": "high",
                                    "integrity_requirement": "high",
                                    "availability_requirement": "high",
                                    "created_at": "2026-01-01T00:00:00Z",
                                    "updated_at": "2026-02-01T00:00:00Z",
                                }
                            ],
                            "out_of_scope": [],
                        }
                    },
                },
            )
            _write_json(
                data_dir / "platforms" / "hackerone-external.json",
                {
                    "schema_version": 3,
                    "platform": "hackerone-external",
                    "synced_at": "2026-12-30",
                    "programs": [
                        {
                            "id": "h1-ext-10",
                            "platform": "hackerone-external",
                            "name": "External Co",
                            "program_url": "https://hackerone.com/external",
                            "website": "https://external.example",
                            "country_code": "GLOBAL",
                            "country_basis": "domain",
                            "org_type": "unknown",
                            "platform_data": {
                                "team_handle": "external",
                                "team_id": "1830",
                                "team_name": "External Co",
                                "external_program_id": "10",
                                "external_program_handle": "external",
                                "external_program_name": "External Co",
                                "offers_rewards": True,
                                "thanks_url": "https://external.example/thanks",
                                "logo_url": "https://profile-photos.hackerone-user-content.com/ext.png",
                            },
                        }
                    ],
                },
            )
            _write_json(
                data_dir / "platforms" / "bugcrowd.json",
                {
                    "schema_version": 3,
                    "platform": "bugcrowd",
                    "synced_at": "2026-12-30",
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
                            "reward_min": 150,
                            "reward_max": 3000,
                            "reward_currency": "USD",
                            "safe_harbor": "stated",
                            "scope_in_count": 1,
                            "scope_out_count": 0,
                            "submission_state": "open",
                            "managed": False,
                            "platform_data": {
                                "slug": "acme",
                                "brief_url": "/engagements/acme",
                                "category": "bug_bounty",
                                "catalog_fallback": False,
                                "brief_id": "brief-1",
                                "engagement_id": "eng-1",
                                "bounty_id": "bounty-1",
                                "engagement_code": "acme",
                                "starts_at": "2026-01-01T00:00:00Z",
                                "ends_at": None,
                                "collaboration_enabled": True,
                                "safe_harbor_label": "Safe harbor",
                                "industry_name": "Software",
                                "industry_tag_id": "tag-1",
                                "is_demo": False,
                                "scope_rank": 2,
                                "service_level": "Self-managed",
                                "engagement_type_label": "Bug Bounty",
                                "engagement_type_icon": "bug-bounty",
                                "access_status": "open",
                                "logo_url": "https://logos.bugcrowdusercontent.com/acme.png",
                                "participation": "open",
                                "crowd_selection_strategy": "none",
                                "reward_summary": {
                                    "summary": "Points - $3,000",
                                    "min_reward": "Points",
                                    "max_reward": "$3,000",
                                    "hint": None,
                                    "compensation_summary": None,
                                },
                                "reward_ranges": [
                                    {
                                        "group_index": 0,
                                        "group_id": "grp-1",
                                        "group_name": "Web",
                                        "tiers": {"1": {"min": 150, "max": 3000}},
                                    }
                                ],
                            },
                        }
                    ],
                },
            )
            _write_json(
                data_dir / "platforms" / "scopes" / "bugcrowd.json",
                {
                    "schema_version": 3,
                    "platform": "bugcrowd",
                    "synced_at": "2026-12-30",
                    "scopes": {
                        "bc-acme": {
                            "in_scope": [
                                {
                                    "target": "https://acme.example",
                                    "type": "website",
                                    "group_index": 0,
                                    "id": "tgt-1",
                                    "uri": "https://acme.example",
                                    "name": "Acme Web",
                                    "ip_address": "192.0.2.1",
                                    "tags": ["API Testing"],
                                }
                            ],
                            "out_of_scope": [],
                        }
                    },
                },
            )
            _write_json(
                data_dir / "platforms" / "intigriti.json",
                {
                    "schema_version": 3,
                    "platform": "intigriti",
                    "synced_at": "2026-12-30",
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
                            "reward_max": 5000,
                            "reward_currency": "EUR",
                            "safe_harbor": "stated",
                            "scope_in_count": 1,
                            "scope_out_count": 0,
                            "submission_state": "open",
                            "managed": False,
                            "platform_data": {
                                "company_handle": "acme",
                                "company_name": "Acme",
                                "company_sustainable": False,
                                "handle": "app",
                                "native_id": "prog-1",
                                "status": "open",
                                "confidentiality_level": "public",
                                "tac_required": False,
                                "two_factor_required": False,
                                "industry": "software",
                                "industry_name": "Software",
                                "program_type": "Bug bounty program",
                                "min_bounty_currency": "EUR",
                                "created_at": "2025-01-01T00:00:00Z",
                                "last_submission_at": "2026-12-01T00:00:00Z",
                                "last_updated_at": "2026-12-15T00:00:00Z",
                                "scope_updated_at": "2026-12-10T00:00:00Z",
                                "allow_collaboration": True,
                                "skip_triage": False,
                                "award_rep": True,
                                "has_updates": True,
                                "average_payout": {"value": 500, "currency": "EUR"},
                                "total_payout": {"value": 10000, "currency": "EUR"},
                                "accepted_submission_count": 20,
                                "submission_count": 100,
                                "testing_requirements": {
                                    "automated_tooling": 5,
                                    "intigriti_me": True,
                                    "request_header": "X-Intigriti-Username:{Username}",
                                    "user_agent": None,
                                },
                                "bounty_tables": [
                                    {
                                        "bounty_tier_id": 3,
                                        "bounty_tier": "Tier 2",
                                        "currency": "EUR",
                                        "ranges": [
                                            {
                                                "min_score": 0.1,
                                                "max_score": 3.9,
                                                "min_bounty": 50,
                                                "max_bounty": 500,
                                                "currency": "EUR",
                                            }
                                        ],
                                    }
                                ],
                            },
                        }
                    ],
                },
            )
            _write_json(
                data_dir / "platforms" / "scopes" / "intigriti.json",
                {
                    "schema_version": 3,
                    "platform": "intigriti",
                    "synced_at": "2026-12-30",
                    "scopes": {
                        "ig-acme-app": {
                            "in_scope": [
                                {
                                    "target": "app.acme.example",
                                    "type": "url",
                                    "bounty_tier": "Tier 2",
                                    "id": "asset-1",
                                    "company_asset_id": "ca-1",
                                    "required_skills": ["web_hacking"],
                                    "source": "https://play.google.com/store/apps/details?id=example.app",
                                }
                            ],
                            "out_of_scope": [],
                        }
                    },
                },
            )
            _write_json(
                data_dir / "platforms" / "yeswehack.json",
                {
                    "schema_version": 3,
                    "platform": "yeswehack",
                    "synced_at": "2026-12-30",
                    "programs": [
                        {
                            "id": "ywh-acme",
                            "platform": "yeswehack",
                            "name": "Acme YWH",
                            "program_url": "https://yeswehack.com/programs/acme",
                            "website": None,
                            "country_code": "FR",
                            "country_basis": "platform",
                            "org_type": "unknown",
                            "offers_bounties": True,
                            "reward_min": 50,
                            "reward_max": 2500,
                            "reward_currency": "EUR",
                            "safe_harbor": "unknown",
                            "scope_in_count": 1,
                            "scope_out_count": 0,
                            "submission_state": "open",
                            "managed": True,
                            "platform_data": {
                                "slug": "acme",
                                "business_unit_name": "Acme",
                                "business_unit_slug": "acme",
                                "business_unit_currency": "EUR",
                                "country": "FR",
                                "activity_area": "Tech",
                                "bounty": True,
                                "vdp": False,
                                "program_type": "bug-bounty",
                                "gift": False,
                                "hall_of_fame": True,
                                "last_update_at": "2026-12-20T12:00:00Z",
                                "average_first_response_time": 1,
                                "supported_languages": ["GB", "FR"],
                                "hunter_audience": None,
                                "report_collaboration_active": True,
                                "report_count_per_scope": False,
                                "report_submission_cost": 2,
                                "scopes_count": 1,
                                "systemic_issue_rule_enabled": False,
                                "leakage_rule_enabled": True,
                                "user_agent": "Acme-YWH",
                                "qualifying_vulnerabilities": ["SQLi"],
                                "non_qualifying_vulnerabilities": ["Clickjacking"],
                                "logo_url": "https://cdn-yeswehack.com/program/thumbnail/acme",
                                "stats": {
                                    "average_first_time_response": 1,
                                    "average_reward": 50000,
                                    "max_reward": 250000,
                                    "total_reports": 100,
                                    "total_reports_current_month": 5,
                                    "total_reports_last24_hours": 1,
                                    "total_reports_last7_days": 3,
                                },
                                "reward_grid": {
                                    "default": {"bounty_low": 50, "bounty_medium": 200, "bounty_high": 500, "bounty_critical": 2500},
                                    "very_low": None,
                                    "low": None,
                                    "medium": None,
                                    "high": None,
                                    "critical": None,
                                },
                            },
                        }
                    ],
                },
            )
            _write_json(
                data_dir / "platforms" / "scopes" / "yeswehack.json",
                {
                    "schema_version": 3,
                    "platform": "yeswehack",
                    "synced_at": "2026-12-30",
                    "scopes": {
                        "ywh-acme": {
                            "in_scope": [
                                {
                                    "target": "https://acme.example",
                                    "type": "web-application",
                                    "scope_type_name": "Web application",
                                    "asset_value": "HIGH",
                                }
                            ],
                            "out_of_scope": [],
                        }
                    },
                },
            )

        with tempfile.TemporaryDirectory() as tmp:
            data_dir = pathlib.Path(tmp) / "data"
            build_reconciled_tree(data_dir)
            self.assertEqual([], vp.validate_platforms(data_dir))

            def assert_bad(mutate, needle: str) -> None:
                build_reconciled_tree(data_dir)
                mutate(data_dir)
                errs = vp.validate_platforms(data_dir)
                self.assertTrue(any(needle in e for e in errs), f"Expected {needle!r} in {errs}")

            def mod(rel: str, fn):
                def _apply(dd: pathlib.Path) -> None:
                    p = dd / "platforms" / rel
                    d = json.loads(p.read_text(encoding="utf-8"))
                    fn(d)
                    _write_json(p, d)
                return _apply

            # Sidecar schema_version mismatch
            assert_bad(mod("scopes/yeswehack.json", lambda d: d.__setitem__("schema_version", 2)), "schema_version 2 != primary 3")
            # Reconciled schema_version 3 rejected on platforms that do not define it
            assert_bad(mod("immunefi.json", lambda d: d.__setitem__("schema_version", 3)), "schema_version 3 is not defined")
            # H1 platform invalid field & missing asset field
            assert_bad(mod("hackerone-platform.json", lambda d: d["programs"][0]["platform_data"].__setitem__("response_efficiency_percentage", -1)), "response_efficiency_percentage")
            assert_bad(mod("hackerone-platform.json", lambda d: d["programs"][0]["platform_data"]["bounty_table"][0].pop("low_minimum")), "missing keys low_minimum")
            assert_bad(mod("scopes/hackerone-platform.json", lambda d: d["scopes"]["h1-platform-42"]["in_scope"][0].pop("max_severity")), "missing asset keys max_severity")
            # H1 external invalid URL & offers_rewards
            assert_bad(mod("hackerone-external.json", lambda d: d["programs"][0]["platform_data"].__setitem__("offers_rewards", "yes")), "offers_rewards")
            assert_bad(mod("hackerone-external.json", lambda d: d["programs"][0]["platform_data"].__setitem__("thanks_url", "not-a-url")), "thanks_url")
            # Bugcrowd invalid reward_summary & tags
            assert_bad(mod("bugcrowd.json", lambda d: d["programs"][0]["platform_data"]["reward_summary"].__setitem__("min_reward", 123)), "reward_summary.min_reward")
            assert_bad(mod("scopes/bugcrowd.json", lambda d: d["scopes"]["bc-acme"]["in_scope"][0].__setitem__("tags", "api")), "tags must be a list of strings")
            # Intigriti invalid testing_requirements & bounty_tables & asset source
            assert_bad(mod("intigriti.json", lambda d: d["programs"][0]["platform_data"]["testing_requirements"].__setitem__("automated_tooling", -1)), "automated_tooling")
            assert_bad(mod("intigriti.json", lambda d: d["programs"][0]["platform_data"]["bounty_tables"][0]["ranges"][0].pop("min_score")), "missing keys min_score")
            assert_bad(mod("scopes/intigriti.json", lambda d: d["scopes"]["ig-acme-app"]["in_scope"][0].__setitem__("source", "ftp://bad")), "source must be http(s) URL")
            # YesWeHack invalid stats, reward_grid, missing asset_value, and invalid asset_value enum
            assert_bad(mod("yeswehack.json", lambda d: d["programs"][0]["platform_data"]["stats"].__setitem__("total_reports", -1)), "total_reports")
            assert_bad(mod("yeswehack.json", lambda d: d["programs"][0]["platform_data"]["reward_grid"].pop("critical")), "missing keys critical")
            assert_bad(mod("scopes/yeswehack.json", lambda d: d["scopes"]["ywh-acme"]["in_scope"][0].pop("asset_value")), "missing asset keys asset_value")
            assert_bad(mod("scopes/yeswehack.json", lambda d: d["scopes"]["ywh-acme"]["in_scope"][0].__setitem__("asset_value", "EXTREME")), "asset_value must be one of")


if __name__ == "__main__":
    unittest.main()
