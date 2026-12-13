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
from render import esc_text, format_active_card, format_passive_line, icon, legend, render_self_entry  # noqa: E402,F401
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

    for fname, title, home_link, guide_link, disclaimer, groups, headers, summary_key, cname_key, notice in (
        (
            "do-not-test.md", "# Do-Not-Test & High-Risk Targets",
            "[Back to Home (EN)](../README.md)", "[Researcher Guide](../GUIDE.md)",
            f"> [!CAUTION]\n> **Do not perform active testing against any entity listed below.** Entries reflect explicit prohibitions, active security incidents, restrictive policies lacking safe harbor, or closed channels verified against public sources." + (f" (last reviewed **{last_checked}**)." if last_checked else "."),
            DNT_GROUPS_EN, "| Entity (Source) | Country | Reason |", "summary_en", "name_en", auto_notice_en,
        ),
        (
            "do-not-test-id.md", "# Daftar Do-Not-Test & Kebijakan Berisiko Tinggi",
            "[Kembali ke Beranda (ID)](../README-id.md)", "[Panduan Peneliti](../GUIDE-id.md)",
            f"> [!CAUTION]\n> **Jangan melakukan pengujian aktif terhadap entitas di bawah ini.** Daftar ini merangkum larangan pengujian eksplisit, insiden aktif, kebijakan restriktif tanpa *safe harbor*, atau kanal tertutup yang terverifikasi dari sumber publik." + (f" (peninjauan terakhir **{last_checked}**)." if last_checked else "."),
            DNT_GROUPS_ID, "| Entitas (Sumber) | Negara | Alasan |", "summary_id", "name_id", auto_notice_id,
        ),
    ):
        lines = [title, "", f"{home_link} · {guide_link}", "", disclaimer, ""]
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
        for lang, cats, back_lbl, back_path, guide_path, passive_warn, empty_msg, notice in (
            (
                "en", CATEGORIES_EN, "Back to Home", "../../../README.md", "../../../GUIDE.md",
                "> [!WARNING]\n> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.",
                "No programs or reporting channels currently listed.",
                "\n\n---\n*Auto-generated from [`data/`](../../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*\n",
            ),
            (
                "id", CATEGORIES_ID, "Kembali ke Beranda", "../../../README-id.md", "../../../GUIDE-id.md",
                "> [!WARNING]\n> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.",
                "Belum ada program atau kontak pelaporan yang tercatat.",
                "\n\n---\n*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*\n",
            ),
        ):
            title = c[f"name_{lang}"]
            by_cat = defaultdict(list)
            for p in progs:
                by_cat[p["category"]].append(p)
            n_passive = sum(1 for p in progs if p["program_type"] == "passive")
            n_active = len(progs) - n_passive

            out = [f"# {title}", ""]
            out.append(" · ".join([f"[{back_lbl}]({back_path})", f"[{'Guide' if lang=='en' else 'Panduan'}]({guide_path})"]))
            out.append("")
            stat_lbl = f"**{n_active} {'active VDPs/bounties' if lang=='en' else 'VDP & bounty aktif'}** · **{n_passive} {'passive channels' if lang=='en' else 'kontak pasif'}**"
            jumps = []
            for ck, clbl in cats:
                cnt = len(by_cat.get(ck, []))
                if cnt:
                    hdr = f"{clbl} ({cnt})"
                    jumps.append(f"[{clbl} ({cnt})](#{anchor_id(hdr)})")
            out.append(stat_lbl + (" · " + " · ".join(jumps) if jumps else ""))
            out.append("")
            if progs:
                out.extend([legend(lang, "../../../"), ""])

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
                    out.append(f"## {clbl} ({len(items)})")
                    out.append("")
                    for p in active_items:
                        out.append(render_self_entry(p, c["name_en"], is_global, lang, "../../../"))
                        out.append("")
                    if passive_items:
                        sub = (f"### Passive reporting channels ({len(passive_items)})" if lang == "en"
                               else f"### Kontak pelaporan pasif ({len(passive_items)})")
                        out.append(sub)
                        out.append("")
                        out.append(passive_warn)
                        out.append("")
                        for p in passive_items:
                            out.append(render_self_entry(p, c["name_en"], is_global, lang, "../../../"))
                        out.append("")

            (dir_root / "self-hosted" / lang / f"{c['slug']}.md").write_text("\n".join(out).rstrip() + notice, encoding="utf-8")


