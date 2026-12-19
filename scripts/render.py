#!/usr/bin/env python3
"""Shared, compact Markdown renderer for every VDP Atlas dataset.

Principle: rich data, minimal presentation. Uninformative metadata
(null / unknown / none / empty) is omitted entirely at this layer; the JSON
sources are untouched. Safety-relevant state (paused/closed/invite-only,
restrictions, passive-only, unverified external) is never hidden in a fold.
"""
from __future__ import annotations

import pathlib
import string
import sys
from typing import Any

_SCRIPTS_DIR = str(pathlib.Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

import i18n  # noqa: E402
from dataset import clean_display_name, clean_note_prose, is_uninformative, present_list, present_str  # noqa: E402

_REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
_UI_CACHE: dict[tuple[str, str, float, float], dict[str, Any]] = {}

# Icons are local thesvg UI SVG files under assets/icons/ (CC BY 4.0, see
# notice/README.md), referenced as <img> tags because GitHub strips inline
# <svg> from Markdown. Every icon carries a meaningful localized alt/title
# (screen readers and hover), and important state is always repeated as
# text next to the icon, never carried by the icon alone. Icon colors are
# mid-tone fills chosen to stay legible on GitHub's light and dark themes.
ICON_LABEL = {
    "coins": ("Monetary bounty", "Bounty berbayar"),
    "shield": ("Safe harbor: stated/partial (as stated, not verified)", "Safe harbor: tertulis/parsial (menurut sumber, belum terverifikasi)"),
    "shield-check": ("Safe harbor: explicit (verified)", "Safe harbor: eksplisit (terverifikasi)"),
    "trophy": ("Hall of Fame", "Hall of Fame"),
    "certificate": ("Certificate", "Sertifikat"),
    "award": ("Public credit", "Kredit publik"),
    "mail": ("Appreciation letter", "Surat apresiasi"),
    "gift": ("Swag / token reward", "Suvenir / imbalan token"),
    "lock": ("Restricted or invite-only (see text)", "Terbatas atau khusus undangan (lihat teks)"),
    "inbox": ("Passive reporting only, no testing authorization", "Pelaporan pasif saja, tanpa izin pengujian"),
    "badge-check": ("CVE credit", "Kredit CVE"),
    "chart-column": ("Leaderboard", "Papan peringkat"),
}
# Canonical legend order; a page legend only lists icons it actually uses.
LEGEND_ORDER = [
    "coins", "shield", "shield-check", "trophy", "certificate", "award",
    "mail", "gift", "badge-check", "chart-column", "lock", "inbox",
]

RECOGNITION_ICONS = {
    "hall_of_fame": "trophy",
    "certificate": "certificate",
    "letter": "mail",
    "swag": "gift",
    "thanks": "award",
    "cve": "badge-check",
    "leaderboard": "chart-column",
}
RECOGNITION_LABEL = {
    "en": {"hall_of_fame": "Hall of Fame", "thanks": "Thank-you credit", "letter": "Appreciation letter",
           "certificate": "Certificate", "cve": "CVE credit", "leaderboard": "Leaderboard",
           "swag": "Swag", "discretionary": "Discretionary recognition"},
    "id": {"hall_of_fame": "Hall of Fame", "thanks": "Ucapan terima kasih", "letter": "Surat apresiasi",
           "certificate": "Sertifikat", "cve": "Kredit CVE", "leaderboard": "Papan peringkat",
           "swag": "Suvenir", "discretionary": "Pengakuan opsional"},
}
REWARD_LABEL = {
    "en": {"paid": "Paid bounty", "token": "Swag / points", "discretionary": "Discretionary reward"},
    "id": {"paid": "Bounty berbayar", "token": "Suvenir / poin", "discretionary": "Imbalan opsional"},
}
SAFE_HARBOR_LABEL = {
    "en": {"explicit": "Explicit", "partial": "Partial"},
    "id": {"explicit": "Eksplisit", "partial": "Parsial"},
}
STATE_LABEL_EN = {"paused": "paused", "closed": "closed", "invite_only": "invite-only"}


def _get_ui(lang: str = "en", root: pathlib.Path | None = None, ui: dict[str, Any] | None = None) -> dict[str, Any]:
    if ui is not None:
        return ui
    base = pathlib.Path(root) if root is not None else _REPO_ROOT
    en_path = base / "locales" / i18n.BASE_LANG / "ui.json"
    lang_path = base / "locales" / lang / "ui.json"
    en_mtime = en_path.stat().st_mtime if en_path.is_file() else -1.0
    lang_mtime = lang_path.stat().st_mtime if lang_path.is_file() else -1.0
    key = (str(base), lang, en_mtime, lang_mtime)
    if key in _UI_CACHE:
        return _UI_CACHE[key]
    try:
        loaded = i18n.load_ui(base, lang) if (en_mtime >= 0 or lang_mtime >= 0) else {}
    except Exception:
        loaded = {}
    _UI_CACHE[key] = loaded
    return loaded


def _ui_str(ui: dict[str, Any], section: str, key: str, default: str) -> str:
    sec = ui.get(section)
    if isinstance(sec, dict):
        val = sec.get(key)
        if isinstance(val, str) and val != "":
            return val
    return default


def icon_label(name: str, lang: str = "en", root: pathlib.Path | None = None, ui: dict[str, Any] | None = None) -> str:
    fallback = ICON_LABEL.get(name, ("", ""))[1 if lang == "id" else 0]
    return _ui_str(_get_ui(lang, root, ui), "icons", name, fallback)


def recognition_label(key: str, lang: str = "en", root: pathlib.Path | None = None, ui: dict[str, Any] | None = None) -> str:
    fallback = RECOGNITION_LABEL.get(lang, RECOGNITION_LABEL["en"]).get(key, "")
    return _ui_str(_get_ui(lang, root, ui), "recognition", key, fallback)


def reward_label(key: str, lang: str = "en", root: pathlib.Path | None = None, ui: dict[str, Any] | None = None) -> str:
    fallback = REWARD_LABEL.get(lang, REWARD_LABEL["en"]).get(key, "")
    return _ui_str(_get_ui(lang, root, ui), "reward", key, fallback)


def safe_harbor_label(key: str, lang: str = "en", root: pathlib.Path | None = None, ui: dict[str, Any] | None = None) -> str:
    fallback = SAFE_HARBOR_LABEL.get(lang, SAFE_HARBOR_LABEL["en"]).get(key, "")
    return _ui_str(_get_ui(lang, root, ui), "safe_harbor", key, fallback)


def icon(
    name: str,
    lang: str = "en",
    base: str = "",
    *,
    root: pathlib.Path | None = None,
    ui: dict[str, Any] | None = None,
) -> str:
    label = icon_label(name, lang, root, ui).replace('"', "&quot;")
    return f'<img src="{base}assets/icons/{name}.svg" width="16" height="16" alt="{label}" title="{label}">'


def _restriction_text(p: dict, lang: str = "en") -> str:
    """Extract restriction text from either multilingual or single-lang hydrated programs."""
    restr = p.get("restriction")
    if not isinstance(restr, dict):
        return ""
    if "description" in restr:
        return present_str(restr.get("description"))
    return present_str(restr.get(lang) or restr.get(i18n.BASE_LANG))


def page_icons_self(programs, lang: str = "en") -> set:
    used: set = set()
    for p in programs:
        used.update(self_entry_icons(p, lang))
    return used


def page_icons_hosted(entries) -> set:
    used: set = set()
    for e in entries:
        used.update(hosted_entry_icons(e))
    return used


def esc_text(s) -> str:
    return str(s).replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def safe_url(u) -> str:
    return str(u).strip().replace("(", "%28").replace(")", "%29").replace(" ", "%20")


def link(name, url) -> str:
    label = esc_text(name)
    # Escape brackets so a stray ] cannot break the link.
    label = label.replace("[", "\\[").replace("]", "\\]")
    url = present_str(url)
    return f"[{label}]({safe_url(url)})" if url else f"**{label}**"


def legend(
    lang: str = "en",
    icon_base: str = "",
    icons=None,
    *,
    root: pathlib.Path | None = None,
    ui: dict[str, Any] | None = None,
) -> str:
    """Collapsed icon legend listing only ``icons`` (default: all known).

    Pages pass the set of icons their entries actually use, so a legend
    never documents icons that cannot appear there (e.g. no legend at all
    on external-reference pages, whose entries carry no icons).
    """
    wanted = [n for n in LEGEND_ORDER if icons is None or n in icons]
    if not wanted:
        return ""
    ui_doc = _get_ui(lang, root, ui)
    title = _ui_str(
        ui_doc,
        "labels",
        "icon_legend_title",
        "Legenda ikon" if lang == "id" else "Icon legend",
    )
    rows = [f"- {icon(name, lang, icon_base, ui=ui_doc)} {icon_label(name, lang, ui=ui_doc)}" for name in wanted]
    default_note = (
        "*Tidak adanya ikon bukan bukti bahwa fitur tersebut tidak tersedia; selalu periksa kebijakan resmi di situs sumber.*"
        if lang == "id"
        else "*Absence of an icon does not prove a feature is unavailable; always check the official policy at the source.*"
    )
    note = _ui_str(ui_doc, "labels", "icon_legend_note", default_note)
    return "\n".join([
        "<details>",
        f"<summary><strong>{title}</strong></summary>",
        "",
        *rows,
        "",
        note,
        "",
        "</details>",
    ])


def alpha_nav(names, prefix: str = "letter") -> str:
    """One-line A-Z jump navigation to ``#<prefix>-x`` anchors on the page."""
    letters = sorted({(n.strip()[0].upper() if n.strip() and n.strip()[0] in _ASCII_LETTERS else "#") for n in names})
    bits = []
    for ch in letters:
        key = "other" if ch == "#" else ch.lower()
        label = "#" if ch == "#" else ch
        bits.append(f"[{label}](#{prefix}-{key})")
    return " · ".join(bits)


def alpha_anchor(name: str, prefix: str = "letter") -> str:
    ch = (name or "").strip()[:1] or "#"
    key = ch.lower() if ch in _ASCII_LETTERS else "other"
    return f'<a id="{prefix}-{key}"></a>'


_ASCII_LETTERS = string.ascii_letters


def _dedup_icons(icons: list[str]) -> list[str]:
    seen: list[str] = []
    for i in icons:
        if i and i not in seen:
            seen.append(i)
    return seen


def self_entry_icons(p: dict, lang: str = "en") -> list[str]:
    """Icons shown on a self-hosted entry headline, deduplicated.

    Deduplication matters: 'swag' recognition and a 'token' reward both
    map to the gift icon, and the lock icon must appear at most once even
    though restrictions are rendered separately from the flag icons.
    """
    icons: list[str] = []
    if p.get("program_type") == "passive":
        icons.append("inbox")
    if p.get("reward") == "paid":
        icons.append("coins")
    sh = present_str(p.get("safe_harbor"))
    if sh == "explicit":
        icons.append("shield-check")
    elif sh == "partial":
        icons.append("shield")
    for rec in present_list(p.get("recognition")):
        if rec in RECOGNITION_ICONS:
            icons.append(RECOGNITION_ICONS[rec])
    if p.get("reward") == "token":
        icons.append("gift")
    if _restriction_text(p, lang):
        icons.append("lock")
    return _dedup_icons(icons)


def hosted_entry_icons(e: dict) -> list[str]:
    icons: list[str] = []
    if e.get("offers_bounties") is True:
        icons.append("coins")
    if present_str(e.get("safe_harbor")) in ("stated", "partial"):
        icons.append("shield")
    if present_str(e.get("submission_state")) == "invite_only":
        icons.append("lock")
    return _dedup_icons(icons)


def render_self_entry(
    p: dict,
    country_en: str,
    is_global: bool,
    lang: str,
    icon_base: str = "",
    *,
    root: pathlib.Path | None = None,
    ui: dict[str, Any] | None = None,
) -> str:
    """One compact bullet: linked name, conditional icons, textual state.

    No per-entry detail block: repeating an "Additional information"
    fold thousands of times is pure clutter. Full metadata lives in the
    JSON datasets; this list only needs to be scannable. The one piece of
    text that always stays visible is an eligibility restriction.
    """
    is_id = lang == "id"
    ui_doc = _get_ui(lang, root, ui)
    dname = clean_display_name(p["name"], country_en, is_global)
    headline = link(dname, present_str(p.get("official_url")))
    icons = self_entry_icons(p, lang)
    parts = [headline]
    if icons:
        parts.append(" ".join(icon(name, lang, icon_base, ui=ui_doc) for name in icons))
    sh = present_str(p.get("safe_harbor"))
    if sh == "partial":
        parts.append(_ui_str(ui_doc, "labels", "partial_tag", "(parsial)" if is_id else "(partial)"))
    if p.get("program_type") == "passive":
        parts.append(_ui_str(ui_doc, "labels", "passive_tag", "(pasif)" if is_id else "(passive)"))
    lines = ["- " + " ".join(parts)]
    restr_text = _restriction_text(p, lang)
    if restr_text:
        # Restriction on its own continuation line keeps the headline
        # scannable without hiding a safety-relevant condition.
        lines.append(f"  - {esc_text(restr_text)}")
    return "\n".join(lines)


# Backwards-compatible names (older imports/tests may reference them).
def format_active_card(p: dict, country_en: str, is_global: bool, lang: str, icon_base: str = "") -> str:
    return render_self_entry(p, country_en, is_global, lang, icon_base)


def format_passive_line(p: dict, country_en: str, is_global: bool, lang: str, icon_base: str = "") -> str:
    return render_self_entry(p, country_en, is_global, lang, icon_base)


def render_hosted_entry(
    e: dict,
    icon_base: str = "",
    *,
    root: pathlib.Path | None = None,
    ui: dict[str, Any] | None = None,
) -> str:
    """Compact hosted bullet: link, bounty/safe-harbor icons, textual state.

    Scraper metadata (scope counts, reward ranges, inferred country, ...)
    is deliberately not listed: 76% of hosted records have unknown safe
    harbor, so a metadata-first layout would mostly render blanks. The
    full record remains in the platform JSON. 'stated'/'partial' keep the
    shield icon and are never upgraded to verified 'explicit'.
    """
    ui_doc = _get_ui("en", root, ui)
    headline = link(str(e.get("name", "")).strip(), e.get("program_url"))
    icons = hosted_entry_icons(e)
    parts = [headline]
    if icons:
        parts.append(" ".join(icon(name, "en", icon_base, ui=ui_doc) for name in icons))
    if present_str(e.get("safe_harbor")) == "partial":
        parts.append(_ui_str(ui_doc, "labels", "partial_tag", "(partial)"))
    state_text = STATE_LABEL_EN.get(present_str(e.get("submission_state")), "")
    if state_text:
        parts.append(f"({state_text})")
    return "- " + " ".join(parts)


def render_external_entry(e: dict) -> str:
    """Bare bullet: external references carry no icons or metadata here.

    Their unverified, not-counted-as-active status is stated once in the
    page header; per-entry decoration would bury the links and imply a
    verification that never happened.
    """
    return "- " + link(str(e.get("name", "")).strip(), e.get("program_url"))
