#!/usr/bin/env python3
"""Builder for the platform dataset pages (directory/platforms/).

Reads data/platforms/<platform>.json and writes one Markdown page per
platform plus an index. Hosted platform listings and external directory
references are displayed and counted separately.
"""
import json
import pathlib

PLATFORM_NAMES = {
    "hackerone-hosted": "HackerOne (Hosted)",
    "hackerone-external": "HackerOne (External Directory)",
    "bugcrowd": "Bugcrowd",
    "intigriti": "Intigriti",
    "yeswehack": "YesWeHack",
    "immunefi": "Immunefi",
    "bugbountych": "Bug Bounty CH (SignalFisher)",
    "gobugfree": "GoBugFree",
    "whitehub": "WhiteHub",
    "bugbase": "Bugbase",
    "hackenproof": "HackenProof",
    "bugbop": "Bugbop",
    "standoff365": "Standoff 365",
    "issuehunt": "IssueHunt",
    "redstorm": "RedStorm",
    "secuna": "Secuna",
}

EXTERNAL_PLATFORMS = {"hackerone-external"}


def _esc_cell(s: str) -> str:
    return str(s).replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def _safe_url(u: str) -> str:
    return str(u).strip().replace("(", "%28").replace(")", "%29")


def _reward(e: dict) -> str:
    offers = e.get("offers_bounties")
    if offers is None:
        return "Unknown"
    if not offers:
        return "VDP"
    rmax = e.get("reward_max")
    rmin = e.get("reward_min")
    cur = e.get("reward_currency") or ""
    if rmax is not None:
        return f"up to {rmax:,.0f} {cur}".strip()
    if rmin is not None:
        return f"from {rmin:,.0f} {cur}".strip()
    return "Bounty (unspecified)"


def _ext_contact_cell(e: dict) -> str:
    disc = e.get("disclosure_url")
    email = e.get("contact_email")
    parts = []
    if disc:
        parts.append(f"[Report]({_safe_url(disc)})")
    if email:
        parts.append(f"`{_esc_cell(email)}`")
    return " · ".join(parts) if parts else "-"


def _render_hosted_page(name: str, entries: list, synced_at: str) -> list[str]:
    lines = [
        f"# {name} programs",
        "",
        "[Back to Home](../../README.md) · [Platform Index](README.md) · [Researcher Guide](../../GUIDE.md)",
        "",
        f"> [!NOTE]\n> **{len(entries)} public programs** synced from {name} (last synced `{synced_at}`). Entries are automated scraper listings for initial discovery only; verify live scope, rewards, eligibility, and safe harbor directly on the platform before testing.",
        "",
        "| Program | Country | Type | Reward | Safe harbor | In-scope | State |",
        "|---|---|---|---|---|---:|---|",
    ]
    for e in entries:
        sc_in = e.get("scope_in_count")
        sc_cell = "-" if sc_in is None else str(sc_in)
        state = e.get("submission_state") or "unknown"
        lines.append(
            f"| [{_esc_cell(e['name'])}]({e['program_url']}) | {_esc_cell(e['country_code'])} | {_esc_cell(e.get('org_type', 'unknown'))} | {_esc_cell(_reward(e))} | {_esc_cell(e['safe_harbor'])} | {sc_cell} | {_esc_cell(state)} |"
        )
    return lines


def _render_external_page(name: str, entries: list, synced_at: str) -> list[str]:
    lines = [
        f"# {name}",
        "",
        "[Back to Home](../../README.md) · [Platform Index](README.md) · [Researcher Guide](../../GUIDE.md)",
        "",
        f"> [!NOTE]\n> **{len(entries)} external directory references** collected automatically from HackerOne (last synced `{synced_at}`). These entries are **not hosted by HackerOne** and have **not been verified by VDP Atlas**. They are **not counted as active VDPs**, and entries may duplicate records in the self-hosted directory or other platforms. Always verify current policy, scope, submission status, rewards, and eligibility at the official source.",
        "",
        "| Organization / Program | Country | Website | Policy | Disclosure / Contact |",
        "|---|---|---|---|---|",
    ]
    for e in entries:
        web = f"[{_esc_cell(e['website'])}]({_safe_url(e['website'])})" if e.get("website") else "-"
        pol = f"[Policy]({_safe_url(e['policy_url'])})" if e.get("policy_url") else "-"
        lines.append(
            f"| [{_esc_cell(e['name'])}]({_safe_url(e['program_url'])}) | {_esc_cell(e['country_code'])} | {web} | {pol} | {_ext_contact_cell(e)} |"
        )
    return lines


