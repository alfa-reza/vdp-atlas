"""gobugfree platform_data (v2) and scope-asset checks."""
from .core import _check_exact_keys, check_fields, check_present, rows

PLATFORM = "gobugfree"
REQUIRED = {
    "engagement_path", "company_slug", "program_slug", "company_name", "status",
    "program_type", "visibility", "verification_level", "verification_label",
    "assets_in_scope_stat", "max_bounty_label", "bounty_currency", "bounty_table", "scope_groups",
}
ASSET_EXTRA = {"label", "description"}


def check_v2(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors,
                 nonempty=["engagement_path", "company_slug", "program_slug"],
                 strings=["company_name", "status", "program_type", "visibility",
                          "verification_level", "verification_label", "max_bounty_label",
                          "bounty_currency"],
                 nonneg_ints=["assets_in_scope_stat"])
    rows(pdata.get("bounty_table"), f"{loc}.bounty_table", errors,
         {"severity", "cvss_range", "reward_min", "reward_max", "reward_currency", "reward_label"},
         nonempty=["severity"], strings=["cvss_range", "reward_currency", "reward_label"],
         nums=["reward_min", "reward_max"])
    sgroups = pdata.get("scope_groups")
    if not isinstance(sgroups, list):
        errors.append(f"{loc}.scope_groups: must be a list")
    else:
        for j, sg in enumerate(sgroups):
            sgwhere = f"{loc}.scope_groups[{j}]"
            if not isinstance(sg, dict):
                errors.append(f"{sgwhere}: must be an object")
                continue
            _check_exact_keys(sg, {"name", "is_in_scope", "asset_count"}, sgwhere, errors)
            check_fields(sg, sgwhere, errors, nonempty=["name"], bools=["is_in_scope"])
            ac = sg.get("asset_count")
            if type(ac) is not int or ac < 0:
                errors.append(f"{sgwhere}.asset_count: must be non-negative integer")


def check_asset(asset, where, errors, schema_version):
    check_present(asset, where, errors, strings=["label", "description"])
