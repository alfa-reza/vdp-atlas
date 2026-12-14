#!/usr/bin/env python3
"""Single source of truth for VDP Atlas counts (README, index pages, exporter)."""
from __future__ import annotations

from collections import Counter, defaultdict


def fmt_num(n: int, lang: str = "en") -> str:
    s = f"{n:,}"
    return s.replace(",", ".") if lang == "id" else s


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
