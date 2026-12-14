#!/usr/bin/env python3
"""Deterministic builder for VDP Atlas: directory listings and READMEs.

Shared loading (dataset.py), counting (stats.py) and rendering (render.py)
keep self-hosted, platform-hosted and external pages visually consistent.
"""
import pathlib
import re
import sys
from collections import defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from dataset import (  # noqa: E402,F401  (re-exported for backwards compat)
    clean_display_name,
    clean_note_prose,
    load_countries,
    load_do_not_test,
    load_platform_docs,
    load_self_hosted,
)
from render import (  # noqa: E402,F401
    alpha_anchor,
    alpha_nav,
    esc_text,
    format_active_card,
    format_passive_line,
    icon,
    legend,
    page_icons_self,
    render_self_entry,
)
from stats import compute_stats, fmt_num  # noqa: E402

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


def build_directory(root: pathlib.Path, programs: list, countries: list, dnt: list) -> None:
    dir_root = root / "directory"
    for sub in ("en", "id"):
        (dir_root / "self-hosted" / sub).mkdir(parents=True, exist_ok=True)

    cmap = {c["country_code"]: c for c in countries}
    by_country = defaultdict(list)
    for p in programs:
        by_country[p["country_code"]].append(p)

    auto_notice_en = "\n\n---\n*Auto-generated from [`data/`](../data/) and validated against primary sources. See [CONTRIBUTING.md](../CONTRIBUTING.md) to suggest updates.*\n"
    auto_notice_id = "\n\n---\n*Dibuat otomatis dari [`data/`](../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../CONTRIBUTING.md) untuk menyarankan pembaruan.*\n"
    last_checked = max((d.get("last_checked", "") for d in dnt), default="")

    for fname, title, home_link, guide_link, switch_link, disclaimer, groups, headers, summary_key, cname_key, notice in (
        (
            "do-not-test.md", "# Do-Not-Test & High-Risk Targets",
            "[Back to Home (EN)](../README.md)", "[Researcher Guide](../GUIDE.md)", "[Bahasa Indonesia](do-not-test-id.md)",
            f"> [!CAUTION]\n> **Do not perform active testing against any entity listed below.** Entries reflect explicit prohibitions, active security incidents, restrictive policies lacking safe harbor, or closed channels verified against public sources." + (f" (last reviewed **{last_checked}**)." if last_checked else "."),
            DNT_GROUPS_EN, "| Entity (Source) | Country | Reason |", "summary_en", "name_en", auto_notice_en,
        ),
        (
            "do-not-test-id.md", "# Daftar Do-Not-Test & Kebijakan Berisiko Tinggi",
            "[Kembali ke Beranda (ID)](../README-id.md)", "[Panduan Peneliti](../GUIDE-id.md)", "[English](do-not-test.md)",
            f"> [!CAUTION]\n> **Jangan melakukan pengujian aktif terhadap entitas di bawah ini.** Daftar ini merangkum larangan pengujian eksplisit, insiden aktif, kebijakan restriktif tanpa *safe harbor*, atau kanal tertutup yang terverifikasi dari sumber publik." + (f" (peninjauan terakhir **{last_checked}**)." if last_checked else "."),
            DNT_GROUPS_ID, "| Entitas (Sumber) | Negara | Alasan |", "summary_id", "name_id", auto_notice_id,
        ),
    ):
        lines = [title, "", f"{home_link} · {guide_link} · {switch_link}", "", disclaimer, ""]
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
                cname = cmap.get(d["country_code"], {}).get(cname_key, d["country_code"])
                lines.append(f"| [{esc_text(d['entity'])}]({d['source_url']}) | {esc_text(cname)} | {esc_text(d[summary_key])} |")
            lines.append("")
        (dir_root / fname).write_text("\n".join(lines).rstrip() + notice, encoding="utf-8")

    for c in countries:
        cc = c["country_code"]
        progs = by_country.get(cc, [])
        is_global = (cc == "GLOBAL")
        for lang, cats, back_lbl, back_path, guide_path, other_lang, other_lbl, passive_warn, empty_msg, notice in (
            (
                "en", CATEGORIES_EN, "Back to Home", "../../../README.md#browse-directory", "../../../GUIDE.md", "id", "Bahasa Indonesia",
                "> [!WARNING]\n> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.",
                "No programs or reporting channels currently listed.",
                "\n\n---\n*Auto-generated from [`data/`](../../../data/) and validated against primary sources. Full metadata: [`data/self-hosted/{cc}.json`](../../../data/self-hosted/{cc}.json). See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*\n",
            ),
            (
                "id", CATEGORIES_ID, "Kembali ke Beranda", "../../../README-id.md#browse-directory", "../../../GUIDE-id.md", "en", "English",
                "> [!WARNING]\n> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.",
                "Belum ada program atau kontak pelaporan yang tercatat.",
                "\n\n---\n*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Metadata lengkap: [`data/self-hosted/{cc}.json`](../../../data/self-hosted/{cc}.json). Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*\n",
            ),
        ):
            title = c[f"name_{lang}"]
            by_cat = defaultdict(list)
            for p in progs:
                by_cat[p["category"]].append(p)
            n_passive = sum(1 for p in progs if p["program_type"] == "passive")
            n_active = len(progs) - n_passive

            out = [f"# {title}", ""]
            out.append(" · ".join([
                f"[{back_lbl}]({back_path})",
                f"[{'Guide' if lang=='en' else 'Panduan'}]({guide_path})",
                f"[{other_lbl}](../{other_lang}/{c['slug']}.md)",
            ]))
            out.append("")
            stat_lbl = (
                f"**{fmt_num(n_active, lang)} {'active VDPs/bounties' if lang=='en' else 'VDP & bounty aktif'}** · "
                f"**{fmt_num(n_passive, lang)} {'passive reporting channels' if lang=='en' else 'kontak pelaporan pasif'}**"
            )
            jumps = []
            for ck, clbl in cats:
                cnt = len(by_cat.get(ck, []))
                if cnt:
                    hdr = f"{clbl} ({cnt})"
                    jumps.append(f"[{clbl} ({fmt_num(cnt, lang)})](#{anchor_id(hdr)})")
            out.append(stat_lbl + (" · " + " · ".join(jumps) if jumps else ""))
            out.append("")
            if progs:
                # Legend lists only icons this page's entries actually use.
                lg = legend(lang, "../../../", page_icons_self(progs))
                if lg:
                    out.extend([lg, ""])
            if not progs:
                out.append(empty_msg)
            else:
                for ck, clbl in cats:
                    items = by_cat.get(ck, [])
                    if not items:
                        continue
                    items.sort(key=lambda x: clean_display_name(x["name"], c["name_en"], is_global).lower())
                    active_items = [p for p in items if p["program_type"] == "active"]
                    passive_items = [p for p in items if p["program_type"] == "passive"]
                    out.append(f"## {clbl} ({fmt_num(len(items), lang)})")
                    out.append("")
                    for p in active_items:
                        out.append(render_self_entry(p, c["name_en"], is_global, lang, "../../../"))
                    if passive_items:
                        sub = (f"### Passive reporting channels ({fmt_num(len(passive_items), lang)})" if lang == "en"
                               else f"### Kontak pelaporan pasif ({fmt_num(len(passive_items), lang)})")
                        out.append(sub)
                        out.append("")
                        out.append(passive_warn)
                        out.append("")
                        for p in passive_items:
                            out.append(render_self_entry(p, c["name_en"], is_global, lang, "../../../"))

            rendered_notice = notice.replace("{cc}", cc.lower())
            (dir_root / "self-hosted" / lang / f"{c['slug']}.md").write_text("\n".join(out).rstrip() + rendered_notice, encoding="utf-8")

    build_country_indexes(dir_root, programs, countries)


