"""secuna platform_data (v2) checks. No asset extras."""
from .core import check_fields, rows

PLATFORM = "secuna"
REQUIRED = {
    "native_id", "status", "program_type_badge", "visibility", "protected", "access_label",
    "launched_at", "launched_at_raw", "last_updated_at", "bounty_range_label", "asset_types",
    "total_reports_resolved", "hunters_joined", "hunters_participating", "reward_tiers",
}


def check_v2(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, nonempty=["native_id"],
                 strings=["status", "program_type_badge", "visibility", "access_label",
                          "launched_at_raw", "bounty_range_label"],
                 dates=["launched_at", "last_updated_at"], str_lists=["asset_types"],
                 nonneg_ints=["total_reports_resolved", "hunters_joined", "hunters_participating"])
    if not isinstance(pdata.get("protected"), bool):
        errors.append(f"{loc}.protected: must be boolean")
    rows(pdata.get("reward_tiers"), f"{loc}.reward_tiers", errors,
         {"severity", "cvss_range", "reward_amount", "currency"},
         nonempty=["severity"], strings=["cvss_range", "currency"], nums=["reward_amount"])
