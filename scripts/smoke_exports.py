#!/usr/bin/env python3
"""Exercise all English-only formats through the public export CLI."""
from __future__ import annotations

import csv
import json
import pathlib
import sqlite3
import subprocess
import sys

from dataset import load_dataset, load_platform_docs
from platforms import is_platform_host

ROOT = pathlib.Path(__file__).resolve().parent.parent


def smoke_exports(root: pathlib.Path, out: pathlib.Path) -> None:
    programs, countries, dnt = load_dataset(root)
    total = len(programs)
    active = sum(p["program_type"] == "active" for p in programs)
    passive = sum(p["program_type"] == "passive" for p in programs)
    subprocess.run(
        [sys.executable, str(root / "scripts/export.py"), "--format", "all", "--out", str(out)],
        check=True, cwd=root,
    )
    payload = json.loads((out / "vdp-atlas.json").read_text(encoding="utf-8"))
    assert payload["meta"]["schema_version"] == "6" and "lang" not in payload["meta"]
    assert payload["programs"] == programs
    assert payload["countries"] == countries
    assert payload["do_not_test"] == dnt
    assert {p.name for p in out.iterdir()} == {
        "vdp-atlas.json", "vdp-atlas.sqlite", "programs.csv", "programs.jsonl", "domains.txt"
    }

    fields_by_id = {
        p["id"]: (p["notes"], p.get("reward_details") or "", (p.get("restriction") or {}).get("description") or "")
        for p in programs
    }
    country_names = {c["country_code"]: c["name"] for c in countries}
    with sqlite3.connect(out / "vdp-atlas.sqlite") as conn:
        for table, expected in (("programs", total), ("v_active_programs", active), ("v_passive_programs", passive)):
            assert conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0] == expected, table
        meta = dict(conn.execute("SELECT key, value FROM export_meta"))
        assert meta["schema_version"] == "6" and "lang" not in meta
        assert dict(conn.execute("SELECT country_code, name FROM countries")) == country_names
        assert {i: (s, json.loads(ds)) for i, s, ds in conn.execute(
            "SELECT id, summary, domains_json FROM do_not_test"
        )} == {d["id"]: (d["summary"], d["domains"]) for d in dnt}
        assert {i: (n, r or "", x or "") for i, n, r, x in conn.execute(
            "SELECT id, notes, reward_details, restriction FROM programs"
        )} == fields_by_id
        for table, required in {
            "programs": ["organization_url", "policy_url", "program_url", "notes", "reward_details", "restriction"],
            "countries": ["name"],
            "do_not_test": ["summary"],
            "v_programs_enriched": ["country_name"],
        }.items():
            cols = {r[1] for r in conn.execute(f"PRAGMA table_info({table})")}
            assert set(required) <= cols, (table, cols)
            assert not any(c.endswith(("_en", "_id")) for c in cols), (table, cols)
            assert not {"official_url", "featured_beginner"} & cols

    with (out / "programs.csv").open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        cols = set(reader.fieldnames or [])
        assert {"organization_url", "policy_url", "program_url", "country_name", "notes", "reward_details", "restriction"} <= cols
        assert not any(c.endswith(("_en", "_id")) for c in cols)
        assert not {"official_url", "featured_beginner"} & cols
        rows = list(reader)
        assert len(rows) == total
        assert {r["id"]: (r["notes"], r["reward_details"], r["restriction"]) for r in rows} == fields_by_id
        assert all(r["country_name"] == country_names[r["country_code"]] for r in rows)
    with (out / "programs.jsonl").open(encoding="utf-8") as fh:
        assert [json.loads(line) for line in fh] == programs
    expected_domains = sorted({
        d.strip().lower() for p in programs if p["program_type"] == "active"
        for d in p.get("domains", []) if d.strip() and not is_platform_host(d.strip())
    })
    assert (out / "domains.txt").read_text(encoding="utf-8").splitlines() == expected_domains
    print(f"English-only export smoke test OK: {total} programs, {active} active, {passive} passive")


def smoke_mixed_exports(root: pathlib.Path, out: pathlib.Path) -> None:
    """Check that flat exports preserve the exact raw listing, without activating targets."""
    expected = {e["id"]: e for doc in load_platform_docs(root) for e in doc["entries"]}
    subprocess.run(
        [sys.executable, str(root / "scripts/export.py"), "--source", "all",
         "--format", "all", "--out", str(out)],
        check=True, cwd=root,
    )
    payload = json.loads((out / "vdp-atlas.all.json").read_text(encoding="utf-8"))
    raw = {p["id"]: p["platform_listing"] for p in payload["programs"] if "platform_listing" in p}
    if raw != expected:
        raise AssertionError("Mixed JSON lost original platform listings")
    with (out / "programs.all.jsonl").open(encoding="utf-8") as fh:
        if [json.loads(line) for line in fh] != payload["programs"]:
            raise AssertionError("Mixed JSONL differs from JSON")
    with (out / "programs.all.csv").open(encoding="utf-8-sig", newline="") as fh:
        raw = {r["id"]: json.loads(r["platform_listing_json"]) for r in csv.DictReader(fh) if r["platform_listing_json"]}
    if raw != expected:
        raise AssertionError("Mixed CSV lost original platform listings")
    with sqlite3.connect(out / "vdp-atlas.all.sqlite") as conn:
        raw = {id: json.loads(s) for id, s in conn.execute(
            "SELECT id, platform_listing_json FROM programs WHERE platform_listing_json IS NOT NULL")}
        if raw != expected:
            raise AssertionError("Mixed SQLite lost original platform listings")
        if conn.execute("SELECT COUNT(*) FROM v_active_programs WHERE platform_listing_json IS NOT NULL").fetchone()[0]:
            raise AssertionError("Platform listings leaked into active view")
    assert (out / "domains.all.txt").read_bytes() == (out / "domains.txt").read_bytes()
    print(f"[all] mixed export smoke test OK: {len(expected)} original platform listings")


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]).resolve()
    smoke_exports(ROOT, out)
    smoke_mixed_exports(ROOT, out)
