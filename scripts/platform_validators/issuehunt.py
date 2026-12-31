"""issuehunt platform_data (v2) and scope-asset checks."""
from .core import _check_exact_keys, check_fields, check_pair, check_present, nullable_obj, rows

PLATFORM = "issuehunt"
REQUIRED = {
    "slug", "native_id", "organization_id", "organization_name", "organization_bounty_approved",
    "program_type", "visibility", "activated", "frozen", "first_activated_at", "cvss_version",
    "reply_speed", "new_reports_count", "credit_system", "organization_icon", "languages",
    "test_forms", "rewards", "scope_groups",
}
ASSET_EXTRA = {"scope_group_id"}


def check_v2(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, colon=True, nonempty=["slug", "native_id"])
    check_fields(pdata, loc, errors, nonempty=["visibility"],
                 strings=["organization_id", "organization_name", "cvss_version", "credit_system"],
                 bools=["organization_bounty_approved", "activated", "frozen"],
                 isos=["first_activated_at"],
                 nonneg_ints=["reply_speed", "new_reports_count"],
                 urls=["organization_icon"], str_lists=["languages"])
    if pdata.get("program_type") not in ("bounty", "vdp"):
        errors.append(f"{loc}.program_type: must be 'bounty' or 'vdp'")
    rows(pdata.get("test_forms"), f"{loc}.test_forms", errors, {"id", "title"},
         strings=["id", "title"])
    rewards = nullable_obj(pdata.get("rewards"), f"{loc}.rewards", errors, {"criticality_rewards", "vrts"})
    if rewards is not None:
        rloc = f"{loc}.rewards"
        crit = rewards.get("criticality_rewards")
        if not isinstance(crit, dict):
            errors.append(f"{rloc}.criticality_rewards: must be an object")
        else:
            for tier, tval in crit.items():
                twhere = f"{rloc}.criticality_rewards[{tier!r}]"
                if not isinstance(tval, dict):
                    errors.append(f"{twhere}: must be an object")
                    continue
                _check_exact_keys(tval, {"from", "to"}, twhere, errors)
                check_pair(tval, twhere, errors, "from", "to")
        vrts = rewards.get("vrts")
        if not isinstance(vrts, list):
            errors.append(f"{rloc}.vrts: must be a list")
        else:
            for j, ventry in enumerate(vrts):
                vwhere = f"{rloc}.vrts[{j}]"
                if not isinstance(ventry, dict):
                    errors.append(f"{vwhere}: must be an object")
                    continue
                _check_exact_keys(ventry, {"criticality", "from", "to"}, vwhere, errors)
                check_fields(ventry, vwhere, errors, strings=["criticality"])
                check_pair(ventry, vwhere, errors, "from", "to")
    sgroups = pdata.get("scope_groups")
    if not isinstance(sgroups, list):
        errors.append(f"{loc}.scope_groups: must be a list")
    else:
        for j, sg in enumerate(sgroups):
            sgwhere = f"{loc}.scope_groups[{j}]"
            if not isinstance(sg, dict):
                errors.append(f"{sgwhere}: must be an object")
                continue
            _check_exact_keys(sg, {"id", "types", "identifier", "description", "scopes"}, sgwhere, errors)
            check_fields(sg, sgwhere, errors, strings=["id", "identifier", "description"],
                         str_lists=["types"])
            rows(sg.get("scopes"), f"{sgwhere}.scopes", errors, {"id", "criticality", "vrt_id"},
                 strings=["id", "criticality", "vrt_id"])


def check_asset(asset, where, errors, schema_version):
    check_present(asset, where, errors, strings=["scope_group_id"])
