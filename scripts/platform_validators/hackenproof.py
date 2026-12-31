"""hackenproof platform_data (v2) and scope-asset checks."""
from .core import check_fields, check_present, nullable_obj

PLATFORM = "hackenproof"
REQUIRED = {
    "slug", "company_slug", "company_name", "company_twitter_link", "company_telegram_link",
    "company_discord_link", "company_linkedin_link", "company_contact_us_link",
    "company_bounty_programs_count", "company_vdp_programs_count", "company_submissions",
    "company_tvl", "company_max_bounty", "company_kyc", "company_created_at",
    "company_last_program_published_at", "program_type", "state", "status_name",
    "audit_program", "deposit", "new_program", "program_of_the_week", "hai_reward",
    "hacker_ranks_count", "logo_url", "focus_area", "private", "managed_by_company_name",
    "kyc_required", "kyc_required_for_payment", "poc_required", "dual_defence",
    "submission_cost", "min_reputation_points", "start_date", "end_date", "published_date",
    "updated_at", "unending_program", "total_rewards", "rewards", "sla", "labels", "repo_url",
    "pool_url", "final_report_url", "submitted_reports", "valid_reports_count", "views_count",
}
ASSET_EXTRA = {"criticality", "id", "position", "target_description"}
ASSET_REQUIRED_EXTRA = set(ASSET_EXTRA)


def check_v2(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, colon=True, nonempty=["slug"])
    check_fields(
        pdata, loc, errors,
        strings=["company_slug", "company_name", "program_type", "managed_by_company_name",
                 "state", "status_name", "focus_area"],
        bools=["private", "kyc_required", "kyc_required_for_payment", "poc_required",
               "dual_defence", "unending_program", "company_kyc", "audit_program", "deposit",
               "new_program", "program_of_the_week"],
        nums=["submission_cost", "min_reputation_points", "total_rewards", "company_tvl",
              "company_max_bounty", "hai_reward"],
        dates=["start_date", "end_date", "published_date", "updated_at", "company_created_at",
               "company_last_program_published_at"],
        urls=["repo_url", "pool_url", "final_report_url", "logo_url", "company_twitter_link",
              "company_telegram_link", "company_discord_link", "company_linkedin_link",
              "company_contact_us_link"],
        nonneg_ints=["submitted_reports", "valid_reports_count", "views_count",
                     "company_bounty_programs_count", "company_vdp_programs_count",
                     "company_submissions", "hacker_ranks_count"],
    )
    rkeys = {"low_min", "low_max", "medium_min", "medium_max",
             "high_min", "high_max", "critical_min", "critical_max"}
    rewards = nullable_obj(pdata.get("rewards"), f"{loc}.rewards", errors, rkeys)
    if rewards is not None:
        check_fields(rewards, f"{loc}.rewards", errors, nums=sorted(rkeys))
    sla = nullable_obj(pdata.get("sla"), f"{loc}.sla", errors,
                       {"first_response", "resolution_time", "time_to_reward", "time_to_triage"})
    if sla is not None:
        check_fields(sla, f"{loc}.sla", errors,
                     ints=["first_response", "resolution_time", "time_to_reward", "time_to_triage"])
    labels = nullable_obj(pdata.get("labels"), f"{loc}.labels", errors,
                          {"types", "languages", "platforms", "project_types"})
    if labels is not None:
        check_fields(labels, f"{loc}.labels", errors,
                     str_lists=["types", "languages", "platforms", "project_types"])


def check_asset(asset, where, errors, schema_version):
    check_present(asset, where, errors,
                  strings=["criticality", "id", "target_description"], ints=["position"])
