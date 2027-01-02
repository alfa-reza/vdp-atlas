#!/usr/bin/env python3
"""Deterministic builder for VDP Atlas: directory listings and the README.

Shared loading (dataset.py), counting (stats.py) and rendering (render.py)
keep independent, platform and external pages visually consistent.
"""
from __future__ import annotations

import os
import pathlib
import re
import string
import sys
from collections import defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from dataset import (  # noqa: E402,F401  (re-exported for backwards compat)
    clean_display_name,
    clean_note_prose,
    load_countries,
    load_do_not_test,
    load_dataset,
    load_platform_docs,
    load_independent,
)
from render import (  # noqa: E402,F401
    CATEGORY_LABELS,
    bucket_label,
    esc_text,
    render_alpha_index,
    render_independent_entry,
)
from stats import compute_stats, fmt_num  # noqa: E402

INDEPENDENT_SPLIT_THRESHOLD = 1000

CATEGORIES = tuple(CATEGORY_LABELS.items())
DNT_GROUPS = (
    ('Active Incidents - Do Not Test', {'active_incident'}),
    ('Testing Explicitly Prohibited', {'testing_prohibited'}),
    ('No Safe Harbor / Restrictive Policy', {'no_safe_harbor', 'policy_conflict'}),
    ('Closed, Paused, Invite-Only, or Non-Institutional Channels', {'closed_channel', 'invite_only', 'vendor_default'}),
)

DNT_COPY = {
    'title': 'Do-Not-Test & High-Risk Targets',
    'caution_body': '**Do not perform active testing against any entity listed below.** Entries '
        'reflect explicit prohibitions, active security incidents, restrictive policies '
        'lacking safe harbor, or closed channels verified against public sources.',
    'last_reviewed_suffix': ' (last reviewed **{last_checked}**).',
    'table_header': '| Entity (Source) | Country | Reason |',
    'auto_notice': '*Auto-generated from [`data/`](../data/) and validated against primary sources. '
        'See [CONTRIBUTING.md](../CONTRIBUTING.md) to suggest updates.*',
}

COUNTRY_COPY = {
    'active_stat': 'active VDPs/bounties',
    'passive_stat': 'passive reporting channels',
    'passive_heading': 'Passive reporting channels',
    'passive_warning': '> [!WARNING]\n'
        '> **No testing authorization or safe harbor.** Report only issues observed '
        'passively without scanning or probing.',
    'empty_message': 'No programs or reporting channels currently listed.',
    'auto_notice': '*Auto-generated from [`data/`](../../../data/) and validated against primary '
        'sources. Full metadata: '
        '[`data/independent/{cc}.json`](../../../data/independent/{cc}.json). See '
        '[CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*',
    'all_letters': 'All letters',
    'split_headers': {'bucket': 'Bucket', 'total': 'Total', 'active': 'Active', 'passive': 'Passive'},
    'split_note': '**{total} independent programs** ({active} {active_label} · {passive} '
        '{passive_label}), split alphabetically to keep each page readable. Passive '
        'channels do not grant active testing authorization; always read the official '
        'policy.',
}

INDEX_COPY = {
    'title': 'Independent programs by country',
    'global_link': 'Global & Multi-Country Programs',
    'active_heading': 'Countries with active programs',
    'passive_heading': 'Passive-only countries ({count}): reporting contacts only',
    'passive_note': '*Contact details for reporting passively observed issues only; never '
        'authorization for active testing.*',
    'auto_notice': '*Auto-generated from [`data/`](../../../data/) and validated against primary '
        'sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*',
}

