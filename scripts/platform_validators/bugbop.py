"""bugbop platform_data (v2) checks. No asset extras."""
from .core import check_fields

PLATFORM = "bugbop"
REQUIRED = {
    "native_id", "access_label", "submission_cta", "bounty_label", "bounty_status",
    "bounties_paid_label", "bounties_paid_count", "bounties_paid_avg", "bounties_paid_currency",
}


def check_v2(pdata, where, errors):
    check_fields(pdata, f"{where}.platform_data", errors, nonempty=["native_id"],
                 strings=["access_label", "submission_cta", "bounty_label", "bounty_status",
                          "bounties_paid_label", "bounties_paid_currency"],
                 nonneg_ints=["bounties_paid_count"], nonneg_nums=["bounties_paid_avg"])
