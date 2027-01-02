#!/usr/bin/env python3
"""Deterministic builder for VDP Atlas: directory listings and READMEs.

Shared loading (dataset.py), counting (stats.py) and rendering (render.py)
keep self-hosted, platform-hosted and external pages visually consistent.
"""
from __future__ import annotations

import os
import pathlib
import re
import string
import sys
from collections import defaultdict
from typing import Any

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import i18n  # noqa: E402
from dataset import (  # noqa: E402,F401  (re-exported for backwards compat)
    clean_display_name,
    clean_note_prose,
    load_countries,
    load_do_not_test,
    load_hydrated_dataset,
    load_platform_docs,
    load_self_hosted,
)
from render import (  # noqa: E402,F401
    bucket_label,
    esc_text,
    render_alpha_index,
    render_self_entry,
)
from stats import compute_stats, fmt_num  # noqa: E402

SELF_SPLIT_THRESHOLD = 1000

# Structural ordering and group membership are language-independent.
CATEGORIES = (
    "national_government", "subnational_government", "company", "university", "open_source",
)
DNT_GROUPS = (
    ("active_incident", {"active_incident"}),
    ("testing_prohibited", {"testing_prohibited"}),
    ("no_safe_harbor", {"no_safe_harbor", "policy_conflict"}),
    ("closed_channel", {"closed_channel", "invite_only", "vendor_default"}),
)

CIRCLECI_BADGE = ("[![CircleCI](https://dl.circleci.com/status-badge/img/circleci/Vudu9MpoarwXHDeg4LDXw7/FFbjtPzXd3m2tACKMordgH/tree/main.svg?style=svg)]"
                  "(https://dl.circleci.com/status-badge/redirect/circleci/Vudu9MpoarwXHDeg4LDXw7/FFbjtPzXd3m2tACKMordgH/tree/main)")


def anchor_id(text: str) -> str:
    a = text.lower()
    a = re.sub(r"[^\w\s-]", "", a).strip()
    return re.sub(r"\s", "-", a)


def _details(title: str, body: list[str]) -> list[str]:
    body = [b for b in body if b is not None]
    if not any(b.strip() for b in body):
        return []
    return ["<details>", f"<summary><strong>{title}</strong></summary>", "", *body, "", "</details>", ""]


def readme_path(root: pathlib.Path, lang: str) -> pathlib.Path:
    return root / "README.md" if lang == i18n.BASE_LANG else root / "locales" / lang / "README.md"


def guide_path(root: pathlib.Path, lang: str) -> pathlib.Path:
    localized = readme_path(root, lang).with_name("GUIDE.md")
    return localized if localized.is_file() else root / "GUIDE.md"


def dnt_path(root: pathlib.Path, lang: str) -> pathlib.Path:
    suffix = "" if lang == i18n.BASE_LANG else f"-{lang}"
    return root / "directory" / f"do-not-test{suffix}.md"


def relative_link(page: pathlib.Path, target: pathlib.Path) -> str:
    return pathlib.Path(os.path.relpath(target, page.parent)).as_posix()


def language_switcher(root, lang, page, target_for, ui_by_lang, *, show_current=False):
    links = []
    for code, ui in ui_by_lang.items():
        label = i18n.locale_name(root, code, ui=ui)
        if code == lang:
            if show_current:
                links.append(f"**{label}**")
        else:
            links.append(f"[{label}]({relative_link(page, target_for(code))})")
    return " · ".join(links)


def navigation(*links: str) -> str:
    return " · ".join(link for link in links if link)


def report_stale_locale_pages(root: pathlib.Path, langs: list[str]) -> None:
    directory = root / "directory"
    stale = [p for p in (directory / "self-hosted").glob("*")
             if p.is_dir() and p.name not in langs]
    expected = {dnt_path(root, lang) for lang in langs}
    stale.extend(p for p in directory.glob("do-not-test*.md") if p not in expected)
    for path in sorted(stale):
        print(f"WARNING: stale generated locale output: {path.relative_to(root)}; remove it if the locale was retired.", file=sys.stderr)


