#!/usr/bin/env python3
"""Stdlib-only i18n synchronization, audit, and coverage CLI for VDP Atlas.

Subcommands / modes (combinable where sensible):
  --check             Audit locale overlays (structural errors, orphans, missing,
                      stale, same-as-en). Exits 0 on missing/stale/same-as-en
                      (warn/notice only); exits 1 on structural errors or when
                      --fail-on-orphan is passed and orphans exist.
  --github-summary    Append Markdown report to $GITHUB_STEP_SUMMARY (when set)
                      and emit GitHub Actions ::warning:: / ::notice:: annotations.
  --extract OUT.JSON  Extract missing and stale strings for translation.
  --update-hashes     Update _hashes to match current canonical English text for
                      all existing translations.
  --prune-orphans     Remove orphan entries and fields from locale overlays.
  --reconcile-moves   Move self-hosted overlay entries across country shards when
                      a program's country_code changed in data/self-hosted/.
  --coverage-md       Print Markdown translation coverage table to stdout.
  --init-locale LANG  Scaffold a new locale directory under locales/<LANG>/.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import pathlib
import re
import sys
from dataclasses import dataclass, field
from typing import Any

_SCRIPTS_DIR = str(pathlib.Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

from i18n import (  # noqa: E402
    BASE_LANG,
    LANG_RE,
    LOCALE_SCHEMA_VERSION,
    SELF_HOSTED_FIELDS,
    list_locales,
    normalize_text,
    short_hash,
)

CC_RE = re.compile(r"^([A-Z]{2}|GLOBAL)$")
ID_RE = re.compile(r"^[a-z0-9-]+$")
HASH_RE = re.compile(r"^[0-9a-f]{8}$")
ALLOWED_DATA_KEYS = frozenset({"_meta", "entries", "_hashes"})
ALLOWED_SH_FIELDS = frozenset(SELF_HOSTED_FIELDS)
MAX_ANNOTATIONS_PER_KIND = 20


@dataclass
class CanonicalData:
    countries: dict[str, str]  # country_code -> name
    dnt: dict[str, str]  # id -> summary
    programs_by_cc: dict[str, dict[str, dict[str, str]]]  # cc -> {pid -> {field -> en_text}}
    program_cc: dict[str, str]  # pid -> cc


@dataclass
class Issue:
    kind: str  # structural | orphan | missing | stale | same_as_en
    file: str
    key: str
    message: str


@dataclass
class LocaleReport:
    lang: str
    structural_errors: list[Issue] = field(default_factory=list)
    orphans: list[Issue] = field(default_factory=list)
    missing: list[Issue] = field(default_factory=list)
    stale: list[Issue] = field(default_factory=list)
    same_as_en: list[Issue] = field(default_factory=list)
    counts: dict[str, tuple[int, int]] = field(default_factory=dict)  # bucket -> (translated, total)


def _utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def _write_json(path: pathlib.Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _sort_overlay_doc(doc: dict[str, Any], *, is_self_hosted: bool = False) -> dict[str, Any]:
    entries = doc.get("entries") or {}
    hashes = doc.get("_hashes") or {}
    if is_self_hosted:
        sorted_entries = {
            pid: {f: entries[pid][f] for f in SELF_HOSTED_FIELDS if f in entries[pid]}
            for pid in sorted(entries)
            if isinstance(entries[pid], dict) and entries[pid]
        }
        sorted_hashes = {
            pid: {f: hashes[pid][f] for f in SELF_HOSTED_FIELDS if f in hashes[pid]}
            for pid in sorted(hashes)
            if isinstance(hashes[pid], dict) and hashes[pid]
        }
    else:
        sorted_entries = {k: entries[k] for k in sorted(entries)}
        sorted_hashes = {k: hashes[k] for k in sorted(hashes)}
    return {
        "_meta": dict(doc.get("_meta") or {}),
        "entries": sorted_entries,
        "_hashes": sorted_hashes,
    }


def load_canonical(root: pathlib.Path) -> CanonicalData:
    data_dir = root / "data"
    countries_raw = json.loads((data_dir / "countries.json").read_text(encoding="utf-8"))
    countries: dict[str, str] = {}
    for c in countries_raw:
        cc = str(c["country_code"])
        name = c.get("name")
        if name is None:
            name = c.get("name_en", "")
        countries[cc] = str(name)

    dnt_raw = json.loads((data_dir / "do-not-test.json").read_text(encoding="utf-8"))
    dnt: dict[str, str] = {}
    for d in dnt_raw:
        did = str(d["id"])
        summary = d.get("summary")
        if summary is None:
            summary = d.get("summary_en", "")
        dnt[did] = str(summary)

    programs_by_cc: dict[str, dict[str, dict[str, str]]] = {}
    program_cc: dict[str, str] = {}
    for pfile in sorted((data_dir / "self-hosted").glob("*.json")):
        cc = pfile.stem.upper()
        items = json.loads(pfile.read_text(encoding="utf-8"))
        cc_map: dict[str, dict[str, str]] = {}
        for p in items:
            pid = str(p["id"])
            fields: dict[str, str] = {}

            notes = p.get("notes")
            if isinstance(notes, dict):
                notes = notes.get("en", "")
            if isinstance(notes, str) and notes.strip() != "":
                fields["notes"] = notes

            rd = p.get("reward_details")
            if isinstance(rd, dict):
                rd = rd.get("en", "")
            if isinstance(rd, str) and rd.strip() != "":
                fields["reward_details"] = rd

            restr = p.get("restriction")
            if isinstance(restr, dict):
                desc = restr.get("description")
                if desc is None:
                    desc = restr.get("en", "")
                if isinstance(desc, str) and desc.strip() != "":
                    fields["restriction"] = desc

            cc_map[pid] = fields
            program_cc[pid] = cc
        programs_by_cc[cc] = cc_map

    return CanonicalData(
        countries=countries,
        dnt=dnt,
        programs_by_cc=programs_by_cc,
        program_cc=program_cc,
    )


def _validate_ui_node(node: Any, path: str, rel_file: str, errs: list[Issue]) -> None:
    if isinstance(node, str):
        if node.strip() == "":
            errs.append(Issue("structural", rel_file, path, f"Empty UI string at '{path}'"))
        return
    if isinstance(node, dict):
        for k, v in node.items():
            if not isinstance(k, str):
                errs.append(Issue("structural", rel_file, path, f"Non-string key in UI file at {path}"))
                continue
            _validate_ui_node(v, f"{path}.{k}" if path else k, rel_file, errs)
        return
    errs.append(
        Issue(
            "structural",
            rel_file,
            path,
            f"UI value at '{path}' must be string or object, got {type(node).__name__}",
        )
    )


def _load_and_validate_overlay(
    path: pathlib.Path,
    rel_file: str,
    lang: str,
    *,
    key_re: re.Pattern[str],
    is_self_hosted: bool = False,
    expected_cc: str | None = None,
    errs: list[Issue],
) -> tuple[dict[str, Any], dict[str, Any]]:
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errs.append(Issue("structural", rel_file, "", f"Invalid JSON: {exc}"))
        return {}, {}

    if not isinstance(doc, dict):
        errs.append(Issue("structural", rel_file, "", "Root JSON value must be an object"))
        return {}, {}

    extra_top = set(doc.keys()) - ALLOWED_DATA_KEYS
    if extra_top:
        errs.append(Issue("structural", rel_file, "", f"Unexpected top-level keys: {sorted(extra_top)}"))

    meta = doc.get("_meta")
    if not isinstance(meta, dict):
        errs.append(Issue("structural", rel_file, "_meta", "Missing or invalid _meta object"))
    else:
        if meta.get("lang") != lang:
            errs.append(
                Issue("structural", rel_file, "_meta.lang", f"_meta.lang={meta.get('lang')!r} does not match {lang!r}")
            )
        if meta.get("schema_version") != LOCALE_SCHEMA_VERSION:
            errs.append(
                Issue(
                    "structural",
                    rel_file,
                    "_meta.schema_version",
                    f"_meta.schema_version must be {LOCALE_SCHEMA_VERSION!r}, got {meta.get('schema_version')!r}",
                )
            )
        if expected_cc and "country_code" in meta and meta.get("country_code") != expected_cc:
            errs.append(
                Issue(
                    "structural",
                    rel_file,
                    "_meta.country_code",
                    f"_meta.country_code={meta.get('country_code')!r} does not match filename {expected_cc!r}",
                )
            )

    entries = doc.get("entries")
    if not isinstance(entries, dict):
        errs.append(Issue("structural", rel_file, "entries", "Missing or invalid entries object"))
        entries = {}

    hashes = doc.get("_hashes")
    if hashes is None:
        errs.append(Issue("structural", rel_file, "_hashes", "Missing _hashes object"))
        hashes = {}
    elif not isinstance(hashes, dict):
        errs.append(Issue("structural", rel_file, "_hashes", "_hashes must be an object"))
        hashes = {}

    for key, val in entries.items():
        if not key_re.match(key):
            errs.append(Issue("structural", rel_file, key, f"Invalid entry key {key!r}"))
            continue
        if is_self_hosted:
            if not isinstance(val, dict) or not val:
                errs.append(Issue("structural", rel_file, key, "Self-hosted entry value must be a non-empty object"))
                continue
            bad_fields = set(val.keys()) - ALLOWED_SH_FIELDS
            if bad_fields:
                errs.append(Issue("structural", rel_file, key, f"Invalid fields: {sorted(bad_fields)}"))
            for fname, fval in val.items():
                if not isinstance(fval, str) or fval.strip() == "":
                    errs.append(
                        Issue("structural", rel_file, f"{key}.{fname}", f"Field {fname!r} must be a non-empty string")
                    )
        else:
            if not isinstance(val, str) or val.strip() == "":
                errs.append(Issue("structural", rel_file, key, "Entry value must be a non-empty string"))

    for key, hval in hashes.items():
        if not key_re.match(key):
            errs.append(Issue("structural", rel_file, f"_hashes.{key}", f"Invalid _hashes key {key!r}"))
            continue
        if is_self_hosted:
            if not isinstance(hval, dict) or not hval:
                errs.append(Issue("structural", rel_file, f"_hashes.{key}", "_hashes entry must be a non-empty object"))
                continue
            bad_fields = set(hval.keys()) - ALLOWED_SH_FIELDS
            if bad_fields:
                errs.append(Issue("structural", rel_file, f"_hashes.{key}", f"Invalid _hashes fields: {sorted(bad_fields)}"))
            for fname, fhash in hval.items():
                if not isinstance(fhash, str) or not HASH_RE.match(fhash):
                    errs.append(
                        Issue("structural", rel_file, f"_hashes.{key}.{fname}", f"Invalid hash {fhash!r} (expected 8 hex chars)")
                    )
        else:
            if not isinstance(hval, str) or not HASH_RE.match(hval):
                errs.append(
                    Issue("structural", rel_file, f"_hashes.{key}", f"Invalid hash {hval!r} (expected 8 hex chars)")
                )

    return entries, hashes


def audit_locale(root: pathlib.Path, lang: str, canon: CanonicalData) -> LocaleReport:
    report = LocaleReport(lang=lang)
    locale_dir = root / "locales" / lang
    rel_base = f"locales/{lang}"

    if not locale_dir.is_dir():
        report.structural_errors.append(
            Issue("structural", rel_base, "", f"Locale directory does not exist: {rel_base}")
        )
        return report

    # 1. Validate ui.json if present
    ui_path = locale_dir / "ui.json"
    if ui_path.is_file():
        rel_ui = f"{rel_base}/ui.json"
        try:
            ui_doc = json.loads(ui_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            report.structural_errors.append(Issue("structural", rel_ui, "", f"Invalid JSON: {exc}"))
        else:
            if not isinstance(ui_doc, dict):
                report.structural_errors.append(Issue("structural", rel_ui, "", "ui.json root must be an object"))
            else:
                meta = ui_doc.get("_meta")
                if not isinstance(meta, dict):
                    report.structural_errors.append(Issue("structural", rel_ui, "_meta", "Missing _meta in ui.json"))
                else:
                    if meta.get("lang") != lang:
                        report.structural_errors.append(
                            Issue("structural", rel_ui, "_meta.lang", f"_meta.lang={meta.get('lang')!r} != {lang!r}")
                        )
                    if meta.get("schema_version") != LOCALE_SCHEMA_VERSION:
                        report.structural_errors.append(
                            Issue("structural", rel_ui, "_meta.schema_version", f"Invalid schema_version {meta.get('schema_version')!r}")
                        )
                for k, v in ui_doc.items():
                    if k == "_meta":
                        continue
                    _validate_ui_node(v, k, rel_ui, report.structural_errors)

    # 2. Countries
    c_path = locale_dir / "countries.json"
    rel_c = f"{rel_base}/countries.json"
    c_entries, c_hashes = (
        _load_and_validate_overlay(c_path, rel_c, lang, key_re=CC_RE, errs=report.structural_errors)
        if c_path.is_file()
        else ({}, {})
    )
    c_translated = 0
    for cc, en_name in sorted(canon.countries.items()):
        tr = c_entries.get(cc)
        if isinstance(tr, str) and tr.strip() != "":
            c_translated += 1
            rec_hash = c_hashes.get(cc)
            cur_hash = short_hash(en_name)
            if not isinstance(rec_hash, str):
                report.structural_errors.append(
                    Issue("structural", rel_c, cc, f"Country {cc} translation has no _hashes entry; run --update-hashes")
                )
            elif rec_hash != cur_hash:
                report.stale.append(
                    Issue("stale", rel_c, cc, f"Country {cc} source changed ({rec_hash} -> {cur_hash})")
                )
        else:
            report.missing.append(Issue("missing", rel_c, cc, f"Missing translation for country {cc}"))
    for cc in sorted(set(c_entries.keys()) | set(c_hashes.keys())):
        if cc not in canon.countries:
            report.orphans.append(Issue("orphan", rel_c, cc, f"Orphan country key {cc}"))
    report.counts["countries"] = (c_translated, len(canon.countries))

    # 3. Do-not-test
    d_path = locale_dir / "do-not-test.json"
    rel_d = f"{rel_base}/do-not-test.json"
    d_entries, d_hashes = (
        _load_and_validate_overlay(d_path, rel_d, lang, key_re=ID_RE, errs=report.structural_errors)
        if d_path.is_file()
        else ({}, {})
    )
    d_translated = 0
    for did, en_sum in sorted(canon.dnt.items()):
        tr = d_entries.get(did)
        if isinstance(tr, str) and tr.strip() != "":
            d_translated += 1
            rec_hash = d_hashes.get(did)
            cur_hash = short_hash(en_sum)
            if not isinstance(rec_hash, str):
                report.structural_errors.append(
                    Issue("structural", rel_d, did, f"Do-not-test {did} translation has no _hashes entry; run --update-hashes")
                )
            elif rec_hash != cur_hash:
                report.stale.append(
                    Issue("stale", rel_d, did, f"Do-not-test {did} source changed ({rec_hash} -> {cur_hash})")
                )
            if normalize_text(tr) == normalize_text(en_sum):
                report.same_as_en.append(
                    Issue("same_as_en", rel_d, did, f"Do-not-test {did} translation is identical to English")
                )
        else:
            report.missing.append(Issue("missing", rel_d, did, f"Missing translation for do-not-test {did}"))
    for did in sorted(set(d_entries.keys()) | set(d_hashes.keys())):
        if did not in canon.dnt:
            report.orphans.append(Issue("orphan", rel_d, did, f"Orphan do-not-test key {did}"))
    report.counts["do_not_test"] = (d_translated, len(canon.dnt))

    # 4. Self-hosted shards
    sh_dir = locale_dir / "self-hosted"
    shard_entries: dict[str, dict[str, Any]] = {}
    shard_hashes: dict[str, dict[str, Any]] = {}
    seen_pids: dict[str, str] = {}

    if sh_dir.is_dir():
        for shard in sorted(sh_dir.glob("*.json")):
            rel_sh = f"{rel_base}/self-hosted/{shard.name}"
            if shard.stem != shard.stem.lower():
                report.structural_errors.append(
                    Issue("structural", rel_sh, shard.stem, "Shard filename must be lowercase")
                )
                continue
            cc = shard.stem.upper()
            if cc in shard_entries:
                report.structural_errors.append(
                    Issue("structural", rel_sh, cc, f"Duplicate shard for country_code {cc}")
                )
                continue
            ents, hshs = _load_and_validate_overlay(
                shard,
                rel_sh,
                lang,
                key_re=ID_RE,
                is_self_hosted=True,
                expected_cc=cc,
                errs=report.structural_errors,
            )
            shard_entries[cc] = ents
            shard_hashes[cc] = hshs
            for pid in ents:
                if pid in seen_pids:
                    report.structural_errors.append(
                        Issue(
                            "structural",
                            rel_sh,
                            pid,
                            f"Duplicate program id {pid!r} also present in {seen_pids[pid]}",
                        )
                    )
                else:
                    seen_pids[pid] = rel_sh

    field_translated = {f: 0 for f in SELF_HOSTED_FIELDS}
    field_total = {f: 0 for f in SELF_HOSTED_FIELDS}

    for cc, progs in sorted(canon.programs_by_cc.items()):
        rel_sh = f"{rel_base}/self-hosted/{cc.lower()}.json"
        ents = shard_entries.get(cc, {})
        hshs = shard_hashes.get(cc, {})
        for pid, fields in sorted(progs.items()):
            p_ent = ents.get(pid) if isinstance(ents.get(pid), dict) else {}
            p_hsh = hshs.get(pid) if isinstance(hshs.get(pid), dict) else {}
            for fname, en_text in fields.items():
                field_total[fname] += 1
                tr = p_ent.get(fname)
                if isinstance(tr, str) and tr.strip() != "":
                    field_translated[fname] += 1
                    rec_hash = p_hsh.get(fname)
                    cur_hash = short_hash(en_text)
                    if not isinstance(rec_hash, str):
                        report.structural_errors.append(
                            Issue(
                                "structural",
                                rel_sh,
                                f"{pid}.{fname}",
                                f"{pid}.{fname} translation has no _hashes entry; run --update-hashes",
                            )
                        )
                    elif rec_hash != cur_hash:
                        report.stale.append(
                            Issue("stale", rel_sh, f"{pid}.{fname}", f"{pid}.{fname} source changed ({rec_hash} -> {cur_hash})")
                        )
                    if normalize_text(tr) == normalize_text(en_text):
                        report.same_as_en.append(
                            Issue("same_as_en", rel_sh, f"{pid}.{fname}", f"{pid}.{fname} translation is identical to English")
                        )
                else:
                    report.missing.append(Issue("missing", rel_sh, f"{pid}.{fname}", f"Missing {fname} for {pid}"))

            # Orphan fields on an existing program (e.g. reward_details/restriction removed or notes cleared)
            for fname in sorted(set(p_ent.keys()) | set(p_hsh.keys())):
                if fname not in fields:
                    report.orphans.append(
                        Issue("orphan", rel_sh, f"{pid}.{fname}", f"Orphan field {fname} on {pid} (canonical is empty/null)")
                    )

        # Orphan program IDs in this shard
        for pid in sorted(set(ents.keys()) | set(hshs.keys())):
            if pid not in progs:
                moved_to = canon.program_cc.get(pid)
                hint = f" (moved to {moved_to}; run --reconcile-moves)" if moved_to else ""
                report.orphans.append(
                    Issue("orphan", rel_sh, pid, f"Orphan program id {pid} in {cc.lower()}.json{hint}")
                )

    # Orphan shards for countries not in canonical self-hosted
    for cc in sorted(set(shard_entries.keys()) | set(shard_hashes.keys())):
        if cc not in canon.programs_by_cc:
            rel_sh = f"{rel_base}/self-hosted/{cc.lower()}.json"
            all_pids = sorted(set(shard_entries.get(cc, {}).keys()) | set(shard_hashes.get(cc, {}).keys()))
            if not all_pids:
                report.orphans.append(Issue("orphan", rel_sh, cc, f"Orphan empty shard {cc.lower()}.json"))
            else:
                for pid in all_pids:
                    moved_to = canon.program_cc.get(pid)
                    hint = f" (moved to {moved_to}; run --reconcile-moves)" if moved_to else ""
                    report.orphans.append(
                        Issue("orphan", rel_sh, pid, f"Orphan program id {pid} in removed shard {cc.lower()}.json{hint}")
                    )

    for fname in SELF_HOSTED_FIELDS:
        report.counts[f"self_hosted.{fname}"] = (field_translated[fname], field_total[fname])

    return report


def _pct(done: int, total: int) -> str:
    if total == 0:
        return "100.0%"
    return f"{(done / total) * 100:.1f}%"


def format_coverage_md(reports: list[LocaleReport]) -> str:
    lines = [
        "### i18n Translation Coverage",
        "",
        "| Locale | Countries | Do-Not-Test | Notes | Reward Details | Restriction | Overall | Stale | Orphans | Same-as-EN |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for r in reports:
        c_d, c_t = r.counts.get("countries", (0, 0))
        d_d, d_t = r.counts.get("do_not_test", (0, 0))
        n_d, n_t = r.counts.get("self_hosted.notes", (0, 0))
        rd_d, rd_t = r.counts.get("self_hosted.reward_details", (0, 0))
        rs_d, rs_t = r.counts.get("self_hosted.restriction", (0, 0))
        tot_d = c_d + d_d + n_d + rd_d + rs_d
        tot_t = c_t + d_t + n_t + rd_t + rs_t
        lines.append(
            f"| `{r.lang}` "
            f"| {c_d}/{c_t} ({_pct(c_d, c_t)}) "
            f"| {d_d}/{d_t} ({_pct(d_d, d_t)}) "
            f"| {n_d}/{n_t} ({_pct(n_d, n_t)}) "
            f"| {rd_d}/{rd_t} ({_pct(rd_d, rd_t)}) "
            f"| {rs_d}/{rs_t} ({_pct(rs_d, rs_t)}) "
            f"| **{tot_d}/{tot_t} ({_pct(tot_d, tot_t)})** "
            f"| {len(r.stale)} "
            f"| {len(r.orphans)} "
            f"| {len(r.same_as_en)} |"
        )
    return "\n".join(lines) + "\n"


def _gha_escape_message(text: str) -> str:
    return text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def _gha_escape_property(text: str) -> str:
    return _gha_escape_message(text).replace(":", "%3A").replace(",", "%2C")


def _emit_annotations(report: LocaleReport, *, emit_gha: bool) -> None:
    if not emit_gha:
        return
    for err in report.structural_errors[:MAX_ANNOTATIONS_PER_KIND]:
        print(f"::error file={_gha_escape_property(err.file)}::[{report.lang}] {_gha_escape_message(err.message)}")
    for iss in report.orphans[:MAX_ANNOTATIONS_PER_KIND]:
        print(f"::warning file={_gha_escape_property(iss.file)}::[{report.lang}] {_gha_escape_message(iss.message)}")
    for iss in report.stale[:MAX_ANNOTATIONS_PER_KIND]:
        print(f"::warning file={_gha_escape_property(iss.file)}::[{report.lang}] {_gha_escape_message(iss.message)}")
    if report.missing or report.same_as_en or report.stale or report.orphans:
        print(
            f"::notice::[{report.lang}] i18n check: "
            f"{len(report.missing)} missing, {len(report.stale)} stale, "
            f"{len(report.orphans)} orphan, {len(report.same_as_en)} same-as-en"
        )


def _write_github_summary(reports: list[LocaleReport]) -> None:
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    md = format_coverage_md(reports)
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as fh:
            fh.write("\n" + md)


def extract_pending(
    root: pathlib.Path,
    lang: str,
    canon: CanonicalData,
    out_path: pathlib.Path,
    *,
    include_same_as_en: bool = False,
) -> int:
    locale_dir = root / "locales" / lang
    countries_out: dict[str, dict[str, Any]] = {}
    dnt_out: dict[str, dict[str, Any]] = {}
    sh_out: dict[str, dict[str, dict[str, dict[str, Any]]]] = {}
    total = 0

    def _load_opt(p: pathlib.Path) -> tuple[dict[str, Any], dict[str, Any]]:
        if not p.is_file():
            return {}, {}
        doc = json.loads(p.read_text(encoding="utf-8"))
        return dict(doc.get("entries") or {}), dict(doc.get("_hashes") or {})

    c_ents, c_hshs = _load_opt(locale_dir / "countries.json")
    for cc, en_name in sorted(canon.countries.items()):
        cur_hash = short_hash(en_name)
        tr = c_ents.get(cc)
        rec_hash = c_hshs.get(cc)
        reason: str | None = None
        if not isinstance(tr, str) or tr.strip() == "":
            reason = "missing"
        elif isinstance(rec_hash, str) and rec_hash != cur_hash:
            reason = "stale"
        if reason:
            countries_out[cc] = {"en": en_name, "current": tr if isinstance(tr, str) else None, "reason": reason, "hash": cur_hash}
            total += 1

    d_ents, d_hshs = _load_opt(locale_dir / "do-not-test.json")
    for did, en_sum in sorted(canon.dnt.items()):
        cur_hash = short_hash(en_sum)
        tr = d_ents.get(did)
        rec_hash = d_hshs.get(did)
        reason = None
        if not isinstance(tr, str) or tr.strip() == "":
            reason = "missing"
        elif isinstance(rec_hash, str) and rec_hash != cur_hash:
            reason = "stale"
        elif include_same_as_en and normalize_text(tr) == normalize_text(en_sum):
            reason = "same_as_en"
        if reason:
            dnt_out[did] = {"en": en_sum, "current": tr if isinstance(tr, str) else None, "reason": reason, "hash": cur_hash}
            total += 1

    for cc, progs in sorted(canon.programs_by_cc.items()):
        s_ents, s_hshs = _load_opt(locale_dir / "self-hosted" / f"{cc.lower()}.json")
        cc_pending: dict[str, dict[str, dict[str, Any]]] = {}
        for pid, fields in sorted(progs.items()):
            p_ent = s_ents.get(pid) if isinstance(s_ents.get(pid), dict) else {}
            p_hsh = s_hshs.get(pid) if isinstance(s_hshs.get(pid), dict) else {}
            p_pending: dict[str, dict[str, Any]] = {}
            for fname, en_text in fields.items():
                cur_hash = short_hash(en_text)
                tr = p_ent.get(fname)
                rec_hash = p_hsh.get(fname)
                reason = None
                if not isinstance(tr, str) or tr.strip() == "":
                    reason = "missing"
                elif isinstance(rec_hash, str) and rec_hash != cur_hash:
                    reason = "stale"
                elif include_same_as_en and normalize_text(tr) == normalize_text(en_text):
                    reason = "same_as_en"
                if reason:
                    p_pending[fname] = {
                        "en": en_text,
                        "current": tr if isinstance(tr, str) else None,
                        "reason": reason,
                        "hash": cur_hash,
                    }
                    total += 1
            if p_pending:
                cc_pending[pid] = p_pending
        if cc_pending:
            sh_out[cc] = cc_pending

    payload = {
        "_meta": {
            "lang": lang,
            "generated_at": _utc_now(),
            "total_items": total,
        },
        "countries": countries_out,
        "do_not_test": dnt_out,
        "self_hosted": sh_out,
    }
    _write_json(out_path, payload)
    return total


def update_hashes(root: pathlib.Path, lang: str, canon: CanonicalData) -> int:
    locale_dir = root / "locales" / lang
    updated = 0

    c_path = locale_dir / "countries.json"
    if c_path.is_file():
        doc = json.loads(c_path.read_text(encoding="utf-8"))
        entries = doc.get("entries") or {}
        hashes = dict(doc.get("_hashes") or {})
        changed = False
        for cc, tr in entries.items():
            if cc in canon.countries and isinstance(tr, str) and tr.strip() != "":
                h = short_hash(canon.countries[cc])
                if hashes.get(cc) != h:
                    hashes[cc] = h
                    updated += 1
                    changed = True
        if changed:
            doc["_hashes"] = hashes
            _write_json(c_path, _sort_overlay_doc(doc))

    d_path = locale_dir / "do-not-test.json"
    if d_path.is_file():
        doc = json.loads(d_path.read_text(encoding="utf-8"))
        entries = doc.get("entries") or {}
        hashes = dict(doc.get("_hashes") or {})
        changed = False
        for did, tr in entries.items():
            if did in canon.dnt and isinstance(tr, str) and tr.strip() != "":
                h = short_hash(canon.dnt[did])
                if hashes.get(did) != h:
                    hashes[did] = h
                    updated += 1
                    changed = True
        if changed:
            doc["_hashes"] = hashes
            _write_json(d_path, _sort_overlay_doc(doc))

    sh_dir = locale_dir / "self-hosted"
    if sh_dir.is_dir():
        for shard in sorted(sh_dir.glob("*.json")):
            cc = shard.stem.upper()
            progs = canon.programs_by_cc.get(cc, {})
            doc = json.loads(shard.read_text(encoding="utf-8"))
            entries = doc.get("entries") or {}
            hashes = dict(doc.get("_hashes") or {})
            changed = False
            for pid, p_ent in entries.items():
                if pid not in progs or not isinstance(p_ent, dict):
                    continue
                p_hsh = dict(hashes.get(pid) or {})
                for fname, tr in p_ent.items():
                    if fname in progs[pid] and isinstance(tr, str) and tr.strip() != "":
                        h = short_hash(progs[pid][fname])
                        if p_hsh.get(fname) != h:
                            p_hsh[fname] = h
                            updated += 1
                            changed = True
                if p_hsh:
                    hashes[pid] = p_hsh
            if changed:
                doc["_hashes"] = hashes
                _write_json(shard, _sort_overlay_doc(doc, is_self_hosted=True))

    return updated


def prune_orphans(root: pathlib.Path, lang: str, canon: CanonicalData) -> int:
    locale_dir = root / "locales" / lang
    pruned = 0

    c_path = locale_dir / "countries.json"
    if c_path.is_file():
        doc = json.loads(c_path.read_text(encoding="utf-8"))
        entries = dict(doc.get("entries") or {})
        hashes = dict(doc.get("_hashes") or {})
        changed = False
        for cc in list(entries.keys()):
            if cc not in canon.countries:
                del entries[cc]
                pruned += 1
                changed = True
        for cc in list(hashes.keys()):
            if cc not in canon.countries or cc not in entries:
                del hashes[cc]
                changed = True
        if changed:
            doc["entries"] = entries
            doc["_hashes"] = hashes
            _write_json(c_path, _sort_overlay_doc(doc))

    d_path = locale_dir / "do-not-test.json"
    if d_path.is_file():
        doc = json.loads(d_path.read_text(encoding="utf-8"))
        entries = dict(doc.get("entries") or {})
        hashes = dict(doc.get("_hashes") or {})
        changed = False
        for did in list(entries.keys()):
            if did not in canon.dnt:
                del entries[did]
                pruned += 1
                changed = True
        for did in list(hashes.keys()):
            if did not in canon.dnt or did not in entries:
                del hashes[did]
                changed = True
        if changed:
            doc["entries"] = entries
            doc["_hashes"] = hashes
            _write_json(d_path, _sort_overlay_doc(doc))

    sh_dir = locale_dir / "self-hosted"
    if sh_dir.is_dir():
        for shard in sorted(sh_dir.glob("*.json")):
            cc = shard.stem.upper()
            progs = canon.programs_by_cc.get(cc)
            if progs is None:
                doc = json.loads(shard.read_text(encoding="utf-8"))
                pruned += max(len(doc.get("entries") or {}), 1)
                shard.unlink()
                continue
            doc = json.loads(shard.read_text(encoding="utf-8"))
            entries = dict(doc.get("entries") or {})
            hashes = dict(doc.get("_hashes") or {})
            changed = False
            for pid in list(entries.keys()):
                if pid not in progs:
                    del entries[pid]
                    hashes.pop(pid, None)
                    pruned += 1
                    changed = True
                    continue
                p_ent = dict(entries[pid])
                p_hsh = dict(hashes.get(pid) or {})
                for fname in list(p_ent.keys()):
                    if fname not in progs[pid]:
                        del p_ent[fname]
                        p_hsh.pop(fname, None)
                        pruned += 1
                        changed = True
                for fname in list(p_hsh.keys()):
                    if fname not in progs[pid] or fname not in p_ent:
                        del p_hsh[fname]
                        changed = True
                if p_ent:
                    entries[pid] = p_ent
                    if p_hsh:
                        hashes[pid] = p_hsh
                    else:
                        hashes.pop(pid, None)
                else:
                    del entries[pid]
                    hashes.pop(pid, None)
                    changed = True
            for pid in list(hashes.keys()):
                if pid not in entries:
                    del hashes[pid]
                    changed = True
            if changed:
                doc["entries"] = entries
                doc["_hashes"] = hashes
                _write_json(shard, _sort_overlay_doc(doc, is_self_hosted=True))

    return pruned


def reconcile_moves(root: pathlib.Path, lang: str, canon: CanonicalData) -> int:
    """Move program entries/hashes across country shards when country_code changed."""
    sh_dir = root / "locales" / lang / "self-hosted"
    if not sh_dir.is_dir():
        return 0

    docs: dict[str, dict[str, Any]] = {}
    dirty: set[str] = set()
    for shard in sorted(sh_dir.glob("*.json")):
        cc = shard.stem.upper()
        docs[cc] = json.loads(shard.read_text(encoding="utf-8"))

    moved = 0
    for src_cc in sorted(list(docs.keys())):
        doc = docs[src_cc]
        entries = doc.get("entries") or {}
        hashes = doc.get("_hashes") or {}
        for pid in sorted(list(entries.keys())):
            dst_cc = canon.program_cc.get(pid)
            if not dst_cc or dst_cc == src_cc:
                continue
            if dst_cc not in docs:
                docs[dst_cc] = {
                    "_meta": {
                        "lang": lang,
                        "schema_version": LOCALE_SCHEMA_VERSION,
                        "country_code": dst_cc,
                    },
                    "entries": {},
                    "_hashes": {},
                }
            dst_entries = docs[dst_cc].setdefault("entries", {})
            dst_hashes = docs[dst_cc].setdefault("_hashes", {})
            src_ent = entries.pop(pid)
            src_hsh = hashes.pop(pid, None)

            if pid not in dst_entries:
                dst_entries[pid] = src_ent
                if src_hsh:
                    dst_hashes[pid] = src_hsh
            else:
                # Merge missing fields without clobbering destination translations
                for fname, val in src_ent.items():
                    if fname not in dst_entries[pid] or not str(dst_entries[pid][fname]).strip():
                        dst_entries[pid][fname] = val
                        if isinstance(src_hsh, dict) and fname in src_hsh:
                            dst_hashes.setdefault(pid, {})[fname] = src_hsh[fname]

            dirty.add(src_cc)
            dirty.add(dst_cc)
            moved += 1

    for cc in sorted(dirty):
        shard = sh_dir / f"{cc.lower()}.json"
        if not docs[cc].get("entries") and cc not in canon.programs_by_cc:
            if shard.exists():
                shard.unlink()
        else:
            _write_json(shard, _sort_overlay_doc(docs[cc], is_self_hosted=True))

    return moved


def init_locale(root: pathlib.Path, lang: str) -> list[str]:
    if lang == "all" or not LANG_RE.fullmatch(lang):
        raise ValueError(f"Invalid locale code {lang!r} (expected BCP-47 like 'fr', 'ja', 'pt-BR')")
    if lang == BASE_LANG:
        raise ValueError("Cannot initialize 'en' overlay: English is canonical in data/")

    locale_dir = root / "locales" / lang
    (locale_dir / "self-hosted").mkdir(parents=True, exist_ok=True)
    created: list[str] = []

    ui_path = locale_dir / "ui.json"
    if not ui_path.exists():
        en_ui_path = root / "locales" / BASE_LANG / "ui.json"
        if en_ui_path.is_file():
            ui_doc = json.loads(en_ui_path.read_text(encoding="utf-8"))
        else:
            ui_doc = {}
        meta = dict(ui_doc.get("_meta") or {})
        meta["lang"] = lang
        meta["schema_version"] = LOCALE_SCHEMA_VERSION
        meta.pop("native_name", None)
        meta.pop("english_name", None)
        ui_doc["_meta"] = meta
        _write_json(ui_path, ui_doc)
        created.append(f"locales/{lang}/ui.json")

    for fname in ("countries.json", "do-not-test.json"):
        fpath = locale_dir / fname
        if not fpath.exists():
            _write_json(
                fpath,
                {
                    "_meta": {
                        "lang": lang,
                        "schema_version": LOCALE_SCHEMA_VERSION,
                    },
                    "entries": {},
                    "_hashes": {},
                },
            )
            created.append(f"locales/{lang}/{fname}")

    return created


def _resolve_langs(root: pathlib.Path, lang_arg: str | None) -> list[str]:
    if not lang_arg or lang_arg == "all":
        return list_locales(root, include_base=False)
    if lang_arg == BASE_LANG:
        return []
    return [lang_arg]


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="VDP Atlas i18n sync, audit, and coverage CLI")
    p.add_argument("--root", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parent.parent, help="Repository root path")
    p.add_argument("--lang", default="all", help="Target locale code (e.g. 'id') or 'all' (default: all non-en locales)")
    p.add_argument("--check", action="store_true", help="Audit locale overlays for structural errors, orphans, missing, stale, and same-as-en")
    p.add_argument("--fail-on-orphan", action="store_true", help="Exit 1 during --check if any orphan keys/fields exist")
    p.add_argument("--github-summary", action="store_true", help="Write Markdown summary to $GITHUB_STEP_SUMMARY and emit GHA annotations")
    p.add_argument("--extract", type=pathlib.Path, metavar="OUT.JSON", help="Extract missing and stale items to OUT.JSON")
    p.add_argument("--include-same-as-en", action="store_true", help="Include same-as-en entries in --extract output")
    p.add_argument("--update-hashes", action="store_true", help="Update _hashes for all existing translations to current canonical English hashes")
    p.add_argument("--prune-orphans", action="store_true", help="Remove orphan entries and fields from locale overlays")
    p.add_argument("--reconcile-moves", action="store_true", help="Move self-hosted entries across shards when program country_code changed")
    p.add_argument("--coverage-md", action="store_true", help="Print Markdown translation coverage table")
    p.add_argument("--init-locale", metavar="LANG", help="Initialize a new locale overlay directory under locales/<LANG>/")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    root = args.root.resolve()

    if args.init_locale:
        try:
            created = init_locale(root, args.init_locale)
        except ValueError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1
        if created:
            print(f"Initialized locale '{args.init_locale}': " + ", ".join(created))
        else:
            print(f"Locale '{args.init_locale}' already initialized (no files overwritten).")
        if not any([args.check, args.extract, args.update_hashes, args.prune_orphans, args.reconcile_moves, args.coverage_md]):
            return 0

    if not any([args.check, args.extract, args.update_hashes, args.prune_orphans, args.reconcile_moves, args.coverage_md]):
        parser.print_help()
        return 0

    canon = load_canonical(root)
    langs = _resolve_langs(root, args.lang)
    if not langs:
        print("No non-English locales found under locales/.")
        return 0

    if args.reconcile_moves:
        for lang in langs:
            moved = reconcile_moves(root, lang, canon)
            print(f"[{lang}] Reconciled {moved} moved program(s).")

    if args.prune_orphans:
        for lang in langs:
            pruned = prune_orphans(root, lang, canon)
            print(f"[{lang}] Pruned {pruned} orphan item(s).")

    if args.update_hashes:
        for lang in langs:
            updated = update_hashes(root, lang, canon)
            print(f"[{lang}] Updated {updated} hash(es).")

    if args.extract:
        if len(langs) != 1:
            print("ERROR: --extract requires a single --lang (e.g. --lang id).", file=sys.stderr)
            return 1
        total = extract_pending(root, langs[0], canon, args.extract, include_same_as_en=args.include_same_as_en)
        print(f"[{langs[0]}] Extracted {total} pending item(s) to {args.extract}")

    reports: list[LocaleReport] = []
    if args.check or args.coverage_md:
        for lang in langs:
            reports.append(audit_locale(root, lang, canon))

    if args.coverage_md:
        print(format_coverage_md(reports), end="")

    exit_code = 0
    if args.check:
        emit_gha = os.environ.get("GITHUB_ACTIONS") == "true" or args.github_summary
        for r in reports:
            _emit_annotations(r, emit_gha=emit_gha)
            status = "FAIL" if (r.structural_errors or (args.fail_on_orphan and r.orphans)) else "OK"
            print(
                f"[{r.lang}] {status}: "
                f"{len(r.structural_errors)} structural, "
                f"{len(r.orphans)} orphan, "
                f"{len(r.missing)} missing, "
                f"{len(r.stale)} stale, "
                f"{len(r.same_as_en)} same-as-en"
            )
            for err in r.structural_errors[:20]:
                print(f"  ERROR {err.file} ({err.key}): {err.message}")
            if r.structural_errors:
                exit_code = 1
            if args.fail_on_orphan and r.orphans:
                exit_code = 1
        if args.github_summary:
            _write_github_summary(reports)

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
