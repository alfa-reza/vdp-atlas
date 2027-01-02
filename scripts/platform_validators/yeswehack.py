"""yeswehack platform_data (v2/v3) and scope-asset checks."""
from .core import check_fields, check_present, nullable_obj

PLATFORM = "yeswehack"
REQUIRED = {
    "slug", "business_unit_name", "business_unit_slug", "business_unit_currency",
    "country", "activity_area", "gift", "hall_of_fame", "last_update_at",
}
RECONCILED_REQUIRED = {
    "slug", "business_unit_name", "business_unit_slug", "business_unit_currency",
    "country", "activity_area", "bounty", "vdp", "program_type", "gift", "hall_of_fame",
    "last_update_at", "average_first_response_time", "supported_languages", "hunter_audience",
    "report_collaboration_active", "report_count_per_scope", "report_submission_cost",
    "scopes_count", "systemic_issue_rule_enabled", "leakage_rule_enabled", "user_agent",
    "qualifying_vulnerabilities", "non_qualifying_vulnerabilities", "logo_url", "stats", "reward_grid",
}
ASSET_EXTRA_V3 = {"scope_type_name", "asset_value"}
YESWEHACK_ASSET_VALUES = {"DEFAULT", "VERY_LOW", "LOW", "MEDIUM", "HIGH", "CRITICAL"}


def check_v2(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, colon=True, nonempty=["slug"])
    check_fields(pdata, loc, errors,
                 strings=["business_unit_name", "business_unit_slug", "business_unit_currency",
                          "country", "activity_area"],
                 bools=["gift", "hall_of_fame"], isos=["last_update_at"])


def check_v3(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, colon=True, nonempty=["slug"])
    check_fields(
        pdata, loc, errors,
        strings=["business_unit_name", "business_unit_slug", "business_unit_currency", "country",
                 "activity_area", "program_type", "hunter_audience", "user_agent"],
        bools=["bounty", "vdp", "gift", "hall_of_fame", "report_collaboration_active",
               "report_count_per_scope", "systemic_issue_rule_enabled", "leakage_rule_enabled"],
        isos=["last_update_at"],
        nonneg_nums=["average_first_response_time"],
        nonneg_ints=["report_submission_cost", "scopes_count"],
        str_lists=["supported_languages", "qualifying_vulnerabilities", "non_qualifying_vulnerabilities"],
        urls=["logo_url"],
    )
    stats = nullable_obj(pdata.get("stats"), f"{loc}.stats", errors, {
        "average_first_time_response", "average_reward", "max_reward", "total_reports",
        "total_reports_current_month", "total_reports_last24_hours", "total_reports_last7_days"})
    if stats is not None:
        check_fields(stats, f"{loc}.stats", errors,
                     nonneg_nums=["average_first_time_response", "average_reward", "max_reward"],
                     nonneg_ints=["total_reports", "total_reports_current_month",
                                  "total_reports_last24_hours", "total_reports_last7_days"])
    rgrid = nullable_obj(pdata.get("reward_grid"), f"{loc}.reward_grid", errors,
                         {"default", "very_low", "low", "medium", "high", "critical"})
    if rgrid is not None:
        bkeys = {"bounty_low", "bounty_medium", "bounty_high", "bounty_critical"}
        for gk in ("default", "very_low", "low", "medium", "high", "critical"):
            row = nullable_obj(rgrid.get(gk), f"{loc}.reward_grid.{gk}", errors, bkeys)
            if row is not None:
                check_fields(row, f"{loc}.reward_grid.{gk}", errors, nums=sorted(bkeys))


def check_asset(asset, where, errors, schema_version):
    if schema_version == 3:
        check_present(asset, where, errors, strings=["scope_type_name"])
        if "asset_value" in asset:
            aval = asset.get("asset_value")
            if aval is not None and (not isinstance(aval, str) or aval not in YESWEHACK_ASSET_VALUES):
                errors.append(
                    f"{where}: asset_value must be one of {sorted(YESWEHACK_ASSET_VALUES)} or null"
                )