def build_country_indexes(dir_root: pathlib.Path, programs: list, countries: list) -> None:
    """Per-language country index pages (tables: counts are compared here).

    Countries with at least one active program and passive-only countries
    are listed separately, each sorted by the localized country name.
    """
    active_counts: defaultdict = defaultdict(int)
    passive_counts: defaultdict = defaultdict(int)
    for p in programs:
        if p["program_type"] == "passive":
            passive_counts[p["country_code"]] += 1
        else:
            active_counts[p["country_code"]] += 1

    for lang, other in (("en", "id"), ("id", "en")):
        is_id = lang == "id"
        name_key = "name_id" if is_id else "name_en"
        active_cs = sorted(
            (c for c in countries if c["country_code"] != "GLOBAL" and active_counts[c["country_code"]] > 0),
            key=lambda c: c[name_key].lower(),
        )
        passive_cs = sorted(
            (c for c in countries if c["country_code"] != "GLOBAL"
             and active_counts[c["country_code"]] == 0 and passive_counts[c["country_code"]] > 0),
            key=lambda c: c[name_key].lower(),
        )
        home = "../../../README-id.md#browse-directory" if is_id else "../../../README.md#browse-directory"
        guide = "../../../GUIDE-id.md" if is_id else "../../../GUIDE.md"
        other_lbl = "English" if is_id else "Bahasa Indonesia"
        lines = [
            "# " + ("Program self-hosted per negara" if is_id else "Self-hosted programs by country"),
            "",
            f"[{'Kembali ke Beranda' if is_id else 'Back to Home'}]({home}) · "
            f"[{'Panduan' if is_id else 'Guide'}]({guide}) · [{other_lbl}](../{other}/README.md)",
            "",
            f"- [{('Program Global & Lintas Negara' if is_id else 'Global & Multi-Country Programs')}](global.md)"
            f" · {fmt_num(active_counts['GLOBAL'], lang)} {'aktif' if is_id else 'active'}"
            f" · {fmt_num(passive_counts['GLOBAL'], lang)} {'pasif' if is_id else 'passive'}",
            "",
            "## " + (f"Negara dengan program aktif ({fmt_num(len(active_cs), lang)})" if is_id
                      else f"Countries with active programs ({fmt_num(len(active_cs), lang)})"),
            "",
            "| " + ("Negara" if is_id else "Country") + " | " + ("Aktif" if is_id else "Active") + " | " + ("Pasif" if is_id else "Passive") + " |",
            "|---|---:|---:|",
        ]
        for c in active_cs:
            lines.append(
                f"| [{esc_text(c[name_key])}]({c['slug']}.md) | {fmt_num(active_counts[c['country_code']], lang)} | {fmt_num(passive_counts[c['country_code']], lang)} |"
            )
        lines.extend([
            "",
            "## " + (f"Negara hanya kontak pasif ({fmt_num(len(passive_cs), lang)}): hanya kontak pelaporan"
                     if is_id else f"Passive-only countries ({fmt_num(len(passive_cs), lang)}): reporting contacts only"),
            "",
            ("*Kontak ini hanya untuk pelaporan temuan yang terlihat secara pasif; bukan izin pengujian aktif.*"
             if is_id else
             "*Contact details for reporting passively observed issues only; never authorization for active testing.*"),
            "",
            "| " + ("Negara" if is_id else "Country") + " | " + ("Kontak pasif" if is_id else "Passive reporting") + " |",
            "|---|---:|",
        ])
        for c in passive_cs:
            lines.append(
                f"| [{esc_text(c[name_key])}]({c['slug']}.md) | {fmt_num(passive_counts[c['country_code']], lang)} |"
            )
        notice = ("\n\n---\n*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*\n"
                  if is_id else
                  "\n\n---\n*Auto-generated from [`data/`](../../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*\n")
        (dir_root / "self-hosted" / lang / "README.md").write_text("\n".join(lines).rstrip() + notice, encoding="utf-8")


