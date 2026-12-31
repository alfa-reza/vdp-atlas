"""standoff365 platform_data (v2) and scope-asset checks."""
from .core import check_fields, check_pair, check_present, dict_rows, nullable_obj

PLATFORM = "standoff365"
REQUIRED = {
    "slug", "native_id", "terms", "reward_kind", "visibility", "with_confirmation",
    "needs_confirmation", "only_max_payment", "reward_tiers", "vendor", "allowed_countries",
    "age_restriction", "kyc_required", "standoff_triage", "triage_type", "published_at",
    "finished_at", "archived_at", "rating", "statistics", "first_response_target_seconds",
    "decision_target_seconds", "payout_target_seconds", "reports_forbidden", "has_triagers",
    "finished", "with_contract", "can_share_rewards", "duplicate_rules", "enable_vpn",
    "triage_enabled", "needs_kyc", "personal_entrepreneurs_allowed", "is_external_partner_program",
    "created_at", "updated_at", "contract_type", "participation_format", "participants_count",
}
ASSET_EXTRA = {"severity", "id", "app_type_id"}
ASSET_REQUIRED_EXTRA = set(ASSET_EXTRA)


def check_v2(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, colon=True, nonempty=["slug"])
    check_fields(
        pdata, loc, errors,
        strings=["terms", "reward_kind", "visibility", "triage_type", "contract_type",
                 "participation_format"],
        bools=["with_confirmation", "needs_confirmation", "only_max_payment", "kyc_required",
               "standoff_triage", "reports_forbidden", "has_triagers", "finished", "with_contract",
               "can_share_rewards", "duplicate_rules", "enable_vpn", "triage_enabled", "needs_kyc",
               "personal_entrepreneurs_allowed", "is_external_partner_program"],
        nonneg_ints=["first_response_target_seconds", "decision_target_seconds",
                     "payout_target_seconds", "participants_count", "age_restriction"],
        isos=["published_at", "finished_at", "archived_at", "created_at", "updated_at"],
    )
    nid = pdata.get("native_id")
    if type(nid) is not int or nid < 1:
        errors.append(f"{loc}.native_id: must be positive integer")
    ac = pdata.get("allowed_countries")
    if not isinstance(ac, list) or not all(type(x) is int for x in ac):
        errors.append(f"{loc}.allowed_countries: must be a list of integers")
    rtiers = nullable_obj(pdata.get("reward_tiers"), f"{loc}.reward_tiers", errors,
                          {"none", "low", "medium", "high", "critical"})
    if rtiers is not None:
        for tk in ("none", "low", "medium", "high", "critical"):
            tv = nullable_obj(rtiers.get(tk), f"{loc}.reward_tiers.{tk}", errors, {"min", "max"})
            if tv is not None:
                check_pair(tv, f"{loc}.reward_tiers.{tk}", errors, "min", "max")
    vendor = nullable_obj(pdata.get("vendor"), f"{loc}.vendor", errors, {
        "id", "name", "short_name", "status", "partner_name", "partner_id",
        "created", "last_modified", "published_at"})
    if vendor is not None:
        check_fields(vendor, f"{loc}.vendor", errors,
                     ints=["id", "partner_id"],
                     strings=["name", "short_name", "status", "partner_name"],
                     isos=["created", "last_modified", "published_at"], iso_short=True)
    rating = nullable_obj(pdata.get("rating"), f"{loc}.rating", errors, {"status", "value"})
    if rating is not None:
        check_fields(rating, f"{loc}.rating", errors, strings=["status"], nums=["value"])
    stats = nullable_obj(pdata.get("statistics"), f"{loc}.statistics", errors, {
        "reports_accepted", "reports_total", "reports_in_progress", "last_accepted_report_date",
        "avg_first_response_seconds", "avg_decision_seconds", "avg_reward_assignment_seconds",
        "rewards"})
    if stats is not None:
        sloc = f"{loc}.statistics"
        check_fields(stats, sloc, errors,
                     nonneg_ints=["reports_accepted", "reports_total", "reports_in_progress"],
                     isos=["last_accepted_report_date"], iso_short=True,
                     nums=["avg_first_response_seconds", "avg_decision_seconds",
                           "avg_reward_assignment_seconds"])
        dict_rows(stats.get("rewards"), f"{sloc}.rewards", errors,
                  {"min", "max", "total_bounties", "average_bounty", "sum_last_period"},
                  nums=["min", "max", "total_bounties", "average_bounty", "sum_last_period"])


def check_asset(asset, where, errors, schema_version):
    check_present(asset, where, errors, strings=["severity"], ints=["id", "app_type_id"])