def build_platforms(root: pathlib.Path) -> int:
    plat_dir = root / "data" / "platforms"
    out_dir = root / "directory" / "platforms"
    out_dir.mkdir(parents=True, exist_ok=True)
    hosted_total = 0
    external_total = 0
    hosted_rows = []
    external_rows = []
    active_stems = set()

    if plat_dir.is_dir():
        for pfile in sorted(plat_dir.glob("*.json")):
            platform = pfile.stem
            active_stems.add(platform)
            doc = json.loads(pfile.read_text(encoding="utf-8"))
            entries = doc.get("programs", [])
            synced_at = doc.get("synced_at", "-")
            entries.sort(key=lambda e: e["name"].lower())
            name = PLATFORM_NAMES.get(platform, platform)

            if platform in EXTERNAL_PLATFORMS:
                external_total += len(entries)
                lines = _render_external_page(name, entries, synced_at)
                external_rows.append(f"| [{name}]({platform}.md) | {len(entries)} | `{synced_at}` |")
            else:
                hosted_total += len(entries)
                lines = _render_hosted_page(name, entries, synced_at)
                hosted_rows.append(f"| [{name}]({platform}.md) | {len(entries)} | `{synced_at}` |")

            lines.extend([
                "",
                "---",
                "*Auto-generated from [`data/platforms/`](../../data/platforms/) via `vdp-atlas-scraper`. Do not edit manually.*",
                "",
            ])
            (out_dir / f"{platform}.md").write_text("\n".join(lines), encoding="utf-8")

    # Remove stale generated Markdown pages when a platform JSON is migrated or removed.
    for old_md in out_dir.glob("*.md"):
        if old_md.name != "README.md" and old_md.stem not in active_stems:
            old_md.unlink()

    index = [
        "# Platform programs",
        "",
        "[Back to Home](../../README.md) · [Researcher Guide](../../GUIDE.md)",
        "",
        f"> [!NOTE]\n> **{hosted_total} public programs** hosted on third-party bug bounty and disclosure platforms, synced automatically from [`vdp-atlas-scraper`](https://github.com/alfa-reza/vdp-atlas-scraper). These are separate from the hand-verified [self-hosted directory](../self-hosted/en/global.md).",
        "",
    ]
    if hosted_rows:
        index.extend([
            "## Hosted Platforms",
            "",
            "| Platform | Programs | Last synced |",
            "|---|---:|---|",
            *hosted_rows,
            "",
        ])
    else:
        index.append("No hosted platform datasets synced yet. Automated sync runs daily via CircleCI (`sync/platforms`).\n")

    if external_rows:
        index.extend([
            "## External Directories (Unverified References)",
            "",
            "> [!WARNING]",
            f"> External Directory lists **{external_total} program and security-contact references** collected automatically from third-party directories. These entries are **not hosted by HackerOne**, have **not been verified by VDP Atlas**, are **not counted as active VDPs**, and may overlap or duplicate entries in the self-hosted directory or other platforms.",
            "",
            "| Directory | Reference entries | Last synced |",
            "|---|---:|---|",
            *external_rows,
            "",
        ])

    (out_dir / "README.md").write_text("\n".join(index), encoding="utf-8")
    print(f"Built platform pages for {hosted_total} hosted programs and {external_total} external references.")
    return hosted_total + external_total