def _country_name_en(c: dict) -> str:
    return str(c.get("name_en") or c.get("name") or c.get("country_code") or "")


def _country_name(c: dict, lang: str) -> str:
    return str(c.get(f"name_{lang}") or c.get("name_en") or c.get("name") or c.get("country_code") or "")


def _dnt_summary(d: dict, lang: str) -> str:
    return str(d.get(f"summary_{lang}") or d.get("summary_en") or d.get("summary") or "")


def build_directory(root: pathlib.Path, programs: list, countries: list, dnt: list) -> None:
    root = pathlib.Path(root)
    dir_root = root / "directory"
    langs = i18n.list_locales(root)
    report_stale_locale_pages(root, langs)
    for sub in langs:
        (dir_root / "self-hosted" / sub).mkdir(parents=True, exist_ok=True)

    ui_by_lang = {lang: i18n.load_ui(root, lang) for lang in langs}
    cmap = {c["country_code"]: c for c in countries}
    by_country = defaultdict(list)
    for p in programs:
        by_country[p["country_code"]].append(p)

    last_checked = max((d.get("last_checked", "") for d in dnt), default="")

    for lang, ui in ui_by_lang.items():
        page = dnt_path(root, lang)
        home_href = relative_link(page, readme_path(root, lang))
        guide_href = relative_link(page, guide_path(root, lang))
        switch = language_switcher(root, lang, page, lambda code: dnt_path(root, code), ui_by_lang)
        copy = ui["pages"]["do_not_test"]
        title = copy["title"]
        home_lbl = ui["labels"]["back_to_home_lang"]
        guide_lbl = ui["labels"]["researcher_guide"]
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
            navigation(f"[{home_lbl}]({home_href})", f"[{guide_lbl}]({guide_href})", switch),
            "",
            disclaimer,
            "",
        ]
        for key, cat_set in DNT_GROUPS:
            rows = [d for d in dnt if d["category"] in cat_set]
            if not rows:
                continue
            lines.append(f"## {ui['dnt_groups'][key]} ({len(rows)})")
            lines.append("")
            lines.append(headers)
            lines.append("|---|---|---|")
            for d in rows:
                c_obj = cmap.get(d["country_code"])
                cname = _country_name(c_obj, lang) if c_obj else d["country_code"]
                lines.append(f"| [{esc_text(d['entity'])}]({d['source_url']}) | {esc_text(cname)} | {esc_text(_dnt_summary(d, lang))} |")
            lines.append("")
        page.write_text("\n".join(lines).rstrip() + f"\n\n---\n{notice_line}\n", encoding="utf-8")

    for c in countries:
        cc = c["country_code"]
        progs = by_country.get(cc, [])
        is_global = (cc == "GLOBAL")
        country_en = _country_name_en(c)

        for lang, ui in ui_by_lang.items():
            page = dir_root / "self-hosted" / lang / f"{c['slug']}.md"
            back_path = relative_link(page, readme_path(root, lang)) + "#browse-directory"
            guide_href = relative_link(page, guide_path(root, lang))
            switch = language_switcher(root, lang, page, lambda code: dir_root / "self-hosted" / code / page.name, ui_by_lang)
            cats = [(key, ui["categories"][key]) for key in CATEGORIES]
            back_lbl = ui["labels"]["back_to_home"]
            guide_lbl = ui["labels"]["guide"]
            copy = ui["pages"]["country"]
            active_stat_lbl = copy["active_stat"]
            passive_stat_lbl = copy["passive_stat"]
            passive_heading_lbl = copy["passive_heading"]
            passive_warn = copy["passive_warning"]
            empty_msg = copy["empty_message"]
            notice_tpl = copy["auto_notice"]

            title = _country_name(c, lang)

            out_dir = dir_root / "self-hosted" / lang
            slug = c["slug"]
            country_slugs = {c["slug"] for c in countries}
            for key in (*string.ascii_lowercase, "other"):
                if f"{slug}-{key}" not in country_slugs:
                    (out_dir / f"{slug}-{key}.md").unlink(missing_ok=True)

            rendered_notice = f"\n\n---\n{notice_tpl.replace('{cc}', cc.lower())}\n"

            def _render_self_sections(items_all: list, include_jumps: bool) -> list[str]:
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
                            jumps.append(f"[{clbl} ({fmt_num(cnt, lang, root=root)})](#{anchor_id(hdr)})")
                    if jumps:
                        sec.extend([" · ".join(jumps), ""])
                for ck, clbl in cats:
                    items = by_cat.get(ck, [])
                    if not items:
                        continue
                    items.sort(key=lambda x: clean_display_name(x["name"], country_en, is_global).lower())
                    active_items = [p for p in items if p["program_type"] == "active"]
                    passive_items = [p for p in items if p["program_type"] == "passive"]
                    sec.append(f"## {clbl} ({fmt_num(len(items), lang, root=root)})")
                    sec.append("")
                    for p in active_items:
                        sec.append(render_self_entry(p, country_en, is_global, lang, "../../../", ui=ui))
                        sec.append("")
                    if passive_items:
                        sec.append(f"### {passive_heading_lbl} ({fmt_num(len(passive_items), lang, root=root)})")
                        sec.append("")
                        sec.append(passive_warn)
                        sec.append("")
                        for p in passive_items:
                            sec.append(render_self_entry(p, country_en, is_global, lang, "../../../", ui=ui))
                            sec.append("")
                return sec

            n_passive = sum(1 for p in progs if p["program_type"] == "passive")
            n_active = len(progs) - n_passive
            stat_lbl = (
                f"**{fmt_num(n_active, lang, root=root)} {active_stat_lbl}** · "
                f"**{fmt_num(n_passive, lang, root=root)} {passive_stat_lbl}**"
            )
            nav_line = navigation(f"[{back_lbl}]({back_path})", f"[{guide_lbl}]({guide_href})", switch)

            if len(progs) > SELF_SPLIT_THRESHOLD:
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
                        fmt_num(len(chunk_items), lang, root=root),
                        fmt_num(cp_active, lang, root=root),
                        fmt_num(cp_passive, lang, root=root),
                    ))

                    chunk_page = out_dir / f"{slug}-{key}.md"
                    chunk_switch = language_switcher(
                        root, lang, chunk_page,
                        lambda code: dir_root / "self-hosted" / code / chunk_page.name,
                        ui_by_lang,
                    )
                    chunk_nav = navigation(
                        f"[{back_lbl}]({back_path})", f"[{guide_lbl}]({guide_href})",
                        chunk_switch, f"[{copy['all_letters']}]({slug}.md)",
                    )
                    cp_stat = (
                        f"**{fmt_num(cp_active, lang, root=root)} {active_stat_lbl}** · "
                        f"**{fmt_num(cp_passive, lang, root=root)} {passive_stat_lbl}**"
                    )
                    chunk_cats = len({p["category"] for p in chunk_items})
                    chunk_lines = [
                        f"# {title}: {label} ({fmt_num(len(chunk_items), lang, root=root)})",
                        "",
                        chunk_nav,
                        "",
                        cp_stat,
                        "",
                        *_render_self_sections(chunk_items, include_jumps=chunk_cats > 1),
                    ]
                    (out_dir / f"{slug}-{key}.md").write_text(
                        "\n".join(chunk_lines).rstrip() + rendered_notice,
                        encoding="utf-8",
                    )

                idx_note = copy["split_note"].format(
                    total=fmt_num(len(progs), lang, root=root),
                    active=fmt_num(n_active, lang, root=root),
                    passive=fmt_num(n_passive, lang, root=root),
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
                    out.extend(_render_self_sections(progs, include_jumps=True))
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

    ui_by_lang = {lang: i18n.load_ui(repo_root, lang) for lang in i18n.list_locales(repo_root)}
    for lang, ui in ui_by_lang.items():
        active_cs = sorted(
            (c for c in countries if c["country_code"] != "GLOBAL" and active_counts[c["country_code"]] > 0),
            key=lambda c: _country_name(c, lang).lower(),
        )
        passive_cs = sorted(
            (c for c in countries if c["country_code"] != "GLOBAL"
             and active_counts[c["country_code"]] == 0 and passive_counts[c["country_code"]] > 0),
            key=lambda c: _country_name(c, lang).lower(),
        )
        page = dir_root / "self-hosted" / lang / "README.md"
        home = relative_link(page, readme_path(repo_root, lang)) + "#browse-directory"
        guide = relative_link(page, guide_path(repo_root, lang))
        switch = language_switcher(repo_root, lang, page, lambda code: dir_root / "self-hosted" / code / "README.md", ui_by_lang)
        copy = ui["pages"]["country_index"]
        labels = ui["labels"]
        title = copy["title"]
        back_lbl = labels["back_to_home"]
        guide_lbl = labels["guide"]
        global_lbl = copy["global_link"]
        active_lbl = labels["active"]
        passive_lbl = labels["passive"]
        active_heading = copy["active_heading"]
        country_col = labels["country_col"]
        active_col = labels["active_col"]
        passive_col = labels["passive_col"]
        passive_heading_tpl = copy["passive_heading"]
        passive_note = copy["passive_note"]
        passive_rep_col = labels["passive_reporting_col"]
        notice_line = copy["auto_notice"]

        lines = [
            f"# {title}",
            "",
            navigation(f"[{back_lbl}]({home})", f"[{guide_lbl}]({guide})", switch),
            "",
            f"- [{global_lbl}](global.md)"
            f" · {fmt_num(active_counts['GLOBAL'], lang, root=repo_root)} {active_lbl}"
            f" · {fmt_num(passive_counts['GLOBAL'], lang, root=repo_root)} {passive_lbl}",
            "",
            f"## {active_heading} ({fmt_num(len(active_cs), lang, root=repo_root)})",
            "",
            f"| {country_col} | {active_col} | {passive_col} |",
            "|---|---:|---:|",
        ]
        for c in active_cs:
            lines.append(
                f"| [{esc_text(_country_name(c, lang))}]({c['slug']}.md) | "
                f"{fmt_num(active_counts[c['country_code']], lang, root=repo_root)} | "
                f"{fmt_num(passive_counts[c['country_code']], lang, root=repo_root)} |"
            )
        lines.extend([
            "",
            "## " + passive_heading_tpl.format(count=fmt_num(len(passive_cs), lang, root=repo_root)),
            "",
            passive_note,
            "",
            f"| {country_col} | {passive_rep_col} |",
            "|---|---:|",
        ])
        for c in passive_cs:
            lines.append(
                f"| [{esc_text(_country_name(c, lang))}]({c['slug']}.md) | "
                f"{fmt_num(passive_counts[c['country_code']], lang, root=repo_root)} |"
            )
        (dir_root / "self-hosted" / lang / "README.md").write_text(
            "\n".join(lines).rstrip() + f"\n\n---\n{notice_line}\n",
            encoding="utf-8",
        )


def build_readmes(root: pathlib.Path, programs: list, countries: list, dnt: list, platform_docs: list | None = None) -> None:
    root = pathlib.Path(root)
    if platform_docs is None:
        platform_docs = load_platform_docs(root)
    stats = compute_stats(programs, platform_docs, countries)
    latest_sync = stats["latest_platform_sync"]

    ui_by_lang = {lang: i18n.load_ui(root, lang) for lang in i18n.list_locales(root)}
    for lang, ui in ui_by_lang.items():
        page = readme_path(root, lang)
        is_base = lang == i18n.BASE_LANG
        prefix = "" if is_base else "../../"
        n = lambda v: fmt_num(v, lang, root=root)  # noqa: E731

        copy = ui["pages"]["readme"]
        tagline = copy["tagline"].format(num_countries=n(stats["num_countries"]))
        guide_lbl = ui["labels"]["researcher_guide"]

        lines: list[str] = []
        if not is_base:
            lines.extend(["<!-- Generated by scripts/build.py. Do not edit manually. -->", ""])
        lines.extend([
            '<div align="center">',
            f'  <img src="{prefix}assets/vdp-atlas.svg" alt="VDP Atlas" width="120" height="120" />',
            "  <h1>VDP Atlas</h1>",
            "</div>",
            "",
            tagline,
            "",
            language_switcher(root, lang, page, lambda code: readme_path(root, code), ui_by_lang, show_current=True),
            "",
            f"![Records](https://img.shields.io/badge/records-{stats['total_raw_records']}-2563eb) "
            f"![Countries](https://img.shields.io/badge/countries-{stats['num_countries']}-2563eb) "
            f"![Platforms](https://img.shields.io/badge/platforms-{stats['hosted_platform_count']}-7c3aed) {CIRCLECI_BADGE}",
            "",
            '<a id="browse-directory"></a>',
            "",
            "## " + copy["directory_heading"],
            "",
            f"| {copy['table_dataset_col']} | {copy['table_records_col']} |",
            "|---|---:|",
            f"| {copy['row_self_active']} | {n(stats['self_active'])} |",
            f"| {copy['row_self_passive']} | {n(stats['self_passive'])} |",
            f"| {copy['row_hosted']} | {n(stats['hosted_total'])} |",
            f"| {copy['row_external']} | {n(stats['external_total'])} |",
            f"| **{copy['row_total']}** | **{n(stats['total_raw_records'])}** |",
            "",
            " · ".join([
                f"[{copy['link_browse_by_country']}]({prefix}directory/self-hosted/{lang}/README.md)",
                f"[{copy['link_global_programs']}]({prefix}directory/self-hosted/{lang}/global.md)",
                f"[{copy['link_hosted_platforms']}]({prefix}directory/platforms/README.md)",
                f"[{copy['link_external_references']}]({prefix}directory/platforms/README.md#external-directories-unverified-references)",
            ]),
            "",
            copy["counts_disclaimer"],
            "",
            '<a id="dataset"></a>',
            "",
            "## " + copy["dataset_heading"],
            "",
            " · ".join([
                f"[{copy['link_json_data']}]({prefix}data/)",
                f"[{copy['link_schema']}]({prefix}schema/)",
                f"[{copy['link_export_docs']}]({prefix}data/README.md)",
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
                f"[{guide_lbl}]({relative_link(page, guide_path(root, lang))})",
                f"[Do-Not-Test]({relative_link(page, dnt_path(root, lang))})",
                f"[{copy['link_contributing']}]({prefix}CONTRIBUTING.md)",
            ]),
            "",
            "> [!CAUTION]",
            "> " + copy["caution_body"],
            "",
            "## " + copy["license_heading"],
            "",
            f"[![License: CC BY 4.0](https://licensebuttons.net/l/by/4.0/88x31.png)]({prefix}LICENSE)",
            "",
        ])
        out_path = page
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(".")
    programs, countries, dnt = load_hydrated_dataset(root, lang="all")
    platform_docs = load_platform_docs(root)

    build_directory(root, programs, countries, dnt)
    build_readmes(root, programs, countries, dnt, platform_docs)

    from build_platforms import build_platforms
    build_platforms(root)

    from manifest import write_manifest
    write_manifest(root)

    stats = compute_stats(programs, platform_docs, countries)
    print(f"Built {len(countries)*len(i18n.list_locales(root))} country/global listings + do-not-test tables + READMEs: "
          f"{stats['self_total']} self-hosted, {stats['hosted_total']} platform-hosted, "
          f"{stats['external_total']} external references.")


if __name__ == "__main__":
    main()
