#!/usr/bin/env python3
"""Shared dataset loaders/normalisation helpers for VDP Atlas generators.

Raw JSON on disk is never mutated. This module is the single place that knows
where each dataset lives and how platform files split into hosted listings
vs. external directory references.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

_SCRIPTS_DIR = str(pathlib.Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

import i18n  # noqa: E402

PLATFORM_NAMES = {
    "hackerone-hosted": "HackerOne (Hosted)",
    "hackerone-external": "HackerOne (External Directory)",
    "bugcrowd": "Bugcrowd",
    "intigriti": "Intigriti",
    "yeswehack": "YesWeHack",
    "immunefi": "Immunefi",
    "bugbountych": "Bug Bounty CH (SignalFisher)",
    "gobugfree": "GoBugFree",
    "whitehub": "WhiteHub",
    "bugbase": "Bugbase",
    "hackenproof": "HackenProof",
    "bugbop": "Bugbop",
    "standoff365": "Standoff 365",
    "issuehunt": "IssueHunt",
    "redstorm": "RedStorm",
    "secuna": "Secuna",
}

EXTERNAL_PLATFORMS = {"hackerone-external"}

# Values that carry no information at the presentation layer. `false` and `0`
# are deliberately NOT in this set: they are meaningful, field-dependent values.
_UNINFORMATIVE = {"unknown", "none", "n/a", "na", "not available", "not specified", "-", "null"}


def is_uninformative(value) -> bool:
    """True for null/empty/unknown/none-style placeholder values (render only)."""
    if value is None:
        return True
    if isinstance(value, str):
        return value.strip().lower() in _UNINFORMATIVE or not value.strip()
    if isinstance(value, (list, tuple, dict, set)):
        return len(value) == 0
    return False


def present_str(value) -> str:
    """Return stripped string, or '' when uninformative."""
    if is_uninformative(value):
        return ""
    return str(value).strip()


def present_list(values) -> list:
    if not values:
        return []
    return [v for v in values if not is_uninformative(v)]


def load_self_hosted(root: pathlib.Path) -> list[dict]:
    root = pathlib.Path(root)
    out: list[dict] = []
    for pfile in sorted((root / "data" / "self-hosted").glob("*.json")):
        out.extend(json.loads(pfile.read_text(encoding="utf-8")))
    return out


def load_countries(root: pathlib.Path) -> list[dict]:
    root = pathlib.Path(root)
    return json.loads((root / "data" / "countries.json").read_text(encoding="utf-8"))


def load_do_not_test(root: pathlib.Path) -> list[dict]:
    root = pathlib.Path(root)
    return json.loads((root / "data" / "do-not-test.json").read_text(encoding="utf-8"))


def load_hydrated_dataset(
    root: pathlib.Path,
    langs: list[str] | None = None,
    lang: str = "all",
) -> tuple[list[dict], list[dict], list[dict]]:
    """Load canonical English data/ and hydrate with locales/ overlays.

    - ``lang="all"`` (default): hydrates multilingual objects/fields across all
      requested or discovered non-base locales (e.g. ``en``, ``id``).
    - ``lang="en"`` / ``lang="id"`` / ...: hydrates flat single-language fields
      with English fallback for missing or empty translations.
    """
    root = pathlib.Path(root)
    programs = load_self_hosted(root)
    countries = load_countries(root)
    dnt = load_do_not_test(root)

    if lang == "all":
        bundles = i18n.load_all_locales(root, langs=langs, include_base=False)
        return i18n.hydrate_dataset(programs, countries, dnt, bundles, lang="all")

    if lang == i18n.BASE_LANG:
        return i18n.hydrate_dataset(programs, countries, dnt, None, lang=i18n.BASE_LANG)

    bundle = i18n.load_locale(root, lang)
    return i18n.hydrate_dataset(programs, countries, dnt, bundle, lang=lang)


def load_platform_docs(root: pathlib.Path) -> list[dict]:
    """Return [{stem, name, kind, schema_version, synced_at, entries, has_scopes}] sorted by stem."""
    root = pathlib.Path(root)
    plat_dir = root / "data" / "platforms"
    scopes_dir = plat_dir / "scopes"
    docs: list[dict] = []
    if not plat_dir.is_dir():
        return docs
    for pfile in sorted(plat_dir.glob("*.json")):
        doc = json.loads(pfile.read_text(encoding="utf-8"))
        entries = sorted(doc.get("programs", []), key=lambda e: str(e.get("name", "")).lower())
        docs.append({
            "stem": pfile.stem,
            "name": PLATFORM_NAMES.get(pfile.stem, pfile.stem),
            "kind": "external" if pfile.stem in EXTERNAL_PLATFORMS else "hosted",
            "schema_version": doc.get("schema_version", 1),
            "synced_at": doc.get("synced_at", ""),
            "entries": entries,
            "has_scopes": (scopes_dir / pfile.name).is_file(),
        })
    return docs


def load_platform_scopes(root: pathlib.Path, platform: str) -> dict[str, dict]:
    """Return {program_id: {in_scope: [...], out_of_scope: [...]}} for a platform sidecar, or {}."""
    sidecar = pathlib.Path(root) / "data" / "platforms" / "scopes" / f"{platform}.json"
    if not sidecar.is_file():
        return {}
    doc = json.loads(sidecar.read_text(encoding="utf-8"))
    scopes = doc.get("scopes", {})
    return scopes if isinstance(scopes, dict) else {}


def clean_display_name(name: str, country_en: str, is_global: bool) -> str:
    n = name.strip()
    if not is_global:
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
    if contact_email and contact_email.lower() in s.lower():
        em = re.escape(contact_email)
        s = re.sub(rf"\s*[;,]\s*{em}(?:\s*\(PGP[^)]*\))?(?=$|[;,.])", "", s, flags=re.I)
        s = re.sub(rf"^{em}[;,\s]*", "", s, flags=re.I)
        s = re.sub(rf"(?<=\.\s){em}\s*[;,]\s*", "", s, flags=re.I)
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
    # A punctuation-only remainder carries no information.
    if not re.search(r"[A-Za-z0-9]", s):
        return ""
    return s
