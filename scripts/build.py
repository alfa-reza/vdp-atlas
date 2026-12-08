#!/usr/bin/env python3
"""Deterministic builder for Worldwide VDP: compiles SQLite, human-scannable directory listings, and READMEs."""
import json
import pathlib
import re
import sqlite3
import sys
from collections import defaultdict
from urllib.parse import urlparse

CATEGORIES_EN = [
    ("national_government", "National government"),
    ("subnational_government", "Subnational governments"),
    ("company", "Companies & platforms"),
    ("university", "Universities & institutions"),
    ("open_source", "Open-source & infrastructure"),
    ("passive_channel", "Passive reporting channels"),
]

CATEGORIES_ID = [
    ("national_government", "Pemerintah pusat"),
    ("subnational_government", "Pemerintah daerah"),
    ("company", "Perusahaan & platform"),
    ("university", "Universitas & institusi"),
    ("open_source", "Open-source & infrastruktur"),
    ("passive_channel", "Kontak pelaporan pasif"),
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

SH_LABEL = {
    "en": {"explicit": "Explicit", "partial": "Partial", "none": "None", "unknown": "Unknown"},
    "id": {"explicit": "Eksplisit", "partial": "Parsial", "none": "Tidak ada", "unknown": "Belum diketahui"},
}

RECOG_LABEL = {
    "en": {
        "hall_of_fame": "Hall of Fame", "thanks": "Thank-you credit", "letter": "Letter",
        "certificate": "Certificate", "cve": "CVE credit", "leaderboard": "Leaderboard",
        "swag": "Swag", "discretionary": "Discretionary", "none": "None", "unknown": "Unknown",
    },
    "id": {
        "hall_of_fame": "Hall of Fame", "thanks": "Ucapan terima kasih", "letter": "Surat apresiasi",
        "certificate": "Sertifikat", "cve": "Kredit CVE", "leaderboard": "Papan peringkat",
        "swag": "Suvenir", "discretionary": "Opsional", "none": "Tidak ada", "unknown": "Belum diketahui",
    },
}

REWARD_LABEL = {
    "en": {"paid": "Paid bounty", "token": "Swag / points", "discretionary": "Discretionary reward", "none": "None", "unknown": "Unknown"},
    "id": {"paid": "Berbayar", "token": "Suvenir / poin", "discretionary": "Imbalan opsional", "none": "Tidak ada", "unknown": "Belum diketahui"},
}


def fmt_num(n: int, lang: str) -> str:
    s = f"{n:,}"
    return s.replace(",", ".") if lang == "id" else s


def clean_display_name(name: str, country_en: str, is_global: bool) -> str:
    n = name.strip()
    if not is_global:
        # Strip redundant country/region prefix when already inside that country's file
        prefixes = [
            f"{country_en}; ", f"{country_en}: ",
            "USA; ", "UK; ", "UAE ", "Australia; ",
        ]
        for pref in prefixes:
            if n.startswith(pref):
                rest = n[len(pref):].strip()
                if len(rest) >= 3:
                    n = rest
                    break
    if "; " in n:
        parts = [x.strip() for x in n.split(";", 1)]
        if parts[1].lower() in ("platform vdp", "host programs", "security", "cvd"):
            n = f"{parts[0]} ({parts[1]})"
        else:
            n = f"{parts[0]} - {parts[1]}"
    return n


def _starts_with_identifier(tail: str) -> bool:
    """Return True if tail starts with a lowercase domain, filename, URL, or email."""
    return bool(re.match(
        r"^(?:https?://|[a-z0-9-]+(?:\.[a-z0-9-]+)+(?=$|[/\s,;.)])|[a-z0-9._+-]+@[a-z0-9.-]+)",
        tail,
    ))


def clean_note_prose(note: str, contact_email: str | None, lang: str) -> str:
    if not note:
        return ""
    s = note.strip()
    # Remove duplicate standalone email already shown as contact
    if contact_email and contact_email.lower() in s.lower():
        em = re.escape(contact_email)
        s = re.sub(rf"\s*[;,]\s*{em}(?:\s*\(PGP[^)]*\))?(?=$|[;,.])", "", s, flags=re.I)
        s = re.sub(rf"^{em}[;,\s]*", "", s, flags=re.I)
        s = re.sub(rf"(?<=\.\s){em}\s*[;,]\s*", "", s, flags=re.I)
    # Strip internal scraper/debug artifacts cleanly without mangling mid-sentence phrases
    noise_pats = [
        r";?\s*platform URL verify-live \([^)]+\)",
        r";?\s*URL platform verify-live \([^)]+\)",
        r";?\s*official page returned HTTP \d+ during [^;]+",
        r";?\s*returned \d+ to automated fetch[^;]*",
        r";?\s*returned HTTP \d+[^;]*",
        r";?\s*returned \d+[^;]*",
        r";?\s*accordion text[^;]*",
        r";?\s*Demoted to passive:[^;]*",
        r";?\s*Diturunkan ke pasif:[^;]*",
        r";?\s*lowest competition in the US wave[^;]*",
        r"(?:^|(?<=[;.]))\s*(?:re-check live|check live|verify-live)(?=$|[;,.])",
        r"(?:^|(?<=[;.]))\s*(?:passive-findings channel|passive findings channel|kanal temuan pasif|saluran temuan pasif)(?=$|[;,.])",
        r"(?:^|(?<=[;.]))\s*(?:no recognition promised|tanpa pengakuan yang dijanjikan)(?=$|[;,.])",
    ]
    for pat in noise_pats:
        s = re.sub(pat, "", s, flags=re.I)
    s = re.sub(r"\.\s*[;,]+\s*", ". ", s)
    s = re.sub(r"(?:\s*[;,]\s*){2,}", "; ", s)
    s = re.sub(r"((?:Open to international researchers|Terbuka untuk peneliti internasional)\.)(?=[A-Za-z0-9])", r"\1 ", s)
    s = re.sub(r"\s{2,}", " ", s).strip(" ;,.")

    # Capitalize lowercase sentence starts after ". " without breaking domains, emails, or abbreviations
    abbrev_before = {"incl", "e.g", "i.e", "etc", "vs", "art", "no", "approx", "al", "dr", "mr", "ms", "st", "fig", "sec"}

    def cap_after_period(match: re.Match) -> str:
        dot_pos = match.start(1)
        before = s[:dot_pos]
        prev_word = re.search(r"([A-Za-z.]+)$", before)
        if prev_word and prev_word.group(1).lower() in abbrev_before:
            return match.group(0)
        if _starts_with_identifier(s[match.start(2):]):
            return match.group(0)
        return match.group(1) + match.group(2).upper()

    s = re.sub(r"(\.\s+)([a-z])", cap_after_period, s)

    if s and s[0].islower() and not _starts_with_identifier(s):
        s = s[0].upper() + s[1:]
    if s and not s.endswith((".", "!", "?", ")", '"')):
        s += "."
    return s


def anchor_id(text: str) -> str:
    a = text.lower()
    a = re.sub(r"[^\w\s-]", "", a).strip()
    return re.sub(r"\s", "-", a)


def build_sqlite(data_dir: pathlib.Path, out_path: pathlib.Path, programs: list, countries: list, dnt: list) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists():
        out_path.unlink()
    conn = sqlite3.connect(str(out_path))
    cur = conn.cursor()

    cur.executescript("""
    CREATE TABLE countries (
        country_code TEXT PRIMARY KEY,
        slug TEXT NOT NULL,
        name_en TEXT NOT NULL,
        name_id TEXT NOT NULL
    );

    CREATE TABLE programs (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        country_code TEXT NOT NULL REFERENCES countries(country_code),
        category TEXT NOT NULL,
        official_url TEXT,
        policy_url TEXT,
        contact_url TEXT,
        contact_email TEXT,
        securitytxt_url TEXT,
        pgp_key_url TEXT,
        hall_of_fame_url TEXT,
        domains_json TEXT NOT NULL,
        channels_json TEXT NOT NULL,
        safe_harbor TEXT NOT NULL,
        safe_harbor_evidence TEXT,
        recognition_json TEXT NOT NULL,
        reward TEXT NOT NULL,
        reward_details_en TEXT,
        reward_details_id TEXT,
        languages_json TEXT NOT NULL,
        restriction_type TEXT,
        restriction_en TEXT,
        restriction_id TEXT,
        verification_status TEXT NOT NULL,
        last_checked TEXT NOT NULL,
        source TEXT NOT NULL,
        featured_beginner INTEGER NOT NULL,
        notes_en TEXT NOT NULL,
        notes_id TEXT NOT NULL
    );

    CREATE TABLE do_not_test (
        id TEXT PRIMARY KEY,
        entity TEXT NOT NULL,
        country_code TEXT NOT NULL REFERENCES countries(country_code),
        category TEXT NOT NULL,
        summary_en TEXT NOT NULL,
        summary_id TEXT NOT NULL,
        source_url TEXT NOT NULL,
        last_checked TEXT NOT NULL
    );

    CREATE INDEX idx_programs_country ON programs(country_code);
    CREATE INDEX idx_programs_safe_harbor ON programs(safe_harbor);
    CREATE INDEX idx_programs_verification ON programs(verification_status);
    CREATE INDEX idx_programs_source ON programs(source);
    CREATE INDEX idx_programs_featured ON programs(featured_beginner);
    CREATE INDEX idx_dnt_country ON do_not_test(country_code);
    """)

    for c in countries:
        cur.execute(
            "INSERT INTO countries (country_code, slug, name_en, name_id) VALUES (?, ?, ?, ?)",
            (c["country_code"], c["slug"], c["name_en"], c["name_id"]),
        )

    for p in programs:
        rdet = p.get("reward_details") or {}
        restr = p.get("restriction") or {}
        cur.execute(
            """INSERT INTO programs VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
            )""",
            (
                p["id"], p["name"], p["country_code"], p["category"],
                p["official_url"], p.get("policy_url"), p.get("contact_url"), p.get("contact_email"),
                p.get("securitytxt_url"), p.get("pgp_key_url"), p.get("hall_of_fame_url"),
                json.dumps(p.get("domains", []), ensure_ascii=False),
                json.dumps(p["channels"], ensure_ascii=False),
                p["safe_harbor"], p.get("safe_harbor_evidence"),
                json.dumps(p["recognition"], ensure_ascii=False),
                p["reward"], rdet.get("en"), rdet.get("id"),
                json.dumps(p["languages"], ensure_ascii=False),
                restr.get("type"), restr.get("en"), restr.get("id"),
                p["verification"]["status"], p["verification"]["last_checked"],
                p["source"], 1 if p.get("featured_beginner") else 0,
                p["notes"]["en"], p["notes"]["id"],
            ),
        )

    for d in dnt:
        cur.execute(
            "INSERT INTO do_not_test VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (d["id"], d["entity"], d["country_code"], d["category"], d["summary_en"], d["summary_id"], d["source_url"], d["last_checked"]),
        )

    conn.commit()
    conn.close()


def format_human_recog(rec_list: list, lang: str) -> str:
    r = [RECOG_LABEL[lang].get(x, x) for x in rec_list if x not in ("none", "unknown")]
    return ", ".join(r)


def format_active_card(p: dict, country_en: str, is_global: bool, lang: str) -> str:
    is_id = (lang == "id")
    dname = clean_display_name(p["name"], country_en, is_global)
    url = p.get("official_url")
    title = f"[**{dname}**]({url})" if url else f"**{dname}**"

    pills = []
    if p.get("contact_email"):
        pills.append(f"`{p['contact_email']}`")
    sh_str = SH_LABEL[lang].get(p["safe_harbor"], p["safe_harbor"])
    pills.append(f"**Safe harbor:** {sh_str}")

    rec_str = format_human_recog(p["recognition"], lang)
    if rec_str:
        lbl = "Pengakuan" if is_id else "Recognition"
        pills.append(f"**{lbl}:** {rec_str}")

    if p["reward"] not in ("none", "unknown"):
        r_lbl = REWARD_LABEL[lang].get(p["reward"], p["reward"])
        rdet = (p.get("reward_details") or {}).get(lang)
        rew_prefix = "Imbalan" if is_id else "Reward"
        pills.append(f"**{rew_prefix}:** {r_lbl}" + (f" ({rdet})" if rdet else ""))

    langs = [x for x in p["languages"] if x != "unknown"]
    if langs:
        pills.append("/".join(langs))

    if p["verification"]["status"] == "needs_live_check":
        pills.append("*(Perlu cek langsung)*" if is_id else "*(Needs live check)*")

    line1 = "- " + " · ".join([title] + pills)
    note = clean_note_prose(p["notes"][lang], p.get("contact_email"), lang)
    restr_line = ""
    if p.get("restriction"):
        rl = "Batasan" if is_id else "Restriction"
        if note and not note.endswith((".", "!", "?")):
            note += "."
        restr_line = f" **{rl}:** {p['restriction'][lang]}."

    lines = [line1]
    if note or restr_line:
        lines.append(f"  {(note + restr_line).strip()}")

    # Extra policy details fold (actual safe harbor quote, HoF URL, extra form URL)
    extras = []
    ev = p.get("safe_harbor_evidence") or ""
    has_real_sh = ev and p["safe_harbor"] in ("explicit", "partial") and "without explicit" not in ev.lower()
    if has_real_sh:
        ql = "Kutipan safe harbor" if is_id else "Safe harbor quote"
        extras.append(f"  - **{ql}:** \"{ev}\"")
    if p.get("hall_of_fame_url"):
        hl = "Tautan Hall of Fame" if is_id else "Hall of Fame link"
        extras.append(f"  - **{hl}:** {p['hall_of_fame_url']}")
    if p.get("contact_url") and p["contact_url"] != url:
        cl = "Formulir laporan" if is_id else "Submission URL"
        extras.append(f"  - **{cl}:** {p['contact_url']}")

    if extras:
        # Determine summary title accurately based on what's inside
        if has_real_sh and not p.get("hall_of_fame_url") and not (p.get("contact_url") and p["contact_url"] != url):
            sum_lbl = "Kutipan safe harbor" if is_id else "Safe harbor quote"
        else:
            sum_lbl = "Tautan kebijakan" if is_id else "Policy links"
        lines.append(f"  <details><summary>{sum_lbl}</summary>")
        lines.append("")
        lines.extend(extras)
        lines.append("")
        lines.append("  </details>")

    return "\n".join(lines)


def format_passive_line(p: dict, country_en: str, is_global: bool, lang: str) -> str:
    is_id = (lang == "id")
    dname = clean_display_name(p["name"], country_en, is_global)
    url = p.get("official_url")
    title = f"[**{dname}**]({url})" if url else f"**{dname}**"

    meta = []
    if p.get("contact_email"):
        meta.append(f"`{p['contact_email']}`")
    langs = [x for x in p["languages"] if x != "unknown"]
    if langs:
        meta.append("/".join(langs))
    if p["verification"]["status"] == "needs_live_check":
        meta.append("perlu cek langsung" if is_id else "needs live check")

    meta_str = f" ({', '.join(meta)})" if meta else ""
    note = clean_note_prose(p["notes"][lang], p.get("contact_email"), lang)
    if p.get("restriction"):
        rl = "Batasan" if is_id else "Restriction"
        if note and not note.endswith((".", "!", "?")):
            note += "."
        note = f"{note} **{rl}:** {p['restriction'][lang]}." if note else f"**{rl}:** {p['restriction'][lang]}."
    return f"- {title}{meta_str}" + (f" - {note}" if note else "")


def build_directory(root: pathlib.Path, programs: list, countries: list, dnt: list) -> None:
    dir_root = root / "directory"
    for sub in ("en", "id"):
        (dir_root / sub).mkdir(parents=True, exist_ok=True)

    cmap = {c["country_code"]: c for c in countries}
    by_country = defaultdict(list)
    for p in programs:
        by_country[p["country_code"]].append(p)

    def esc_cell(s: str) -> str:
        return s.replace("|", "\\|").replace("\n", " ").strip()

    # Do-Not-Test pages (grouped, 3 compact columns)
    auto_notice_en = "\n\n---\n*Auto-generated from [`data/`](../data/) and validated against primary sources. See [CONTRIBUTING.md](../CONTRIBUTING.md) to suggest updates.*\n"
    auto_notice_id = "\n\n---\n*Dibuat otomatis dari [`data/`](../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../CONTRIBUTING.md) untuk menyarankan pembaruan.*\n"

    for fname, title, home_link, guide_link, disclaimer, groups, headers, summary_key, cname_key, notice in (
        (
            "do-not-test.md",
            "# Do-Not-Test & High-Risk Targets",
            "[Back to Home (EN)](../README.md)",
            "[Researcher Guide](../GUIDE.md)",
            "> [!CAUTION]\n> **Do not perform active testing against any entity listed below.** Entries reflect explicit prohibitions, active security incidents, restrictive policies lacking safe harbor, or closed channels verified against public sources (last reviewed **2026-12-08**).",
            DNT_GROUPS_EN,
            "| Entity (Source) | Country | Reason |",
            "summary_en",
            "name_en",
            auto_notice_en,
        ),
        (
            "do-not-test-id.md",
            "# Daftar Do-Not-Test & Kebijakan Berisiko Tinggi",
            "[Kembali ke Beranda (ID)](../README-id.md)",
            "[Panduan Peneliti](../GUIDE-id.md)",
            "> [!CAUTION]\n> **Jangan melakukan pengujian aktif terhadap entitas di bawah ini.** Daftar ini merangkum larangan pengujian eksplisit, insiden aktif, kebijakan restriktif tanpa *safe harbor*, atau kanal tertutup yang terverifikasi dari sumber publik (peninjauan terakhir **2026-12-08**).",
            DNT_GROUPS_ID,
            "| Entitas (Sumber) | Negara | Alasan |",
            "summary_id",
            "name_id",
            auto_notice_id,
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
                lines.append(f"| [{esc_cell(d['entity'])}]({d['source_url']}) | {esc_cell(cname)} | {esc_cell(d[summary_key])} |")
            lines.append("")
        content_str = "\n".join(lines).rstrip() + notice
        (dir_root / fname).write_text(content_str, encoding="utf-8")

    # Country & Global pages
    for c in countries:
        cc = c["country_code"]
        progs = by_country.get(cc, [])
        is_global = (cc == "GLOBAL")
        for lang, cats, back_lbl, back_path, guide_path, legal_hdr, passive_warn, empty_msg, notice in (
            (
                "en", CATEGORIES_EN, "Back to Home", "../../README.md", "../../GUIDE.md",
                "## Legal Context",
                "> [!WARNING]\n> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.",
                "No programs or reporting channels currently listed.",
                "\n\n---\n*Auto-generated from [`data/`](../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../CONTRIBUTING.md) to suggest updates.*\n",
            ),
            (
                "id", CATEGORIES_ID, "Kembali ke Beranda", "../../README-id.md", "../../GUIDE-id.md",
                "## Konteks Hukum",
                "> [!WARNING]\n> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.",
                "Belum ada program atau kontak pelaporan yang tercatat.",
                "\n\n---\n*Dibuat otomatis dari [`data/`](../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../CONTRIBUTING.md) untuk menyarankan pembaruan.*\n",
            ),
        ):
            title = c[f"name_{lang}"]
            by_cat = defaultdict(list)
            for p in progs:
                by_cat[p["category"]].append(p)
            n_passive = len(by_cat.get("passive_channel", []))
            n_active = len(progs) - n_passive

            out = [f"# {title}", ""]
            nav_parts = [f"[{back_lbl}]({back_path})", f"[{'Guide' if lang=='en' else 'Panduan'}]({guide_path})"]
            out.append(" · ".join(nav_parts))
            out.append("")

            # Summary + quick jump links
            stat_lbl = f"**{n_active} {'active VDPs/bounties' if lang=='en' else 'VDP & bounty aktif'}** · **{n_passive} {'passive channels' if lang=='en' else 'kontak pasif'}**"
            jumps = []
            for ck, clbl in cats:
                cnt = len(by_cat.get(ck, []))
                if cnt:
                    hdr = f"{clbl} ({cnt})"
                    jumps.append(f"[{clbl} ({cnt})](#{anchor_id(hdr)})")
            out.append(stat_lbl + (" · " + " · ".join(jumps) if jumps else ""))
            out.append("")

            lns = c.get("legal_notes", [])
            if lns:
                out.append(legal_hdr)
                out.append("")
                out.append("> [!NOTE]")
                for ln in lns:
                    src_lbl = "Sumber resmi" if lang == "id" else "Primary source"
                    chk_lbl = "dicek" if lang == "id" else "checked"
                    out.append(f"> - **{ln['law_name']}:** {ln[f'summary_{lang}']} ([{src_lbl}]({ln['source_url']}), {chk_lbl} {ln['last_checked']})")
                out.append("")

            if not progs:
                out.append(empty_msg)
            else:
                for ck, clbl in cats:
                    items = by_cat.get(ck, [])
                    if not items:
                        continue
                    items.sort(key=lambda x: clean_display_name(x["name"], c["name_en"], is_global).lower())
                    out.append(f"## {clbl} ({len(items)})")
                    out.append("")
                    if ck == "passive_channel":
                        out.append(passive_warn)
                        out.append("")
                        for p in items:
                            out.append(format_passive_line(p, c["name_en"], is_global, lang))
                        out.append("")
                    else:
                        for p in items:
                            out.append(format_active_card(p, c["name_en"], is_global, lang))
                            out.append("")

            content_str = "\n".join(out).rstrip() + notice
            (dir_root / lang / f"{c['slug']}.md").write_text(content_str, encoding="utf-8")


def build_readmes(root: pathlib.Path, programs: list, countries: list, dnt: list) -> None:
    by_country_vdp = defaultdict(int)
    by_country_passive = defaultdict(int)
    featured = []
    for p in programs:
        if p["category"] == "passive_channel":
            by_country_passive[p["country_code"]] += 1
        else:
            by_country_vdp[p["country_code"]] += 1
        if p.get("featured_beginner"):
            featured.append(p)

    cmap = {c["country_code"]: c for c in countries}
    featured.sort(key=lambda x: clean_display_name(x["name"], cmap[x["country_code"]]["name_en"], x["country_code"] == "GLOBAL").lower())

    total = len(programs)
    total_vdp = sum(by_country_vdp.values())
    total_passive = sum(by_country_passive.values())
    num_countries = sum(1 for c in countries if c["country_code"] != "GLOBAL")
    cnt_ai = sum(1 for p in programs if p["verification"]["status"] == "ai_checked")
    cnt_live = sum(1 for p in programs if p["verification"]["status"] == "needs_live_check")
    cnt_explicit = sum(1 for p in programs if p["safe_harbor"] == "explicit")

    active_countries = [c for c in countries if c["country_code"] != "GLOBAL" and by_country_vdp[c["country_code"]] > 0]
    passive_countries = [c for c in countries if c["country_code"] != "GLOBAL" and by_country_vdp[c["country_code"]] == 0]
    top_hubs = sorted(active_countries, key=lambda c: (-by_country_vdp[c["country_code"]], c["name_en"].lower()))[:10]

    # English README
    en = [
        '<div align="center">',
        "",
        "# Worldwide VDP",
        "",
        f"**Curated directory of Vulnerability Disclosure Programs (VDPs), public bug bounties, and official security contacts across {num_countries} countries and global platforms.**",
        "",
        "**English** · [Bahasa Indonesia](README-id.md)",
        "",
        f"![Entries](https://img.shields.io/badge/entries-{total}-2563eb) "
        f"![Active VDPs](https://img.shields.io/badge/active_VDPs-{total_vdp}-16a34a) "
        f"![Explicit Safe Harbor](https://img.shields.io/badge/explicit_safe_harbor-{cnt_explicit}-0d9488) "
        "[![License: CC BY-SA 4.0](https://img.shields.io/badge/license-CC_BY--SA_4.0-lightgrey.svg)](LICENSE)",
        "",
        "</div>",
        "",
        "---",
        "",
        "> [!WARNING]",
        "> **Always read the live official policy before touching any target.**",
        "",
        "> [!NOTE]",
        f"> As of **2026-12-08**, this directory tracks **{fmt_num(total, 'en')} entries** (**{fmt_num(total_vdp, 'en')} active VDPs & bug bounties** and **{fmt_num(total_passive, 'en')} passive reporting channels**). Policy terms were reviewed via AI + QA audit across **{fmt_num(cnt_ai, 'en')}** entries, while **{fmt_num(cnt_live, 'en')}** still require direct browser verification; human review PRs are welcome.",
        "> **Single Source of Truth:** Structured JSON files in [`data/`](data/) are the single source of truth; all `directory/` pages and SQLite databases are auto-generated.",
        "",
        "## Quick Links",
        "",
        "| Purpose | Link |",
        "|---|---|",
        "| Learn what labels mean and safe testing rules | [Researcher Guide & Safety Rules](GUIDE.md) |",
        f"| Avoid prohibited, broken, or high-risk targets ({len(dnt)}) | [Do-Not-Test Warnings](directory/do-not-test.md) |",
        "| Browse global & open-source targets | [Global & Multi-Country Programs](directory/en/global.md) |",
        "| Contribute or verify a program via GitHub | [Contribute / Verify a Program](CONTRIBUTING.md) |",
        "| Download JSON / SQLite for scripts & websites | [Data & Automation](#dataset--automation) |",
        "",
        "## Beginner-Friendly Targets",
        "",
        f"All **{len(featured)} programs** below currently pass our stricter checks: **explicit written safe harbor**, **live-reviewed policy terms**, and **verified public recognition**.",
        "",
        "| Program | Country | Recognition | Language |",
        "|---|---|---|---|",
    ]
    for p in featured:
        cc = p["country_code"]
        cname = cmap[cc]["name_en"] if cc != "GLOBAL" else "Global"
        dname = clean_display_name(p["name"], cname, cc == "GLOBAL")
        rec = format_human_recog(p["recognition"], "en") or "Thank-you credit"
        langs = "/".join(x for x in p["languages"] if x != "unknown") or "-"
        en.append(f"| [**{dname}**]({p['official_url']}) | [{cname}](directory/en/{cmap[cc]['slug']}.md) | {rec} | {langs} |")

    en.extend([
        "",
        "## Browse by Country",
        "",
        "### Top Hubs",
        "",
        "| Country / Scope | Active VDPs & Bounties | Passive Channels |",
        "|---|---:|---:|",
        f"| [Global & Multi-Country Programs](directory/en/global.md) | {by_country_vdp['GLOBAL']} | {by_country_passive['GLOBAL']} |",
    ])
    for c in top_hubs:
        cc = c["country_code"]
        en.append(f"| [{c['name_en']}](directory/en/{c['slug']}.md) | {by_country_vdp[cc]} | {by_country_passive[cc]} |")

    en.extend([
        "",
        f"<details><summary><strong>All countries with active VDPs & bounties ({len(active_countries)})</strong></summary>",
        "",
        "| Country | Active VDPs & Bounties | Passive Channels |",
        "|---|---:|---:|",
    ])
    for c in sorted(active_countries, key=lambda x: x["name_en"].lower()):
        cc = c["country_code"]
        en.append(f"| [{c['name_en']}](directory/en/{c['slug']}.md) | {by_country_vdp[cc]} | {by_country_passive[cc]} |")
    en.extend([
        "",
        "</details>",
        "",
        f"<details><summary><strong>Countries with passive reporting channels only ({len(passive_countries)} - no testing authorization)</strong></summary>",
        "",
        "| Country | Passive Channels |",
        "|---|---:|",
    ])
    for c in sorted(passive_countries, key=lambda x: x["name_en"].lower()):
        cc = c["country_code"]
        en.append(f"| [{c['name_en']}](directory/en/{c['slug']}.md) | {by_country_passive[cc]} |")
    en.extend([
        "",
        "</details>",
        "",
        "---",
        "",
        "## Dataset & Automation",
        "",
        "The canonical dataset lives in structured JSON under [`data/`](data/), validated by [`schema/`](schema/) and compiled into [`dist/programs.sqlite`](dist/programs.sqlite) plus [`directory/`](directory/en/global.md):",
        "",
        "```bash",
        "python3 scripts/validate.py data",
        "python3 scripts/build.py .",
        "```",
        "",
        "## Contributing & License",
        "",
        "- See [CONTRIBUTING.md](CONTRIBUTING.md) to add or verify a program via GitHub Issues or Pull Requests.",
        "- Licensed under [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](LICENSE).",
    ])
    (root / "README.md").write_text("\n".join(en) + "\n", encoding="utf-8")

    # Indonesian README
    id_lines = [
        '<div align="center">',
        "",
        "# Worldwide VDP",
        "",
        f"**Direktori kurasi Vulnerability Disclosure Program (VDP), bug bounty publik, dan kontak keamanan resmi di {num_countries} negara serta platform global.**",
        "",
        "**Bahasa Indonesia** · [English](README.md)",
        "",
        f"![Total Entri](https://img.shields.io/badge/entri-{total}-2563eb) "
        f"![VDP Aktif](https://img.shields.io/badge/VDP_aktif-{total_vdp}-16a34a) "
        f"![Safe Harbor Eksplisit](https://img.shields.io/badge/safe_harbor_eksplisit-{cnt_explicit}-0d9488) "
        "[![Lisensi: CC BY-SA 4.0](https://img.shields.io/badge/lisensi-CC_BY--SA_4.0-lightgrey.svg)](LICENSE)",
        "",
        "</div>",
        "",
        "---",
        "",
        "> [!WARNING]",
        "> **Selalu baca kebijakan resmi di situs target sebelum menguji sistem apa pun.**",
        "",
        "> [!NOTE]",
        f"> Per **2026-12-08**, direktori ini menghimpun **{fmt_num(total, 'id')} entri** (**{fmt_num(total_vdp, 'id')} VDP & bug bounty aktif** dan **{fmt_num(total_passive, 'id')} kontak pelaporan pasif**). Sebanyak **{fmt_num(cnt_ai, 'id')}** entri telah diperiksa terhadap halaman resmi dengan audit AI + QA, sedangkan **{fmt_num(cnt_live, 'id')}** entri masih memerlukan pengecekan langsung di browser; PR verifikasi manusia sangat diterima.",
        "> **Sumber Kebenaran Tunggal:** Berkas JSON terstruktur di [`data/`](data/) adalah sumber kebenaran tunggal; seluruh halaman `directory/` dan database SQLite dihasilkan secara otomatis.",
        "",
        "## Navigasi Cepat",
        "",
        "| Kebutuhan | Tautan |",
        "|---|---|",
        f"| Mulai dari target aman di Indonesia | [Direktori Indonesia ({by_country_vdp['ID']} VDP, {by_country_passive['ID']} pasif)](directory/id/Indonesia.md) |",
        "| Pahami arti label & etika pengujian aman | [Panduan Peneliti & Etika Pengujian](GUIDE-id.md) |",
        f"| Hindari target terlarang atau berisiko tinggi ({len(dnt)}) | [Daftar Do-Not-Test](directory/do-not-test-id.md) |",
        "| Jelajahi target global & open-source | [Program Global & Lintas Negara](directory/id/global.md) |",
        "| Kontribusi atau verifikasi program via GitHub | [Kontribusi / Verifikasi Program](CONTRIBUTING.md) |",
        "| Unduh JSON / SQLite untuk skrip & web | [Dataset & Otomasi](#dataset--otomasi) |",
        "",
        "## Target Pilihan untuk Pemula",
        "",
        f"Seluruh **{len(featured)} program** di bawah ini memiliki **jaminan *safe harbor* tertulis**, halaman kebijakannya telah diperiksa saat audit QA, serta menawarkan **apresiasi publik yang terverifikasi**.",
        "",
        "| Program | Negara | Bentuk Apresiasi | Bahasa |",
        "|---|---|---|---|",
    ]
    for p in featured:
        cc = p["country_code"]
        cname = cmap[cc]["name_id"] if cc != "GLOBAL" else "Global"
        dname = clean_display_name(p["name"], cmap[cc]["name_en"], cc == "GLOBAL")
        rec = format_human_recog(p["recognition"], "id") or "Ucapan terima kasih"
        langs = "/".join(x for x in p["languages"] if x != "unknown") or "-"
        id_lines.append(f"| [**{dname}**]({p['official_url']}) | [{cname}](directory/id/{cmap[cc]['slug']}.md) | {rec} | {langs} |")

    id_lines.extend([
        "",
        "## Jelajahi per Negara",
        "",
        "### Sorotan Populer",
        "",
        "| Negara / Cakupan | VDP & Bounty Aktif | Kontak Pasif |",
        "|---|---:|---:|",
        f"| [Indonesia](directory/id/Indonesia.md) | {by_country_vdp['ID']} | {by_country_passive['ID']} |",
        f"| [Program Global & Lintas Negara](directory/id/global.md) | {by_country_vdp['GLOBAL']} | {by_country_passive['GLOBAL']} |",
    ])
    for c in top_hubs:
        cc = c["country_code"]
        if cc == "ID":
            continue
        id_lines.append(f"| [{c['name_id']}](directory/id/{c['slug']}.md) | {by_country_vdp[cc]} | {by_country_passive[cc]} |")

    id_lines.extend([
        "",
        f"<details><summary><strong>Semua negara dengan VDP & bounty aktif ({len(active_countries)})</strong></summary>",
        "",
        "| Negara | VDP & Bounty Aktif | Kontak Pasif |",
        "|---|---:|---:|",
    ])
    for c in sorted(active_countries, key=lambda x: x["name_id"].lower()):
        cc = c["country_code"]
        id_lines.append(f"| [{c['name_id']}](directory/id/{c['slug']}.md) | {by_country_vdp[cc]} | {by_country_passive[cc]} |")
    id_lines.extend([
        "",
        "</details>",
        "",
        f"<details><summary><strong>Negara yang baru memiliki kontak pelaporan pasif ({len(passive_countries)} - tanpa izin menguji)</strong></summary>",
        "",
        "| Negara | Kontak Pasif |",
        "|---|---:|",
    ])
    for c in sorted(passive_countries, key=lambda x: x["name_id"].lower()):
        cc = c["country_code"]
        id_lines.append(f"| [{c['name_id']}](directory/id/{c['slug']}.md) | {by_country_passive[cc]} |")
    id_lines.extend([
        "",
        "</details>",
        "",
        "---",
        "",
        "## Dataset & Otomasi",
        "",
        "Sumber utama dikelola dalam format JSON di [`data/`](data/), divalidasi oleh [`schema/`](schema/), lalu dikompilasi ke [`dist/programs.sqlite`](dist/programs.sqlite) serta direktori [`directory/`](directory/id/global.md):",
        "",
        "```bash",
        "python3 scripts/validate.py data",
        "python3 scripts/build.py .",
        "```",
        "",
        "## Kontribusi & Lisensi",
        "",
        "- Baca [CONTRIBUTING.md (EN)](CONTRIBUTING.md) untuk menambah atau memperbarui entri via GitHub Issue maupun Pull Request.",
        "- Dilisensikan di bawah [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](LICENSE).",
    ])
    (root / "README-id.md").write_text("\n".join(id_lines) + "\n", encoding="utf-8")


def main() -> None:
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(".")
    data_dir = root / "data"
    programs = json.loads((data_dir / "programs.json").read_text(encoding="utf-8"))
    countries = json.loads((data_dir / "countries.json").read_text(encoding="utf-8"))
    dnt = json.loads((data_dir / "do-not-test.json").read_text(encoding="utf-8"))

    build_sqlite(data_dir, root / "dist" / "programs.sqlite", programs, countries, dnt)
    build_directory(root, programs, countries, dnt)
    build_readmes(root, programs, countries, dnt)
    
    # Also write dist/programs.min.json for web/API readiness
    dist_dir = root / "dist"
    dist_dir.mkdir(parents=True, exist_ok=True)
    (dist_dir / "programs.min.json").write_text(json.dumps(programs, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    print(f"Built SQLite + min.json + {len(countries)*2} country/global listings + do-not-test tables + READMEs for {len(programs)} programs.")


if __name__ == "__main__":
    main()
