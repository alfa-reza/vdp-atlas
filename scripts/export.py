#!/usr/bin/env python3
"""Simple local dataset exporter for VDP Atlas (Python 3 stdlib only).

Exports canonical JSON under `data/` (hydrated with `locales/`) to `dist/` (gitignored):
  - json    : Full JSON bundle (countries + programs + do_not_test)
  - sqlite  : SQLite database (tables + indexes + views)
  - csv     : Excel-friendly CSV (UTF-8 BOM, includes country name)
  - jsonl   : Newline-delimited JSON (1 program per line, for jq/streaming)
  - domains : Active target domains only (domains.txt, excludes passive programs)

Run with no arguments for a 3-step interactive prompt, or pass CLI flags.

Use --source self-hosted (default, legacy behaviour), hosted (platform-hosted
listings), external (external directory references), or all (self-hosted +
hosted + external, distinguished by the dataset field). Platform/external
records use program_type platform_hosted/external_reference (never `active`)
and are never written to domains.txt active targets.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import pathlib
import sqlite3
import sys
from dataclasses import dataclass, field
from typing import Any

_SCRIPTS_DIR = str(pathlib.Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

import i18n  # noqa: E402
from dataset import load_hydrated_dataset, load_platform_docs  # noqa: E402
from platforms import is_platform_host  # noqa: E402
from validate import _ENUMS  # noqa: E402

SOURCES = ("self-hosted", "hosted", "external", "all")

FORMATS = ("json", "sqlite", "csv", "jsonl", "domains")
VALID_CATEGORIES = _ENUMS["category"]
VALID_PROGRAM_TYPES = _ENUMS["program_type"]


@dataclass
class Config:
    root: pathlib.Path = field(default_factory=lambda: pathlib.Path(__file__).resolve().parent.parent)
    out_dir: pathlib.Path = field(default_factory=lambda: pathlib.Path("dist"))
    formats: list[str] = field(default_factory=lambda: ["json", "sqlite"])
    lang: str = "all"  # all | en | id | <locale>
    active_only: bool = False
    countries: list[str] = field(default_factory=list)
    categories: list[str] = field(default_factory=list)
    program_types: list[str] = field(default_factory=list)
    safe_harbor: list[str] = field(default_factory=list)
    reward: list[str] = field(default_factory=list)
    search: str = ""
    compact: bool = False
    # self-hosted (default, legacy behaviour) | hosted | external | all
    # `all` = self-hosted + platform-hosted + external references, each record
    # tagged with dataset/program_type so consumers can separate them.
    # External references are never merged into `domains.txt` active targets.
    source: str = "self-hosted"


def load_dataset(root: pathlib.Path) -> tuple[list[dict], list[dict], list[dict]]:
    """Load canonical data hydrated with the discovered locales."""
    return load_hydrated_dataset(root, lang="all")


def normalize_platform_entry(e: dict, kind: str, langs: list[str]) -> dict:
    """Map a scraper listing onto the exporter's flat program shape.

    Hosted/external listings are deliberately NOT program_type=active:
    `active` is reserved for hand-verified self-hosted programs, so SQLite
    views v_active_programs and domains.txt can never absorb them.
    `stated` safe harbor is preserved as-is, never upgraded to `explicit`.
    The untouched scraper record is kept under `platform_listing`.
    """
    org = e.get("org_type")
    category = {"government": "national_government", "education": "university"}.get(org, "company")
    offers = e.get("offers_bounties")
    reward = "paid" if offers is True else ("none" if offers is False else "unknown")
    is_external = kind == "external"
    return {
        "id": e.get("id", ""),
        "name": e.get("name", ""),
        "country_code": e.get("country_code") or "GLOBAL",
        "category": category,
        "program_type": "external_reference" if is_external else "platform_hosted",
        "dataset": "external" if is_external else "platform_hosted",
        "verified": False,
        "submission_state": e.get("submission_state"),
        "organization_url": e.get("website") or "",
        "policy_url": e.get("policy_url") or "",
        "program_url": e.get("program_url") or "",
        "contact_url": e.get("disclosure_url") or "",
        "contact_email": e.get("contact_email") or "",
        "securitytxt_url": "",
        "pgp_key_url": "",
        "hall_of_fame_url": "",
        "domains": [],
        "channels": [],
        "safe_harbor": e.get("safe_harbor") or "unknown",
        "safe_harbor_evidence": "",
        "recognition": [],
        "reward": reward,
        "reward_details": {code: "" for code in langs},
        "languages": ["unknown"],
        "restriction": None,
        "source": "platform_scraper",
        "notes": {code: "" for code in langs},
        "platform_listing": dict(e),
    }


def load_source_dataset(root: pathlib.Path, source: str) -> tuple[list[dict], list[dict], list[dict]]:
    """Default (`self-hosted`) is byte-for-byte the legacy dataset."""
    programs, countries, dnt = load_dataset(root)
    if source == "self-hosted":
        return programs, countries, dnt
    docs = load_platform_docs(root)
    kinds = {"hosted": {"hosted"}, "external": {"external"}, "all": {"hosted", "external"}}[source]
    langs = i18n.list_locales(root)
    extra = [normalize_platform_entry(e, d["kind"], langs) for d in docs if d["kind"] in kinds for e in d["entries"]]
    return (programs + extra) if source == "all" else extra, countries, dnt


def _source_tag(cfg: Config) -> str:
    return "" if cfg.source == "self-hosted" else f".{cfg.source}"


def filter_programs(programs: list[dict], cfg: Config) -> list[dict]:
    c_set = {c.upper() for c in cfg.countries}
    cat_set = set(cfg.categories)
    ptype_set = set(cfg.program_types)
    sh_set = set(cfg.safe_harbor)
    rew_set = set(cfg.reward)
    q = cfg.search.strip().lower()

    out: list[dict] = []
    for p in programs:
        if c_set and p["country_code"].upper() not in c_set:
            continue
        if cfg.active_only and p["program_type"] != "active":
            continue
        if cat_set and p["category"] not in cat_set:
            continue
        if ptype_set and p["program_type"] not in ptype_set:
            continue
        if sh_set and p["safe_harbor"] not in sh_set:
            continue
        if rew_set and p["reward"] not in rew_set:
            continue
        if q:
            notes = p.get("notes")
            if isinstance(notes, dict):
                notes_text = " ".join(v for v in notes.values() if isinstance(v, str))
            elif isinstance(notes, str):
                notes_text = notes
            else:
                notes_text = ""
            hay = " ".join([
                p.get("id") or "", p.get("name") or "", p.get("organization_url") or "",
                p.get("policy_url") or "", p.get("program_url") or "", p.get("contact_url") or "",
                " ".join(p.get("domains") or []), notes_text,
            ]).lower()
            if q not in hay:
                continue
        out.append(p)
    return out


def filter_related(
    programs: list[dict], countries: list[dict], dnt: list[dict], cfg: Config
) -> tuple[list[dict], list[dict]]:
    if not cfg.countries:
        return countries, dnt
    wanted = {c.upper() for c in cfg.countries}
    used = wanted | {p["country_code"].upper() for p in programs}
    return (
        [c for c in countries if c["country_code"].upper() in used],
        [d for d in dnt if d["country_code"].upper() in wanted],
    )


def _pick(obj: dict | str | None, lang: str) -> str | None:
    if isinstance(obj, str):
        return obj
    if not isinstance(obj, dict):
        return None
    val = obj.get(lang)
    if isinstance(val, str) and val != "":
        return val
    en_val = obj.get("en")
    if isinstance(en_val, str):
        return en_val
    return val if isinstance(val, str) else None


def localize_country(
    c: dict, lang: str, *, for_sqlite: bool = False, langs: list[str] | None = None
) -> dict:
    en_name = c.get("name_en") or c.get("name") or ""
    if lang == "all":
        if for_sqlite:
            row = {"country_code": c["country_code"], "slug": c["slug"]}
            for code in langs or [i18n.BASE_LANG]:
                row[f"name_{code}"] = en_name if code == "en" else (c.get(f"name_{code}") or en_name)
            return row
        return dict(c)
    return {
        "country_code": c["country_code"],
        "slug": c["slug"],
        "name": c.get(f"name_{lang}") or en_name,
    }


def localize_dnt(
    d: dict, lang: str, *, for_sqlite: bool = False, langs: list[str] | None = None
) -> dict:
    en_summary = d.get("summary_en") or d.get("summary") or ""
    if lang == "all":
        if for_sqlite:
            row = {
                "id": d["id"],
                "entity": d["entity"],
                "country_code": d["country_code"],
                "category": d["category"],
            }
            for code in langs or [i18n.BASE_LANG]:
                row[f"summary_{code}"] = (
                    en_summary if code == "en" else (d.get(f"summary_{code}") or en_summary)
                )
            row["domains_json"] = json.dumps(d.get("domains", []), ensure_ascii=False)
            row["source_url"] = d["source_url"]
            row["last_checked"] = d["last_checked"]
            return row
        return dict(d)
    return {
        "id": d["id"],
        "entity": d["entity"],
        "country_code": d["country_code"],
        "category": d["category"],
        "summary": d.get(f"summary_{lang}") or en_summary,
        ("domains_json" if for_sqlite else "domains"): (
            json.dumps(d.get("domains", []), ensure_ascii=False) if for_sqlite else d.get("domains", [])
        ),
        "source_url": d["source_url"],
        "last_checked": d["last_checked"],
    }


def localize_program(p: dict, lang: str) -> dict:
    item = dict(p)
    if lang == "all":
        return item
    item["notes"] = _pick(p.get("notes"), lang) or ""
    item["reward_details"] = _pick(p.get("reward_details"), lang)
    restr = p.get("restriction")
    if isinstance(restr, dict):
        desc = restr.get("description") if "description" in restr else _pick(restr, lang)
        item["restriction"] = {"type": restr.get("type"), "description": desc}
    else:
        item["restriction"] = None
    return item


def _suffix(lang: str) -> str:
    return "" if lang == "all" else f".{lang}"


def export_json(
    out_dir: pathlib.Path, programs: list[dict], countries: list[dict], dnt: list[dict], cfg: Config
) -> tuple[pathlib.Path, str]:
    payload = {
        "meta": {
            "schema_version": "4",
            "exported_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "lang": cfg.lang,
            "total_programs": len(programs),
            "source": cfg.source,
            "total_countries": len(countries),
            "total_do_not_test": len(dnt),
        },
        "countries": [localize_country(c, cfg.lang) for c in countries],
        "programs": [localize_program(p, cfg.lang) for p in programs],
        "do_not_test": [localize_dnt(d, cfg.lang) for d in dnt],
    }
    ext = ".min.json" if cfg.compact else ".json"
    out_path = out_dir / f"vdp-atlas{_suffix(cfg.lang)}{_source_tag(cfg)}{ext}"
    text = (
        json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        if cfg.compact
        else json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    )
    out_path.write_text(text, encoding="utf-8")
    return out_path, f"{len(programs)} programs (full JSON, lang={cfg.lang})"


def export_jsonl(
    out_dir: pathlib.Path, programs: list[dict], cfg: Config
) -> tuple[pathlib.Path, str]:
    out_path = out_dir / f"programs{_suffix(cfg.lang)}{_source_tag(cfg)}.jsonl"
    with out_path.open("w", encoding="utf-8", newline="\n") as fh:
        for p in programs:
            fh.write(json.dumps(localize_program(p, cfg.lang), ensure_ascii=False, separators=(",", ":")) + "\n")
    return out_path, f"{len(programs)} lines (lang={cfg.lang})"


def _program_flat_row(
    p: dict,
    cmap: dict[str, dict],
    lang: str,
    for_sqlite: bool = False,
    langs: list[str] | None = None,
    include_platform_listing: bool = False,
) -> dict[str, Any]:
    all_langs = langs or [i18n.BASE_LANG]
    c = cmap.get(p["country_code"], {})
    rdet = p.get("reward_details") or {}
    restr = p.get("restriction") or {}
    notes = p.get("notes") or {}

    def fmt_arr(val: list | None) -> str:
        arr = val or []
        return json.dumps(arr, ensure_ascii=False) if for_sqlite else "; ".join(str(x) for x in arr)

    en_country = c.get("name_en") or c.get("name") or ""
    row: dict[str, Any] = {
        "id": p.get("id", ""),
        "name": p.get("name", ""),
        "country_code": p.get("country_code", "GLOBAL"),
    }
    if not for_sqlite:
        if lang == "all":
            for code in all_langs:
                row[f"country_name_{code}"] = (
                    en_country if code == "en" else (c.get(f"name_{code}") or en_country)
                )
        else:
            row["country_name"] = c.get(f"name_{lang}") or en_country

    row.update({
        "category": p.get("category", "company"),
        "program_type": p.get("program_type", ""),
        "organization_url": p.get("organization_url") or (None if for_sqlite else ""),
        "policy_url": p.get("policy_url") or (None if for_sqlite else ""),
        "program_url": p.get("program_url") or (None if for_sqlite else ""),
        "contact_url": p.get("contact_url") or (None if for_sqlite else ""),
        "contact_email": p.get("contact_email") or (None if for_sqlite else ""),
        "securitytxt_url": p.get("securitytxt_url") or (None if for_sqlite else ""),
        "pgp_key_url": p.get("pgp_key_url") or (None if for_sqlite else ""),
        "hall_of_fame_url": p.get("hall_of_fame_url") or (None if for_sqlite else ""),
        "domains_json" if for_sqlite else "domains": fmt_arr(p.get("domains")),
        "channels_json" if for_sqlite else "channels": fmt_arr(p.get("channels")),
        "safe_harbor": p.get("safe_harbor", "unknown"),
        "safe_harbor_evidence": p.get("safe_harbor_evidence") or (None if for_sqlite else ""),
        "recognition_json" if for_sqlite else "recognition": fmt_arr(p.get("recognition")),
        "reward": p.get("reward", "unknown"),
    })

    if lang == "all":
        for code in all_langs:
            row[f"reward_details_{code}"] = _pick(rdet, code) or (None if for_sqlite else "")
    else:
        row["reward_details"] = _pick(rdet, lang) or (None if for_sqlite else "")

    row["languages_json" if for_sqlite else "languages"] = fmt_arr(p.get("languages"))
    row["restriction_type"] = restr.get("type") or (None if for_sqlite else "")
    if lang == "all":
        r_en = restr.get("en") or restr.get("description")
        for code in all_langs:
            r_val = r_en if code == "en" else (restr.get(code) or r_en)
            row[f"restriction_{code}"] = r_val or (None if for_sqlite else "")
    else:
        r_val = restr.get("description") if "description" in restr else _pick(restr, lang)
        row["restriction"] = r_val or (None if for_sqlite else "")

    row["source"] = p.get("source", "")

    if lang == "all":
        n_en = _pick(notes, "en") or ""
        for code in all_langs:
            if code == "en":
                row["notes_en"] = n_en
            else:
                row[f"notes_{code}"] = (_pick(notes, code) or "") if n_en != "" else ""
    else:
        row["notes"] = _pick(notes, lang) or ""
    if include_platform_listing:
        listing = p.get("platform_listing")
        row["platform_listing_json"] = (
            json.dumps(listing, ensure_ascii=False, separators=(",", ":"))
            if listing is not None else (None if for_sqlite else "")
        )
    return row


def export_csv(
    out_dir: pathlib.Path, programs: list[dict], cmap: dict[str, dict], cfg: Config
) -> tuple[pathlib.Path, str]:
    out_path = out_dir / f"programs{_suffix(cfg.lang)}{_source_tag(cfg)}.csv"
    langs = i18n.list_locales(cfg.root)
    rows = [_program_flat_row(p, cmap, cfg.lang, for_sqlite=False, langs=langs,
                              include_platform_listing=cfg.source != "self-hosted") for p in programs]
    with out_path.open("w", encoding="utf-8-sig", newline="") as fh:
        if rows:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
    return out_path, f"{len(rows)} rows (Excel UTF-8 CSV, lang={cfg.lang})"


def _quote_identifier(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def _insert_dicts(cur: sqlite3.Cursor, table: str, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    cols = list(rows[0].keys())
    placeholders = ", ".join("?" for _ in cols)
    sql = f"INSERT INTO {_quote_identifier(table)} ({', '.join(map(_quote_identifier, cols))}) VALUES ({placeholders})"
    cur.executemany(sql, [[r[c] for c in cols] for r in rows])


def export_sqlite(
    out_dir: pathlib.Path, programs: list[dict], countries: list[dict], dnt: list[dict], cmap: dict[str, dict], cfg: Config
) -> tuple[pathlib.Path, str]:
    out_path = out_dir / f"vdp-atlas{_suffix(cfg.lang)}{_source_tag(cfg)}.sqlite"
    if out_path.exists():
        out_path.unlink()

    single = cfg.lang != "all"
    langs = i18n.list_locales(cfg.root)
    if single:
        c_cols = "name TEXT NOT NULL"
        p_loc_cols = (
            "reward_details TEXT, languages_json TEXT NOT NULL, restriction_type TEXT, restriction TEXT, "
            "source TEXT NOT NULL, notes TEXT NOT NULL"
        )
        d_cols = "summary TEXT NOT NULL"
        v_country = "c.name AS country_name"
    else:
        c_cols = ", ".join(f"{_quote_identifier(f'name_{code}')} TEXT NOT NULL" for code in langs)
        p_loc_cols = (
            ", ".join(f"{_quote_identifier(f'reward_details_{code}')} TEXT" for code in langs)
            + ", languages_json TEXT NOT NULL, restriction_type TEXT, "
            + ", ".join(f"{_quote_identifier(f'restriction_{code}')} TEXT" for code in langs)
            + ", source TEXT NOT NULL, "
            + ", ".join(f"{_quote_identifier(f'notes_{code}')} TEXT NOT NULL" for code in langs)
        )
        d_cols = ", ".join(f"{_quote_identifier(f'summary_{code}')} TEXT NOT NULL" for code in langs)
        v_country = ", ".join(f"c.{_quote_identifier(f'name_{code}')} AS {_quote_identifier(f'country_name_{code}')}" for code in langs)

    platform_col = ", platform_listing_json TEXT" if cfg.source != "self-hosted" else ""
    conn = sqlite3.connect(str(out_path))
    cur = conn.cursor()
    cur.executescript(f"""
        CREATE TABLE export_meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
        CREATE TABLE countries (country_code TEXT PRIMARY KEY, slug TEXT NOT NULL, {c_cols});
        CREATE TABLE programs (
            id TEXT PRIMARY KEY, name TEXT NOT NULL,
            country_code TEXT NOT NULL REFERENCES countries(country_code),
            category TEXT NOT NULL, program_type TEXT NOT NULL, organization_url TEXT, policy_url TEXT, program_url TEXT, contact_url TEXT,
            contact_email TEXT, securitytxt_url TEXT, pgp_key_url TEXT, hall_of_fame_url TEXT,
            domains_json TEXT NOT NULL, channels_json TEXT NOT NULL, safe_harbor TEXT NOT NULL,
            safe_harbor_evidence TEXT, recognition_json TEXT NOT NULL, reward TEXT NOT NULL,
            {p_loc_cols}{platform_col}
        );
        CREATE TABLE do_not_test (
            id TEXT PRIMARY KEY, entity TEXT NOT NULL,
            country_code TEXT NOT NULL REFERENCES countries(country_code),
            category TEXT NOT NULL, {d_cols}, domains_json TEXT NOT NULL, source_url TEXT NOT NULL, last_checked TEXT NOT NULL
        );
        CREATE INDEX idx_programs_country ON programs(country_code);
        CREATE INDEX idx_programs_category ON programs(category);
        CREATE INDEX idx_programs_program_type ON programs(program_type);
        CREATE INDEX idx_programs_safe_harbor ON programs(safe_harbor);
        CREATE INDEX idx_programs_reward ON programs(reward);
        CREATE INDEX idx_dnt_country ON do_not_test(country_code);
        CREATE VIEW v_programs_enriched AS
            SELECT p.*, {v_country}, c.slug AS country_slug
            FROM programs p JOIN countries c ON c.country_code = p.country_code;
        CREATE VIEW v_active_programs AS
            SELECT * FROM v_programs_enriched WHERE program_type = 'active';
        CREATE VIEW v_passive_programs AS
            SELECT * FROM v_programs_enriched WHERE program_type = 'passive';
    """)

    cur.executemany("INSERT INTO export_meta VALUES (?, ?)", [
        ("schema_version", "4"),
        ("exported_at", dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")),
        ("lang", cfg.lang),
        ("total_programs", str(len(programs))),
    ])
    _insert_dicts(
        cur, "countries", [localize_country(c, cfg.lang, for_sqlite=True, langs=langs) for c in countries]
    )
    _insert_dicts(
        cur, "programs", [_program_flat_row(p, cmap, cfg.lang, for_sqlite=True, langs=langs,
                           include_platform_listing=cfg.source != "self-hosted") for p in programs]
    )
    _insert_dicts(cur, "do_not_test", [localize_dnt(d, cfg.lang, for_sqlite=True, langs=langs) for d in dnt])
    conn.commit()
    conn.close()
    return out_path, f"{len(programs)} programs (SQLite + views, lang={cfg.lang})"


def export_domains(out_dir: pathlib.Path, programs: list[dict], cfg: Config | None = None) -> tuple[pathlib.Path, str]:
    active = [p for p in programs if p["program_type"] == "active"]
    domains = sorted({d.strip().lower() for p in active for d in (p.get("domains") or []) if d.strip() and not is_platform_host(d.strip())})
    out_path = out_dir / (f"domains{_source_tag(cfg)}.txt" if cfg else "domains.txt")
    out_path.write_text("\n".join(domains) + ("\n" if domains else ""), encoding="utf-8")
    skipped = len(programs) - len(active)
    note = f"{len(domains)} active domains" + (f" (skipped {skipped} passive)" if skipped else "")
    return out_path, note


def _ask(label: str, default: str = "") -> str:
    try:
        ans = input(f"{label} [{default}]: " if default else f"{label}: ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nCancelled.")
        sys.exit(130)
    return ans or default


def run_wizard(programs: list[dict], countries: list[dict], cfg: Config) -> Config:
    active_cnt = sum(1 for p in programs if p["program_type"] == "active")
    passive_cnt = len(programs) - active_cnt
    print(f"\nVDP Atlas Exporter ({len(programs):,} entries: {active_cnt:,} active | {passive_cnt:,} passive | {len(countries)} countries)\n")

    print("Source dataset:")
    print("  1) self-hosted (default)  2) hosted (platform listings)  3) external (references)  4) all")
    smap = {"1": "self-hosted", "2": "hosted", "3": "external", "4": "all",
            "self-hosted": "self-hosted", "hosted": "hosted", "external": "external", "all": "all"}
    while True:
        ans = _ask("Source", "1").lower()
        if ans in smap:
            cfg.source = smap[ans]
            break
        print("  Enter 1, 2, 3, or 4.")

    print("\n1/3 Format (comma-separated, e.g. 1,2 or 'all'):")
    print("  1) json    - Full JSON (countries + programs + do-not-test)")
    print("  2) sqlite  - SQLite database")
    print("  3) csv     - Excel-ready CSV")
    print("  4) jsonl   - JSON Lines (1 program per line)")
    print("  5) domains - Active domains list (domains.txt)")
    fmap = {"1": "json", "2": "sqlite", "3": "csv", "4": "jsonl", "5": "domains"}
    while True:
        raw = _ask("Format", "1,2").lower()
        if raw == "all":
            cfg.formats = list(FORMATS)
            break
        picked = [fmap.get(t, t) for t in (x.strip() for x in raw.split(",")) if t]
        if picked and all(f in FORMATS for f in picked):
            cfg.formats = list(dict.fromkeys(picked))
            break
        print("  Invalid choice. Use 1-5, format names, or 'all'.")

    print("\n2/3 Language (notes, rewards, restrictions, countries, do-not-test):")
    langs = i18n.list_locales(cfg.root)
    print("  1) all (all available locales)")
    lmap = {"1": "all", "all": "all"}
    for idx, code in enumerate(langs, start=2):
        label = i18n.locale_name(cfg.root, code, native=False)
        print(f"  {idx}) {code} ({label})")
        lmap[str(idx)] = code
        lmap[code.lower()] = code
    while True:
        ans = _ask("Language", "1").lower()
        if ans in lmap:
            cfg.lang = lmap[ans]
            break
        print("  Choose a listed number or locale code.")

    print("\n3/3 Filter:")
    print(f"  1) Active programs only ({active_cnt:,} VDPs & bounties)")
    print(f"  2) All entries ({len(programs):,}, including passive channels)")
    print("  3) Explicit safe harbor only")
    print("  4) Paid bounties only")
    print("  5) Filter by country / keyword")
    print(f"  6) Passive only ({passive_cnt:,} passive reporting channels)")
    fchoice = _ask("Filter", "1")
    if fchoice == "1":
        cfg.active_only = True
    elif fchoice == "3":
        cfg.active_only = True
        cfg.safe_harbor = ["explicit"]
    elif fchoice == "4":
        cfg.active_only = True
        cfg.reward = ["paid"]
    elif fchoice == "5":
        cc = _ask("  Country codes (e.g. ID,SG,GLOBAL; blank = all)", "")
        if cc:
            cfg.countries = [x.strip().upper() for x in cc.split(",") if x.strip()]
        cfg.search = _ask("  Keyword search (blank = none)", "")
    elif fchoice == "6":
        cfg.program_types = ["passive"]
    print()
    return cfg


def parse_args(argv: list[str]) -> tuple[argparse.Namespace, bool]:
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    lang_choices = ("all", *i18n.list_locales(repo_root))
    p = argparse.ArgumentParser(description="Export VDP Atlas dataset locally into dist/.")
    p.add_argument("--format", dest="formats", default="json,sqlite", help="Comma-separated: json,sqlite,csv,jsonl,domains, or 'all'")
    p.add_argument("--lang", choices=lang_choices, default="all", help="Output language (default: all)")
    p.add_argument("--active-only", action="store_true", help="Only active programs (program_type=active); excludes passive reporting channels")
    p.add_argument("--country", default="", help="Filter country codes (e.g. ID,SG,GLOBAL)")
    p.add_argument("--category", default="", help="Filter categories (comma-separated: national_government,subnational_government,company,university,open_source)")
    p.add_argument("--program-type", default="", help="Filter program type: active,passive")
    p.add_argument("--safe-harbor", default="", help="Filter safe_harbor: explicit,partial,none,unknown")
    p.add_argument("--reward", default="", help="Filter reward: paid,token,discretionary,none,unknown")
    p.add_argument("--search", default="", help="Search text in name, domains, or notes")
    p.add_argument("--compact", action="store_true", help="Minify JSON output (.min.json)")
    p.add_argument("--source", choices=SOURCES, default="self-hosted",
                   help="Dataset source (default: self-hosted, legacy behaviour). "
                        "hosted = platform-hosted listings, external = external references, "
                        "all = self-hosted + hosted + external (tagged by dataset field; "
                        "external/platform records are never exported as active domains)")
    p.add_argument("--out", default="dist", help="Output directory (default: dist)")
    p.add_argument("-i", "--interactive", action="store_true", help="Run interactive prompt")
    args = p.parse_args(argv)
    cats = [x.strip() for x in args.category.split(",") if x.strip()]
    for cat in cats:
        if cat == "passive_channel":
            p.error(
                "passive_channel is no longer a category; use --program-type passive "
                "to export passive reporting channels, or pick one of: "
                + ", ".join(VALID_CATEGORIES)
            )
        if cat not in VALID_CATEGORIES:
            p.error(f"unknown category {cat!r}; valid: {', '.join(VALID_CATEGORIES)}")
    ptypes = [x.strip() for x in args.program_type.split(",") if x.strip()]
    for pt in ptypes:
        if pt not in VALID_PROGRAM_TYPES:
            p.error(f"unknown program type {pt!r}; valid: {', '.join(VALID_PROGRAM_TYPES)}")
    return args, (args.interactive or (len(argv) == 0 and sys.stdin.isatty()))


def _human_size(n: int) -> str:
    if n < 1024:
        return f"{n} B"
    if n < 1024 * 1024:
        return f"{n / 1024:.1f} KB"
    return f"{n / (1024 * 1024):.2f} MB"


def main(argv: list[str] | None = None) -> int:
    raw = sys.argv[1:] if argv is None else argv
    args, interactive = parse_args(raw)
    cfg = Config(out_dir=pathlib.Path(args.out))
    cfg.source = getattr(args, "source", "self-hosted") or "self-hosted"

    if interactive:
        # Wizard counts reflect the self-hosted view; source is chosen inside.
        programs, countries, dnt = load_dataset(cfg.root)
        cfg = run_wizard(programs, countries, cfg)
        programs, countries, dnt = load_source_dataset(cfg.root, cfg.source)
    else:
        programs, countries, dnt = load_source_dataset(cfg.root, cfg.source)
        if args.formats.strip().lower() == "all":
            cfg.formats = list(FORMATS)
        else:
            fmts = [x.strip().lower() for x in args.formats.split(",") if x.strip()]
            bad = [f for f in fmts if f not in FORMATS]
            if bad:
                print(f"Unsupported format(s): {', '.join(bad)}", file=sys.stderr)
                return 2
            cfg.formats = fmts
        cfg.lang = args.lang
        cfg.active_only = args.active_only
        cfg.countries = [x.strip().upper() for x in args.country.split(",") if x.strip()]
        cfg.categories = [x.strip() for x in args.category.split(",") if x.strip()]
        cfg.program_types = [x.strip() for x in args.program_type.split(",") if x.strip()]
        cfg.safe_harbor = [x.strip() for x in args.safe_harbor.split(",") if x.strip()]
        cfg.reward = [x.strip() for x in args.reward.split(",") if x.strip()]
        cfg.search = args.search
        cfg.compact = args.compact

    if cfg.active_only and "passive" in cfg.program_types:
        print("error: --active-only cannot be combined with --program-type passive", file=sys.stderr)
        return 2

    f_programs = filter_programs(programs, cfg)
    f_countries, f_dnt = filter_related(f_programs, countries, dnt, cfg)
    cmap = {c["country_code"]: c for c in countries}

    out_dir = cfg.out_dir if cfg.out_dir.is_absolute() else (cfg.root / cfg.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    results: list[tuple[pathlib.Path, str]] = []
    for fmt in cfg.formats:
        if fmt == "json":
            results.append(export_json(out_dir, f_programs, f_countries, f_dnt, cfg))
        elif fmt == "sqlite":
            results.append(export_sqlite(out_dir, f_programs, f_countries, f_dnt, cmap, cfg))
        elif fmt == "csv":
            results.append(export_csv(out_dir, f_programs, cmap, cfg))
        elif fmt == "jsonl":
            results.append(export_jsonl(out_dir, f_programs, cfg))
        elif fmt == "domains":
            results.append(export_domains(out_dir, f_programs, cfg))

    print("Exported:")
    for path, desc in results:
        rel = path.relative_to(cfg.root) if path.is_relative_to(cfg.root) else path
        print(f"  - {rel} ({_human_size(path.stat().st_size)}) - {desc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