README_COPY = {
    'tagline': 'An open dataset of vulnerability disclosure programs, bug bounties, and security '
        'reporting channels across {num_countries} countries and global platforms.',
    'directory_heading': 'Directory',
    'table_dataset_col': 'Dataset',
    'table_records_col': 'Records',
    'row_independent_active': 'Independent active programs',
    'row_independent_passive': 'Passive reporting channels',
    'row_platform': 'Platform programs',
    'row_external': 'External references',
    'row_total': 'Total',
    'link_browse_by_country': 'Browse by Country',
    'link_global_programs': 'Global Programs',
    'link_platform_programs': 'Platform Programs',
    'link_external_references': 'External References',
    'counts_disclaimer': 'Counts represent records, not unique organizations or authorized testing '
        'targets. Passive channels and external references do not grant testing '
        'authorization.',
    'dataset_heading': 'Dataset',
    'link_json_data': 'JSON data',
    'link_schema': 'Schema',
    'link_export_docs': 'Export documentation',
    'latest_platform_sync': 'Latest platform data sync in this snapshot: `{date}`',
    'platform_sync_cadence': 'Platform data on `main` is updated weekly. For daily updates, browse '
        'the [platform '
        'directory](https://github.com/alfa-reza/vdp-atlas/tree/sync/platforms/directory/platforms) '
        'or [raw JSON '
        'data](https://github.com/alfa-reza/vdp-atlas/tree/sync/platforms/data/platforms) '
        'on `sync/platforms`.',
    'resources_heading': 'Resources',
    'link_contributing': 'Contributing',
    'caution_body': 'Being listed here does not grant permission to test. Always read the live '
        'official policy, stay within scope, and stop if in doubt.',
    'license_heading': 'License',
}

CIRCLECI_BADGE = ("[![CircleCI](https://dl.circleci.com/status-badge/img/circleci/Vudu9MpoarwXHDeg4LDXw7/FFbjtPzXd3m2tACKMordgH/tree/main.svg?style=svg)]"
                  "(https://dl.circleci.com/status-badge/redirect/circleci/Vudu9MpoarwXHDeg4LDXw7/FFbjtPzXd3m2tACKMordgH/tree/main)")


def anchor_id(text: str) -> str:
    a = text.lower()
    a = re.sub(r"[^\w\s-]", "", a).strip()
    return re.sub(r"\s", "-", a)


def relative_link(page: pathlib.Path, target: pathlib.Path) -> str:
    return pathlib.Path(os.path.relpath(target, page.parent)).as_posix()


def navigation(*links: str) -> str:
    return " · ".join(link for link in links if link)


def country_name(c: dict) -> str:
    return str(c.get("name") or c.get("country_code") or "")


