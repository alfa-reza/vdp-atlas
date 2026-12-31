"""bugbountych platform_data (v2) checks. No asset extras."""
from .core import check_fields

PLATFORM = "bugbountych"
REQUIRED = {"native_id", "organization_name", "state", "type", "start_date_time",
            "end_date_time", "scopes_count"}


def check_v2(pdata, where, errors):
    loc = f"{where}.platform_data"
    check_fields(pdata, loc, errors, colon=True, nonempty=["native_id"])
    check_fields(pdata, loc, errors, strings=["organization_name"], ints=["state", "type"],
                 isos=["start_date_time", "end_date_time"], nonneg_ints=["scopes_count"])
