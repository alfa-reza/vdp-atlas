#!/usr/bin/env python3
"""Shared collapsible-panel Markdown renderer for every VDP Atlas dataset.

Every entry (self-hosted, hosted platform, external reference) renders as a
GitHub-compatible ``<details><summary>`` panel: the summary line carries the
scanning essentials as plain text (never icon-only), and the body exposes the
full stored record with blank lines around the Markdown list so GitHub renders
it cleanly. Uninformative placeholder values (null / unknown / none / empty)
are omitted; ``False`` and ``0`` are preserved where meaningful.
"""
from __future__ import annotations

import html
import pathlib
import string
import sys
from collections import Counter
from typing import Any

_SCRIPTS_DIR = str(pathlib.Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

import i18n  # noqa: E402
from dataset import clean_display_name, is_uninformative, present_list, present_str  # noqa: E402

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


# Volatile/UI-only platform_data keys omitted from rendered panels to avoid daily diff churn.
_VOLATILE_PLATFORM_KEYS = frozenset({
    "logo_url",
    "organization_icon",
    "statistics",
    "participants_count",
    "hunters_joined",
    "hunters_participating",
    "new_reports_count",
    "accepted_reports",
    "rewarded_reports",
    "total_reports_resolved",
    "rating",
    "updated_at",
    "updated_date",
    "last_update_at",
    "last_updated_at",
    "scope_updated_at",
})
_SEVERITY_ORDER = ("none", "informational", "info", "low", "medium", "high", "critical")


def _esc_summary(s: Any) -> str:
    return html.escape(esc_text(s), quote=False)


def _loc_text(val: Any, lang: str) -> str:
    if isinstance(val, dict):
        if "description" in val:
            return present_str(val.get("description"))
        return present_str(val.get(lang) or val.get(i18n.BASE_LANG))
    return present_str(val)


def _fmt_num_simple(val: Any) -> str:
    if isinstance(val, bool):
        return "yes" if val else "no"
    if isinstance(val, int):
        return f"{val:,}"
    if isinstance(val, float):
        return f"{int(val):,}" if val.is_integer() else f"{val:,.2f}"
    return esc_text(val)


def _fmt_panel(summary_parts: list[str], body_lines: list[str]) -> str:
    summary = " · ".join(p for p in summary_parts if p)
    lines = ["<details>", f"<summary>{summary}</summary>"]
    if body_lines:
        lines.extend(["", *body_lines, ""])
    lines.append("</details>")
    return "\n".join(lines)


def _fmt_bounty_table(table: Any, currency: str = "") -> str:
    if not isinstance(table, list):
        return _fmt_value(table)
    chunks: list[str] = []
    for row in table:
        if not isinstance(row, dict):
            continue
        ordered = [k for k in _SEVERITY_ORDER if k in row and row[k] is not None]
        ordered.extend(k for k in sorted(row) if k not in ordered and row[k] is not None)
        if ordered:
            chunks.append(", ".join(f"{k} {_fmt_num_simple(row[k])}" for k in ordered))
    out = "; ".join(chunks)
    if out and currency:
        out += f" {currency}"
    return out


def _fmt_reward_ranges(ranges: Any, currency: str = "") -> str:
    if not isinstance(ranges, list):
        return _fmt_value(ranges)
    parts: list[str] = []
    for grp in ranges:
        if not isinstance(grp, dict):
            continue
        tiers = grp.get("tiers")
        if not isinstance(tiers, dict) or not tiers:
            continue
        tier_bits: list[str] = []
        for tk in sorted(tiers):
            tv = tiers[tk]
            if not isinstance(tv, dict):
                continue
            lo, hi = tv.get("min"), tv.get("max")
            if lo is not None and hi is not None:
                rng = f"{_fmt_num_simple(lo)}-{_fmt_num_simple(hi)}" if lo != hi else _fmt_num_simple(lo)
            elif hi is not None:
                rng = f"up to {_fmt_num_simple(hi)}"
            elif lo is not None:
                rng = f"from {_fmt_num_simple(lo)}"
            else:
                continue
            tier_bits.append(f"P{tk} {rng}")
        if tier_bits:
            gname = esc_text(grp.get("group_name") or "default")
            cur = f" {currency}" if currency else ""
            parts.append(f"{gname}: {', '.join(tier_bits)}{cur}")
    return "; ".join(parts)


def _fmt_scope_groups(groups: Any) -> str:
    if not isinstance(groups, list):
        return _fmt_value(groups)
    parts: list[str] = []
    for g in groups:
        if not isinstance(g, dict):
            parts.append(esc_text(g))
            continue
        name = present_str(g.get("name") or g.get("group_name") or g.get("identifier"))
        direction = "in" if g.get("is_in_scope") is True else ("out" if g.get("is_in_scope") is False else "")
        cnt = g.get("asset_count")
        bits = [b for b in (name, direction, f"{_fmt_num_simple(cnt)} assets" if cnt is not None else "") if b]
        if bits:
            parts.append(" · ".join(esc_text(b) for b in bits))
    return "; ".join(parts)


def _fmt_value(val: Any) -> str:
    if isinstance(val, bool):
        return "yes" if val else "no"
    if isinstance(val, (int, float)):
        return _fmt_num_simple(val)
    if isinstance(val, str):
        return esc_text(val)
    if isinstance(val, list):
        items = [_fmt_value(v) for v in val if not is_uninformative(v)]
        return ", ".join(x for x in items if x) if all(not isinstance(v, dict) for v in val) else "; ".join(x for x in items if x)
    if isinstance(val, dict):
        pairs = []
        for k in sorted(val):
            v = val[k]
            if v is None or v == "" or v == [] or v == {}:
                continue
            fv = _fmt_value(v)
            if fv:
                pairs.append(f"{k}: {fv}")
        return ", ".join(pairs)
    return esc_text(val)


def _fmt_platform_data(pd: Any, currency: str = "") -> list[str]:
    if not isinstance(pd, dict):
        return []
    lines: list[str] = []
    for k in sorted(pd):
        if k in _VOLATILE_PLATFORM_KEYS:
            continue
        v = pd[k]
        if v is None or v == "" or v == [] or v == {}:
            continue
        if isinstance(v, str) and v.strip().lower() in ("unknown", "none", "n/a", "null"):
            continue
        if k == "bounty_table":
            fv = _fmt_bounty_table(v, currency)
        elif k == "reward_ranges":
            fv = _fmt_reward_ranges(v, currency)
        elif k == "scope_groups":
            fv = _fmt_scope_groups(v)
        else:
            fv = _fmt_value(v)
        if not fv:
            continue
        label = k.replace("_", " ").capitalize()
        lines.append(f"- {label}: {fv}")
    return lines


def _fmt_scope_breakdown(assets: Any) -> str:
    if not isinstance(assets, list) or not assets:
        return ""
    counts = Counter(
        (str(a.get("type") or "other").strip().lower() if isinstance(a, dict) else "other")
        for a in assets
    )
    return ", ".join(f"{t}: {c}" for t, c in sorted(counts.items()))


def _fmt_reward_summary(e: dict) -> str:
    rmin, rmax = e.get("reward_min"), e.get("reward_max")
    cur = present_str(e.get("reward_currency"))
    if rmin is not None and rmax is not None:
        rng = f"{_fmt_num_simple(rmin)}-{_fmt_num_simple(rmax)}" if rmin != rmax else _fmt_num_simple(rmin)
        return f"bounty {rng}" + (f" {cur}" if cur else "")
    if rmax is not None:
        return f"bounty up to {_fmt_num_simple(rmax)}" + (f" {cur}" if cur else "")
    if rmin is not None:
        return f"bounty from {_fmt_num_simple(rmin)}" + (f" {cur}" if cur else "")
    if e.get("offers_bounties") is True:
        return "bounty"
    if e.get("offers_bounties") is False:
        return "no bounty"
    return ""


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
    """Collapsible panel for a hand-verified self-hosted entry (EN/ID)."""
    del icon_base  # kept for backwards-compatible signature
    is_id = lang == "id"
    ui_doc = _get_ui(lang, root, ui)
    L = lambda key, en_def, id_def: _ui_str(ui_doc, "panel", key, id_def if is_id else en_def)  # noqa: E731

    dname = clean_display_name(p["name"], country_en, is_global)
    ptype = present_str(p.get("program_type"))
    reward = present_str(p.get("reward"))
    recs = [r for r in present_list(p.get("recognition")) if r != "none"]
    sh = present_str(p.get("safe_harbor"))
    restr_text = _restriction_text(p, lang)
    restr_type = present_str((p.get("restriction") or {}).get("type")) if isinstance(p.get("restriction"), dict) else ""

    summary = [f"<strong>{_esc_summary(dname)}</strong>"]
    if reward and reward != "none":
        summary.append(_esc_summary(reward_label(reward, lang, ui=ui_doc) or reward))
    elif recs:
        summary.append(_esc_summary(", ".join(recognition_label(r, lang, ui=ui_doc) or r for r in recs[:2])))
    if ptype == "passive":
        summary.append(_esc_summary(L("type_passive", "passive", "pasif")))
    if sh in ("explicit", "partial"):
        sh_lbl = safe_harbor_label(sh, lang, ui=ui_doc) or sh
        summary.append(_esc_summary(L("summary_safe_harbor", "safe harbor: {state}", "safe harbor: {state}").format(state=sh_lbl)))
    if restr_text:
        summary.append(_esc_summary(L("restricted_tag", "restricted", "terbatas")))

    body: list[str] = []
    for field, key, en_def, id_def in (
        ("official_url", "official_url", "Official URL", "URL resmi"),
        ("policy_url", "policy_url", "Policy", "Kebijakan"),
        ("contact_url", "contact_url", "Contact", "Kontak"),
        ("contact_email", "contact_email", "Email", "Email"),
        ("securitytxt_url", "securitytxt_url", "security.txt", "security.txt"),
        ("pgp_key_url", "pgp_key_url", "PGP key", "Kunci PGP"),
        ("hall_of_fame_url", "hall_of_fame_url", "Hall of Fame", "Hall of Fame"),
    ):
        val = present_str(p.get(field))
        if val:
            body.append(f"- {L(key, en_def, id_def)}: {esc_text(val)}")

    cat = present_str(p.get("category"))
    if cat:
        cat_lbl = _ui_str(ui_doc, "categories", cat, cat)
        body.append(f"- {L('category', 'Category', 'Kategori')}: {esc_text(cat_lbl)}")
    if ptype:
        pt_lbl = L("type_passive", "passive", "pasif") if ptype == "passive" else L("type_active", "active", "aktif")
        body.append(f"- {L('program_type', 'Type', 'Tipe')}: {esc_text(pt_lbl)}")

    domains = present_list(p.get("domains"))
    if domains:
        body.append(f"- {L('domains', 'Domains', 'Domain')}: {', '.join(esc_text(d) for d in domains)}")
    channels = present_list(p.get("channels"))
    if channels:
        body.append(f"- {L('channels', 'Channels', 'Kanal')}: {', '.join(esc_text(c) for c in channels)}")
    languages = present_list(p.get("languages"))
    if languages:
        body.append(f"- {L('languages', 'Languages', 'Bahasa')}: {', '.join(esc_text(l) for l in languages)}")

    if sh:
        if sh in ("explicit", "partial"):
            sh_val = safe_harbor_label(sh, lang, ui=ui_doc) or sh
        elif sh == "none":
            sh_val = L("safe_harbor_none", "none", "tidak ada")
        else:
            sh_val = L("safe_harbor_unknown", "unknown", "tidak diketahui")
        body.append(f"- {L('safe_harbor', 'Safe harbor', 'Safe harbor')}: {esc_text(sh_val)}")
    sh_ev = present_str(p.get("safe_harbor_evidence"))
    if sh_ev:
        body.append(f"- {L('safe_harbor_evidence', 'Safe harbor evidence', 'Bukti safe harbor')}: {esc_text(sh_ev)}")

    if reward:
        rw_val = reward_label(reward, lang, ui=ui_doc) if reward != "none" else L("reward_none", "none", "tidak ada")
        body.append(f"- {L('reward', 'Reward', 'Imbalan')}: {esc_text(rw_val or reward)}")
    rw_details = _loc_text(p.get("reward_details"), lang)
    if rw_details:
        body.append(f"- {L('reward_details', 'Reward details', 'Detail imbalan')}: {esc_text(rw_details)}")
    if recs:
        rec_str = ", ".join(recognition_label(r, lang, ui=ui_doc) or r for r in recs)
        body.append(f"- {L('recognition', 'Recognition', 'Pengakuan')}: {esc_text(rec_str)}")
    if restr_text:
        rline = f"{restr_type}: {restr_text}" if restr_type else restr_text
        body.append(f"- {L('restriction', 'Restriction', 'Pembatasan')}: {esc_text(rline)}")
    if p.get("featured_beginner") is True:
        body.append(f"- {L('featured_beginner', 'Beginner-friendly', 'Ramah pemula')}: {L('yes', 'yes', 'ya')}")

    src = present_str(p.get("source"))
    if src:
        body.append(f"- {L('source', 'Source', 'Sumber')}: {esc_text(src)}")
    notes = _loc_text(p.get("notes"), lang)
    if notes:
        body.append(f"- {L('notes', 'Notes', 'Catatan')}: {esc_text(notes)}")

    return _fmt_panel(summary, body)


# Backwards-compatible names (older imports/tests may reference them).
def format_active_card(p: dict, country_en: str, is_global: bool, lang: str, icon_base: str = "") -> str:
    return render_self_entry(p, country_en, is_global, lang, icon_base)


def format_passive_line(p: dict, country_en: str, is_global: bool, lang: str, icon_base: str = "") -> str:
    return render_self_entry(p, country_en, is_global, lang, icon_base)


def _fmt_scope_summary(sc_in: Any, sc_out: Any, in_bd: str = "", out_bd: str = "") -> str:
    bits = []
    if sc_in is not None or in_bd:
        in_s = _fmt_num_simple(sc_in) if sc_in is not None else "?"
        bits.append(f"{in_s} in" + (f" ({in_bd})" if in_bd else ""))
    if sc_out is not None or out_bd:
        out_s = _fmt_num_simple(sc_out) if sc_out is not None else "?"
        bits.append(f"{out_s} out" + (f" ({out_bd})" if out_bd else ""))
    return " / ".join(bits)


def render_hosted_entry(
    e: dict,
    icon_base: str = "",
    *,
    root: pathlib.Path | None = None,
    ui: dict[str, Any] | None = None,
    scope_data: dict[str, Any] | None = None,
    scope_sidecar_link: str = "",
) -> str:
    """Collapsible panel for a hosted platform listing (English)."""
    del icon_base, root, ui  # kept for backwards-compatible signature
    name = str(e.get("name", "")).strip()
    state = present_str(e.get("submission_state"))
    state_lbl = STATE_LABEL_EN.get(state, state)
    reward_sum = _fmt_reward_summary(e)
    sh = present_str(e.get("safe_harbor"))
    sc_in = e.get("scope_in_count")
    sc_out = e.get("scope_out_count")
    sc_sum = _fmt_scope_summary(sc_in, sc_out)

    summary = [f"<strong>{_esc_summary(name)}</strong>"]
    if reward_sum:
        summary.append(_esc_summary(reward_sum))
    if sc_sum:
        summary.append(f"scope {sc_sum}")
    if sh in ("stated", "partial"):
        summary.append(f"safe harbor: {_esc_summary(sh)}")
    if state_lbl:
        summary.append(_esc_summary(state_lbl))

    body: list[str] = []
    if present_str(e.get("program_url")):
        body.append(f"- Program: {esc_text(e['program_url'])}")
    if present_str(e.get("website")):
        body.append(f"- Website: {esc_text(e['website'])}")
    cc = present_str(e.get("country_code"))
    if cc:
        cb = present_str(e.get("country_basis"))
        body.append(f"- Country: {esc_text(cc)}" + (f" ({esc_text(cb)})" if cb else ""))
    if present_str(e.get("org_type")):
        body.append(f"- Org type: {esc_text(e['org_type'])}")
    if sh:
        body.append(f"- Safe harbor: {esc_text(sh)} (verify on the platform)")
    else:
        body.append("- Safe harbor: unknown (verify on the platform)")
    if isinstance(e.get("managed"), bool):
        body.append(f"- Managed: {'yes' if e['managed'] else 'no'}")
    if reward_sum:
        body.append(f"- Reward: {reward_sum}")

    in_bd = _fmt_scope_breakdown((scope_data or {}).get("in_scope"))
    out_bd = _fmt_scope_breakdown((scope_data or {}).get("out_of_scope"))
    sc_body = _fmt_scope_summary(sc_in, sc_out, in_bd, out_bd)
    if sc_body:
        tail = f", full target list in [scope sidecar]({safe_url(scope_sidecar_link)})" if scope_sidecar_link else ""
        body.append(f"- Scope: {sc_body}{tail}")

    body.extend(_fmt_platform_data(e.get("platform_data"), present_str(e.get("reward_currency"))))
    return _fmt_panel(summary, body)


def render_external_entry(e: dict) -> str:
    """Collapsible panel for an external directory reference (English)."""
    name = str(e.get("name", "")).strip()
    cc = present_str(e.get("country_code"))
    policy = present_str(e.get("policy_url"))
    disclosure = present_str(e.get("disclosure_url"))
    email = present_str(e.get("contact_email"))

    summary = [f"<strong>{_esc_summary(name)}</strong>"]
    if cc and cc != "GLOBAL":
        summary.append(_esc_summary(cc))
    if policy:
        summary.append("policy")
    if disclosure and disclosure != policy:
        summary.append("disclosure")
    if email:
        summary.append("contact")

    body: list[str] = []
    if present_str(e.get("program_url")):
        body.append(f"- Program: {esc_text(e['program_url'])}")
    if present_str(e.get("website")):
        body.append(f"- Website: {esc_text(e['website'])}")
    if policy:
        body.append(f"- Policy: {esc_text(policy)}")
    if disclosure and disclosure != policy:
        body.append(f"- Disclosure: {esc_text(disclosure)}")
    if email:
        body.append(f"- Email: {esc_text(email)}")
    if cc:
        cb = present_str(e.get("country_basis"))
        body.append(f"- Country: {esc_text(cc)}" + (f" ({esc_text(cb)})" if cb else ""))
    if present_str(e.get("org_type")):
        body.append(f"- Org type: {esc_text(e['org_type'])}")
    body.extend(_fmt_platform_data(e.get("platform_data")))
    return _fmt_panel(summary, body)