def build_directory(root: pathlib.Path, programs: list, countries: list, dnt: list) -> None:
    root = pathlib.Path(root)
    dir_root = root / "directory"
    (dir_root / "independent" / "en").mkdir(parents=True, exist_ok=True)
    cmap = {c["country_code"]: c for c in countries}
    by_country = defaultdict(list)
    for p in programs:
        by_country[p["country_code"]].append(p)

    last_checked = max((d.get("last_checked", "") for d in dnt), default="")

    page = root / "directory" / "do-not-test.md"
    home_href = relative_link(page, root / "README.md")
    guide_href = relative_link(page, root / "GUIDE.md")

    copy = DNT_COPY
    title = copy["title"]
    home_lbl = "Back to Home"
    guide_lbl = "Researcher Guide"
    caution_body = copy["caution_body"]
    reviewed_tpl = copy["last_reviewed_suffix"]
    headers = copy["table_header"]
    notice_line = copy["auto_notice"]
    disclaimer = f"> [!CAUTION]\n> {caution_body}" + (
        reviewed_tpl.format(last_checked=last_checked) if last_checked else "."
    )

    lines = [
        f"# {title}",
        "",
        navigation(f"[{home_lbl}]({home_href})", f"[{guide_lbl}]({guide_href})"),
        "",
        disclaimer,
        "",
    ]
    for title, cat_set in DNT_GROUPS:
        rows = [d for d in dnt if d["category"] in cat_set]
        if not rows:
            continue
        lines.append(f"## {title} ({len(rows)})")
        lines.append("")
        lines.append(headers)
        lines.append("|---|---|---|")
        for d in rows:
            c_obj = cmap.get(d["country_code"])
            cname = country_name(c_obj) if c_obj else d["country_code"]
            lines.append(f"| [{esc_text(d['entity'])}]({d['source_url']}) | {esc_text(cname)} | {esc_text(d['summary'])} |")
        lines.append("")
    page.write_text("\n".join(lines).rstrip() + f"\n\n---\n{notice_line}\n", encoding="utf-8")

    for c in countries:
        cc = c["country_code"]
        progs = by_country.get(cc, [])
        is_global = (cc == "GLOBAL")
        country_en = country_name(c)

        page = dir_root / "independent" / "en" / f"{c['slug']}.md"
        back_path = relative_link(page, root / "README.md") + "#browse-directory"
        guide_href = relative_link(page, root / "GUIDE.md")

        cats = CATEGORIES
        back_lbl = "Back to Home"
        guide_lbl = "Guide"
        copy = COUNTRY_COPY
        active_stat_lbl = copy["active_stat"]
        passive_stat_lbl = copy["passive_stat"]
        passive_heading_lbl = copy["passive_heading"]
        passive_warn = copy["passive_warning"]
        empty_msg = copy["empty_message"]
        notice_tpl = copy["auto_notice"]

        title = country_name(c)

        out_dir = dir_root / "independent" / "en"
        slug = c["slug"]
        country_slugs = {c["slug"] for c in countries}
        for key in (*string.ascii_lowercase, "other"):
            if f"{slug}-{key}" not in country_slugs:
                (out_dir / f"{slug}-{key}.md").unlink(missing_ok=True)

        rendered_notice = f"\n\n---\n{notice_tpl.replace('{cc}', cc.lower())}\n"

        def _render_independent_sections(items_all: list, include_jumps: bool) -> list[str]:
            by_cat = defaultdict(list)
            for p in items_all:
                by_cat[p["category"]].append(p)
            sec: list[str] = []
            if include_jumps:
                jumps = []
                for ck, clbl in cats:
                    cnt = len(by_cat.get(ck, []))
                    if cnt:
                        hdr = f"{clbl} ({cnt})"
                        jumps.append(f"[{clbl} ({fmt_num(cnt)})](#{anchor_id(hdr)})")
                if jumps:
                    sec.extend([" · ".join(jumps), ""])
            for ck, clbl in cats:
                items = by_cat.get(ck, [])
                if not items:
                    continue
                items.sort(key=lambda x: clean_display_name(x["name"], country_en, is_global).lower())
                active_items = [p for p in items if p["program_type"] == "active"]
                passive_items = [p for p in items if p["program_type"] == "passive"]
                sec.append(f"## {clbl} ({fmt_num(len(items))})")
                sec.append("")
                for p in active_items:
                    sec.append(render_independent_entry(p, country_en, is_global))
                    sec.append("")
                if passive_items:
                    sec.append(f"### {passive_heading_lbl} ({fmt_num(len(passive_items))})")
                    sec.append("")
                    sec.append(passive_warn)
                    sec.append("")
                    for p in passive_items:
                        sec.append(render_independent_entry(p, country_en, is_global))
                        sec.append("")
            return sec

        n_passive = sum(1 for p in progs if p["program_type"] == "passive")
        n_active = len(progs) - n_passive
        stat_lbl = (
            f"**{fmt_num(n_active)} {active_stat_lbl}** · "
            f"**{fmt_num(n_passive)} {passive_stat_lbl}**"
        )
        nav_line = navigation(f"[{back_lbl}]({back_path})", f"[{guide_lbl}]({guide_href})")

        if len(progs) > INDEPENDENT_SPLIT_THRESHOLD:
            chunks: dict[str, list] = defaultdict(list)
            for p in progs:
                nm = clean_display_name(p["name"], country_en, is_global).strip()
                ch = nm[:1].lower() if nm and nm[0] in string.ascii_letters else "other"
                chunks[ch].append(p)
            keys = sorted(chunks, key=lambda k: (k == "other", k))

            idx_rows: list[tuple[str, ...]] = []
            for key in keys:
                chunk_items = chunks[key]
                label = bucket_label(key)
                cp_passive = sum(1 for p in chunk_items if p["program_type"] == "passive")
                cp_active = len(chunk_items) - cp_passive
                idx_rows.append((
                    key,
                    fmt_num(len(chunk_items)),
                    fmt_num(cp_active),
                    fmt_num(cp_passive),
                ))

                chunk_nav = navigation(
                    f"[{back_lbl}]({back_path})", f"[{guide_lbl}]({guide_href})",
                    f"[{copy['all_letters']}]({slug}.md)",
                )
                cp_stat = (
                    f"**{fmt_num(cp_active)} {active_stat_lbl}** · "
                    f"**{fmt_num(cp_passive)} {passive_stat_lbl}**"
                )
                chunk_cats = len({p["category"] for p in chunk_items})
                chunk_lines = [
                    f"# {title}: {label} ({fmt_num(len(chunk_items))})",
                    "",
                    chunk_nav,
                    "",
                    cp_stat,
                    "",
                    *_render_independent_sections(chunk_items, include_jumps=chunk_cats > 1),
                ]
                (out_dir / f"{slug}-{key}.md").write_text(
                    "\n".join(chunk_lines).rstrip() + rendered_notice,
                    encoding="utf-8",
                )

            idx_note = copy["split_note"].format(
                total=fmt_num(len(progs)),
                active=fmt_num(n_active),
                passive=fmt_num(n_passive),
                active_label=active_stat_lbl, passive_label=passive_stat_lbl,
            )
            idx_headers = tuple(copy["split_headers"][key] for key in ("bucket", "total", "active", "passive"))
            idx_lines = render_alpha_index(title, nav_line, idx_note, slug, idx_rows, idx_headers)
            (out_dir / f"{slug}.md").write_text(
                "\n".join(idx_lines).rstrip() + rendered_notice,
                encoding="utf-8",
            )
        else:
            out = [f"# {title}", "", nav_line, "", stat_lbl, ""]
            if not progs:
                out.append(empty_msg)
            else:
                out.extend(_render_independent_sections(progs, include_jumps=True))
            (out_dir / f"{slug}.md").write_text(
                "\n".join(out).rstrip() + rendered_notice,
                encoding="utf-8",
            )

    build_country_indexes(dir_root, programs, countries, root=root)


