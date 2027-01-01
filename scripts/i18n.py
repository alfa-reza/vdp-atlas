#!/usr/bin/env python3
"""Stdlib-only internationalization (i18n) loader and hydrator for VDP Atlas.

Canonical English records live in ``data/`` with flat string fields:
  - ``data/countries.json``: ``name``
  - ``data/do-not-test.json``: ``summary``
  - ``data/self-hosted/<cc>.json``: ``notes`` (str), ``reward_details`` (str | null),
    ``restriction`` (``{type, description}`` | null)

Localized overlays live in ``locales/<lang>/``:
  - ``locales/<lang>/ui.json``
  - ``locales/<lang>/countries.json``
  - ``locales/<lang>/do-not-test.json``
  - ``locales/<lang>/self-hosted/<cc>.json``

Raw JSON on disk is never mutated; hydration always returns new dicts.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
from typing import Any

BASE_LANG = "en"
LOCALE_SCHEMA_VERSION = "1"
LANG_RE = re.compile(r"^[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})*$")
SELF_HOSTED_FIELDS = ("notes", "reward_details", "restriction")


def normalize_text(text: str | None) -> str:
    """Normalize CRLF/CR line endings and collapse whitespace runs."""
    if not text:
        return ""
    s = str(text).replace("\r\n", "\n").replace("\r", "\n").strip()
    return re.sub(r"\s+", " ", s)


def short_hash(text: str | None) -> str:
    """Return an 8-char lowercase SHA-256 hex digest of normalized text."""
    normalized = normalize_text(text)
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:8]


def _read_json(path: pathlib.Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def ordered_locales(codes) -> list[str]:
    """One stable order for rendering, hydration, validation and exports."""
    return sorted(set(codes), key=lambda code: ({"en": 0, "id": 1}.get(code, 2), code))


def list_locales(root: pathlib.Path, *, include_base: bool = True) -> list[str]:
    """List available locale codes under ``<root>/locales/``."""
    locales_dir = pathlib.Path(root) / "locales"
    if not locales_dir.is_dir():
        return []
    found: list[str] = []
    for child in locales_dir.iterdir():
        if not child.is_dir():
            continue
        code = child.name
        if code == "all" or not LANG_RE.fullmatch(code):
            continue
        if not include_base and code == BASE_LANG:
            continue
        found.append(code)
    return ordered_locales(found)


def load_locale(root: pathlib.Path, lang: str) -> dict[str, Any]:
    """Load all data translation overlays for ``lang`` into a structured bundle.

    For the canonical base language (``"en"``) or any missing overlay files,
    returns empty maps cleanly without raising.
    """
    locale_dir = pathlib.Path(root) / "locales" / lang
    bundle: dict[str, Any] = {
        "lang": lang,
        "countries": {},
        "do_not_test": {},
        "self_hosted": {},
        "self_hosted_by_cc": {},
        "hashes": {
            "countries": {},
            "do_not_test": {},
            "self_hosted": {},
        },
        "meta": {
            "countries": {},
            "do_not_test": {},
            "self_hosted": {},
        },
    }
    if lang == BASE_LANG or not locale_dir.is_dir():
        return bundle

    countries_file = locale_dir / "countries.json"
    if countries_file.is_file():
        doc = _read_json(countries_file)
        bundle["countries"] = dict(doc.get("entries") or {})
        bundle["hashes"]["countries"] = dict(doc.get("_hashes") or {})
        bundle["meta"]["countries"] = dict(doc.get("_meta") or {})

    dnt_file = locale_dir / "do-not-test.json"
    if dnt_file.is_file():
        doc = _read_json(dnt_file)
        bundle["do_not_test"] = dict(doc.get("entries") or {})
        bundle["hashes"]["do_not_test"] = dict(doc.get("_hashes") or {})
        bundle["meta"]["do_not_test"] = dict(doc.get("_meta") or {})

    sh_dir = locale_dir / "self-hosted"
    if sh_dir.is_dir():
        for shard in sorted(sh_dir.glob("*.json")):
            cc = shard.stem.upper()
            doc = _read_json(shard)
            entries = dict(doc.get("entries") or {})
            hashes = dict(doc.get("_hashes") or {})
            bundle["self_hosted_by_cc"][cc] = entries
            bundle["meta"]["self_hosted"][cc] = dict(doc.get("_meta") or {})
            for pid, fields in entries.items():
                if isinstance(fields, dict):
                    bundle["self_hosted"][pid] = dict(fields)
            for pid, fhashes in hashes.items():
                if isinstance(fhashes, dict):
                    bundle["hashes"]["self_hosted"][pid] = dict(fhashes)

    return bundle


def load_all_locales(
    root: pathlib.Path,
    langs: list[str] | None = None,
    *,
    include_base: bool = False,
) -> dict[str, dict[str, Any]]:
    """Load multiple locale bundles keyed by language code."""
    target_langs = langs if langs is not None else list_locales(root, include_base=include_base)
    return {code: load_locale(root, code) for code in target_langs}


def _deep_merge_ui(base: Any, overlay: Any) -> Any:
    if isinstance(base, dict) and isinstance(overlay, dict):
        merged: dict[str, Any] = {}
        for k, v in base.items():
            if k == "_meta":
                continue
            if k in overlay:
                merged[k] = _deep_merge_ui(v, overlay[k])
            else:
                merged[k] = _deep_merge_ui(v, None)
        for k, v in overlay.items():
            if k == "_meta" or k in merged:
                continue
            merged[k] = _deep_merge_ui(None, v)
        return merged
    if isinstance(overlay, str):
        if overlay != "":
            return overlay
        return base if isinstance(base, str) else ""
    if isinstance(overlay, dict):
        return {k: _deep_merge_ui(None, v) for k, v in overlay.items() if k != "_meta"}
    if isinstance(base, dict):
        return {k: _deep_merge_ui(v, None) for k, v in base.items() if k != "_meta"}
    return base if overlay is None else overlay


def load_ui(root: pathlib.Path, lang: str = BASE_LANG) -> dict[str, Any]:
    """Load UI strings for ``lang`` with deep fallback to ``locales/en/ui.json``."""
    locales_dir = pathlib.Path(root) / "locales"
    en_path = locales_dir / BASE_LANG / "ui.json"
    en_doc = _read_json(en_path) if en_path.is_file() else {}
    if lang == BASE_LANG:
        return json.loads(json.dumps(en_doc))

    lang_path = locales_dir / lang / "ui.json"
    if not lang_path.is_file():
        return json.loads(json.dumps(en_doc))

    lang_doc = _read_json(lang_path)
    merged = _deep_merge_ui(en_doc, lang_doc)
    if not isinstance(merged, dict):
        merged = {}
    meta = dict(lang_doc.get("_meta") or en_doc.get("_meta") or {"lang": lang, "schema_version": LOCALE_SCHEMA_VERSION})
    out: dict[str, Any] = {"_meta": meta}
    out.update(merged)
    return out


def locale_name(root: pathlib.Path, lang: str, *, native: bool = True, ui=None) -> str:
    """Read a locale's own display name, never inherited English metadata."""
    meta = (load_ui(root, lang) if ui is None else ui).get("_meta", {})
    if meta.get("lang") != lang:
        return lang
    keys = ("native_name", "english_name") if native else ("english_name", "native_name")
    for key in keys:
        value = meta.get(key)
        if isinstance(value, str) and value.strip():
            return value
    return lang


