#!/usr/bin/env python3
"""Deterministic builder for VDP Atlas: directory listings and READMEs.

Shared loading (dataset.py), counting (stats.py) and rendering (render.py)
keep self-hosted, platform-hosted and external pages visually consistent.
"""
from __future__ import annotations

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

CATEGORIES_EN = [
    ("national_government", "National government"),
    ("subnational_government", "Subnational governments"),
    ("company", "Companies & platforms"),
    ("university", "Universities & institutions"),
    ("open_source", "Open-source & infrastructure"),
]
CATEGORIES_ID = [
    ("national_government", "Pemerintah pusat"),
    ("subnational_government", "Pemerintah daerah"),
    ("company", "Perusahaan & platform"),
    ("university", "Universitas & institusi"),
    ("open_source", "Open-source & infrastruktur"),
]
DNT_GROUPS_EN = [
    ("active_incident", "Active Incidents - Do Not Test"),
    ("testing_prohibited", "Testing Explicitly Prohibited"),
    ("no_safe_harbor", "No Safe Harbor / Restrictive Policy", {"no_safe_harbor", "policy_conflict"}),
    ("closed_channel", "Closed, Paused, Invite-Only, or Non-Institutional Channels", {"closed_channel", "invite_only", "vendor_default"}),
]
DNT_GROUPS_ID = [
    ("active_incident", "Insiden Aktif - Dilarang Menguji"),
    ("testing_prohibited", "Pengujian Dilarang Secara Eksplisit"),
    ("no_safe_harbor", "Tanpa Safe Harbor / Ketentuan Restriktif", {"no_safe_harbor", "policy_conflict"}),
    ("closed_channel", "Ditutup, Dijeda, Khusus Undangan, atau Kanal Bawaan Vendor", {"closed_channel", "invite_only", "vendor_default"}),
]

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


def _ui_val(ui: dict[str, Any], *path: str, default: str) -> str:
    cur: Any = ui
    for part in path:
        if not isinstance(cur, dict) or part not in cur:
            return default
        cur = cur[part]
    return cur if isinstance(cur, str) and cur != "" else default


def _categories_for(ui: dict[str, Any], lang: str) -> list[tuple[str, str]]:
    defaults = CATEGORIES_ID if lang == "id" else CATEGORIES_EN
    return [(ck, _ui_val(ui, "categories", ck, default=lbl)) for ck, lbl in defaults]


def _dnt_groups_for(ui: dict[str, Any], lang: str) -> list[tuple]:
    defaults = DNT_GROUPS_ID if lang == "id" else DNT_GROUPS_EN
    out: list[tuple] = []
    for g in defaults:
        lbl = _ui_val(ui, "dnt_groups", g[0], default=g[1])
        out.append((g[0], lbl, g[2]) if len(g) == 3 else (g[0], lbl))
    return out


def _country_name_en(c: dict) -> str:
    return str(c.get("name_en") or c.get("name") or c.get("country_code") or "")


def _country_name(c: dict, lang: str) -> str:
    return str(c.get(f"name_{lang}") or c.get("name_en") or c.get("name") or c.get("country_code") or "")


def _dnt_summary(d: dict, lang: str) -> str:
    return str(d.get(f"summary_{lang}") or d.get("summary_en") or d.get("summary") or "")


