#!/usr/bin/env python3
"""Exercise every discovered locale through the public export CLI."""
from __future__ import annotations

import csv
import json
import pathlib
import sqlite3
import subprocess
import sys

import i18n
from dataset import load_self_hosted, load_do_not_test, load_platform_docs
from platforms import is_platform_host

ROOT = pathlib.Path(__file__).resolve().parent.parent


def smoke_exports(root: pathlib.Path, out: pathlib.Path) -> None:
    programs = load_self_hosted(root)
    total = len(programs)
    active = sum(p["program_type"] == "active" for p in programs)
    passive = sum(p["program_type"] == "passive" for p in programs)
    langs = i18n.list_locales(root)
    dnt_domains = {d["id"]: d.get("domains", []) for d in load_do_not_test(root)}

    for lang in ["all", *langs]:
        subprocess.run(
            [sys.executable, str(root / "scripts/export.py"), "--format", "all",
             "--lang", lang, "--out", str(out)],
            check=True, cwd=root,
        )
        suffix = "" if lang == "all" else f".{lang}"
        payload = json.loads((out / f"vdp-atlas{suffix}.json").read_text(encoding="utf-8"))
        if len(payload["programs"]) != total or payload["meta"]["lang"] != lang or payload["meta"]["schema_version"] != "4":
            raise AssertionError(f"{lang}: JSON count or metadata mismatch")
        if {d["id"]: d["domains"] for d in payload["do_not_test"]} != dnt_domains:
            raise AssertionError(f"{lang}: JSON DNT domains changed or missing")
        with sqlite3.connect(out / f"vdp-atlas{suffix}.sqlite") as conn:
            if {id: json.loads(domains) for id, domains in conn.execute("SELECT id, domains_json FROM do_not_test")} != dnt_domains:
                raise AssertionError(f"{lang}: SQLite DNT domains changed or missing")
            for table, expected in (("programs", total), ("v_active_programs", active), ("v_passive_programs", passive)):
                actual = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
                if actual != expected:
                    raise AssertionError(f"{lang}: {table} count {actual} != {expected}")
            meta = dict(conn.execute("SELECT key, value FROM export_meta"))
            if meta["lang"] != lang or meta["schema_version"] != "4":
                raise AssertionError(f"{lang}: SQLite metadata mismatch")
            program_columns = [r[1] for r in conn.execute("PRAGMA table_info(programs)")]
            for column in ("organization_url", "policy_url", "program_url"):
                if column not in program_columns:
                    raise AssertionError(f"{lang}: missing programs.{column} column")
            for column in ("official_url", "featured_beginner"):
                if column in program_columns:
                    raise AssertionError(f"{lang}: removed column programs.{column} still present")
            prefixes = {"countries": ("name",), "programs": ("notes", "reward_details", "restriction"),
                        "do_not_test": ("summary",), "v_programs_enriched": ("country_name",)}
            for table, fields in prefixes.items():
                columns = [r[1] for r in conn.execute(f"PRAGMA table_info({table})")]
                for field in fields:
                    expected = [f"{field}_{code}" for code in langs] if lang == "all" else [field]
                    if [c for c in columns if c in expected] != expected:
                        raise AssertionError(f"{lang}: missing or misordered columns {table}.{expected}")

        with (out / f"programs{suffix}.csv").open(encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            for column in ("organization_url", "policy_url", "program_url"):
                if column not in (reader.fieldnames or []):
                    raise AssertionError(f"{lang}: missing CSV {column} column")
            for column in ("official_url", "featured_beginner"):
                if column in (reader.fieldnames or []):
                    raise AssertionError(f"{lang}: removed CSV column {column} still present")
            if sum(1 for _ in reader) != total:
                raise AssertionError(f"{lang}: CSV count mismatch")
            if total and lang == "all":
                for field in ("country_name", "notes", "reward_details", "restriction"):
                    expected = [f"{field}_{code}" for code in langs]
                    if [c for c in reader.fieldnames if c in expected] != expected:
                        raise AssertionError(f"{lang}: missing or misordered CSV columns {expected}")
        with (out / f"programs{suffix}.jsonl").open(encoding="utf-8") as fh:
            records = [json.loads(line) for line in fh]
        if records != payload["programs"]:
            raise AssertionError(f"{lang}: JSONL differs from JSON")
        if any(is_platform_host(d) for d in (out / "domains.txt").read_text(encoding="utf-8").split()):
            raise AssertionError(f"{lang}: platform hosts in active domains")
        print(f"[{lang}] export smoke test OK: {total} programs, {active} active, {passive} passive")


def smoke_mixed_exports(root: pathlib.Path, out: pathlib.Path) -> None:
    """Check that flat exports preserve the exact raw listing, without activating targets."""
    expected = {e["id"]: e for doc in load_platform_docs(root) for e in doc["entries"]}
    subprocess.run(
        [sys.executable, str(root / "scripts/export.py"), "--source", "all", "--lang", "en",
         "--format", "all", "--out", str(out)],
        check=True, cwd=root,
    )
    payload = json.loads((out / "vdp-atlas.en.all.json").read_text(encoding="utf-8"))
    raw = {p["id"]: p["platform_listing"] for p in payload["programs"] if "platform_listing" in p}
    if raw != expected:
        raise AssertionError("Mixed JSON lost original platform listings")
    with (out / "programs.en.all.jsonl").open(encoding="utf-8") as fh:
        if [json.loads(line) for line in fh] != payload["programs"]:
            raise AssertionError("Mixed JSONL differs from JSON")
    with (out / "programs.en.all.csv").open(encoding="utf-8-sig", newline="") as fh:
        raw = {r["id"]: json.loads(r["platform_listing_json"]) for r in csv.DictReader(fh) if r["platform_listing_json"]}
    if raw != expected:
        raise AssertionError("Mixed CSV lost original platform listings")
    with sqlite3.connect(out / "vdp-atlas.en.all.sqlite") as conn:
        raw = {id: json.loads(s) for id, s in conn.execute(
            "SELECT id, platform_listing_json FROM programs WHERE platform_listing_json IS NOT NULL")}
        if raw != expected:
            raise AssertionError("Mixed SQLite lost original platform listings")
        if conn.execute("SELECT COUNT(*) FROM v_active_programs WHERE platform_listing_json IS NOT NULL").fetchone()[0]:
            raise AssertionError("Platform listings leaked into active view")
    print(f"[all/en] mixed export smoke test OK: {len(expected)} original platform listings")


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]).resolve()
    smoke_exports(ROOT, out)
    smoke_mixed_exports(ROOT, out)
