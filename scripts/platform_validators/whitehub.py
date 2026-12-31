"""whitehub platform_data (v2) and scope-asset checks."""
from .core import _is_nullable_int, check_fields, check_present, rows

PLATFORM = "whitehub"
REQUIRED = {
    "slug", "company_name", "visibility", "status_label", "managed_by_whitehub",
    "reward_range_label", "accepted_reports", "rewarded_reports", "listing_position",
    "listing_name", "listing_url", "language", "logo_url", "reward_tiers",
}
ASSET_EXTRA = {"name", "type_label"}


def check_v2(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, nonempty=["slug"],
                 strings=["company_name", "visibility", "status_label", "reward_range_label",
                          "listing_name", "language"],
                 bools=["managed_by_whitehub"],
                 nonneg_ints=["accepted_reports", "rewarded_reports"],
                 urls=["listing_url", "logo_url"], url_label="URL string")
    if not _is_nullable_int(pdata.get("listing_position"), min_value=1):
        errors.append(f"{loc}.listing_position: must be integer >= 1 or null")
    rows(pdata.get("reward_tiers"), f"{loc}.reward_tiers", errors,
         {"severity", "points", "reward_min", "reward_max", "currency"},
         nonempty=["severity"], nums=["points", "reward_min", "reward_max"],
         strings=["currency"])


def check_asset(asset, where, errors, schema_version):
    check_present(asset, where, errors, strings=["name", "type_label"])
