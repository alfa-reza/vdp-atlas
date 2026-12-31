"""bugcrowd platform_data (v2/v3) and scope-asset checks."""
from .core import BRIEF_URL_RE, check_fields, check_pair, check_present, nullable_obj, _check_exact_keys

PLATFORM = "bugcrowd"
REQUIRED = {"slug", "brief_url", "category", "catalog_fallback", "reward_ranges"}
RECONCILED_REQUIRED = {
    "slug", "brief_url", "category", "catalog_fallback", "brief_id", "engagement_id",
    "bounty_id", "engagement_code", "starts_at", "ends_at", "collaboration_enabled",
    "safe_harbor_label", "industry_name", "industry_tag_id", "is_demo", "scope_rank",
    "service_level", "engagement_type_label", "engagement_type_icon", "access_status",
    "logo_url", "participation", "crowd_selection_strategy", "reward_summary", "reward_ranges",
}
ASSET_EXTRA = {"group_index"}
ASSET_EXTRA_V3 = {"group_index", "id", "uri", "name", "ip_address", "tags"}


def _reward_ranges(pdata, loc, errors):
    rr = pdata.get("reward_ranges")
    if not isinstance(rr, list):
        errors.append(f"{loc}: reward_ranges must be a list")
        return
    for j, grp in enumerate(rr):
        gwhere = f"{loc}.reward_ranges[{j}]"
        if not isinstance(grp, dict):
            errors.append(f"{gwhere}: must be an object")
            continue
        _check_exact_keys(grp, {"group_index", "group_id", "group_name", "tiers"}, gwhere, errors)
        gidx = grp.get("group_index")
        if type(gidx) is not int or gidx < 0:
            errors.append(f"{gwhere}.group_index: must be non-negative integer")
        check_fields(grp, gwhere, errors, strings=["group_id", "group_name"])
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
                check_pair(tval, twhere, errors, "min", "max")


def _common(pdata, loc, errors):
    check_fields(pdata, loc, errors, colon=True, nonempty=["slug"])
    burl = pdata.get("brief_url")
    if not isinstance(burl, str) or not BRIEF_URL_RE.match(burl):
        errors.append(f"{loc}: brief_url must be a relative path or http(s) URL")
    cat = pdata.get("category")
    if cat is not None and cat not in ("bug_bounty", "vdp"):
        errors.append(f"{loc}: invalid category {cat!r}")
    if not isinstance(pdata.get("catalog_fallback"), bool):
        errors.append(f"{loc}: catalog_fallback must be boolean")
    _reward_ranges(pdata, loc, errors)


def check_v2(pdata, where, errors):
    _common(pdata, f"{where}.platform_data", errors)


def check_v3(pdata, where, errors):
    loc = f"{where}.platform_data"
    _common(pdata, loc, errors)
    check_fields(
        pdata, loc, errors,
        strings=["brief_id", "engagement_id", "bounty_id", "engagement_code", "safe_harbor_label",
                 "industry_name", "industry_tag_id", "service_level", "engagement_type_label",
                 "engagement_type_icon", "access_status", "participation", "crowd_selection_strategy"],
        bools=["collaboration_enabled", "is_demo"],
        nonneg_ints=["scope_rank"],
        isos=["starts_at", "ends_at"],
        urls=["logo_url"],
    )
    rsum = nullable_obj(pdata.get("reward_summary"), f"{loc}.reward_summary", errors,
                        {"summary", "min_reward", "max_reward", "hint", "compensation_summary"})
    if rsum is not None:
        check_fields(rsum, f"{loc}.reward_summary", errors,
                     strings=["summary", "min_reward", "max_reward", "hint", "compensation_summary"])


def check_asset(asset, where, errors, schema_version):
    check_present(asset, where, errors, nonneg_ints=["group_index"])
    if schema_version == 3:
        check_present(asset, where, errors,
                      strings=["id", "uri", "name", "ip_address"], str_lists=["tags"])
