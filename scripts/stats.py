#!/usr/bin/env python3
"""Single source of truth for VDP Atlas counts (README, index pages, exporter)."""
from __future__ import annotations

from collections import Counter, defaultdict


def fmt_num(n: int) -> str:
    return f"{n:,}"


def compute_stats(independent: list[dict], platform_docs: list[dict], countries: list[dict]) -> dict:
    by_country_active: Counter = Counter()
    by_country_passive: Counter = Counter()
    for p in independent:
        if p.get("program_type") == "passive":
            by_country_passive[p["country_code"]] += 1
        else:
            by_country_active[p["country_code"]] += 1

    platform_program_docs = [d for d in platform_docs if d["kind"] == "platform"]
    external_docs = [d for d in platform_docs if d["kind"] == "external"]
    platform_entries = [e for d in platform_program_docs for e in d["entries"]]
    external_entries = [e for d in external_docs for e in d["entries"]]

    platform_by_state = Counter(str(e.get("submission_state") or "unknown") for e in platform_entries)
    platform_programs_by_platform = {d["stem"]: len(d["entries"]) for d in platform_program_docs}
    external_by_platform = {d["stem"]: len(d["entries"]) for d in external_docs}
    sync_dates = [d["synced_at"] for d in platform_docs if d.get("synced_at")]

    return {
        "independent_total": len(independent),
        "independent_active": sum(by_country_active.values()),
        "independent_passive": sum(by_country_passive.values()),
        "independent_explicit_safe_harbor": sum(1 for p in independent if p.get("safe_harbor") == "explicit"),
        "independent_partial_safe_harbor": sum(1 for p in independent if p.get("safe_harbor") == "partial"),
        "by_country_active": defaultdict(int, by_country_active),
        "by_country_passive": defaultdict(int, by_country_passive),
        "platform_total": len(platform_entries),
        "platform_by_state": dict(platform_by_state),
        "platform_offers_bounties": sum(1 for e in platform_entries if e.get("offers_bounties") is True),
        "platform_no_bounty": sum(1 for e in platform_entries if e.get("offers_bounties") is False),
        "platform_bounty_unknown": sum(1 for e in platform_entries if e.get("offers_bounties") is None),
        "platform_safe_harbor_stated": sum(1 for e in platform_entries if e.get("safe_harbor") == "stated"),
        "platform_safe_harbor_partial": sum(1 for e in platform_entries if e.get("safe_harbor") == "partial"),
        "platform_programs_by_platform": platform_programs_by_platform,
        "platform_count": len(platform_program_docs),
        "external_total": len(external_entries),
        "external_by_platform": external_by_platform,
        "external_platform_count": len(external_docs),
        "main_entries": len(independent) + len(platform_entries),
        "total_raw_records": len(independent) + len(platform_entries) + len(external_entries),
        "num_countries": sum(1 for c in countries if c["country_code"] != "GLOBAL"),
        "latest_platform_sync": max(sync_dates) if sync_dates else "",
        "platform_docs": platform_docs,
    }
