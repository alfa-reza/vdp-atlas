"""hackerone-platform platform_data (v2/v3) and scope-asset checks."""
from .core import check_fields, check_present, rows

PLATFORM = "hackerone-platform"
REQUIRED = {"handle", "native_id", "team_state", "triage_active", "base_bounty", "bounty_table"}
RECONCILED_REQUIRED = {
    "handle", "native_id", "team_state", "triage_active", "base_bounty", "currency",
    "started_accepting_at", "launched_at", "response_efficiency_percentage",
    "response_efficiency_indicator", "resolved_report_count", "allows_bounty_splitting",
    "allows_private_disclosure", "offers_swag", "top_bounty_lower_amount",
    "top_bounty_upper_amount", "minimum_bounty_table_value", "maximum_bounty_table_value",
    "bounty_table_use_range", "bounty_table_updated_at", "logo_url", "bounty_table",
}
ASSET_EXTRA = {"eligible_for_bounty"}
ASSET_EXTRA_V3 = {
    "eligible_for_bounty", "id", "max_severity", "confidentiality_requirement",
    "integrity_requirement", "availability_requirement", "created_at", "updated_at",
}


def check_v2(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, colon=True, nonempty=["handle"],
                 strings=["native_id", "team_state"], bools=["triage_active"], nums=["base_bounty"])
    rows(pdata.get("bounty_table"), f"{loc}.bounty_table", errors,
         {"low", "medium", "high", "critical"},
         list_msg=f"{loc}: bounty_table must be a list", row_msg="row must be an object",
         nums=["low", "medium", "high", "critical"])


def check_v3(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, colon=True, nonempty=["handle"])
    check_fields(pdata, loc, errors,
                 strings=["native_id", "team_state", "currency", "response_efficiency_indicator"],
                 bools=["triage_active", "allows_bounty_splitting", "allows_private_disclosure",
                        "offers_swag", "bounty_table_use_range"],
                 nums=["base_bounty", "top_bounty_lower_amount", "top_bounty_upper_amount",
                       "minimum_bounty_table_value", "maximum_bounty_table_value"],
                 nonneg_ints=["response_efficiency_percentage", "resolved_report_count"],
                 isos=["started_accepting_at", "launched_at", "bounty_table_updated_at"],
                 urls=["logo_url"])
    tiers = {"low_minimum", "low", "medium_minimum", "medium",
             "high_minimum", "high", "critical_minimum", "critical"}
    rows(pdata.get("bounty_table"), f"{loc}.bounty_table", errors, tiers | {"id"},
         list_msg=f"{loc}: bounty_table must be a list", row_msg="row must be an object",
         strings=["id"], nums=sorted(tiers))


def check_asset(asset, where, errors, schema_version):
    if schema_version == 3:
        check_present(asset, where, errors, bools=["eligible_for_bounty"],
                      strings=["id", "max_severity", "confidentiality_requirement",
                               "integrity_requirement", "availability_requirement"],
                      isos=["created_at", "updated_at"])
    else:
        check_present(asset, where, errors, bools=["eligible_for_bounty"])