def build_directory(root: pathlib.Path, programs: list, countries: list, dnt: list) -> None:
    root = pathlib.Path(root)
    dir_root = root / "directory"
    for sub in ("en", "id"):
        (dir_root / "self-hosted" / sub).mkdir(parents=True, exist_ok=True)

    ui_by_lang = {lang: i18n.load_ui(root, lang) for lang in ("en", "id")}
    cmap = {c["country_code"]: c for c in countries}
    by_country = defaultdict(list)
    for p in programs:
        by_country[p["country_code"]].append(p)

    last_checked = max((d.get("last_checked", "") for d in dnt), default="")

    dnt_configs = (
        (
            "en", "do-not-test.md", "../README.md", "../GUIDE.md", "do-not-test-id.md",
            "Do-Not-Test & High-Risk Targets",
            "Back to Home (EN)", "Researcher Guide", "Bahasa Indonesia",
            "**Do not perform active testing against any entity listed below.** Entries reflect explicit prohibitions, active security incidents, restrictive policies lacking safe harbor, or closed channels verified against public sources.",
            " (last reviewed **{last_checked}**).",
            "| Entity (Source) | Country | Reason |",
            "*Auto-generated from [`data/`](../data/) and validated against primary sources. See [CONTRIBUTING.md](../CONTRIBUTING.md) to suggest updates.*",
        ),
        (
            "id", "do-not-test-id.md", "../locales/id/README.md", "../locales/id/GUIDE.md", "do-not-test.md",
            "Daftar Do-Not-Test & Kebijakan Berisiko Tinggi",
            "Kembali ke Beranda (ID)", "Panduan Peneliti", "English",
            "**Jangan melakukan pengujian aktif terhadap entitas di bawah ini.** Daftar ini merangkum larangan pengujian eksplisit, insiden aktif, kebijakan restriktif tanpa *safe harbor*, atau kanal tertutup yang terverifikasi dari sumber publik.",
            " (peninjauan terakhir **{last_checked}**).",
            "| Entitas (Sumber) | Negara | Alasan |",
            "*Dibuat otomatis dari [`data/`](../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../CONTRIBUTING.md) untuk menyarankan pembaruan.*",
        ),
    )

    for (
        lang, fname, home_href, guide_href, switch_href,
        def_title, def_home, def_guide, def_switch,
        def_caution, def_reviewed, def_headers, def_notice,
    ) in dnt_configs:
        ui = ui_by_lang[lang]
        title = _ui_val(ui, "pages", "do_not_test", "title", default=def_title)
        home_lbl = _ui_val(ui, "labels", "back_to_home_lang", default=def_home)
        guide_lbl = _ui_val(ui, "labels", "researcher_guide", default=def_guide)
        switch_lbl = _ui_val(ui, "labels", "other_language", default=def_switch)
        caution_body = _ui_val(ui, "pages", "do_not_test", "caution_body", default=def_caution)
        reviewed_tpl = _ui_val(ui, "pages", "do_not_test", "last_reviewed_suffix", default=def_reviewed)
        headers = _ui_val(ui, "pages", "do_not_test", "table_header", default=def_headers)
        notice_line = _ui_val(ui, "pages", "do_not_test", "auto_notice", default=def_notice)
        disclaimer = f"> [!CAUTION]\n> {caution_body}" + (
            reviewed_tpl.format(last_checked=last_checked) if last_checked else "."
        )
        groups = _dnt_groups_for(ui, lang)

        lines = [
            f"# {title}",
            "",
            f"[{home_lbl}]({home_href}) · [{guide_lbl}]({guide_href}) · [{switch_lbl}]({switch_href})",
            "",
            disclaimer,
            "",
        ]
        for g in groups:
            cat_set = g[2] if len(g) == 3 else {g[0]}
            rows = [d for d in dnt if d["category"] in cat_set]
            if not rows:
                continue
            lines.append(f"## {g[1]} ({len(rows)})")
            lines.append("")
            lines.append(headers)
            lines.append("|---|---|---|")
            for d in rows:
                c_obj = cmap.get(d["country_code"])
                cname = _country_name(c_obj, lang) if c_obj else d["country_code"]
                lines.append(f"| [{esc_text(d['entity'])}]({d['source_url']}) | {esc_text(cname)} | {esc_text(_dnt_summary(d, lang))} |")
            lines.append("")
        (dir_root / fname).write_text("\n".join(lines).rstrip() + f"\n\n---\n{notice_line}\n", encoding="utf-8")

    country_lang_configs = (
        (
            "en", "id", "../../../README.md#browse-directory", "../../../GUIDE.md",
            "Back to Home", "Guide", "Bahasa Indonesia",
            "active VDPs/bounties", "passive reporting channels", "Passive reporting channels",
            "> [!WARNING]\n> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.",
            "No programs or reporting channels currently listed.",
            "*Auto-generated from [`data/`](../../../data/) and validated against primary sources. Full metadata: [`data/self-hosted/{cc}.json`](../../../data/self-hosted/{cc}.json). See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*",
        ),
        (
            "id", "en", "../../../locales/id/README.md#browse-directory", "../../../locales/id/GUIDE.md",
            "Kembali ke Beranda", "Panduan", "English",
            "VDP & bounty aktif", "kontak pelaporan pasif", "Kontak pelaporan pasif",
            "> [!WARNING]\n> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.",
            "Belum ada program atau kontak pelaporan yang tercatat.",
            "*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Metadata lengkap: [`data/self-hosted/{cc}.json`](../../../data/self-hosted/{cc}.json). Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*",
        ),
    )

    for c in countries:
        cc = c["country_code"]
        progs = by_country.get(cc, [])
        is_global = (cc == "GLOBAL")
        country_en = _country_name_en(c)

        for (
            lang, other_lang, back_path, guide_path,
            def_back, def_guide, def_other,
            def_active_stat, def_passive_stat, def_passive_heading,
            def_passive_warn, def_empty, def_notice,
        ) in country_lang_configs:
            ui = ui_by_lang[lang]
            cats = _categories_for(ui, lang)
            back_lbl = _ui_val(ui, "labels", "back_to_home", default=def_back)
            guide_lbl = _ui_val(ui, "labels", "guide", default=def_guide)
            other_lbl = _ui_val(ui, "labels", "other_language", default=def_other)
            active_stat_lbl = _ui_val(ui, "pages", "country", "active_stat", default=def_active_stat)
            passive_stat_lbl = _ui_val(ui, "pages", "country", "passive_stat", default=def_passive_stat)
            passive_heading_lbl = _ui_val(ui, "pages", "country", "passive_heading", default=def_passive_heading)
            passive_warn = _ui_val(ui, "pages", "country", "passive_warning", default=def_passive_warn)
            empty_msg = _ui_val(ui, "pages", "country", "empty_message", default=def_empty)
            notice_tpl = _ui_val(ui, "pages", "country", "auto_notice", default=def_notice)
            title = _country_name(c, lang)

            out_dir = dir_root / "self-hosted" / lang
            slug = c["slug"]
            for old_chunk in out_dir.glob(f"{slug}-*.md"):
                old_chunk.unlink()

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
            nav_line = " · ".join([
                f"[{back_lbl}]({back_path})",
                f"[{guide_lbl}]({guide_path})",
                f"[{other_lbl}](../{other_lang}/{slug}.md)",
            ])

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

                    all_letters_lbl = "Semua huruf" if lang == "id" else "All letters"
                    chunk_nav = " · ".join([
                        f"[{back_lbl}]({back_path})",
                        f"[{guide_lbl}]({guide_path})",
                        f"[{other_lbl}](../{other_lang}/{slug}-{key}.md)",
                        f"[{all_letters_lbl}]({slug}.md)",
                    ])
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

                if lang == "id":
                    idx_note = (
                        f"**{fmt_num(len(progs), lang, root=root)} program self-hosted** "
                        f"({fmt_num(n_active, lang, root=root)} {active_stat_lbl} · "
                        f"{fmt_num(n_passive, lang, root=root)} {passive_stat_lbl}), "
                        "dibagi per huruf agar setiap halaman mudah dibaca. "
                        "Kanal pasif tidak memberikan izin pengujian aktif; selalu baca kebijakan resmi."
                    )
                    idx_headers = ("Kelompok", "Total", "Aktif", "Pasif")
                else:
                    idx_note = (
                        f"**{fmt_num(len(progs), lang, root=root)} self-hosted programs** "
                        f"({fmt_num(n_active, lang, root=root)} {active_stat_lbl} · "
                        f"{fmt_num(n_passive, lang, root=root)} {passive_stat_lbl}), "
                        "split alphabetically to keep each page readable. "
                        "Passive channels do not grant active testing authorization; always read the official policy."
                    )
                    idx_headers = ("Bucket", "Total", "Active", "Passive")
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

    for lang, other in (("en", "id"), ("id", "en")):
        is_id = lang == "id"
        ui = i18n.load_ui(repo_root, lang)
        active_cs = sorted(
            (c for c in countries if c["country_code"] != "GLOBAL" and active_counts[c["country_code"]] > 0),
            key=lambda c: _country_name(c, lang).lower(),
        )
        passive_cs = sorted(
            (c for c in countries if c["country_code"] != "GLOBAL"
             and active_counts[c["country_code"]] == 0 and passive_counts[c["country_code"]] > 0),
            key=lambda c: _country_name(c, lang).lower(),
        )
        home = "../../../locales/id/README.md#browse-directory" if is_id else "../../../README.md#browse-directory"
        guide = "../../../locales/id/GUIDE.md" if is_id else "../../../GUIDE.md"
        title = _ui_val(
            ui, "pages", "country_index", "title",
            default="Program self-hosted per negara" if is_id else "Self-hosted programs by country",
        )
        back_lbl = _ui_val(ui, "labels", "back_to_home", default="Kembali ke Beranda" if is_id else "Back to Home")
        guide_lbl = _ui_val(ui, "labels", "guide", default="Panduan" if is_id else "Guide")
        other_lbl = _ui_val(ui, "labels", "other_language", default="English" if is_id else "Bahasa Indonesia")
        global_lbl = _ui_val(
            ui, "pages", "country_index", "global_link",
            default="Program Global & Lintas Negara" if is_id else "Global & Multi-Country Programs",
        )
        active_lbl = _ui_val(ui, "labels", "active", default="aktif" if is_id else "active")
        passive_lbl = _ui_val(ui, "labels", "passive", default="pasif" if is_id else "passive")
        active_heading = _ui_val(
            ui, "pages", "country_index", "active_heading",
            default="Negara dengan program aktif" if is_id else "Countries with active programs",
        )
        country_col = _ui_val(ui, "labels", "country_col", default="Negara" if is_id else "Country")
        active_col = _ui_val(ui, "labels", "active_col", default="Aktif" if is_id else "Active")
        passive_col = _ui_val(ui, "labels", "passive_col", default="Pasif" if is_id else "Passive")
        passive_heading_tpl = _ui_val(
            ui, "pages", "country_index", "passive_heading",
            default=(
                "Negara hanya kontak pasif ({count}): hanya kontak pelaporan"
                if is_id
                else "Passive-only countries ({count}): reporting contacts only"
            ),
        )
        passive_note = _ui_val(
            ui, "pages", "country_index", "passive_note",
            default=(
                "*Kontak ini hanya untuk pelaporan temuan yang terlihat secara pasif; bukan izin pengujian aktif.*"
                if is_id
                else "*Contact details for reporting passively observed issues only; never authorization for active testing.*"
            ),
        )
        passive_rep_col = _ui_val(
            ui, "labels", "passive_reporting_col",
            default="Kontak pasif" if is_id else "Passive reporting",
        )
        notice_line = _ui_val(
            ui, "pages", "country_index", "auto_notice",
            default=(
                "*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*"
                if is_id
                else "*Auto-generated from [`data/`](../../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*"
            ),
        )

        lines = [
            f"# {title}",
            "",
            f"[{back_lbl}]({home}) · [{guide_lbl}]({guide}) · [{other_lbl}](../{other}/README.md)",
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

    for lang in ("en", "id"):
        is_id = lang == "id"
        prefix = "../../" if is_id else ""
        ui = i18n.load_ui(root, lang)
        n = lambda v: fmt_num(v, lang, root=root)  # noqa: E731

        def R(key: str, en_def: str, id_def: str) -> str:
            return _ui_val(ui, "pages", "readme", key, default=id_def if is_id else en_def)

        tagline = R(
            "tagline",
            "An open dataset of vulnerability disclosure programs, bug bounties, and security reporting channels across {num_countries} countries and global platforms.",
            "Dataset terbuka program pengungkapan kerentanan (VDP), bug bounty, dan kanal pelaporan keamanan di {num_countries} negara serta platform global.",
        ).format(num_countries=n(stats["num_countries"]))

        guide_lbl = _ui_val(
            ui, "labels", "researcher_guide",
            default="Panduan Peneliti" if is_id else "Researcher Guide",
        )

        lines: list[str] = []
        if is_id:
            lines.extend(["<!-- Generated by scripts/build.py. Do not edit manually. -->", ""])
        lines.extend([
            '<div align="center">',
            f'  <img src="{prefix}assets/vdp-atlas.svg" alt="VDP Atlas" width="120" height="120" />',
            "  <h1>VDP Atlas</h1>",
            "</div>",
            "",
            tagline,
            "",
            "**English** · [Bahasa Indonesia](locales/id/README.md)" if not is_id else "[English](../../README.md) · **Bahasa Indonesia**",
            "",
            f"![Records](https://img.shields.io/badge/records-{stats['total_raw_records']}-2563eb) "
            f"![Countries](https://img.shields.io/badge/countries-{stats['num_countries']}-2563eb) "
            f"![Platforms](https://img.shields.io/badge/platforms-{stats['hosted_platform_count']}-7c3aed) {CIRCLECI_BADGE}",
            "",
            '<a id="browse-directory"></a>',
            "",
            "## " + R("directory_heading", "Directory", "Direktori"),
            "",
            f"| {R('table_dataset_col', 'Dataset', 'Dataset')} | {R('table_records_col', 'Records', 'Record')} |",
            "|---|---:|",
            f"| {R('row_self_active', 'Self-hosted active programs', 'Program aktif self-hosted')} | {n(stats['self_active'])} |",
            f"| {R('row_self_passive', 'Passive reporting channels', 'Kanal pelaporan pasif')} | {n(stats['self_passive'])} |",
            f"| {R('row_hosted', 'Platform-hosted programs', 'Program platform-hosted')} | {n(stats['hosted_total'])} |",
            f"| {R('row_external', 'External references', 'Referensi eksternal')} | {n(stats['external_total'])} |",
            f"| **{R('row_total', 'Total', 'Total')}** | **{n(stats['total_raw_records'])}** |",
            "",
            " · ".join([
                f"[{R('link_browse_by_country', 'Browse by Country', 'Indeks Negara')}]({prefix}directory/self-hosted/{lang}/README.md)",
                f"[{R('link_global_programs', 'Global Programs', 'Program Global')}]({prefix}directory/self-hosted/{lang}/global.md)",
                f"[{R('link_hosted_platforms', 'Hosted Platforms', 'Platform Hosted')}]({prefix}directory/platforms/README.md)",
                f"[{R('link_external_references', 'External References', 'Referensi Eksternal')}]({prefix}directory/platforms/README.md#external-directories-unverified-references)",
            ]),
            "",
            R(
                "counts_disclaimer",
                "Counts represent records, not unique organizations or authorized testing targets. Passive channels and external references do not grant testing authorization.",
                "Angka menunjukkan jumlah record, bukan organisasi unik atau target pengujian yang diizinkan. Kanal pasif dan referensi eksternal tidak memberikan izin pengujian.",
            ),
            "",
            '<a id="dataset"></a>',
            "",
            "## " + R("dataset_heading", "Dataset", "Dataset"),
            "",
            " · ".join([
                f"[{R('link_json_data', 'JSON data', 'Data JSON')}]({prefix}data/)",
                f"[{R('link_schema', 'Schema', 'Skema')}]({prefix}schema/)",
                f"[{R('link_export_docs', 'Export documentation', 'Dokumentasi ekspor')}]({prefix}data/README.md)",
            ]),
            "",
        ])
        if latest_sync:
            lines.extend([
                R(
                    "latest_platform_sync",
                    "Latest platform sync: `{date}`",
                    "Sinkronisasi platform terakhir: `{date}`",
                ).format(date=latest_sync),
                "",
            ])

        lines.extend([
            "## " + R("resources_heading", "Resources", "Sumber Daya"),
            "",
            " · ".join([
                f"[{guide_lbl}](GUIDE.md)",
                f"[Do-Not-Test]({prefix}{'directory/do-not-test.md' if not is_id else 'directory/do-not-test-id.md'})",
                f"[{R('link_contributing', 'Contributing', 'Kontribusi')}]({prefix}CONTRIBUTING.md)",
            ]),
            "",
            "> [!CAUTION]",
            "> " + R(
                "caution_body",
                "Being listed here does not grant permission to test. Always read the live official policy, stay within scope, and stop if in doubt.",
                "Tercantum di sini bukan berarti diizinkan untuk menguji. Selalu baca kebijakan resmi terkini, patuhi scope, dan berhenti jika ragu.",
            ),
            "",
            "## " + R("license_heading", "License", "Lisensi"),
            "",
            f"[![License: CC BY 4.0](https://licensebuttons.net/l/by/4.0/88x31.png)]({prefix}LICENSE)",
            "",
        ])
        out_path = root / "locales" / "id" / "README.md" if is_id else root / "README.md"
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

    stats = compute_stats(programs, platform_docs, countries)
    print(f"Built {len(countries)*2} country/global listings + do-not-test tables + READMEs: "
          f"{stats['self_total']} self-hosted, {stats['hosted_total']} platform-hosted, "
          f"{stats['external_total']} external references.")


if __name__ == "__main__":
    main()
