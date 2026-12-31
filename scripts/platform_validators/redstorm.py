"""redstorm platform_data (v2) checks. No asset extras."""
from .core import check_fields, rows

PLATFORM = "redstorm"
REQUIRED = {"slug", "company_name", "managed_by", "logo_url", "reward_range_label", "reward_tiers"}


def check_v2(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, nonempty=["slug"],
                 strings=["company_name", "managed_by", "reward_range_label"],
                 urls=["logo_url"], url_label="URL string")
    rows(pdata.get("reward_tiers"), f"{loc}.reward_tiers", errors,
         {"severity", "label", "points", "reward_amount", "currency", "raw_reward"},
         nonempty=["severity"], strings=["label", "currency", "raw_reward"],
         nonneg_ints=["points"], nums=["reward_amount"])