def build_readmes(root: pathlib.Path, programs: list, countries: list, dnt: list, platform_docs: list | None = None) -> None:
    if platform_docs is None:
        platform_docs = load_platform_docs(root)
    stats = compute_stats(programs, platform_docs, countries)
    latest_sync = stats["latest_platform_sync"]

    active_country_count = sum(1 for c in countries if c["country_code"] != "GLOBAL" and stats["by_country_active"].get(c["country_code"], 0) > 0)
    passive_country_count = sum(1 for c in countries if c["country_code"] != "GLOBAL" and stats["by_country_active"].get(c["country_code"], 0) == 0 and stats["by_country_passive"].get(c["country_code"], 0) > 0)

    for lang in ("en", "id"):
        is_id = lang == "id"
        n = lambda v: fmt_num(v, lang)  # noqa: E731

        def T(en: str, id_: str) -> str:
            return id_ if is_id else en

        lines: list[str] = [
            "# VDP Atlas",
            "",
            T(
                f"An open dataset of vulnerability disclosure programs, bug bounties, and security reporting channels across {n(stats['num_countries'])} countries and global platforms.",
                f"Dataset terbuka program pengungkapan kerentanan (VDP), bug bounty, dan kanal pelaporan keamanan di {n(stats['num_countries'])} negara serta platform global.",
            ),
            "",
            "**English** · [Bahasa Indonesia](README-id.md)" if not is_id else "[English](README.md) · **Bahasa Indonesia**",
            "",
            f"![Records](https://img.shields.io/badge/records-{stats['total_raw_records']}-2563eb) "
            f"![Countries](https://img.shields.io/badge/countries-{stats['num_countries']}-2563eb) "
            f"![Platforms](https://img.shields.io/badge/platforms-{stats['hosted_platform_count']}-7c3aed) {CIRCLECI_BADGE}",
            "",
            '<a id="browse-directory"></a>',
            "",
            "## " + T("Directory", "Direktori"),
            "",
            "| " + T("Dataset", "Dataset") + " | " + T("Records", "Record") + " |",
            "|---|---:|",
            f"| {T('Self-hosted active programs', 'Program aktif self-hosted')} | {n(stats['self_active'])} |",
            f"| {T('Passive reporting channels', 'Kanal pelaporan pasif')} | {n(stats['self_passive'])} |",
            f"| {T('Platform-hosted programs', 'Program platform-hosted')} | {n(stats['hosted_total'])} |",
            f"| {T('External references', 'Referensi eksternal')} | {n(stats['external_total'])} |",
            f"| **{T('Total', 'Total')}** | **{n(stats['total_raw_records'])}** |",
            "",
            " · ".join([
                f"[{T('Browse by Country', 'Indeks Negara')}](directory/self-hosted/{lang}/README.md)",
                f"[{T('Global Programs', 'Program Global')}](directory/self-hosted/{lang}/global.md)",
                f"[{T('Hosted Platforms', 'Platform Hosted')}](directory/platforms/README.md)",
                f"[{T('External References', 'Referensi Eksternal')}](directory/platforms/README.md#external-directories-unverified-references)",
            ]),
            "",
            T(
                "Counts represent records, not unique organizations or authorized testing targets. Passive channels and external references do not grant testing authorization.",
                "Angka menunjukkan jumlah record, bukan organisasi unik atau target pengujian yang diizinkan. Kanal pasif dan referensi eksternal tidak memberikan izin pengujian.",
            ),
            "",
            '<a id="dataset"></a>',
            "",
            "## " + T("Dataset", "Dataset"),
            "",
            " · ".join([
                f"[{T('JSON data', 'Data JSON')}](data/)",
                f"[{T('Schema', 'Skema')}](schema/)",
                f"[{T('Export documentation', 'Dokumentasi ekspor')}](data/README.md)",
            ]),
            "",
        ]
        if latest_sync:
            lines.extend([
                T(f"Latest platform sync: `{latest_sync}`", f"Sinkronisasi platform terakhir: `{latest_sync}`"),
                "",
            ])

        lines.extend([
            "## " + T("Resources", "Sumber Daya"),
            "",
            " · ".join([
                f"[{T('Researcher Guide', 'Panduan Peneliti')}]({'GUIDE.md' if not is_id else 'GUIDE-id.md'})",
                f"[Do-Not-Test]({'directory/do-not-test.md' if not is_id else 'directory/do-not-test-id.md'})",
                f"[{T('Contributing', 'Kontribusi')}](CONTRIBUTING.md)",
            ]),
            "",
            "> [!CAUTION]",
            "> " + T(
                "Being listed here does not grant permission to test. Always read the live official policy, stay within scope, and stop if in doubt.",
                "Tercantum di sini bukan berarti diizinkan untuk menguji. Selalu baca kebijakan resmi terkini, patuhi scope, dan berhenti jika ragu.",
            ),
            "",
            "## " + T("License", "Lisensi"),
            "",
            "[CC BY-SA 4.0](LICENSE)",
            "",
        ])
        fname = "README-id.md" if is_id else "README.md"
        (root / fname).write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(".")
    programs = load_self_hosted(root)
    countries = load_countries(root)
    dnt = load_do_not_test(root)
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