def _normalize_bundles(bundles: dict[str, Any] | None) -> dict[str, dict[str, Any]]:
    """Accept either ``{lang: bundle}`` or a single bundle dict from ``load_locale``."""
    if not bundles:
        return {}
    if (
        isinstance(bundles.get("lang"), str)
        and "self_hosted" in bundles
        and "countries" in bundles
        and "do_not_test" in bundles
    ):
        return {bundles["lang"]: bundles}
    return {
        k: v
        for k, v in bundles.items()
        if isinstance(k, str) and isinstance(v, dict)
    }


def _target_langs(bundle_map: dict[str, dict[str, Any]]) -> list[str]:
    return ordered_locales([BASE_LANG, *bundle_map])


def _pick_translation(translated: Any, fallback: str) -> str:
    if isinstance(translated, str) and translated.strip() != "":
        return translated
    return fallback


def hydrate_program(
    p: dict[str, Any],
    bundles: dict[str, Any] | None = None,
    *,
    lang: str = "all",
) -> dict[str, Any]:
    """Hydrate a canonical English self-hosted program record.

    - ``lang="all"`` (default): returns bilingual/multilingual objects for
      ``notes``, ``reward_details`` (preserving ``None``), and ``restriction``
      (preserving ``None``, with ``{type, en, <lang>, ...}``).
    - ``lang="<code >"`` (e.g. ``"en"``, ``"id"``): returns flat canonical shape
      localized to that single language with English fallback.

    Preserves empty ``notes`` (``""``) and ``None`` for ``reward_details`` and
    ``restriction`` across all modes.
    """
    bundle_map = _normalize_bundles(bundles)
    pid = str(p.get("id") or "")
    item = dict(p)

    en_notes = p.get("notes")
    en_notes_str = en_notes if isinstance(en_notes, str) else ""

    en_rd = p.get("reward_details")
    en_restr = p.get("restriction")

    if lang == "all":
        langs = _target_langs(bundle_map)

        # notes: preserve empty string ""
        notes_map: dict[str, str] = {BASE_LANG: en_notes_str}
        for code in langs:
            if code == BASE_LANG:
                continue
            if en_notes_str == "":
                notes_map[code] = ""
            else:
                entry = (bundle_map.get(code, {}).get("self_hosted") or {}).get(pid) or {}
                notes_map[code] = _pick_translation(entry.get("notes"), en_notes_str)
        item["notes"] = notes_map

        # reward_details: preserve None and empty string ""
        if en_rd is None:
            item["reward_details"] = None
        else:
            en_rd_str = en_rd if isinstance(en_rd, str) else ""
            rd_map: dict[str, str] = {BASE_LANG: en_rd_str}
            for code in langs:
                if code == BASE_LANG:
                    continue
                if en_rd_str == "":
                    rd_map[code] = ""
                else:
                    entry = (bundle_map.get(code, {}).get("self_hosted") or {}).get(pid) or {}
                    rd_map[code] = _pick_translation(entry.get("reward_details"), en_rd_str)
            item["reward_details"] = rd_map

        # restriction: preserve None
        if not isinstance(en_restr, dict):
            item["restriction"] = None
        else:
            en_desc = str(en_restr.get("description") or "")
            restr_out: dict[str, Any] = {
                "type": en_restr.get("type"),
                BASE_LANG: en_desc,
            }
            for code in langs:
                if code == BASE_LANG:
                    continue
                entry = (bundle_map.get(code, {}).get("self_hosted") or {}).get(pid) or {}
                restr_out[code] = _pick_translation(entry.get("restriction"), en_desc)
            item["restriction"] = restr_out

        return item

    # Single-language flat hydration
    if lang == BASE_LANG:
        item["notes"] = en_notes_str
        item["reward_details"] = None if en_rd is None else (en_rd if isinstance(en_rd, str) else "")
        item["restriction"] = (
            {"type": en_restr.get("type"), "description": str(en_restr.get("description") or "")}
            if isinstance(en_restr, dict)
            else None
        )
        return item

    entry = (bundle_map.get(lang, {}).get("self_hosted") or {}).get(pid) or {}
    item["notes"] = "" if en_notes_str == "" else _pick_translation(entry.get("notes"), en_notes_str)
    if en_rd is None:
        item["reward_details"] = None
    else:
        en_rd_str = en_rd if isinstance(en_rd, str) else ""
        item["reward_details"] = "" if en_rd_str == "" else _pick_translation(entry.get("reward_details"), en_rd_str)
    if not isinstance(en_restr, dict):
        item["restriction"] = None
    else:
        en_desc = str(en_restr.get("description") or "")
        item["restriction"] = {
            "type": en_restr.get("type"),
            "description": _pick_translation(entry.get("restriction"), en_desc),
        }
    return item


