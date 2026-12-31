"""intigriti platform_data (v2/v3) and scope-asset checks."""
from .core import _check_exact_keys, check_fields, check_present, rows, nullable_obj

PLATFORM = "intigriti"
REQUIRED = {
    "company_handle", "handle", "native_id", "status", "confidentiality_level",
    "tac_required", "two_factor_required", "min_bounty_currency", "scope_updated_at",
}
RECONCILED_REQUIRED = {
    "company_handle", "company_name", "company_sustainable", "handle", "native_id",
    "status", "confidentiality_level", "tac_required", "two_factor_required", "industry",
    "industry_name", "program_type", "min_bounty_currency", "created_at",
    "last_submission_at", "last_updated_at", "scope_updated_at", "allow_collaboration",
    "skip_triage", "award_rep", "has_updates", "average_payout", "total_payout",
    "accepted_submission_count", "submission_count", "testing_requirements", "bounty_tables",
}
ASSET_EXTRA = {"bounty_tier"}
ASSET_EXTRA_V3 = {"bounty_tier", "id", "company_asset_id", "required_skills", "source"}


def check_v2(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, colon=True, nonempty=["company_handle", "handle"])
    check_fields(pdata, loc, errors,
                 strings=["native_id", "status", "confidentiality_level", "min_bounty_currency"],
                 bools=["tac_required", "two_factor_required"], isos=["scope_updated_at"])


def check_v3(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, colon=True, nonempty=["company_handle", "handle"])
    check_fields(
        pdata, loc, errors,
        strings=["company_name", "native_id", "status", "confidentiality_level", "industry",
                 "industry_name", "program_type", "min_bounty_currency"],
        bools=["company_sustainable", "tac_required", "two_factor_required", "allow_collaboration",
               "skip_triage", "award_rep", "has_updates"],
        isos=["created_at", "last_submission_at", "last_updated_at", "scope_updated_at"],
        nonneg_ints=["accepted_submission_count", "submission_count"],
    )
    for k in ("average_payout", "total_payout"):
        mval = nullable_obj(pdata.get(k), f"{loc}.{k}", errors, {"value", "currency"})
        if mval is not None:
            check_fields(mval, f"{loc}.{k}", errors, strings=["currency"], nums=["value"])
    treq = nullable_obj(pdata.get("testing_requirements"), f"{loc}.testing_requirements", errors,
                        {"automated_tooling", "intigriti_me", "request_header", "user_agent"})
    if treq is not None:
        check_fields(treq, f"{loc}.testing_requirements", errors,
                     strings=["request_header", "user_agent"], bools=["intigriti_me"],
                     nonneg_ints=["automated_tooling"])
    btables = pdata.get("bounty_tables")
    if not isinstance(btables, list):
        errors.append(f"{loc}.bounty_tables: must be a list")
    else:
        for j, row in enumerate(btables):
            rwhere = f"{loc}.bounty_tables[{j}]"
            if not isinstance(row, dict):
                errors.append(f"{rwhere}: must be an object")
                continue
            _check_exact_keys(row, {"bounty_tier_id", "bounty_tier", "currency", "ranges"}, rwhere, errors)
            check_fields(row, rwhere, errors, strings=["bounty_tier", "currency"], ints=["bounty_tier_id"])
            rows(row.get("ranges"), f"{rwhere}.ranges", errors,
                 {"min_score", "max_score", "min_bounty", "max_bounty", "currency"},
                 strings=["currency"], nums=["min_score", "max_score", "min_bounty", "max_bounty"])


def check_asset(asset, where, errors, schema_version):
    check_present(asset, where, errors, strings=["bounty_tier"])
    if schema_version == 3:
        check_present(asset, where, errors, strings=["id", "company_asset_id"],
                      str_lists=["required_skills"], urls=["source"])
