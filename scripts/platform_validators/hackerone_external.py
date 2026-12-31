"""hackerone-external platform_data (v2/v3) checks. No scope sidecar."""
from .core import check_fields

PLATFORM = "hackerone-external"
REQUIRED = {
    "team_handle", "team_id", "team_name",
    "external_program_id", "external_program_handle", "external_program_name",
}
RECONCILED_REQUIRED = REQUIRED | {"offers_rewards", "thanks_url", "logo_url"}


def check_v2(pdata, where, errors):
    check_fields(pdata, f"{where}.platform_data", errors, strings=sorted(REQUIRED))


def check_v3(pdata, where, errors):
    check_fields(pdata, f"{where}.platform_data", errors, strings=sorted(REQUIRED),
                 bools=["offers_rewards"], urls=["thanks_url", "logo_url"])
