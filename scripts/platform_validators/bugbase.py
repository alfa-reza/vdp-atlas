"""bugbase platform_data (v2) and scope-asset checks."""
from .core import _check_exact_keys, _is_str_list, check_fields, check_pair, check_present, nullable_obj

PLATFORM = "bugbase"
REQUIRED = {
    "native_id", "username", "program_type", "is_private", "is_managed", "is_visible",
    "is_accepting_bugs", "is_accepting_drafts", "is_blacklisted", "non_target",
    "campaign_active", "labels", "created_at", "public_currency", "min_bounty", "max_bounty",
    "avg_bounty", "bounty_vals", "additional_data", "scope_groups", "require_whitelist",
    "active_campaigns", "vault_enabled", "vpn_enabled", "logo_url",
}
ASSET_EXTRA = {
    "scope_group_id", "asset_name", "labels", "status", "updated_at", "resolved_bugs_count",
    "resolved_bugs_percentage", "total_submissions", "whitelist_requirements",
    "custom_whitelist_description",
}
ASSET_REQUIRED_EXTRA = set(ASSET_EXTRA)
_TIERS = {"low", "medium", "high", "critical"}


def _bounty_vals(bvals, bwhere, errors):
    obj = nullable_obj(bvals, bwhere, errors, _TIERS)
    if obj is not None:
        check_fields(obj, bwhere, errors, nums=sorted(_TIERS))


def check_v2(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, colon=True, nonempty=["native_id", "username", "program_type"])
    check_fields(pdata, loc, errors,
                 bools=["is_private", "is_managed", "is_visible", "is_accepting_bugs",
                        "is_accepting_drafts", "is_blacklisted", "non_target", "campaign_active"],
                 str_lists=["labels", "require_whitelist", "active_campaigns", "vault_enabled",
                            "vpn_enabled"],
                 urls=["logo_url"], isos=["created_at"], strings=["public_currency"],
                 nums=["min_bounty", "max_bounty", "avg_bounty"])
    _bounty_vals(pdata.get("bounty_vals"), f"{loc}.bounty_vals", errors)
    add_data = pdata.get("additional_data")
    if not isinstance(add_data, dict):
        errors.append(f"{loc}.additional_data: must be an object")
    else:
        for ak, aval in add_data.items():
            if not _is_str_list(aval):
                errors.append(f"{loc}.additional_data[{ak!r}]: must be a list of strings")
    sgroups = pdata.get("scope_groups")
    if not isinstance(sgroups, list):
        errors.append(f"{loc}.scope_groups: must be a list")
    else:
        sgkeys = {"id", "group_name", "is_in_scope", "group_labels", "rewards", "display",
                  "asset_count", "bounty_vals", "bounty_range"}
        for j, sg in enumerate(sgroups):
            sgwhere = f"{loc}.scope_groups[{j}]"
            if not isinstance(sg, dict):
                errors.append(f"{sgwhere}: must be an object")
                continue
            _check_exact_keys(sg, sgkeys, sgwhere, errors)
            check_fields(sg, sgwhere, errors,
                         strings=["id", "group_name", "display"], bools=["is_in_scope"],
                         str_lists=["group_labels", "rewards"])
            ac = sg.get("asset_count")
            if type(ac) is not int or ac < 0:
                errors.append(f"{sgwhere}.asset_count: must be non-negative integer")
            _bounty_vals(sg.get("bounty_vals"), f"{sgwhere}.bounty_vals", errors)
            br = nullable_obj(sg.get("bounty_range"), f"{sgwhere}.bounty_range", errors, _TIERS)
            if br is not None:
                for tk in sorted(_TIERS):
                    rp = nullable_obj(br.get(tk), f"{sgwhere}.bounty_range.{tk}", errors,
                                      {"lower", "upper"})
                    if rp is not None:
                        check_pair(rp, f"{sgwhere}.bounty_range.{tk}", errors, "lower", "upper")


def check_asset(asset, where, errors, schema_version):
    check_present(asset, where, errors,
                  strings=["scope_group_id", "asset_name", "status", "custom_whitelist_description"],
                  str_lists=["labels"], isos=["updated_at"],
                  nonneg_ints=["resolved_bugs_count", "total_submissions"],
                  nonneg_nums=["resolved_bugs_percentage"],
                  nullable_str_lists=["whitelist_requirements"])
