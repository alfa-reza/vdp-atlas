#!/usr/bin/env python3
"""Single source of truth for VDP Atlas counts (README, index pages, exporter)."""
from __future__ import annotations

import pathlib
import sys
from collections import Counter, defaultdict

_SCRIPTS_DIR = str(pathlib.Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

import i18n  # noqa: E402

_REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
_SEP_CACHE: dict[tuple[str, str, float, float], str] = {}


def _thousands_sep(lang: str, root: pathlib.Path | None = None) -> str:
    base = pathlib.Path(root) if root is not None else _REPO_ROOT
    ui_path = base / "locales" / lang / "ui.json"
    mtime = ui_path.stat().st_mtime if ui_path.is_file() else -1.0
    en_path = base / "locales" / i18n.BASE_LANG / "ui.json"
    en_mtime = en_path.stat().st_mtime if en_path.is_file() else -1.0
    cache_key = (str(base), lang, mtime, en_mtime)
    if cache_key in _SEP_CACHE:
        return _SEP_CACHE[cache_key]

    sep = ","
    if (base / "locales" / i18n.BASE_LANG / "ui.json").is_file():
        try:
            ui = i18n.load_ui(base, lang)
            val = ui.get("number_thousands_sep")
            if isinstance(val, str) and val:
                sep = val
        except Exception:
            pass
    _SEP_CACHE[cache_key] = sep
    return sep


def fmt_num(
    n: int,
    lang: str = "en",
    root: pathlib.Path | None = None,
    sep: str | None = None,
) -> str:
    s = f"{n:,}"
    use_sep = sep if sep is not None else _thousands_sep(lang, root)
    return s.replace(",", use_sep) if use_sep != "," else s


def compute_stats(self_hosted: list[dict], platform_docs: list[dict], countries: list[dict]) -> dict:
    by_country_active: Counter = Counter()
    by_country_passive: Counter = Counter()
    for p in self_hosted:
        if p.get("program_type") == "passive":
            by_country_passive[p["country_code"]] += 1
        else:
            by_country_active[p["country_code"]] += 1

    hosted_docs = [d for d in platform_docs if d["kind"] == "hosted"]
    external_docs = [d for d in platform_docs if d["kind"] == "external"]
    hosted_entries = [e for d in hosted_docs for e in d["entries"]]
    external_entries = [e for d in external_docs for e in d["entries"]]

    hosted_by_state = Counter(str(e.get("submission_state") or "unknown") for e in hosted_entries)
    hosted_by_platform = {d["stem"]: len(d["entries"]) for d in hosted_docs}
    external_by_platform = {d["stem"]: len(d["entries"]) for d in external_docs}
    sync_dates = [d["synced_at"] for d in platform_docs if d.get("synced_at")]

    return {
        "self_total": len(self_hosted),
        "self_active": sum(by_country_active.values()),
        "self_passive": sum(by_country_passive.values()),
        "self_explicit_safe_harbor": sum(1 for p in self_hosted if p.get("safe_harbor") == "explicit"),
        "self_partial_safe_harbor": sum(1 for p in self_hosted if p.get("safe_harbor") == "partial"),
        "featured_beginner": sum(1 for p in self_hosted if p.get("featured_beginner")),
        "by_country_active": defaultdict(int, by_country_active),
        "by_country_passive": defaultdict(int, by_country_passive),
        "hosted_total": len(hosted_entries),
        "hosted_by_state": dict(hosted_by_state),
        "hosted_offers_bounties": sum(1 for e in hosted_entries if e.get("offers_bounties") is True),
        "hosted_no_bounty": sum(1 for e in hosted_entries if e.get("offers_bounties") is False),
        "hosted_bounty_unknown": sum(1 for e in hosted_entries if e.get("offers_bounties") is None),
        "hosted_safe_harbor_stated": sum(1 for e in hosted_entries if e.get("safe_harbor") == "stated"),
        "hosted_safe_harbor_partial": sum(1 for e in hosted_entries if e.get("safe_harbor") == "partial"),
        "hosted_by_platform": hosted_by_platform,
        "hosted_platform_count": len(hosted_docs),
        "external_total": len(external_entries),
        "external_by_platform": external_by_platform,
        "external_platform_count": len(external_docs),
        "main_entries": len(self_hosted) + len(hosted_entries),
        "total_raw_records": len(self_hosted) + len(hosted_entries) + len(external_entries),
        "num_countries": sum(1 for c in countries if c["country_code"] != "GLOBAL"),
        "latest_platform_sync": max(sync_dates) if sync_dates else "",
        "platform_docs": platform_docs,
    }