def hydrate_country(
    c: dict[str, Any],
    bundles: dict[str, Any] | None = None,
    *,
    lang: str = "all",
) -> dict[str, Any]:
    """Hydrate a canonical English country record.

    - ``lang="all"``: ``{country_code, slug, name_en, name_<lang>, ...}``
    - ``lang="<code>"``: ``{country_code, slug, name}``
    """
    bundle_map = _normalize_bundles(bundles)
    cc = str(c.get("country_code") or "")
    en_name = str(c.get("name") or "")

    if lang == "all":
        out: dict[str, Any] = {
            "country_code": cc,
            "slug": c.get("slug", ""),
            "name_en": en_name,
        }
        for code in _target_langs(bundle_map):
            if code == BASE_LANG:
                continue
            tr = (bundle_map.get(code, {}).get("countries") or {}).get(cc)
            out[f"name_{code}"] = _pick_translation(tr, en_name)
        return out

    if lang == BASE_LANG:
        return {
            "country_code": cc,
            "slug": c.get("slug", ""),
            "name": en_name,
        }

    tr = (bundle_map.get(lang, {}).get("countries") or {}).get(cc)
    return {
        "country_code": cc,
        "slug": c.get("slug", ""),
        "name": _pick_translation(tr, en_name),
    }


def hydrate_dnt(
    d: dict[str, Any],
    bundles: dict[str, Any] | None = None,
    *,
    lang: str = "all",
) -> dict[str, Any]:
    """Hydrate a canonical English do-not-test record.

    - ``lang="all"``: replaces ``summary`` with ``summary_en``, ``summary_<lang>``, ...
    - ``lang="<code>"``: keeps flat ``summary`` localized to ``lang`` with English fallback.
    """
    bundle_map = _normalize_bundles(bundles)
    did = str(d.get("id") or "")
    en_summary = str(d.get("summary") or "")

    if lang == "all":
        langs = _target_langs(bundle_map)
        out: dict[str, Any] = {}
        inserted = False
        for k, v in d.items():
            if k == "summary":
                out["summary_en"] = en_summary
                for code in langs:
                    if code == BASE_LANG:
                        continue
                    tr = (bundle_map.get(code, {}).get("do_not_test") or {}).get(did)
                    out[f"summary_{code}"] = _pick_translation(tr, en_summary)
                inserted = True
            else:
                out[k] = v
        if not inserted:
            out["summary_en"] = en_summary
            for code in langs:
                if code == BASE_LANG:
                    continue
                tr = (bundle_map.get(code, {}).get("do_not_test") or {}).get(did)
                out[f"summary_{code}"] = _pick_translation(tr, en_summary)
        return out

    out = dict(d)
    if lang == BASE_LANG:
        out["summary"] = en_summary
        return out

    tr = (bundle_map.get(lang, {}).get("do_not_test") or {}).get(did)
    out["summary"] = _pick_translation(tr, en_summary)
    return out


