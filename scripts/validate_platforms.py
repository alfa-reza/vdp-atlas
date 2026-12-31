#!/usr/bin/env python3
"""Validator for platform datasets (data/platforms/*.json) and scope sidecars
(data/platforms/scopes/*.json).

Supports all active schema versions during migration:
- Compact schema (schema_version omitted or 1): single compact record shape
  for platforms that have not moved to a per-platform schema yet.
- Per-platform schema (schema_version: 2): shared hosted or minimal external
  core plus strict per-platform `platform_data` extensions
  (schema/platforms/<platform>.schema.json) and required scope asset sidecars
  (data/platforms/scopes/<platform>.json) for hosted platforms.
- Reconciled per-platform schema (schema_version: 3): expanded schemas for
  the initial five platforms (`hackerone-hosted`, `hackerone-external`,
  `bugcrowd`, `intigriti`, `yeswehack`) after reconciling deferred structured
  fields from the raw-data audit; schema_version 2 remains accepted for
  those five datasets until production sync writes their updated payloads
  and sidecars.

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
    "immunefi",
    "hackenproof",
    "standoff365",
    "issuehunt",
    "bugbase",
    "bugbountych",
    "gobugfree",
    "bugbop",
    "whitehub",
    "redstorm",
    "secuna",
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
    "immunefi": {
        "slug", "launch_date", "end_date", "updated_date", "paused_at",
        "evaluation_end_date", "kyc", "invite_only", "is_paused",
        "hide_assets_in_scope", "ecosystem", "product_type",
        "program_type", "project_type", "rewards_token", "github_url",
        "language", "features", "immunefi_standard",
        "responsible_publication_category", "ten_percent_economic_rule",
        "eligibility_criteria", "poc_per_type_and_severity",
        "primary_payment_wallet", "logo_url", "audits", "known_issues",
        "rewards",
    },
    "hackenproof": {
        "slug", "company_slug", "company_name",
        "company_twitter_link", "company_telegram_link",
        "company_discord_link", "company_linkedin_link",
        "company_contact_us_link", "company_bounty_programs_count",
        "company_vdp_programs_count", "company_submissions",
        "company_tvl", "company_max_bounty", "company_kyc",
        "company_created_at", "company_last_program_published_at",
        "program_type", "state", "status_name", "audit_program",
        "deposit", "new_program", "program_of_the_week", "hai_reward",
        "hacker_ranks_count", "logo_url", "focus_area",
        "private", "managed_by_company_name", "kyc_required",
        "kyc_required_for_payment", "poc_required", "dual_defence",
        "submission_cost", "min_reputation_points", "start_date",
        "end_date", "published_date", "updated_at", "unending_program",
        "total_rewards", "rewards", "sla", "labels", "repo_url",
        "pool_url", "final_report_url", "submitted_reports",
        "valid_reports_count", "views_count",
    },
    "standoff365": {
        "slug", "native_id", "terms", "reward_kind", "visibility",
        "with_confirmation", "needs_confirmation", "only_max_payment",
        "reward_tiers", "vendor", "allowed_countries", "age_restriction",
        "kyc_required", "standoff_triage", "triage_type", "published_at",
        "finished_at", "archived_at", "rating", "statistics",
        "first_response_target_seconds", "decision_target_seconds",
        "payout_target_seconds", "reports_forbidden", "has_triagers",
        "finished", "with_contract", "can_share_rewards",
        "duplicate_rules", "enable_vpn", "triage_enabled",
        "needs_kyc", "personal_entrepreneurs_allowed",
        "is_external_partner_program", "created_at", "updated_at",
        "contract_type", "participation_format", "participants_count",
    },
    "issuehunt": {
        "slug", "native_id", "organization_id", "organization_name",
        "organization_bounty_approved", "program_type", "visibility",
        "activated", "frozen", "first_activated_at", "cvss_version",
        "reply_speed", "new_reports_count", "credit_system",
        "organization_icon", "languages", "test_forms",
        "rewards", "scope_groups",
    },
    "bugbase": {
        "native_id", "username", "program_type",
        "is_private", "is_managed", "is_visible",
        "is_accepting_bugs", "is_accepting_drafts", "is_blacklisted",
        "non_target", "campaign_active", "labels", "created_at",
        "public_currency", "min_bounty", "max_bounty", "avg_bounty",
        "bounty_vals", "additional_data", "scope_groups",
        "require_whitelist", "active_campaigns", "vault_enabled",
        "vpn_enabled", "logo_url",
    },
    "bugbountych": {
        "native_id", "organization_name", "state", "type",
        "start_date_time", "end_date_time", "scopes_count",
    },
    "gobugfree": {
        "engagement_path", "company_slug", "program_slug",
        "company_name", "status", "program_type", "visibility",
        "verification_level", "verification_label",
        "assets_in_scope_stat", "max_bounty_label",
        "bounty_currency", "bounty_table", "scope_groups",
    },
    "bugbop": {
        "native_id", "access_label", "submission_cta",
        "bounty_label", "bounty_status",
        "bounties_paid_label", "bounties_paid_count",
        "bounties_paid_avg", "bounties_paid_currency",
    },
    "whitehub": {
        "slug", "company_name", "visibility", "status_label",
        "managed_by_whitehub", "reward_range_label",
        "accepted_reports", "rewarded_reports",
        "listing_position", "listing_name", "listing_url",
        "language", "logo_url", "reward_tiers",
    },
    "redstorm": {
        "slug", "company_name", "managed_by", "logo_url",
        "reward_range_label", "reward_tiers",
    },
    "secuna": {
        "native_id", "status", "program_type_badge",
        "visibility", "protected", "access_label",
        "launched_at", "launched_at_raw", "last_updated_at",
        "bounty_range_label", "asset_types",
        "total_reports_resolved", "hunters_joined",
        "hunters_participating", "reward_tiers",
    },
}

SCOPE_ASSET_EXTRA_FIELDS: dict[str, set[str]] = {
    "hackerone-hosted": {"eligible_for_bounty"},
    "bugcrowd": {"group_index"},
    "intigriti": {"bounty_tier"},
    "immunefi": {
        "is_primacy_of_impact", "id", "added_at", "revision", "description",
    },
    "hackenproof": {"criticality", "id", "position", "target_description"},
    "standoff365": {"severity", "id", "app_type_id"},
    "issuehunt": {"scope_group_id"},
    "bugbase": {
        "scope_group_id", "asset_name", "labels", "status", "updated_at",
        "resolved_bugs_count", "resolved_bugs_percentage",
        "total_submissions", "whitelist_requirements",
        "custom_whitelist_description",
    },
    "gobugfree": {"label", "description"},
    "whitehub": {"name", "type_label"},
}

# Platforms whose scope assets always carry every extra key (null when the
# platform does not report a value), so the validator requires exact keys.
# Other platforms keep extra asset keys optional.
SCOPE_ASSET_REQUIRED_EXTRA_FIELDS: dict[str, set[str]] = {
    "immunefi": {
        "is_primacy_of_impact", "id", "added_at", "revision", "description",
    },
    "hackenproof": {"criticality", "id", "position", "target_description"},
    "standoff365": {"severity", "id", "app_type_id"},
    "bugbase": {
        "scope_group_id", "asset_name", "labels", "status", "updated_at",
        "resolved_bugs_count", "resolved_bugs_percentage",
        "total_submissions", "whitelist_requirements",
        "custom_whitelist_description",
    },
}

RECONCILED_PLATFORMS = {
    "hackerone-hosted",
    "hackerone-external",
    "bugcrowd",
    "intigriti",
    "yeswehack",
}

YESWEHACK_ASSET_VALUES = {
    "DEFAULT",
    "VERY_LOW",
    "LOW",
    "MEDIUM",
    "HIGH",
    "CRITICAL",
}

PLATFORM_DATA_RECONCILED_REQUIRED: dict[str, set[str]] = {
    "hackerone-hosted": {
        "handle", "native_id", "team_state", "triage_active",
        "base_bounty", "currency", "started_accepting_at", "launched_at",
        "response_efficiency_percentage", "response_efficiency_indicator",
        "resolved_report_count", "allows_bounty_splitting",
        "allows_private_disclosure", "offers_swag",
        "top_bounty_lower_amount", "top_bounty_upper_amount",
        "minimum_bounty_table_value", "maximum_bounty_table_value",
        "bounty_table_use_range", "bounty_table_updated_at",
        "logo_url", "bounty_table",
    },
    "hackerone-external": {
        "team_handle", "team_id", "team_name",
        "external_program_id", "external_program_handle",
        "external_program_name", "offers_rewards", "thanks_url",
        "logo_url",
    },
    "bugcrowd": {
        "slug", "brief_url", "category", "catalog_fallback",
        "brief_id", "engagement_id", "bounty_id", "engagement_code",
        "starts_at", "ends_at", "collaboration_enabled",
        "safe_harbor_label", "industry_name", "industry_tag_id",
        "is_demo", "scope_rank", "service_level",
        "engagement_type_label", "engagement_type_icon",
        "access_status", "logo_url", "participation",
        "crowd_selection_strategy", "reward_summary", "reward_ranges",
    },
    "intigriti": {
        "company_handle", "company_name", "company_sustainable",
        "handle", "native_id", "status", "confidentiality_level",
        "tac_required", "two_factor_required", "industry",
        "industry_name", "program_type", "min_bounty_currency",
        "created_at", "last_submission_at", "last_updated_at",
        "scope_updated_at", "allow_collaboration", "skip_triage",
        "award_rep", "has_updates", "average_payout", "total_payout",
        "accepted_submission_count", "submission_count",
        "testing_requirements", "bounty_tables",
    },
    "yeswehack": {
        "slug", "business_unit_name", "business_unit_slug",
        "business_unit_currency", "country", "activity_area",
        "bounty", "vdp", "program_type", "gift", "hall_of_fame",
        "last_update_at", "average_first_response_time",
        "supported_languages", "hunter_audience",
        "report_collaboration_active", "report_count_per_scope",
        "report_submission_cost", "scopes_count",
        "systemic_issue_rule_enabled", "leakage_rule_enabled",
        "user_agent", "qualifying_vulnerabilities",
        "non_qualifying_vulnerabilities", "logo_url",
        "stats", "reward_grid",
    },
}

SCOPE_ASSET_RECONCILED_EXTRA_FIELDS: dict[str, set[str]] = {
    "hackerone-hosted": {
        "eligible_for_bounty", "id", "max_severity",
        "confidentiality_requirement", "integrity_requirement",
        "availability_requirement", "created_at", "updated_at",
    },
    "bugcrowd": {
        "group_index", "id", "uri", "name", "ip_address", "tags",
    },
    "intigriti": {
        "bounty_tier", "id", "company_asset_id", "required_skills", "source",
    },
    "yeswehack": {"scope_type_name", "asset_value"},
}

SCOPE_ASSET_RECONCILED_REQUIRED_EXTRA_FIELDS: dict[str, set[str]] = {
    k: set(v) for k, v in SCOPE_ASSET_RECONCILED_EXTRA_FIELDS.items()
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


def _is_nullable_iso_utc(val: object) -> bool:
    return val is None or (isinstance(val, str) and bool(ISO_UTC_RE.match(val)))


def _is_nullable_date(val: object) -> bool:
    return val is None or (isinstance(val, str) and bool(DATE_RE.match(val)))


def _is_nullable_url(val: object) -> bool:
    return val is None or (isinstance(val, str) and bool(URL_RE.match(val)))


def _validate_platform_data_reconciled(platform: str, pdata: object, where: str, errors: list[str]) -> None:
    if not isinstance(pdata, dict):
        errors.append(f"{where}: platform_data must be an object")
        return

    req = PLATFORM_DATA_RECONCILED_REQUIRED[platform]
    _check_exact_keys(pdata, req, f"{where}.platform_data", errors)

    if platform == "hackerone-hosted":
        if not _is_nonempty_str(pdata.get("handle")):
            errors.append(f"{where}.platform_data: handle must be non-empty string")
        for k in ("native_id", "team_state", "currency", "response_efficiency_indicator"):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        for k in (
            "triage_active", "allows_bounty_splitting", "allows_private_disclosure",
            "offers_swag", "bounty_table_use_range",
        ):
            if not _is_nullable_bool(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be boolean or null")
        for k in (
            "base_bounty", "top_bounty_lower_amount", "top_bounty_upper_amount",
            "minimum_bounty_table_value", "maximum_bounty_table_value",
        ):
            if not _is_nullable_num(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be number or null")
        for k in ("response_efficiency_percentage", "resolved_report_count"):
            if not _is_nullable_int(pdata.get(k), min_value=0):
                errors.append(f"{where}.platform_data.{k}: must be non-negative integer or null")
        for k in ("started_accepting_at", "launched_at", "bounty_table_updated_at"):
            if not _is_nullable_iso_utc(pdata.get(k)):
                errors.append(
                    f"{where}.platform_data.{k}: must be UTC ISO-8601 string (YYYY-MM-DDTHH:MM:SSZ) or null"
                )
        if not _is_nullable_url(pdata.get("logo_url")):
            errors.append(f"{where}.platform_data.logo_url: must be http(s) URL or null")
        btable = pdata.get("bounty_table")
        if not isinstance(btable, list):
            errors.append(f"{where}.platform_data: bounty_table must be a list")
        else:
            tier_keys = {
                "low_minimum", "low", "medium_minimum", "medium",
                "high_minimum", "high", "critical_minimum", "critical",
            }
            all_keys = tier_keys | {"id"}
            for j, row in enumerate(btable):
                rwhere = f"{where}.platform_data.bounty_table[{j}]"
                if not isinstance(row, dict):
                    errors.append(f"{rwhere}: row must be an object")
                    continue
                _check_exact_keys(row, all_keys, rwhere, errors)
                if not _is_nullable_str(row.get("id")):
                    errors.append(f"{rwhere}.id: must be string or null")
                for tk in tier_keys:
                    if not _is_nullable_num(row.get(tk)):
                        errors.append(f"{rwhere}.{tk}: must be number or null")

    elif platform == "hackerone-external":
        for k in (
            "team_handle", "team_id", "team_name",
            "external_program_id", "external_program_handle",
            "external_program_name",
        ):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        if not _is_nullable_bool(pdata.get("offers_rewards")):
            errors.append(f"{where}.platform_data.offers_rewards: must be boolean or null")
        for k in ("thanks_url", "logo_url"):
            if not _is_nullable_url(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be http(s) URL or null")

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
        for k in (
            "brief_id", "engagement_id", "bounty_id", "engagement_code",
            "safe_harbor_label", "industry_name", "industry_tag_id",
            "service_level", "engagement_type_label", "engagement_type_icon",
            "access_status", "participation", "crowd_selection_strategy",
        ):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        for k in ("collaboration_enabled", "is_demo"):
            if not _is_nullable_bool(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be boolean or null")
        if not _is_nullable_int(pdata.get("scope_rank"), min_value=0):
            errors.append(f"{where}.platform_data.scope_rank: must be non-negative integer or null")
        for k in ("starts_at", "ends_at"):
            if not _is_nullable_iso_utc(pdata.get(k)):
                errors.append(
                    f"{where}.platform_data.{k}: must be UTC ISO-8601 string (YYYY-MM-DDTHH:MM:SSZ) or null"
                )
        if not _is_nullable_url(pdata.get("logo_url")):
            errors.append(f"{where}.platform_data.logo_url: must be http(s) URL or null")
        rsum = pdata.get("reward_summary")
        if rsum is not None:
            rwhere = f"{where}.platform_data.reward_summary"
            if not isinstance(rsum, dict):
                errors.append(f"{rwhere}: must be object or null")
            else:
                rskeys = {"summary", "min_reward", "max_reward", "hint", "compensation_summary"}
                _check_exact_keys(rsum, rskeys, rwhere, errors)
                for k in rskeys:
                    if not _is_nullable_str(rsum.get(k)):
                        errors.append(f"{rwhere}.{k}: must be string or null")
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
        for k in (
            "company_name", "native_id", "status", "confidentiality_level",
            "industry", "industry_name", "program_type", "min_bounty_currency",
        ):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        for k in (
            "company_sustainable", "tac_required", "two_factor_required",
            "allow_collaboration", "skip_triage", "award_rep", "has_updates",
        ):
            if not _is_nullable_bool(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be boolean or null")
        for k in ("created_at", "last_submission_at", "last_updated_at", "scope_updated_at"):
            if not _is_nullable_iso_utc(pdata.get(k)):
                errors.append(
                    f"{where}.platform_data.{k}: must be UTC ISO-8601 string (YYYY-MM-DDTHH:MM:SSZ) or null"
                )
        for k in ("average_payout", "total_payout"):
            mval = pdata.get(k)
            if mval is not None:
                mwhere = f"{where}.platform_data.{k}"
                if not isinstance(mval, dict):
                    errors.append(f"{mwhere}: must be object or null")
                else:
                    _check_exact_keys(mval, {"value", "currency"}, mwhere, errors)
                    if not _is_nullable_num(mval.get("value")):
                        errors.append(f"{mwhere}.value: must be number or null")
                    if not _is_nullable_str(mval.get("currency")):
                        errors.append(f"{mwhere}.currency: must be string or null")
        for k in ("accepted_submission_count", "submission_count"):
            if not _is_nullable_int(pdata.get(k), min_value=0):
                errors.append(f"{where}.platform_data.{k}: must be non-negative integer or null")
        treq = pdata.get("testing_requirements")
        if treq is not None:
            twhere = f"{where}.platform_data.testing_requirements"
            if not isinstance(treq, dict):
                errors.append(f"{twhere}: must be object or null")
            else:
                _check_exact_keys(
                    treq, {"automated_tooling", "intigriti_me", "request_header", "user_agent"},
                    twhere, errors,
                )
                if not _is_nullable_int(treq.get("automated_tooling"), min_value=0):
                    errors.append(f"{twhere}.automated_tooling: must be non-negative integer or null")
                if not _is_nullable_bool(treq.get("intigriti_me")):
                    errors.append(f"{twhere}.intigriti_me: must be boolean or null")
                for k in ("request_header", "user_agent"):
                    if not _is_nullable_str(treq.get(k)):
                        errors.append(f"{twhere}.{k}: must be string or null")
        btables = pdata.get("bounty_tables")
        if not isinstance(btables, list):
            errors.append(f"{where}.platform_data.bounty_tables: must be a list")
        else:
            for j, row in enumerate(btables):
                rwhere = f"{where}.platform_data.bounty_tables[{j}]"
                if not isinstance(row, dict):
                    errors.append(f"{rwhere}: must be an object")
                    continue
                _check_exact_keys(row, {"bounty_tier_id", "bounty_tier", "currency", "ranges"}, rwhere, errors)
                if not _is_nullable_int(row.get("bounty_tier_id")):
                    errors.append(f"{rwhere}.bounty_tier_id: must be integer or null")
                for k in ("bounty_tier", "currency"):
                    if not _is_nullable_str(row.get(k)):
                        errors.append(f"{rwhere}.{k}: must be string or null")
                ranges = row.get("ranges")
                if not isinstance(ranges, list):
                    errors.append(f"{rwhere}.ranges: must be a list")
                else:
                    rg_keys = {"min_score", "max_score", "min_bounty", "max_bounty", "currency"}
                    for k_idx, rg in enumerate(ranges):
                        rgwhere = f"{rwhere}.ranges[{k_idx}]"
                        if not isinstance(rg, dict):
                            errors.append(f"{rgwhere}: must be an object")
                            continue
                        _check_exact_keys(rg, rg_keys, rgwhere, errors)
                        for rk in ("min_score", "max_score", "min_bounty", "max_bounty"):
                            if not _is_nullable_num(rg.get(rk)):
                                errors.append(f"{rgwhere}.{rk}: must be number or null")
                        if not _is_nullable_str(rg.get("currency")):
                            errors.append(f"{rgwhere}.currency: must be string or null")

    elif platform == "yeswehack":
        if not _is_nonempty_str(pdata.get("slug")):
            errors.append(f"{where}.platform_data: slug must be non-empty string")
        for k in (
            "business_unit_name", "business_unit_slug", "business_unit_currency",
            "country", "activity_area", "program_type", "hunter_audience", "user_agent",
        ):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        for k in (
            "bounty", "vdp", "gift", "hall_of_fame", "report_collaboration_active",
            "report_count_per_scope", "systemic_issue_rule_enabled", "leakage_rule_enabled",
        ):
            if not _is_nullable_bool(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be boolean or null")
        if not _is_nullable_iso_utc(pdata.get("last_update_at")):
            errors.append(
                f"{where}.platform_data.last_update_at: must be UTC ISO-8601 string (YYYY-MM-DDTHH:MM:SSZ) or null"
            )
        if not _is_nullable_nonneg_num(pdata.get("average_first_response_time")):
            errors.append(f"{where}.platform_data.average_first_response_time: must be non-negative number or null")
        for k in ("report_submission_cost", "scopes_count"):
            if not _is_nullable_int(pdata.get(k), min_value=0):
                errors.append(f"{where}.platform_data.{k}: must be non-negative integer or null")
        for k in ("supported_languages", "qualifying_vulnerabilities", "non_qualifying_vulnerabilities"):
            if not _is_str_list(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be a list of strings")
        if not _is_nullable_url(pdata.get("logo_url")):
            errors.append(f"{where}.platform_data.logo_url: must be http(s) URL or null")
        stats = pdata.get("stats")
        if stats is not None:
            swhere = f"{where}.platform_data.stats"
            if not isinstance(stats, dict):
                errors.append(f"{swhere}: must be object or null")
            else:
                skeys = {
                    "average_first_time_response", "average_reward", "max_reward",
                    "total_reports", "total_reports_current_month",
                    "total_reports_last24_hours", "total_reports_last7_days",
                }
                _check_exact_keys(stats, skeys, swhere, errors)
                for k in ("average_first_time_response", "average_reward", "max_reward"):
                    if not _is_nullable_nonneg_num(stats.get(k)):
                        errors.append(f"{swhere}.{k}: must be non-negative number or null")
                for k in (
                    "total_reports", "total_reports_current_month",
                    "total_reports_last24_hours", "total_reports_last7_days",
                ):
                    if not _is_nullable_int(stats.get(k), min_value=0):
                        errors.append(f"{swhere}.{k}: must be non-negative integer or null")
        rgrid = pdata.get("reward_grid")
        if rgrid is not None:
            gwhere = f"{where}.platform_data.reward_grid"
            if not isinstance(rgrid, dict):
                errors.append(f"{gwhere}: must be object or null")
            else:
                gkeys = {"default", "very_low", "low", "medium", "high", "critical"}
                _check_exact_keys(rgrid, gkeys, gwhere, errors)
                bkeys = {"bounty_low", "bounty_medium", "bounty_high", "bounty_critical"}
                for gk in gkeys:
                    row = rgrid.get(gk)
                    if row is None:
                        continue
                    rwhere = f"{gwhere}.{gk}"
                    if not isinstance(row, dict):
                        errors.append(f"{rwhere}: must be object or null")
                        continue
                    _check_exact_keys(row, bkeys, rwhere, errors)
                    for bk in bkeys:
                        if not _is_nullable_num(row.get(bk)):
                            errors.append(f"{rwhere}.{bk}: must be number or null")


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

    elif platform == "immunefi":
        if not _is_nonempty_str(pdata.get("slug")):
            errors.append(f"{where}.platform_data: slug must be non-empty string")
        for k in ("launch_date", "end_date", "updated_date", "paused_at", "evaluation_end_date"):
            if not _is_nullable_iso_utc(pdata.get(k)):
                errors.append(
                    f"{where}.platform_data.{k}: must be UTC ISO-8601 string (YYYY-MM-DDTHH:MM:SSZ) or null"
                )
        for k in ("kyc", "invite_only", "is_paused", "hide_assets_in_scope", "immunefi_standard", "ten_percent_economic_rule"):
            if not _is_nullable_bool(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be boolean or null")
        for k in (
            "ecosystem", "product_type", "program_type", "project_type",
            "language", "features", "eligibility_criteria",
            "poc_per_type_and_severity",
        ):
            if not _is_str_list(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be a list of strings")
        for k in ("rewards_token", "responsible_publication_category", "primary_payment_wallet"):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        for k in ("github_url", "logo_url"):
            if not _is_nullable_url(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be http(s) URL or null")
        audits = pdata.get("audits")
        if not isinstance(audits, list):
            errors.append(f"{where}.platform_data.audits: must be a list")
        else:
            for j, row in enumerate(audits):
                awhere = f"{where}.platform_data.audits[{j}]"
                if not isinstance(row, dict):
                    errors.append(f"{awhere}: must be an object")
                    continue
                _check_exact_keys(row, {"id", "url", "auditor", "date"}, awhere, errors)
                for k in ("id", "auditor"):
                    if not _is_nullable_str(row.get(k)):
                        errors.append(f"{awhere}.{k}: must be string or null")
                if not _is_nullable_url(row.get("url")):
                    errors.append(f"{awhere}.url: must be http(s) URL or null")
                if not _is_nullable_iso_utc(row.get("date")):
                    errors.append(f"{awhere}.date: must be UTC ISO-8601 string or null")
        known_issues = pdata.get("known_issues")
        if not isinstance(known_issues, list):
            errors.append(f"{where}.platform_data.known_issues: must be a list")
        else:
            ki_keys = {
                "id", "link", "description", "last_updated_at",
                "related_impact_in_scope",
            }
            for j, row in enumerate(known_issues):
                kwhere = f"{where}.platform_data.known_issues[{j}]"
                if not isinstance(row, dict):
                    errors.append(f"{kwhere}: must be an object")
                    continue
                _check_exact_keys(row, ki_keys, kwhere, errors)
                if not _is_nullable_int(row.get("id")):
                    errors.append(f"{kwhere}.id: must be integer or null")
                if not _is_nullable_url(row.get("link")):
                    errors.append(f"{kwhere}.link: must be http(s) URL or null")
                for k in ("description", "related_impact_in_scope"):
                    if not _is_nullable_str(row.get(k)):
                        errors.append(f"{kwhere}.{k}: must be string or null")
                if not _is_nullable_iso_utc(row.get("last_updated_at")):
                    errors.append(f"{kwhere}.last_updated_at: must be UTC ISO-8601 string or null")
        rewards = pdata.get("rewards")
        if not isinstance(rewards, list):
            errors.append(f"{where}.platform_data.rewards: must be a list")
        else:
            r_keys = {
                "severity", "asset_type", "reward_model", "min_reward",
                "max_reward", "fixed_reward", "other_impact_max_reward",
                "reward_calculation_percentage", "poc_required",
                "primacy", "level", "payout",
            }
            for j, row in enumerate(rewards):
                rwhere = f"{where}.platform_data.rewards[{j}]"
                if not isinstance(row, dict):
                    errors.append(f"{rwhere}: must be an object")
                    continue
                _check_exact_keys(row, r_keys, rwhere, errors)
                for k in ("severity", "asset_type", "reward_model", "primacy", "level", "payout"):
                    if not _is_nullable_str(row.get(k)):
                        errors.append(f"{rwhere}.{k}: must be string or null")
                for k in ("min_reward", "max_reward", "fixed_reward", "other_impact_max_reward", "reward_calculation_percentage"):
                    if not _is_nullable_num(row.get(k)):
                        errors.append(f"{rwhere}.{k}: must be number or null")
                if not _is_nullable_bool(row.get("poc_required")):
                    errors.append(f"{rwhere}.poc_required: must be boolean or null")

    elif platform == "hackenproof":
        if not _is_nonempty_str(pdata.get("slug")):
            errors.append(f"{where}.platform_data: slug must be non-empty string")
        for k in (
            "company_slug", "company_name", "program_type",
            "managed_by_company_name", "state", "status_name", "focus_area",
        ):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        for k in (
            "private", "kyc_required", "kyc_required_for_payment",
            "poc_required", "dual_defence", "unending_program", "company_kyc",
            "audit_program", "deposit", "new_program", "program_of_the_week",
        ):
            if not _is_nullable_bool(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be boolean or null")
        for k in (
            "submission_cost", "min_reputation_points", "total_rewards",
            "company_tvl", "company_max_bounty", "hai_reward",
        ):
            if not _is_nullable_num(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be number or null")
        for k in (
            "start_date", "end_date", "published_date", "updated_at",
            "company_created_at", "company_last_program_published_at",
        ):
            if not _is_nullable_date(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be YYYY-MM-DD or null")
        for k in (
            "repo_url", "pool_url", "final_report_url", "logo_url",
            "company_twitter_link", "company_telegram_link",
            "company_discord_link", "company_linkedin_link",
            "company_contact_us_link",
        ):
            if not _is_nullable_url(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be http(s) URL or null")
        for k in (
            "submitted_reports", "valid_reports_count", "views_count",
            "company_bounty_programs_count", "company_vdp_programs_count",
            "company_submissions", "hacker_ranks_count",
        ):
            if not _is_nullable_int(pdata.get(k), min_value=0):
                errors.append(f"{where}.platform_data.{k}: must be non-negative integer or null")
        rewards = pdata.get("rewards")
        if rewards is not None:
            rwhere = f"{where}.platform_data.rewards"
            if not isinstance(rewards, dict):
                errors.append(f"{rwhere}: must be object or null")
            else:
                rkeys = {
                    "low_min", "low_max", "medium_min", "medium_max",
                    "high_min", "high_max", "critical_min", "critical_max",
                }
                _check_exact_keys(rewards, rkeys, rwhere, errors)
                for k in rkeys:
                    if not _is_nullable_num(rewards.get(k)):
                        errors.append(f"{rwhere}.{k}: must be number or null")
        sla = pdata.get("sla")
        if sla is not None:
            swhere = f"{where}.platform_data.sla"
            if not isinstance(sla, dict):
                errors.append(f"{swhere}: must be object or null")
            else:
                skeys = {"first_response", "resolution_time", "time_to_reward", "time_to_triage"}
                _check_exact_keys(sla, skeys, swhere, errors)
                for k in skeys:
                    if not _is_nullable_int(sla.get(k)):
                        errors.append(f"{swhere}.{k}: must be integer or null")
        labels = pdata.get("labels")
        if labels is not None:
            lwhere = f"{where}.platform_data.labels"
            if not isinstance(labels, dict):
                errors.append(f"{lwhere}: must be object or null")
            else:
                lkeys = {"types", "languages", "platforms", "project_types"}
                _check_exact_keys(labels, lkeys, lwhere, errors)
                for k in lkeys:
                    if not _is_str_list(labels.get(k)):
                        errors.append(f"{lwhere}.{k}: must be a list of strings")

    elif platform == "standoff365":
        if not _is_nonempty_str(pdata.get("slug")):
            errors.append(f"{where}.platform_data: slug must be non-empty string")
        nid = pdata.get("native_id")
        if type(nid) is not int or nid < 1:
            errors.append(f"{where}.platform_data.native_id: must be positive integer")
        for k in (
            "terms", "reward_kind", "visibility", "triage_type",
            "contract_type", "participation_format",
        ):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        for k in (
            "with_confirmation", "needs_confirmation", "only_max_payment",
            "kyc_required", "standoff_triage", "reports_forbidden",
            "has_triagers", "finished", "with_contract", "can_share_rewards",
            "duplicate_rules", "enable_vpn", "triage_enabled", "needs_kyc",
            "personal_entrepreneurs_allowed", "is_external_partner_program",
        ):
            if not _is_nullable_bool(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be boolean or null")
        for k in (
            "first_response_target_seconds", "decision_target_seconds",
            "payout_target_seconds", "participants_count",
        ):
            if not _is_nullable_int(pdata.get(k), min_value=0):
                errors.append(f"{where}.platform_data.{k}: must be non-negative integer or null")
        ac = pdata.get("allowed_countries")
        if not isinstance(ac, list) or not all(type(x) is int for x in ac):
            errors.append(f"{where}.platform_data.allowed_countries: must be a list of integers")
        if not _is_nullable_int(pdata.get("age_restriction"), min_value=0):
            errors.append(f"{where}.platform_data.age_restriction: must be non-negative integer or null")
        for k in ("published_at", "finished_at", "archived_at", "created_at", "updated_at"):
            if not _is_nullable_iso_utc(pdata.get(k)):
                errors.append(
                    f"{where}.platform_data.{k}: must be UTC ISO-8601 string (YYYY-MM-DDTHH:MM:SSZ) or null"
                )
        rtiers = pdata.get("reward_tiers")
        if rtiers is not None:
            rtwhere = f"{where}.platform_data.reward_tiers"
            if not isinstance(rtiers, dict):
                errors.append(f"{rtwhere}: must be object or null")
            else:
                tkeys = {"none", "low", "medium", "high", "critical"}
                _check_exact_keys(rtiers, tkeys, rtwhere, errors)
                for tk in tkeys:
                    tv = rtiers.get(tk)
                    if tv is None:
                        continue
                    twhere = f"{rtwhere}.{tk}"
                    if not isinstance(tv, dict):
                        errors.append(f"{twhere}: must be object or null")
                        continue
                    _check_exact_keys(tv, {"min", "max"}, twhere, errors)
                    if not _is_nullable_num(tv.get("min")) or not _is_nullable_num(tv.get("max")):
                        errors.append(f"{twhere}: min/max must be number or null")
        vendor = pdata.get("vendor")
        if vendor is not None:
            vwhere = f"{where}.platform_data.vendor"
            if not isinstance(vendor, dict):
                errors.append(f"{vwhere}: must be object or null")
            else:
                vkeys = {
                    "id", "name", "short_name", "status", "partner_name",
                    "partner_id", "created", "last_modified", "published_at",
                }
                _check_exact_keys(vendor, vkeys, vwhere, errors)
                for k in ("id", "partner_id"):
                    if not _is_nullable_int(vendor.get(k)):
                        errors.append(f"{vwhere}.{k}: must be integer or null")
                for k in ("name", "short_name", "status", "partner_name"):
                    if not _is_nullable_str(vendor.get(k)):
                        errors.append(f"{vwhere}.{k}: must be string or null")
                for k in ("created", "last_modified", "published_at"):
                    if not _is_nullable_iso_utc(vendor.get(k)):
                        errors.append(f"{vwhere}.{k}: must be UTC ISO-8601 string or null")
        rating = pdata.get("rating")
        if rating is not None:
            rwhere = f"{where}.platform_data.rating"
            if not isinstance(rating, dict):
                errors.append(f"{rwhere}: must be object or null")
            else:
                _check_exact_keys(rating, {"status", "value"}, rwhere, errors)
                if not _is_nullable_str(rating.get("status")):
                    errors.append(f"{rwhere}.status: must be string or null")
                if not _is_nullable_num(rating.get("value")):
                    errors.append(f"{rwhere}.value: must be number or null")
        stats = pdata.get("statistics")
        if stats is not None:
            swhere = f"{where}.platform_data.statistics"
            if not isinstance(stats, dict):
                errors.append(f"{swhere}: must be object or null")
            else:
                skeys = {
                    "reports_accepted", "reports_total", "reports_in_progress",
                    "last_accepted_report_date", "avg_first_response_seconds",
                    "avg_decision_seconds", "avg_reward_assignment_seconds",
                    "rewards",
                }
                _check_exact_keys(stats, skeys, swhere, errors)
                for k in ("reports_accepted", "reports_total", "reports_in_progress"):
                    if not _is_nullable_int(stats.get(k), min_value=0):
                        errors.append(f"{swhere}.{k}: must be non-negative integer or null")
                if not _is_nullable_iso_utc(stats.get("last_accepted_report_date")):
                    errors.append(f"{swhere}.last_accepted_report_date: must be UTC ISO-8601 string or null")
                for k in ("avg_first_response_seconds", "avg_decision_seconds", "avg_reward_assignment_seconds"):
                    if not _is_nullable_num(stats.get(k)):
                        errors.append(f"{swhere}.{k}: must be number or null")
                srew = stats.get("rewards")
                if not isinstance(srew, dict):
                    errors.append(f"{swhere}.rewards: must be an object")
                else:
                    srkeys = {"min", "max", "total_bounties", "average_bounty", "sum_last_period"}
                    for cur, entry in srew.items():
                        cwhere = f"{swhere}.rewards[{cur!r}]"
                        if not isinstance(entry, dict):
                            errors.append(f"{cwhere}: must be an object")
                            continue
                        _check_exact_keys(entry, srkeys, cwhere, errors)
                        for k in srkeys:
                            if not _is_nullable_num(entry.get(k)):
                                errors.append(f"{cwhere}.{k}: must be number or null")

    elif platform == "issuehunt":
        if not _is_nonempty_str(pdata.get("slug")):
            errors.append(f"{where}.platform_data: slug must be non-empty string")
        if not _is_nonempty_str(pdata.get("native_id")):
            errors.append(f"{where}.platform_data: native_id must be non-empty string")
        for k in ("organization_id", "organization_name", "cvss_version", "credit_system"):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        for k in ("organization_bounty_approved", "activated", "frozen"):
            if not _is_nullable_bool(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be boolean or null")
        if pdata.get("program_type") not in {"bounty", "vdp"}:
            errors.append(f"{where}.platform_data.program_type: must be 'bounty' or 'vdp'")
        if not _is_nonempty_str(pdata.get("visibility")):
            errors.append(f"{where}.platform_data.visibility: must be non-empty string")
        if not _is_nullable_iso_utc(pdata.get("first_activated_at")):
            errors.append(
                f"{where}.platform_data.first_activated_at: must be UTC ISO-8601 string (YYYY-MM-DDTHH:MM:SSZ) or null"
            )
        for k in ("reply_speed", "new_reports_count"):
            if not _is_nullable_int(pdata.get(k), min_value=0):
                errors.append(f"{where}.platform_data.{k}: must be non-negative integer or null")
        if not _is_nullable_url(pdata.get("organization_icon")):
            errors.append(f"{where}.platform_data.organization_icon: must be http(s) URL or null")
        if not _is_str_list(pdata.get("languages")):
            errors.append(f"{where}.platform_data.languages: must be a list of strings")
        test_forms = pdata.get("test_forms")
        if not isinstance(test_forms, list):
            errors.append(f"{where}.platform_data.test_forms: must be a list")
        else:
            for j, row in enumerate(test_forms):
                twhere = f"{where}.platform_data.test_forms[{j}]"
                if not isinstance(row, dict):
                    errors.append(f"{twhere}: must be an object")
                    continue
                _check_exact_keys(row, {"id", "title"}, twhere, errors)
                for k in ("id", "title"):
                    if not _is_nullable_str(row.get(k)):
                        errors.append(f"{twhere}.{k}: must be string or null")
        rewards = pdata.get("rewards")
        if rewards is not None:
            rwhere = f"{where}.platform_data.rewards"
            if not isinstance(rewards, dict):
                errors.append(f"{rwhere}: must be object or null")
            else:
                _check_exact_keys(rewards, {"criticality_rewards", "vrts"}, rwhere, errors)
                crit = rewards.get("criticality_rewards")
                if not isinstance(crit, dict):
                    errors.append(f"{rwhere}.criticality_rewards: must be an object")
                else:
                    for tier, tval in crit.items():
                        twhere = f"{rwhere}.criticality_rewards[{tier!r}]"
                        if not isinstance(tval, dict):
                            errors.append(f"{twhere}: must be an object")
                            continue
                        _check_exact_keys(tval, {"from", "to"}, twhere, errors)
                        if not _is_nullable_num(tval.get("from")) or not _is_nullable_num(tval.get("to")):
                            errors.append(f"{twhere}: from/to must be number or null")
                vrts = rewards.get("vrts")
                if not isinstance(vrts, list):
                    errors.append(f"{rwhere}.vrts: must be a list")
                else:
                    for j, ventry in enumerate(vrts):
                        vwhere = f"{rwhere}.vrts[{j}]"
                        if not isinstance(ventry, dict):
                            errors.append(f"{vwhere}: must be an object")
                            continue
                        _check_exact_keys(ventry, {"criticality", "from", "to"}, vwhere, errors)
                        if not _is_nullable_str(ventry.get("criticality")):
                            errors.append(f"{vwhere}.criticality: must be string or null")
                        if not _is_nullable_num(ventry.get("from")) or not _is_nullable_num(ventry.get("to")):
                            errors.append(f"{vwhere}: from/to must be number or null")
        sgroups = pdata.get("scope_groups")
        if not isinstance(sgroups, list):
            errors.append(f"{where}.platform_data.scope_groups: must be a list")
        else:
            for j, sg in enumerate(sgroups):
                sgwhere = f"{where}.platform_data.scope_groups[{j}]"
                if not isinstance(sg, dict):
                    errors.append(f"{sgwhere}: must be an object")
                    continue
                _check_exact_keys(
                    sg, {"id", "types", "identifier", "description", "scopes"},
                    sgwhere, errors,
                )
                if not _is_nullable_str(sg.get("id")):
                    errors.append(f"{sgwhere}.id: must be string or null")
                if not _is_str_list(sg.get("types")):
                    errors.append(f"{sgwhere}.types: must be a list of strings")
                for k in ("identifier", "description"):
                    if not _is_nullable_str(sg.get(k)):
                        errors.append(f"{sgwhere}.{k}: must be string or null")
                scopes = sg.get("scopes")
                if not isinstance(scopes, list):
                    errors.append(f"{sgwhere}.scopes: must be a list")
                else:
                    for k_idx, sc in enumerate(scopes):
                        scwhere = f"{sgwhere}.scopes[{k_idx}]"
                        if not isinstance(sc, dict):
                            errors.append(f"{scwhere}: must be an object")
                            continue
                        _check_exact_keys(sc, {"id", "criticality", "vrt_id"}, scwhere, errors)
                        for sk in ("id", "criticality", "vrt_id"):
                            if not _is_nullable_str(sc.get(sk)):
                                errors.append(f"{scwhere}.{sk}: must be string or null")

    elif platform == "bugbase":
        for k in ("native_id", "username", "program_type"):
            if not _is_nonempty_str(pdata.get(k)):
                errors.append(f"{where}.platform_data: {k} must be non-empty string")
        for k in (
            "is_private", "is_managed", "is_visible",
            "is_accepting_bugs", "is_accepting_drafts", "is_blacklisted",
            "non_target", "campaign_active",
        ):
            if not _is_nullable_bool(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be boolean or null")
        for k in (
            "labels", "require_whitelist", "active_campaigns",
            "vault_enabled", "vpn_enabled",
        ):
            if not _is_str_list(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be a list of strings")
        if not _is_nullable_url(pdata.get("logo_url")):
            errors.append(f"{where}.platform_data.logo_url: must be http(s) URL or null")
        if not _is_nullable_iso_utc(pdata.get("created_at")):
            errors.append(
                f"{where}.platform_data.created_at: must be UTC ISO-8601 string (YYYY-MM-DDTHH:MM:SSZ) or null"
            )
        if not _is_nullable_str(pdata.get("public_currency")):
            errors.append(f"{where}.platform_data.public_currency: must be string or null")
        for k in ("min_bounty", "max_bounty", "avg_bounty"):
            if not _is_nullable_num(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be number or null")

        def _validate_bounty_vals(bvals: object, bwhere: str) -> None:
            if bvals is None:
                return
            if not isinstance(bvals, dict):
                errors.append(f"{bwhere}: must be object or null")
                return
            tkeys = {"low", "medium", "high", "critical"}
            _check_exact_keys(bvals, tkeys, bwhere, errors)
            for tk in tkeys:
                if not _is_nullable_num(bvals.get(tk)):
                    errors.append(f"{bwhere}.{tk}: must be number or null")

        _validate_bounty_vals(pdata.get("bounty_vals"), f"{where}.platform_data.bounty_vals")

        add_data = pdata.get("additional_data")
        if not isinstance(add_data, dict):
            errors.append(f"{where}.platform_data.additional_data: must be an object")
        else:
            for ak, aval in add_data.items():
                if not _is_str_list(aval):
                    errors.append(f"{where}.platform_data.additional_data[{ak!r}]: must be a list of strings")

        sgroups = pdata.get("scope_groups")
        if not isinstance(sgroups, list):
            errors.append(f"{where}.platform_data.scope_groups: must be a list")
        else:
            sgkeys = {
                "id", "group_name", "is_in_scope", "group_labels",
                "rewards", "display", "asset_count",
                "bounty_vals", "bounty_range",
            }
            for j, sg in enumerate(sgroups):
                sgwhere = f"{where}.platform_data.scope_groups[{j}]"
                if not isinstance(sg, dict):
                    errors.append(f"{sgwhere}: must be an object")
                    continue
                _check_exact_keys(sg, sgkeys, sgwhere, errors)
                for sk in ("id", "group_name", "display"):
                    if not _is_nullable_str(sg.get(sk)):
                        errors.append(f"{sgwhere}.{sk}: must be string or null")
                if not _is_nullable_bool(sg.get("is_in_scope")):
                    errors.append(f"{sgwhere}.is_in_scope: must be boolean or null")
                for sk in ("group_labels", "rewards"):
                    if not _is_str_list(sg.get(sk)):
                        errors.append(f"{sgwhere}.{sk}: must be a list of strings")
                ac = sg.get("asset_count")
                if type(ac) is not int or ac < 0:
                    errors.append(f"{sgwhere}.asset_count: must be non-negative integer")
                _validate_bounty_vals(sg.get("bounty_vals"), f"{sgwhere}.bounty_vals")
                br = sg.get("bounty_range")
                if br is not None:
                    brwhere = f"{sgwhere}.bounty_range"
                    if not isinstance(br, dict):
                        errors.append(f"{brwhere}: must be object or null")
                    else:
                        tkeys = {"low", "medium", "high", "critical"}
                        _check_exact_keys(br, tkeys, brwhere, errors)
                        for tk in tkeys:
                            rp = br.get(tk)
                            if rp is None:
                                continue
                            rpwhere = f"{brwhere}.{tk}"
                            if not isinstance(rp, dict):
                                errors.append(f"{rpwhere}: must be object or null")
                                continue
                            _check_exact_keys(rp, {"lower", "upper"}, rpwhere, errors)
                            if not _is_nullable_num(rp.get("lower")) or not _is_nullable_num(rp.get("upper")):
                                errors.append(f"{rpwhere}: lower/upper must be number or null")

    elif platform == "bugbountych":
        if not _is_nonempty_str(pdata.get("native_id")):
            errors.append(f"{where}.platform_data: native_id must be non-empty string")
        if not _is_nullable_str(pdata.get("organization_name")):
            errors.append(f"{where}.platform_data.organization_name: must be string or null")
        for k in ("state", "type"):
            if not _is_nullable_int(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be integer or null")
        for k in ("start_date_time", "end_date_time"):
            if not _is_nullable_iso_utc(pdata.get(k)):
                errors.append(
                    f"{where}.platform_data.{k}: must be UTC ISO-8601 string (YYYY-MM-DDTHH:MM:SSZ) or null"
                )
        if not _is_nullable_int(pdata.get("scopes_count"), min_value=0):
            errors.append(f"{where}.platform_data.scopes_count: must be non-negative integer or null")

    elif platform == "gobugfree":
        for k in ("engagement_path", "company_slug", "program_slug"):
            if not _is_nonempty_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be non-empty string")
        for k in (
            "company_name", "status", "program_type", "visibility",
            "verification_level", "verification_label",
            "max_bounty_label", "bounty_currency",
        ):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        if not _is_nullable_int(pdata.get("assets_in_scope_stat"), min_value=0):
            errors.append(f"{where}.platform_data.assets_in_scope_stat: must be non-negative integer or null")
        btable = pdata.get("bounty_table")
        if not isinstance(btable, list):
            errors.append(f"{where}.platform_data.bounty_table: must be a list")
        else:
            bt_keys = {
                "severity", "cvss_range", "reward_min",
                "reward_max", "reward_currency", "reward_label",
            }
            for j, row in enumerate(btable):
                rwhere = f"{where}.platform_data.bounty_table[{j}]"
                if not isinstance(row, dict):
                    errors.append(f"{rwhere}: must be an object")
                    continue
                _check_exact_keys(row, bt_keys, rwhere, errors)
                if not _is_nonempty_str(row.get("severity")):
                    errors.append(f"{rwhere}.severity: must be non-empty string")
                for rk in ("cvss_range", "reward_currency", "reward_label"):
                    if not _is_nullable_str(row.get(rk)):
                        errors.append(f"{rwhere}.{rk}: must be string or null")
                for rk in ("reward_min", "reward_max"):
                    if not _is_nullable_num(row.get(rk)):
                        errors.append(f"{rwhere}.{rk}: must be number or null")
        sgroups = pdata.get("scope_groups")
        if not isinstance(sgroups, list):
            errors.append(f"{where}.platform_data.scope_groups: must be a list")
        else:
            sg_keys = {"name", "is_in_scope", "asset_count"}
            for j, sg in enumerate(sgroups):
                sgwhere = f"{where}.platform_data.scope_groups[{j}]"
                if not isinstance(sg, dict):
                    errors.append(f"{sgwhere}: must be an object")
                    continue
                _check_exact_keys(sg, sg_keys, sgwhere, errors)
                if not _is_nonempty_str(sg.get("name")):
                    errors.append(f"{sgwhere}.name: must be non-empty string")
                if not _is_nullable_bool(sg.get("is_in_scope")):
                    errors.append(f"{sgwhere}.is_in_scope: must be boolean or null")
                ac = sg.get("asset_count")
                if type(ac) is not int or ac < 0:
                    errors.append(f"{sgwhere}.asset_count: must be non-negative integer")

    elif platform == "bugbop":
        if not _is_nonempty_str(pdata.get("native_id")):
            errors.append(f"{where}.platform_data.native_id: must be non-empty string")
        for k in (
            "access_label", "submission_cta", "bounty_label",
            "bounty_status", "bounties_paid_label", "bounties_paid_currency",
        ):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        if not _is_nullable_int(pdata.get("bounties_paid_count"), min_value=0):
            errors.append(f"{where}.platform_data.bounties_paid_count: must be non-negative integer or null")
        avg = pdata.get("bounties_paid_avg")
        if avg is not None and (not _is_num(avg) or avg < 0):
            errors.append(f"{where}.platform_data.bounties_paid_avg: must be non-negative number or null")

    elif platform == "whitehub":
        if not _is_nonempty_str(pdata.get("slug")):
            errors.append(f"{where}.platform_data.slug: must be non-empty string")
        for k in (
            "company_name", "visibility", "status_label",
            "reward_range_label", "listing_name", "language",
        ):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        if not _is_nullable_bool(pdata.get("managed_by_whitehub")):
            errors.append(f"{where}.platform_data.managed_by_whitehub: must be boolean or null")
        for k in ("accepted_reports", "rewarded_reports"):
            if not _is_nullable_int(pdata.get(k), min_value=0):
                errors.append(f"{where}.platform_data.{k}: must be non-negative integer or null")
        if not _is_nullable_int(pdata.get("listing_position"), min_value=1):
            errors.append(f"{where}.platform_data.listing_position: must be integer >= 1 or null")
        for k in ("listing_url", "logo_url"):
            if not _is_nullable_url(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be URL string or null")
        rtiers = pdata.get("reward_tiers")
        if not isinstance(rtiers, list):
            errors.append(f"{where}.platform_data.reward_tiers: must be a list")
        else:
            rt_keys = {"severity", "points", "reward_min", "reward_max", "currency"}
            for j, row in enumerate(rtiers):
                rwhere = f"{where}.platform_data.reward_tiers[{j}]"
                if not isinstance(row, dict):
                    errors.append(f"{rwhere}: must be an object")
                    continue
                _check_exact_keys(row, rt_keys, rwhere, errors)
                if not _is_nonempty_str(row.get("severity")):
                    errors.append(f"{rwhere}.severity: must be non-empty string")
                for rk in ("points", "reward_min", "reward_max"):
                    if not _is_nullable_num(row.get(rk)):
                        errors.append(f"{rwhere}.{rk}: must be number or null")
                if not _is_nullable_str(row.get("currency")):
                    errors.append(f"{rwhere}.currency: must be string or null")

    elif platform == "redstorm":
        if not _is_nonempty_str(pdata.get("slug")):
            errors.append(f"{where}.platform_data.slug: must be non-empty string")
        for k in ("company_name", "managed_by", "reward_range_label"):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        if not _is_nullable_url(pdata.get("logo_url")):
            errors.append(f"{where}.platform_data.logo_url: must be URL string or null")
        rtiers = pdata.get("reward_tiers")
        if not isinstance(rtiers, list):
            errors.append(f"{where}.platform_data.reward_tiers: must be a list")
        else:
            rt_keys = {"severity", "label", "points", "reward_amount", "currency", "raw_reward"}
            for j, row in enumerate(rtiers):
                rwhere = f"{where}.platform_data.reward_tiers[{j}]"
                if not isinstance(row, dict):
                    errors.append(f"{rwhere}: must be an object")
                    continue
                _check_exact_keys(row, rt_keys, rwhere, errors)
                if not _is_nonempty_str(row.get("severity")):
                    errors.append(f"{rwhere}.severity: must be non-empty string")
                for rk in ("label", "currency", "raw_reward"):
                    if not _is_nullable_str(row.get(rk)):
                        errors.append(f"{rwhere}.{rk}: must be string or null")
                if not _is_nullable_int(row.get("points"), min_value=0):
                    errors.append(f"{rwhere}.points: must be non-negative integer or null")
                if not _is_nullable_num(row.get("reward_amount")):
                    errors.append(f"{rwhere}.reward_amount: must be number or null")

    elif platform == "secuna":
        if not _is_nonempty_str(pdata.get("native_id")):
            errors.append(f"{where}.platform_data.native_id: must be non-empty string")
        for k in (
            "status", "program_type_badge", "visibility",
            "access_label", "launched_at_raw", "bounty_range_label",
        ):
            if not _is_nullable_str(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be string or null")
        if not isinstance(pdata.get("protected"), bool):
            errors.append(f"{where}.platform_data.protected: must be boolean")
        for k in ("launched_at", "last_updated_at"):
            if not _is_nullable_date(pdata.get(k)):
                errors.append(f"{where}.platform_data.{k}: must be YYYY-MM-DD or null")
        if not _is_str_list(pdata.get("asset_types")):
            errors.append(f"{where}.platform_data.asset_types: must be a list of strings")
        for k in ("total_reports_resolved", "hunters_joined", "hunters_participating"):
            if not _is_nullable_int(pdata.get(k), min_value=0):
                errors.append(f"{where}.platform_data.{k}: must be non-negative integer or null")
        rtiers = pdata.get("reward_tiers")
        if not isinstance(rtiers, list):
            errors.append(f"{where}.platform_data.reward_tiers: must be a list")
        else:
            rt_keys = {"severity", "cvss_range", "reward_amount", "currency"}
            for j, row in enumerate(rtiers):
                rwhere = f"{where}.platform_data.reward_tiers[{j}]"
                if not isinstance(row, dict):
                    errors.append(f"{rwhere}: must be an object")
                    continue
                _check_exact_keys(row, rt_keys, rwhere, errors)
                if not _is_nonempty_str(row.get("severity")):
                    errors.append(f"{rwhere}.severity: must be non-empty string")
                for rk in ("cvss_range", "currency"):
                    if not _is_nullable_str(row.get(rk)):
                        errors.append(f"{rwhere}.{rk}: must be string or null")
                if not _is_nullable_num(row.get("reward_amount")):
                    errors.append(f"{rwhere}.reward_amount: must be number or null")


def _validate_scope_asset(
    platform: str,
    asset: object,
    where: str,
    errors: list[str],
    schema_version: int = 2,
) -> None:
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
    if platform == "hackerone-hosted":
        if "eligible_for_bounty" in asset and not _is_nullable_bool(asset.get("eligible_for_bounty")):
            errors.append(f"{where}: eligible_for_bounty must be boolean or null")
        if schema_version == 3:
            for k in (
                "id", "max_severity", "confidentiality_requirement",
                "integrity_requirement", "availability_requirement",
            ):
                if k in asset and not _is_nullable_str(asset.get(k)):
                    errors.append(f"{where}: {k} must be string or null")
            for k in ("created_at", "updated_at"):
                if k in asset and not _is_nullable_iso_utc(asset.get(k)):
                    errors.append(f"{where}: {k} must be UTC ISO-8601 string or null")
    if platform == "bugcrowd":
        if "group_index" in asset:
            gidx = asset.get("group_index")
            if gidx is not None and (type(gidx) is not int or gidx < 0):
                errors.append(f"{where}: group_index must be non-negative integer or null")
        if schema_version == 3:
            for k in ("id", "uri", "name", "ip_address"):
                if k in asset and not _is_nullable_str(asset.get(k)):
                    errors.append(f"{where}: {k} must be string or null")
            if "tags" in asset and not _is_str_list(asset.get("tags")):
                errors.append(f"{where}: tags must be a list of strings")
    if platform == "intigriti":
        if "bounty_tier" in asset and not _is_nullable_str(asset.get("bounty_tier")):
            errors.append(f"{where}: bounty_tier must be string or null")
        if schema_version == 3:
            for k in ("id", "company_asset_id"):
                if k in asset and not _is_nullable_str(asset.get(k)):
                    errors.append(f"{where}: {k} must be string or null")
            if "required_skills" in asset and not _is_str_list(asset.get("required_skills")):
                errors.append(f"{where}: required_skills must be a list of strings")
            if "source" in asset and not _is_nullable_url(asset.get("source")):
                errors.append(f"{where}: source must be http(s) URL or null")
    if platform == "yeswehack" and schema_version == 3:
        if "scope_type_name" in asset and not _is_nullable_str(asset.get("scope_type_name")):
            errors.append(f"{where}: scope_type_name must be string or null")
        if "asset_value" in asset:
            aval = asset.get("asset_value")
            if aval is not None and (not isinstance(aval, str) or aval not in YESWEHACK_ASSET_VALUES):
                errors.append(
                    f"{where}: asset_value must be one of {sorted(YESWEHACK_ASSET_VALUES)} or null"
                )
    if platform == "immunefi":
        if "is_primacy_of_impact" in asset and not _is_nullable_bool(asset.get("is_primacy_of_impact")):
            errors.append(f"{where}: is_primacy_of_impact must be boolean or null")
        for k in ("id", "description"):
            if k in asset and not _is_nullable_str(asset.get(k)):
                errors.append(f"{where}: {k} must be string or null")
        if "added_at" in asset and not _is_nullable_iso_utc(asset.get("added_at")):
            errors.append(f"{where}: added_at must be UTC ISO-8601 string or null")
        if "revision" in asset and not _is_nullable_int(asset.get("revision"), min_value=0):
            errors.append(f"{where}: revision must be non-negative integer or null")
    if platform == "hackenproof":
        for k in ("criticality", "id", "target_description"):
            if k in asset and not _is_nullable_str(asset.get(k)):
                errors.append(f"{where}: {k} must be string or null")
        if "position" in asset and not _is_nullable_int(asset.get("position")):
            errors.append(f"{where}: position must be integer or null")
    if platform == "standoff365":
        if "severity" in asset and not _is_nullable_str(asset.get("severity")):
            errors.append(f"{where}: severity must be string or null")
        for k in ("id", "app_type_id"):
            if k in asset and not _is_nullable_int(asset.get(k)):
                errors.append(f"{where}: {k} must be integer or null")
    if platform == "issuehunt" and "scope_group_id" in asset:
        if not _is_nullable_str(asset.get("scope_group_id")):
            errors.append(f"{where}: scope_group_id must be string or null")
    if platform == "bugbase":
        for k in ("scope_group_id", "asset_name", "status", "custom_whitelist_description"):
            if k in asset and not _is_nullable_str(asset.get(k)):
                errors.append(f"{where}: {k} must be string or null")
        if "labels" in asset and not _is_str_list(asset.get("labels")):
            errors.append(f"{where}: labels must be a list of strings")
        if "updated_at" in asset and not _is_nullable_iso_utc(asset.get("updated_at")):
            errors.append(f"{where}: updated_at must be UTC ISO-8601 string or null")
        for k in ("resolved_bugs_count", "total_submissions"):
            if k in asset and not _is_nullable_int(asset.get(k), min_value=0):
                errors.append(f"{where}: {k} must be non-negative integer or null")
        if "resolved_bugs_percentage" in asset and not _is_nullable_nonneg_num(
            asset.get("resolved_bugs_percentage")
        ):
            errors.append(f"{where}: resolved_bugs_percentage must be non-negative number or null")
        if "whitelist_requirements" in asset:
            wr = asset.get("whitelist_requirements")
            if wr is not None and not _is_str_list(wr):
                errors.append(f"{where}: whitelist_requirements must be a list of strings or null")
    if platform == "gobugfree":
        for k in ("label", "description"):
            if k in asset and not _is_nullable_str(asset.get(k)):
                errors.append(f"{where}: {k} must be string or null")
    if platform == "whitehub":
        for k in ("name", "type_label"):
            if k in asset and not _is_nullable_str(asset.get(k)):
                errors.append(f"{where}: {k} must be string or null")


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
                        errors.append(
                            f"scopes/{sfile.name}: missing scope entry for program {pid}"
                        )

    # Every hosted platform using a per-platform schema must have a scope sidecar file.
    for platform, meta in sorted(platform_meta.items()):
        if meta["schema_version"] in (2, 3) and platform not in EXTERNAL_PLATFORMS:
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
        if not DATE_RE.match(synced_at):
            errors.append(f"{pfile.name}: bad synced_at")
        entries = doc.get("programs")
        if not isinstance(entries, list):
            errors.append(f"{pfile.name}: programs must be a list")
            continue

        is_external_per_platform = schema_version in (2, 3) and platform in EXTERNAL_PLATFORMS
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
            elif schema_version == 3:
                _validate_platform_data_reconciled(platform, e.get("platform_data"), where, errors)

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