def build_country_indexes(
    dir_root: pathlib.Path,
    programs: list,
    countries: list,
    root: pathlib.Path | None = None,
) -> None:
    """Per-language country index pages (tables: counts are compared here).

    Countries with at least one active program and passive-only countries
    are listed separately, each sorted by the localized country name.
    """
    dir_root = pathlib.Path(dir_root)
    repo_root = pathlib.Path(root) if root is not None else dir_root.parent

    active_counts: defaultdict = defaultdict(int)
    passive_counts: defaultdict = defaultdict(int)
    for p in programs:
        if p["program_type"] == "passive":
            passive_counts[p["country_code"]] += 1
        else:
            active_counts[p["country_code"]] += 1

    active_cs = sorted(
        (c for c in countries if c["country_code"] != "GLOBAL" and active_counts[c["country_code"]] > 0),
        key=lambda c: country_name(c).lower(),
    )
    passive_cs = sorted(
        (c for c in countries if c["country_code"] != "GLOBAL"
         and active_counts[c["country_code"]] == 0 and passive_counts[c["country_code"]] > 0),
        key=lambda c: country_name(c).lower(),
    )
    page = dir_root / "independent" / "en" / "README.md"
    home = relative_link(page, repo_root / "README.md") + "#browse-directory"
    guide = relative_link(page, repo_root / "GUIDE.md")

    copy = INDEX_COPY
    title = copy["title"]
    back_lbl = 'Back to Home'
    guide_lbl = 'Guide'
    global_lbl = copy["global_link"]
    active_lbl = 'active'
    passive_lbl = 'passive'
    active_heading = copy["active_heading"]
    country_col = 'Country'
    active_col = 'Active'
    passive_col = 'Passive'
    passive_heading_tpl = copy["passive_heading"]
    passive_note = copy["passive_note"]
    passive_rep_col = 'Passive reporting'
    notice_line = copy["auto_notice"]

    lines = [
        f"# {title}",
        "",
        navigation(f"[{back_lbl}]({home})", f"[{guide_lbl}]({guide})"),
        "",
        f"- [{global_lbl}](global.md)"
        f" · {fmt_num(active_counts['GLOBAL'])} {active_lbl}"
        f" · {fmt_num(passive_counts['GLOBAL'])} {passive_lbl}",
        "",
        f"## {active_heading} ({fmt_num(len(active_cs))})",
        "",
        f"| {country_col} | {active_col} | {passive_col} |",
        "|---|---:|---:|",
    ]
    for c in active_cs:
        lines.append(
            f"| [{esc_text(country_name(c))}]({c['slug']}.md) | "
            f"{fmt_num(active_counts[c['country_code']])} | "
            f"{fmt_num(passive_counts[c['country_code']])} |"
        )
    lines.extend([
        "",
        "## " + passive_heading_tpl.format(count=fmt_num(len(passive_cs))),
        "",
        passive_note,
        "",
        f"| {country_col} | {passive_rep_col} |",
        "|---|---:|",
    ])
    for c in passive_cs:
        lines.append(
            f"| [{esc_text(country_name(c))}]({c['slug']}.md) | "
            f"{fmt_num(passive_counts[c['country_code']])} |"
        )
    (dir_root / "independent" / "en" / "README.md").write_text(
        "\n".join(lines).rstrip() + f"\n\n---\n{notice_line}\n",
        encoding="utf-8",
    )


