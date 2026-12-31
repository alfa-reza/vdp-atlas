"""immunefi platform_data (v2) and scope-asset checks."""
from .core import check_fields, check_present, rows

PLATFORM = "immunefi"
REQUIRED = {
    "slug", "launch_date", "end_date", "updated_date", "paused_at", "evaluation_end_date",
    "kyc", "invite_only", "is_paused", "hide_assets_in_scope", "ecosystem", "product_type",
    "program_type", "project_type", "rewards_token", "github_url", "language", "features",
    "immunefi_standard", "responsible_publication_category", "ten_percent_economic_rule",
    "eligibility_criteria", "poc_per_type_and_severity", "primary_payment_wallet", "logo_url",
    "audits", "known_issues", "rewards",
}
ASSET_EXTRA = {"is_primacy_of_impact", "id", "added_at", "revision", "description"}
ASSET_REQUIRED_EXTRA = set(ASSET_EXTRA)  # assets always carry every extra key


def check_v2(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, colon=True, nonempty=["slug"])
    check_fields(
        pdata, loc, errors,
        isos=["launch_date", "end_date", "updated_date", "paused_at", "evaluation_end_date"],
        bools=["kyc", "invite_only", "is_paused", "hide_assets_in_scope", "immunefi_standard",
               "ten_percent_economic_rule"],
        str_lists=["ecosystem", "product_type", "program_type", "project_type", "language",
                   "features", "eligibility_criteria", "poc_per_type_and_severity"],
        strings=["rewards_token", "responsible_publication_category", "primary_payment_wallet"],
        urls=["github_url", "logo_url"],
    )
    rows(pdata.get("audits"), f"{loc}.audits", errors, {"id", "url", "auditor", "date"},
         strings=["id", "auditor"], urls=["url"], isos=["date"], iso_short=True)
    rows(pdata.get("known_issues"), f"{loc}.known_issues", errors,
         {"id", "link", "description", "last_updated_at", "related_impact_in_scope"},
         ints=["id"], urls=["link"], strings=["description", "related_impact_in_scope"],
         isos=["last_updated_at"], iso_short=True)
    rows(pdata.get("rewards"), f"{loc}.rewards", errors,
         {"severity", "asset_type", "reward_model", "min_reward", "max_reward", "fixed_reward",
          "other_impact_max_reward", "reward_calculation_percentage", "poc_required",
          "primacy", "level", "payout"},
         strings=["severity", "asset_type", "reward_model", "primacy", "level", "payout"],
         nums=["min_reward", "max_reward", "fixed_reward", "other_impact_max_reward",
               "reward_calculation_percentage"],
         bools=["poc_required"])


def check_asset(asset, where, errors, schema_version):
    check_present(asset, where, errors, bools=["is_primacy_of_impact"],
                  strings=["id", "description"], isos=["added_at"], nonneg_ints=["revision"])