def hydrate_program_lang(
    p: dict[str, Any],
    bundle: dict[str, Any] | None,
    lang: str,
) -> dict[str, Any]:
    """Single-language convenience wrapper around ``hydrate_program``."""
    return hydrate_program(p, bundle, lang=lang)


def hydrate_country_lang(
    c: dict[str, Any],
    bundle: dict[str, Any] | None,
    lang: str,
) -> dict[str, Any]:
    """Single-language convenience wrapper around ``hydrate_country``."""
    return hydrate_country(c, bundle, lang=lang)


def hydrate_dnt_lang(
    d: dict[str, Any],
    bundle: dict[str, Any] | None,
    lang: str,
) -> dict[str, Any]:
    """Single-language convenience wrapper around ``hydrate_dnt``."""
    return hydrate_dnt(d, bundle, lang=lang)


def hydrate_dataset(
    programs: list[dict[str, Any]],
    countries: list[dict[str, Any]],
    dnt: list[dict[str, Any]],
    bundles: dict[str, Any] | None = None,
    *,
    lang: str = "all",
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """Hydrate programs, countries, and do-not-test lists in one call."""
    return (
        [hydrate_program(p, bundles, lang=lang) for p in programs],
        [hydrate_country(c, bundles, lang=lang) for c in countries],
        [hydrate_dnt(d, bundles, lang=lang) for d in dnt],
    )