def _country_bullet(c: dict, stats: dict, lang: str) -> str:
    cc = c["country_code"]
    name_key = "name_id" if lang == "id" else "name_en"
    active = stats["by_country_active"].get(cc, 0)
    passive = stats["by_country_passive"].get(cc, 0)
    bits = []
    if active:
        bits.append(f"{fmt_num(active, lang)} {'aktif' if lang=='id' else 'active'}")
    if passive:
        bits.append(f"{fmt_num(passive, lang)} {'pasif' if lang=='id' else 'passive'}")
    suffix = f" · {' · '.join(bits)}" if bits else ""
    return f"- [{esc_text(c[name_key])}](directory/self-hosted/{lang}/{c['slug']}.md){suffix}"


def build_readmes(root: pathlib.Path, programs: list, countries: list, dnt: list, platform_docs: list | None = None) -> None:
    if platform_docs is None:
        platform_docs = load_platform_docs(root)
    stats = compute_stats(programs, platform_docs, countries)
    cmap = {c["country_code"]: c for c in countries}
    latest_sync = stats["latest_platform_sync"]

    featured = sorted(
        [p for p in programs if p.get("featured_beginner")],
        key=lambda x: clean_display_name(x["name"], cmap[x["country_code"]]["name_en"], x["country_code"] == "GLOBAL").lower(),
    )
    countries_with = [c for c in countries if stats["by_country_active"].get(c["country_code"], 0) + stats["by_country_passive"].get(c["country_code"], 0) > 0]
    countries_with.sort(key=lambda c: c["name_en"].lower())
    top_hubs = [c for c in sorted(countries_with, key=lambda c: (-stats["by_country_active"].get(c["country_code"], 0), c["name_en"].lower())) if c["country_code"] != "GLOBAL"][:5]
    global_c = cmap.get("GLOBAL")

    for lang in ("en", "id"):
        is_id = lang == "id"
        n = lambda v: fmt_num(v, lang)  # noqa: E731
        main_entries = stats["main_entries"]

        def T(en: str, id_: str) -> str:
            return id_ if is_id else en

        lines: list[str] = [
            '<div align="center">',
            "",
            "# VDP Atlas",
            "",
            "**" + T(
                f"Curated directory of Vulnerability Disclosure Programs (VDPs), public bug bounties, and official security contacts across {stats['num_countries']} countries and global platforms.",
                f"Direktori kurasi Vulnerability Disclosure Program (VDP), bug bounty publik, dan kontak keamanan resmi di {stats['num_countries']} negara serta platform global.",
            ) + "**",
            "",
            "**English** · [Bahasa Indonesia](README-id.md)" if not is_id else "[English](README.md) · **Bahasa Indonesia**",
            "",
            f"![Entries](https://img.shields.io/badge/entries-{main_entries}-2563eb) "
            f"![Countries](https://img.shields.io/badge/countries-{stats['num_countries']}-2563eb) "
            f"![Platforms](https://img.shields.io/badge/platforms-{stats['hosted_platform_count']}-7c3aed) {CIRCLECI_BADGE}",
            "",
            "</div>",
            "",
            "> [!WARNING]",
            "> " + T("**Always read the live official policy before touching any target.**",
                     "**Selalu baca kebijakan resmi di situs target sebelum menguji sistem apa pun.**"),
            "",
            f"[{'Researcher Guide' if not is_id else 'Panduan Peneliti'}]({'GUIDE.md' if not is_id else 'GUIDE-id.md'}) · "
            f"[Do-Not-Test]({'directory/do-not-test.md' if not is_id else 'directory/do-not-test-id.md'}) · "
            f"[{'Contributing' if not is_id else 'Kontribusi'}](CONTRIBUTING.md) · "
            f"[{'Dataset' if not is_id else 'Dataset'}](#dataset)",
            "",
            "## " + T("Browse Directory", "Jelajahi Direktori"),
            "",
        ]

        # --- Self-hosted (outer details, nested country list) ---
        self_body: list[str] = [
            f"- [{T('Global & Multi-Country Programs', 'Program Global & Lintas Negara')}](directory/self-hosted/{lang}/global.md)"
            f" · {n(stats['by_country_active'].get('GLOBAL', 0))} {T('active', 'aktif')} · {n(stats['by_country_passive'].get('GLOBAL', 0))} {T('passive', 'pasif')}",
            "",
            T("**Top hubs:** ", "**Sorotan:** ") + " · ".join(
                f"[{esc_text(c['name_id'] if is_id else c['name_en'])}](directory/self-hosted/{lang}/{c['slug']}.md)"
                for c in top_hubs if c["country_code"] != "GLOBAL"
            ),
            "",
        ]
        country_lines = [_country_bullet(c, stats, lang) for c in countries_with if c["country_code"] != "GLOBAL"]
        self_body.extend(_details(
            T(f"Browse by Country ({len(country_lines)})", f"Jelajahi per Negara ({len(country_lines)})"),
            country_lines,
        ))
        passive_note_en = f"Passive reporting channels ({n(stats['self_passive'])} of the self-hosted total) are marked with {icon('inbox')} on country pages: reporting only, no testing authorization."
        passive_note_id = f"Kontak pelaporan pasif ({n(stats['self_passive'])} dari total self-hosted) ditandai {icon('inbox', 'id')} di halaman negara: hanya pelaporan, tanpa izin pengujian."
        self_body.append(f"{icon('inbox')} {T(passive_note_en, passive_note_id)}")
        lines.extend(_details(
            T(f"Self-hosted Programs ({n(stats['self_total'])})", f"Program Self-hosted ({n(stats['self_total'])})"),
            self_body,
        ))

        # --- Platform-hosted ---
        plat_body: list[str] = [
            "> " + T(
                "Automated scraper listings from third-party platforms, unverified by VDP Atlas, and **not** counted as hand-verified self-hosted programs. Counts below are records, not unique organisations.",
                "Daftar hasil scraping otomatis dari platform pihak ketiga, belum diverifikasi VDP Atlas, dan **tidak** dihitung sebagai program self-hosted terverifikasi. Angka di bawah adalah jumlah record, bukan organisasi unik.",
            ),
            "",
        ]
        by_state = stats["hosted_by_state"]
        state_bits = " · ".join(
            f"{k.replace('_', '-')} {n(by_state[k])}" for k in ("open", "paused", "closed", "invite_only", "unknown") if by_state.get(k)
        )
        if state_bits:
            plat_body.extend([f"**{T('Submission state', 'Status pengajuan')}**: {state_bits}", ""])
        for doc in sorted([d for d in platform_docs if d["kind"] == "hosted"], key=lambda d: -len(d["entries"])):
            plat_body.append(f"- [{esc_text(doc['name'])}](directory/platforms/{doc['stem']}.md) · {n(len(doc['entries']))}")
        if stats["hosted_safe_harbor_stated"] or stats["hosted_safe_harbor_partial"]:
            plat_body.append("")
            plat_body.append(T(
                f"{icon('shield')} on platform pages means safe harbor *stated* ({n(stats['hosted_safe_harbor_stated'])}) or *partial* ({n(stats['hosted_safe_harbor_partial'])}) by the platform listing; never upgraded here to verified “explicit”.",
                f"{icon('shield', 'id')} di halaman platform berarti safe harbor *stated* ({n(stats['hosted_safe_harbor_stated'])}) atau *partial* ({n(stats['hosted_safe_harbor_partial'])}) menurut listing platform; tidak pernah dinaikkan di sini menjadi “explicit” terverifikasi.",
            ))
        lines.extend(_details(
            T(f"Platform-hosted Programs ({n(stats['hosted_total'])})", f"Program Platform-hosted ({n(stats['hosted_total'])})"),
            plat_body,
        ))

        # --- External directories ---
        ext_body = [
            "> [!WARNING]",
            "> " + T(
                "External references are **not hosted programs**, have **not been verified by VDP Atlas**, and are **not counted as active VDPs**. They may duplicate self-hosted records.",
                "Referensi eksternal **bukan** program yang dihosting platform, **belum** diverifikasi VDP Atlas, dan **tidak** dihitung sebagai VDP aktif. Dapat menumpuk dengan record self-hosted.",
            ),
            "",
        ]
        for doc in [d for d in platform_docs if d["kind"] == "external"]:
            ext_body.append(f"- [{esc_text(doc['name'])}](directory/platforms/{doc['stem']}.md) · {n(len(doc['entries']))} {T('references', 'referensi')}"
                            + (f" · {T('synced', 'sinkron')} `{doc['synced_at']}`" if doc.get("synced_at") else ""))
        lines.extend(_details(
            T(f"External Directories ({n(stats['external_total'])})", f"Direktori Eksternal ({n(stats['external_total'])})"),
            ext_body,
        ))

        # --- Beginner-friendly ---
        beg_body = [
            T(f"Programs with explicit written safe harbor, live-reviewed terms, and verified public recognition ({n(len(featured))}).",
              f"Program dengan safe harbor tertulis eksplisit, ketentuan yang telah diperiksa langsung, dan apresiasi publik terverifikasi ({n(len(featured))})."),
            "",
        ]
        for p in featured:
            cc = p["country_code"]
            cname = cmap[cc]["name_id"] if (is_id and cc != "GLOBAL") else cmap[cc]["name_en"]
            first_line = render_self_entry(p, cmap[cc]["name_en"], cc == "GLOBAL", lang).splitlines()[0]
            beg_body.append(f"{first_line} · [{esc_text(cname)}](directory/self-hosted/{lang}/{cmap[cc]['slug']}.md)")
        lines.extend(_details(
            T(f"Beginner-friendly Programs ({n(len(featured))})", f"Program Ramah Pemula ({n(len(featured))})"),
            beg_body,
        ))

        # --- Dataset & Statistics ---
        def row(label_en: str, label_id: str, value: int) -> str:
            return f"| {T(label_en, label_id)} | {n(value)} |"
        ds_body = [
            "| " + T("Dataset", "Dataset") + " | " + T("Records", "Record") + " |",
            "|---|---:|",
            row("Self-hosted active VDPs & bounties", "Self-hosted VDP & bounty aktif", stats["self_active"]),
            row("Self-hosted passive reporting channels", "Self-hosted kontak pelaporan pasif", stats["self_passive"]),
            row("Platform-hosted listings (unverified)", "Listing platform-hosted (belum diverifikasi)", stats["hosted_total"]),
            row("External directory references (unverified, counted separately)", "Referensi direktori eksternal (terpisah)", stats["external_total"]),
            row("**Main directory entries (self-hosted + platform-hosted)**", "**Total entri direktori utama (self-hosted + platform-hosted)**", stats["main_entries"]),
            row("Total raw records (main + external)", "Total record mentah (utama + eksternal)", stats["total_raw_records"]),
            row("Self-hosted with explicit safe harbor", "Self-hosted dengan safe harbor eksplisit", stats["self_explicit_safe_harbor"]),
            row("Do-Not-Test entries", "Entri Do-Not-Test", len(dnt)),
            "",
            T("Counts are records, not deduplicated unique organisations. Platform-hosted and external records may overlap self-hosted ones.",
              "Angka adalah jumlah record, bukan organisasi unik yang telah dideduplikasi. Record platform-hosted dan eksternal dapat tumpang tindih dengan self-hosted."),
            "",
            ("*" + T(f"Platform data last synced `{latest_sync}`.", f"Data platform terakhir disinkronkan `{latest_sync}`.") + "*") if latest_sync else "",
            "",
            T("Structured JSON in [`data/`](data/) is the single source of truth; all `directory/` pages and READMEs are auto-generated (`python3 scripts/build.py .`).",
              "JSON terstruktur di [`data/`](data/) adalah sumber kebenaran tunggal; seluruh halaman `directory/` dan README dibuat otomatis (`python3 scripts/build.py .`)."),
            "",
            "```bash",
            "python3 scripts/export.py                                 # self-hosted (default, unchanged)",
            "python3 scripts/export.py --source hosted               # platform-hosted listings only",
            "python3 scripts/export.py --source external             # external references only",
            "python3 scripts/export.py --source all                  # self-hosted + hosted + external (dataset field distinguishes them)",
            "```",
            "",
            T("`domains.txt` is only produced from self-hosted active programs; platform domains and external references are never exported as active targets.",
              "`domains.txt` hanya dihasilkan dari program aktif self-hosted; domain platform dan referensi eksternal tidak pernah diekspor sebagai target aktif."),
        ]
        ds_body = [b for b in ds_body if b != "" or True]
        lines.extend(_details(T("Dataset & Statistics", "Dataset & Statistik"), ds_body))
        # Stable anchor target for the nav link above.
        lines.extend(["<a id=\"dataset\"></a>", ""])

        # --- Researcher resources + safety + license (always visible) ---
        lines.extend([
            "## " + T("Researcher Resources", "Sumber Daya Peneliti"),
            "",
            f"- [{T('Researcher Guide & Safety Rules', 'Panduan Peneliti & Etika Pengujian')}]({'GUIDE.md' if not is_id else 'GUIDE-id.md'})",
            f"- [Do-Not-Test ({n(len(dnt))})]({'directory/do-not-test.md' if not is_id else 'directory/do-not-test-id.md'})",
            f"- [{T('Contributing: add or verify a program', 'Kontribusi: tambah atau verifikasi program')}](CONTRIBUTING.md)",
            "",
            "## " + T("Safety Notice", "Peringatan Keamanan"),
            "",
            "> [!CAUTION]",
            "> " + T(
                f"Listed here does not mean authorized to test. Read the live official policy, stay in scope, and stop if in doubt. Passive channels ({icon('inbox')}) and external references are reporting/discovery aids only.",
                f"Tercantum di sini bukan berarti diizinkan untuk menguji. Baca kebijakan resmi terkini, patuhi scope, dan berhenti jika ragu. Kanal pasif ({icon('inbox', 'id')}) dan referensi eksternal hanya alat pelaporan/penemuan.",
            ),
            "",
            "## " + T("License", "Lisensi"),
            "",
            f"[{T('Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)', 'Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)')}](LICENSE) "
            "[![CC BY-SA 4.0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/by-sa.svg)](https://creativecommons.org/licenses/by-sa/4.0/)",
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