def build_readme(root: pathlib.Path, programs: list, countries: list, platform_docs: list | None = None) -> None:
    root = pathlib.Path(root)
    if platform_docs is None:
        platform_docs = load_platform_docs(root)
    stats = compute_stats(programs, platform_docs, countries)
    latest_sync = stats["latest_platform_sync"]

    page = root / "README.md"
    n = fmt_num

    copy = README_COPY
    tagline = copy["tagline"].format(num_countries=n(stats["num_countries"]))
    guide_lbl = "Researcher Guide"

    lines: list[str] = []
    lines.extend([
        '<div align="center">',
        '  <img src="assets/vdp-atlas.svg" alt="VDP Atlas" width="120" height="120" />',
        "  <h1>VDP Atlas</h1>",
        "</div>",
        "",
        tagline,
        "",
        "**English** · [Bahasa Indonesia](README-id.md)",
        "",
        f"![Records](https://img.shields.io/badge/records-{stats['total_raw_records']}-2563eb) "
        f"![Countries](https://img.shields.io/badge/countries-{stats['num_countries']}-2563eb) "
        f"![Platforms](https://img.shields.io/badge/platforms-{stats['platform_count']}-7c3aed) {CIRCLECI_BADGE}",
        "",
        '<a id="browse-directory"></a>',
        "",
        "## " + copy["directory_heading"],
        "",
        f"| {copy['table_dataset_col']} | {copy['table_records_col']} |",
        "|---|---:|",
        f"| {copy['row_independent_active']} | {n(stats['independent_active'])} |",
        f"| {copy['row_independent_passive']} | {n(stats['independent_passive'])} |",
        f"| {copy['row_platform']} | {n(stats['platform_total'])} |",
        f"| {copy['row_external']} | {n(stats['external_total'])} |",
        f"| **{copy['row_total']}** | **{n(stats['total_raw_records'])}** |",
        "",
        " · ".join([
            f"[{copy['link_browse_by_country']}](directory/independent/en/README.md)",
            f"[{copy['link_global_programs']}](directory/independent/en/global.md)",
            f"[{copy['link_platform_programs']}](directory/platforms/README.md)",
            f"[{copy['link_external_references']}](directory/platforms/README.md#external-directories-unverified-references)",
        ]),
        "",
        copy["counts_disclaimer"],
        "",
        '<a id="dataset"></a>',
        "",
        "## " + copy["dataset_heading"],
        "",
        " · ".join([
            f"[{copy['link_json_data']}](data/)",
            f"[{copy['link_schema']}](schema/)",
            f"[{copy['link_export_docs']}](data/README.md)",
        ]),
        "",
    ])
    if latest_sync:
        lines.extend([
            copy["latest_platform_sync"].format(date=latest_sync),
            "",
        ])

    lines.extend([
        copy["platform_sync_cadence"],
        "",
        "## " + copy["resources_heading"],
        "",
        " · ".join([
            f"[{guide_lbl}]({relative_link(page, root / "GUIDE.md")})",
            f"[Do-Not-Test]({relative_link(page, root / "directory" / "do-not-test.md")})",
            f"[{copy['link_contributing']}](CONTRIBUTING.md)",
        ]),
        "",
        "> [!CAUTION]",
        "> " + copy["caution_body"],
        "",
        "## " + copy["license_heading"],
        "",
        "[![License: CC BY 4.0](https://licensebuttons.net/l/by/4.0/88x31.png)](LICENSE)",
        "",
    ])
    out_path = page
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(".")
    programs, countries, dnt = load_dataset(root)
    platform_docs = load_platform_docs(root)

    build_directory(root, programs, countries, dnt)
    build_readme(root, programs, countries, platform_docs)

    from build_platforms import build_platforms
    build_platforms(root)

    from manifest import write_manifest
    write_manifest(root)

    stats = compute_stats(programs, platform_docs, countries)
    print(f"Built {len(countries)} country/global listings + do-not-test table + README: "
          f"{stats['independent_total']} independent programs, {stats['platform_total']} platform programs, "
          f"{stats['external_total']} external references.")


if __name__ == "__main__":
    main()
