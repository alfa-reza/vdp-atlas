#!/usr/bin/env python3
"""Builder for the platform dataset pages (directory/platforms/).

Reads data/platforms/<platform>.json and writes one Markdown page per
platform plus an index. Platform entries are automated listings, so pages
say so plainly and never present scraped safe-harbor values as verified.
"""
import json
import pathlib

PLATFORM_NAMES = {
    "hackerone": "HackerOne",
    "bugcrowd": "Bugcrowd",
    "intigriti": "Intigriti",
    "yeswehack": "YesWeHack",
    "immunefi": "Immunefi",
    "bugbountych": "Bug Bounty CH (SignalFisher)",
    "gobugfree": "GoBugFree",
    "whitehub": "WhiteHub",
    "bugbase": "Bugbase",
    "redstorm": "RedStorm",
    "secuna": "Secuna",
}


def _esc_cell(s: str) -> str:
    return str(s).replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def _reward(e: dict) -> str:
    if not e.get("offers_bounties"):
        return "VDP"
    rmax = e.get("reward_max")
    rmin = e.get("reward_min")
    cur = e.get("reward_currency") or ""
    if rmax is not None:
        return f"up to {rmax:,.0f} {cur}".strip()
    if rmin is not None:
        return f"from {rmin:,.0f} {cur}".strip()
    return "Bounty (unspecified)"


def build_platforms(root: pathlib.Path) -> int:
    plat_dir = root / "data" / "platforms"
    out_dir = root / "directory" / "platforms"
    out_dir.mkdir(parents=True, exist_ok=True)
    total = 0
    index_rows = []
    if plat_dir.is_dir():
        for pfile in sorted(plat_dir.glob("*.json")):
            platform = pfile.stem
            doc = json.loads(pfile.read_text(encoding="utf-8"))
            entries = doc.get("programs", [])
            synced_at = doc.get("synced_at", "-")
            entries.sort(key=lambda e: e["name"].lower())
            total += len(entries)
            name = PLATFORM_NAMES.get(platform, platform)
            lines = [
                f"# {name} programs",
                "",
                "[Back to Home](../../README.md) · [Platform Index](README.md) · [Researcher Guide](../../GUIDE.md)",
                "",
                f"> [!NOTE]\n> **{len(entries)} public programs** synced from {name} (last synced `{synced_at}`). Entries are automated scraper listings for initial discovery only; verify live scope, rewards, and safe harbor directly on the platform before testing.",
                "",
                "| Program | Country | Type | Reward | Safe harbor | In-scope | State |",
                "|---|---|---|---|---|---:|---|",
            ]
            for e in entries:
                lines.append(
                    f"| [{_esc_cell(e['name'])}]({e['program_url']}) | {_esc_cell(e['country_code'])} | {_esc_cell(e.get('org_type', 'unknown'))} | {_esc_cell(_reward(e))} | {_esc_cell(e['safe_harbor'])} | {e['scope_in_count']} | {_esc_cell(e['submission_state'])} |"
                )
            lines.append("")
            lines.append("---")
            lines.append("*Auto-generated from [`data/platforms/`](../../data/platforms/) via `vdp-atlas-scraper`. Do not edit manually.*")
            lines.append("")
            (out_dir / f"{platform}.md").write_text("\n".join(lines), encoding="utf-8")
            index_rows.append(f"| [{name}]({platform}.md) | {len(entries)} | `{synced_at}` |")

    index = [
        "# Platform programs",
        "",
        "[Back to Home](../../README.md) · [Researcher Guide](../../GUIDE.md)",
        "",
        f"> [!NOTE]\n> **{total} public programs** hosted on third-party bug bounty and disclosure platforms, synced automatically from [`vdp-atlas-scraper`](https://github.com/alfa-reza/vdp-atlas-scraper). These are separate from the hand-verified [self-hosted directory](../self-hosted/en/global.md).",
        "",
    ]
    if index_rows:
        index.extend([
            "| Platform | Programs | Last synced |",
            "|---|---:|---|",
            *index_rows,
            "",
        ])
    else:
        index.append("No platform datasets synced yet. Automated sync runs daily via CircleCI (`sync/platforms`).\n")
    (out_dir / "README.md").write_text("\n".join(index), encoding="utf-8")
    print(f"Built platform pages for {total} platform programs.")
    return total
