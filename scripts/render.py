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


def recognition_label(key: str, lang: str = "en", root: pathlib.Path | None = None, ui: dict[str, Any] | None = None) -> str:
    fallback = RECOGNITION_LABEL.get(lang, RECOGNITION_LABEL["en"]).get(key, "")
    return _ui_str(_get_ui(lang, root, ui), "recognition", key, fallback)


def reward_label(key: str, lang: str = "en", root: pathlib.Path | None = None, ui: dict[str, Any] | None = None) -> str:
    fallback = REWARD_LABEL.get(lang, REWARD_LABEL["en"]).get(key, "")
    return _ui_str(_get_ui(lang, root, ui), "reward", key, fallback)


def safe_harbor_label(key: str, lang: str = "en", root: pathlib.Path | None = None, ui: dict[str, Any] | None = None) -> str:
    fallback = SAFE_HARBOR_LABEL.get(lang, SAFE_HARBOR_LABEL["en"]).get(key, "")
    return _ui_str(_get_ui(lang, root, ui), "safe_harbor", key, fallback)


def _restriction_text(p: dict, lang: str = "en") -> str:
    """Extract restriction text from either multilingual or single-lang hydrated programs."""
    restr = p.get("restriction")
    if not isinstance(restr, dict):
        return ""
    if "description" in restr:
        return present_str(restr.get("description"))
    return present_str(restr.get(lang) or restr.get(i18n.BASE_LANG))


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


def bucket_label(key: str) -> str:
    """Canonical display label for alphabetical bucket keys ('other' -> '#')."""
    return "#" if key == "other" else key.upper()


def alpha_nav(names, prefix: str = "letter") -> str:
    """One-line A-Z jump navigation to ``#<prefix>-x`` anchors ('#' last)."""
    letters = sorted(
        {(n.strip()[0].upper() if n.strip() and n.strip()[0] in _ASCII_LETTERS else "#") for n in names},
        key=lambda ch: (ch == "#", ch),
    )
    bits = []
    for ch in letters:
        key = "other" if ch == "#" else ch.lower()
        bits.append(f"[{ch}](#{prefix}-{key})")
    return " · ".join(bits)


def alpha_anchor(name: str, prefix: str = "letter") -> str:
    ch = (name or "").strip()[:1] or "#"
    key = ch.lower() if ch in _ASCII_LETTERS else "other"
    return f'<a id="{prefix}-{key}"></a>'


def render_alpha_index(
    title: str,
    nav: str,
    note: str,
    stem: str,
    rows: list[tuple[str, ...]],
    headers: tuple[str, ...],
) -> list[str]:
    """Shared alphabetical index page renderer with a compact count table.

    ``rows`` are ``(bucket_key, col1, col2, ...)`` ordered with ``"other"``
    last; ``headers`` are ``(bucket_col, col1_header, ...)``.
    """
    aligns = ["---"] + ["---:" for _ in headers[1:]]
    lines = [
        f"# {title}",
        "",
        nav,
        "",
        f"> [!NOTE]\n> {note}",
        "",
        "| " + " | ".join(headers) + " |",
        "|" + "|".join(aligns) + "|",
    ]
    for row in rows:
        key = row[0]
        label = bucket_label(key)
        cells = [f"[{label}]({stem}-{key}.md)"] + [str(c) for c in row[1:]]
        lines.append("| " + " | ".join(cells) + " |")
    return lines


_ASCII_LETTERS = string.ascii_letters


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


_ACRONYMS = frozenset({"api", "aws", "bsc", "cms", "cve", "cvss", "dex", "dlt", "eth", "evm", "id", "ios", "ip", "kyc", "nft", "ofac", "poc", "sdn", "spa", "url", "vdp", "vpn"})
_ID_KEYS = frozenset({"id", "native_id", "team_id", "external_program_id", "group_id", "organization_id"})
_ISO_DATE_RE = __import__("re").compile(r"^(\d{4}-\d{2}-\d{2})T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z$")
_REWARD_DETAIL_KEYS = frozenset({"bounty_table", "reward_ranges", "rewards", "reward_tiers", "bounty_vals", "bounty_currency", "max_bounty_label", "bounty_range_label", "reward_range_label", "min_bounty_currency", "reward_kind"})
_ELIGIBILITY_KEYS = frozenset({"eligibility_criteria", "allowed_countries", "age_restriction", "kyc", "kyc_required", "needs_kyc", "tac_required", "two_factor_required", "invite_only", "is_private", "confidentiality_level", "responsible_publication_category", "duplicate_rules", "known_issues", "primary_payment_wallet"})
_OMIT_PLATFORM_KEYS = frozenset({"brief_url", "is_paused", "base_bounty"})


def _norm_url(u: str) -> str:
    return u.strip().rstrip("/").lower()


def _human_label(value: Any) -> str:
    s = str(value).strip()
    if "_" not in s:
        return esc_text(s)
    words = s.split("_")
    out = [w.upper() if w.lower() in _ACRONYMS else w for w in words]
    return esc_text(" ".join(out))


def _label_key(k: str) -> str:
    words = k.split("_")
    out = [w.upper() if w.lower() in _ACRONYMS else w for w in words]
    text = " ".join(out)
    return text[0].upper() + text[1:] if text else text


def _fmt_reward_table_html(headers: list[str], rows: list[list[str]]) -> str:
    """Compact GitHub-safe HTML <table> for structured reward tiers."""
    th = "".join(f"<th>{html.escape(h, quote=False)}</th>" for h in headers)
    trs = "".join(
        "<tr>" + "".join(f"<td>{html.escape(c, quote=False)}</td>" for c in r) + "</tr>"
        for r in rows
    )
    return f"<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>"


def _fmt_bounty_table(table: Any, currency: str = "") -> str:
    if not isinstance(table, list):
        return _fmt_value(table)
    rows: list[list[str]] = []
    for row in table:
        if not isinstance(row, dict):
            continue
        ordered = [k for k in _SEVERITY_ORDER if k in row and row[k] is not None]
        ordered.extend(k for k in sorted(row) if k not in ordered and row[k] is not None)
        for k in ordered:
            amt = _fmt_num_simple(row[k]) + (f" {currency}" if currency else "")
            rows.append([_label_key(k), amt])
    if not rows:
        return ""
    return _fmt_reward_table_html(["Severity", "Reward"], rows)


def _fmt_reward_ranges(ranges: Any, currency: str = "") -> str:
    if not isinstance(ranges, list):
        return _fmt_value(ranges)
    rows: list[list[str]] = []
    cur = f" {currency}" if currency else ""
    for grp in ranges:
        if not isinstance(grp, dict):
            continue
        tiers = grp.get("tiers")
        if not isinstance(tiers, dict) or not tiers:
            continue
        gname = esc_text(grp.get("group_name") or "default")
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
            rows.append([gname, f"P{tk}", f"{rng}{cur}"])
    if not rows:
        return ""
    return _fmt_reward_table_html(["Group", "Tier", "Reward"], rows)


def _fmt_immunefi_rewards(rewards: list, currency: str = "") -> str:
    rows: list[list[str]] = []
    cur = f" {currency}" if currency else ""
    for row in rewards:
        if not isinstance(row, dict):
            continue
        atype = _human_label(row.get("asset_type") or "other")
        sev = _label_key(str(row.get("severity") or "other"))
        lo, hi, fixed = row.get("min_reward"), row.get("max_reward"), row.get("fixed_reward")
        if lo is not None and hi is not None:
            amt = f"{_fmt_num_simple(lo)}-{_fmt_num_simple(hi)}{cur}" if lo != hi else f"{_fmt_num_simple(lo)}{cur}"
        elif fixed is not None:
            amt = f"{_fmt_num_simple(fixed)}{cur} (fixed)"
        elif hi is not None:
            amt = f"up to {_fmt_num_simple(hi)}{cur}"
        elif lo is not None:
            amt = f"from {_fmt_num_simple(lo)}{cur}"
        else:
            amt = _human_label(row.get("reward_model") or "")
        if amt:
            rows.append([atype, sev, amt])
    if not rows:
        return ""
    return _fmt_reward_table_html(["Asset type", "Severity", "Reward"], rows)


def _fmt_value(val: Any, *, humanize: bool = False, key_name: str = "") -> str:
    if isinstance(val, bool):
        return "yes" if val else "no"
    if isinstance(val, (int, float)):
        if key_name in _ID_KEYS and isinstance(val, int):
            return str(val)
        return _fmt_num_simple(val)
    if isinstance(val, str):
        m = _ISO_DATE_RE.match(val.strip())
        if m:
            return m.group(1)
        return _human_label(val) if humanize else esc_text(val)
    if isinstance(val, list):
        items = [_fmt_value(v, humanize=humanize, key_name=key_name) for v in val if not is_uninformative(v)]
        return ", ".join(x for x in items if x) if all(not isinstance(v, dict) for v in val) else "; ".join(x for x in items if x)
    if isinstance(val, dict):
        pairs = []
        for k in sorted(val):
            v = val[k]
            if v is None or v == "" or v == [] or v == {}:
                continue
            fv = _fmt_value(v, humanize=humanize, key_name=k)
            if fv:
                pairs.append(f"{k}: {fv}")
        return ", ".join(pairs)
    return esc_text(val)


def _fmt_platform_data_groups(
    pd: Any,
    currency: str = "",
    *,
    dedup_external: bool = False,
) -> tuple[list[str], list[str], list[str], list[str]]:
    """Split platform_data into (reward_table_blocks, reward_lines, eligibility_lines, metadata_lines)."""
    if not isinstance(pd, dict):
        return [], [], [], []
    table_blocks: list[str] = []
    rewards_lines: list[str] = []
    elig_lines: list[str] = []
    meta_lines: list[str] = []
    skip_keys = set(_OMIT_PLATFORM_KEYS)
    if dedup_external:
        if pd.get("team_name") and pd.get("team_name") == pd.get("external_program_name"):
            skip_keys.add("team_name")
        if pd.get("team_handle") and pd.get("team_handle") == pd.get("external_program_handle"):
            skip_keys.add("team_handle")
    for k in sorted(pd):
        if k in _VOLATILE_PLATFORM_KEYS or k in skip_keys:
            continue
        v = pd[k]
        if v is None or v == "" or v == [] or v == {}:
            continue
        if isinstance(v, str) and v.strip().lower() in ("unknown", "none", "n/a", "null"):
            continue
        if k == "bounty_table":
            tb = _fmt_bounty_table(v, currency)
            if tb:
                table_blocks.append(tb)
            continue
        if k == "reward_ranges":
            tb = _fmt_reward_ranges(v, currency)
            if tb:
                table_blocks.append(tb)
            continue
        if k == "rewards" and isinstance(v, list):
            tb = _fmt_immunefi_rewards(v, currency)
            if tb:
                table_blocks.append(tb)
                continue
        if k == "scope_groups":
            fv = _fmt_scope_groups(v)
        elif k in ("eligibility_criteria", "program_type", "product_type", "project_type", "poc_per_type_and_severity", "responsible_publication_category"):
            fv = _fmt_value(v, humanize=True, key_name=k)
        else:
            fv = _fmt_value(v, key_name=k)
        if not fv:
            continue
        line = f"- {_label_key(k)}: {fv}"
        if k in _REWARD_DETAIL_KEYS:
            rewards_lines.append(line)
        elif k in _ELIGIBILITY_KEYS:
            elig_lines.append(line)
        else:
            meta_lines.append(line)
    return table_blocks, rewards_lines, elig_lines, meta_lines


def _fmt_scope_breakdown(assets: Any) -> str:
    if not isinstance(assets, list) or not assets:
        return ""
    counts = Counter(
        (_human_label(a.get("type") or "other").lower() if isinstance(a, dict) else "other")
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


def _fmt_scope_summary(sc_in: Any, sc_out: Any, in_bd: str = "", out_bd: str = "") -> str:
    bits = []
    if sc_in is not None or in_bd:
        in_s = _fmt_num_simple(sc_in) if sc_in is not None else "?"
        bits.append(f"{in_s} in" + (f" ({in_bd})" if in_bd else ""))
    if sc_out is not None or out_bd:
        out_s = _fmt_num_simple(sc_out) if sc_out is not None else "?"
        bits.append(f"{out_s} out" + (f" ({out_bd})" if out_bd else ""))
    return " / ".join(bits)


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

    # Summary order: name, provenance, type/status, reward/recognition, safe harbor, restriction.
    summary = [f"<strong>{_esc_summary(dname)}</strong>", "self-hosted"]
    if ptype == "passive":
        summary.append(_esc_summary(L("type_passive", "passive", "pasif")))
    elif ptype == "active":
        summary.append(_esc_summary(L("type_active", "active", "aktif")))
    if reward and reward != "none":
        summary.append(_esc_summary(reward_label(reward, lang, ui=ui_doc) or reward))
    elif recs:
        summary.append(_esc_summary(", ".join(recognition_label(r, lang, ui=ui_doc) or r for r in recs[:2])))
    if sh in ("explicit", "partial"):
        sh_lbl = safe_harbor_label(sh, lang, ui=ui_doc) or sh
        summary.append(_esc_summary(L("summary_safe_harbor", "safe harbor: {state}", "safe harbor: {state}").format(state=sh_lbl)))
    if restr_text:
        summary.append(_esc_summary(L("restricted_tag", "restricted", "terbatas")))

    body: list[str] = []
    links: list[str] = []
    # 1. Links first, combining identical URLs.
    seen_urls: dict[str, int] = {}
    for field, key, en_def, id_def in (
        ("official_url", "official_url", "Official URL", "URL resmi"),
        ("policy_url", "policy_url", "Policy", "Kebijakan"),
        ("contact_url", "contact_url", "Contact", "Kontak"),
        ("securitytxt_url", "securitytxt_url", "security.txt", "security.txt"),
        ("pgp_key_url", "pgp_key_url", "PGP key", "Kunci PGP"),
        ("hall_of_fame_url", "hall_of_fame_url", "Hall of Fame", "Hall of Fame"),
    ):
        val = present_str(p.get(field))
        if not val:
            continue
        norm = _norm_url(val)
        lbl = L(key, en_def, id_def)
        if norm in seen_urls:
            idx = seen_urls[norm]
            existing_lbl, existing_url = links[idx][2:].split(": ", 1)
            links[idx] = f"- {existing_lbl} / {lbl}: {existing_url}"
        else:
            seen_urls[norm] = len(links)
            links.append(f"- {lbl}: {esc_text(val)}")
    email = present_str(p.get("contact_email"))
    if email:
        links.append(f"- {L('contact_email', 'Email', 'Email')}: {esc_text(email)}")
    if links:
        body.extend(links)

    # 2. Scope, rewards, eligibility, notes.
    details: list[str] = []
    if ptype:
        pt_lbl = L("type_passive", "passive", "pasif") if ptype == "passive" else L("type_active", "active", "aktif")
        details.append(f"- {L('program_type', 'Type', 'Tipe')}: {esc_text(pt_lbl)}")
    cat = present_str(p.get("category"))
    if cat:
        cat_lbl = _ui_str(ui_doc, "categories", cat, cat)
        details.append(f"- {L('category', 'Category', 'Kategori')}: {esc_text(cat_lbl)}")
    domains = present_list(p.get("domains"))
    if domains:
        details.append(f"- {L('domains', 'Domains', 'Domain')}: {', '.join(esc_text(d) for d in domains)}")
    channels = present_list(p.get("channels"))
    if channels:
        details.append(f"- {L('channels', 'Channels', 'Kanal')}: {', '.join(esc_text(c) for c in channels)}")
    languages = present_list(p.get("languages"))
    if languages:
        details.append(f"- {L('languages', 'Languages', 'Bahasa')}: {', '.join(esc_text(l) for l in languages)}")
    if sh:
        if sh in ("explicit", "partial"):
            sh_val = safe_harbor_label(sh, lang, ui=ui_doc) or sh
        elif sh == "none":
            sh_val = L("safe_harbor_none", "none", "tidak ada")
        else:
            sh_val = L("safe_harbor_unknown", "unknown", "tidak diketahui")
        details.append(f"- {L('safe_harbor', 'Safe harbor', 'Safe harbor')}: {esc_text(sh_val)}")
    sh_ev = present_str(p.get("safe_harbor_evidence"))
    if sh_ev:
        details.append(f"- {L('safe_harbor_evidence', 'Safe harbor evidence', 'Bukti safe harbor')}: {esc_text(sh_ev)}")
    if reward:
        rw_val = reward_label(reward, lang, ui=ui_doc) if reward != "none" else L("reward_none", "none", "tidak ada")
        details.append(f"- {L('reward', 'Reward', 'Imbalan')}: {esc_text(rw_val or reward)}")
    rw_details = _loc_text(p.get("reward_details"), lang)
    if rw_details:
        details.append(f"- {L('reward_details', 'Reward details', 'Detail imbalan')}: {esc_text(rw_details)}")
    if recs:
        rec_str = ", ".join(recognition_label(r, lang, ui=ui_doc) or r for r in recs)
        details.append(f"- {L('recognition', 'Recognition', 'Pengakuan')}: {esc_text(rec_str)}")
    if restr_text:
        rline = f"{restr_type}: {restr_text}" if restr_type else restr_text
        details.append(f"- {L('restriction', 'Restriction', 'Pembatasan')}: {esc_text(rline)}")
    if p.get("featured_beginner") is True:
        details.append(f"- {L('featured_beginner', 'Beginner-friendly', 'Ramah pemula')}: {L('yes', 'yes', 'ya')}")
    notes = _loc_text(p.get("notes"), lang)
    if notes:
        details.append(f"- {L('notes', 'Notes', 'Catatan')}: {esc_text(notes)}")
    # 3. Source metadata last.
    src = present_str(p.get("source"))
    if src:
        details.append(f"- {L('source', 'Source', 'Sumber')}: {esc_text(src)}")
    if details:
        if body:
            body.append("")
        body.extend(details)

    return _fmt_panel(summary, body)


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
    scope_data: dict[str, Any] | None = None,
    scope_sidecar_link: str = "",
) -> str:
    """Collapsible panel for a hosted platform listing (English)."""
    del icon_base, root, ui  # kept for backwards-compatible signature
    name = str(e.get("name", "")).strip()
    pid = present_str(e.get("id"))
    state = present_str(e.get("submission_state"))
    state_lbl = STATE_LABEL_EN.get(state, state)
    reward_sum = _fmt_reward_summary(e)
    sh = present_str(e.get("safe_harbor"))
    sc_in = e.get("scope_in_count")
    sc_out = e.get("scope_out_count")
    sc_sum = _fmt_scope_summary(sc_in, sc_out)

    # Summary order: name, status, reward, scope, safe harbor.
    summary = [f"<strong>{_esc_summary(name)}</strong>"]
    if state_lbl:
        summary.append(_esc_summary(state_lbl))
    if reward_sum:
        summary.append(_esc_summary(reward_sum))
    if sc_sum:
        summary.append(f"scope {sc_sum}")
    if sh in ("stated", "partial"):
        summary.append(f"safe harbor: {_esc_summary(sh)}")

    body: list[str] = []
    # 1. Links first, combining identical URLs.
    prog_url = present_str(e.get("program_url"))
    web_url = present_str(e.get("website"))
    links: list[str] = []
    if prog_url:
        links.append(f"- Program: {esc_text(prog_url)}")
    if web_url and _norm_url(web_url) != _norm_url(prog_url):
        links.append(f"- Website: {esc_text(web_url)}")
    if links:
        body.extend(links)

    # 2. Scope & rewards.
    scope_rewards: list[str] = []
    in_bd = _fmt_scope_breakdown((scope_data or {}).get("in_scope"))
    out_bd = _fmt_scope_breakdown((scope_data or {}).get("out_of_scope"))
    sc_body = _fmt_scope_summary(sc_in, sc_out, in_bd, out_bd)
    if sc_body or scope_sidecar_link:
        tail = ""
        if scope_sidecar_link:
            key_hint = f'key `scopes["{pid}"]`' if pid else "platform JSON"
            if scope_data is None:
                tail = f", no snapshot record for {key_hint} in [platform-wide JSON snapshot]({safe_url(scope_sidecar_link)})"
            else:
                snap_in = len(scope_data.get("in_scope") or [])
                snap_out = len(scope_data.get("out_of_scope") or [])
                mismatch = (
                    (sc_in is not None and snap_in != sc_in)
                    or (sc_out is not None and snap_out != sc_out)
                )
                if mismatch:
                    tail = f", snapshot count differs ({snap_in} in / {snap_out} out) at {key_hint} in [platform-wide JSON snapshot]({safe_url(scope_sidecar_link)})"
                else:
                    tail = f", {key_hint} in [platform-wide JSON snapshot]({safe_url(scope_sidecar_link)})"
        scope_rewards.append(f"- Scope: {(sc_body or 'unknown')}{tail}")
    if reward_sum:
        scope_rewards.append(f"- Reward: {reward_sum}")
    table_blocks, rewards_lines, elig_lines, meta_lines = _fmt_platform_data_groups(
        e.get("platform_data"),
        present_str(e.get("reward_currency")),
    )
    scope_rewards.extend(rewards_lines)
    if scope_rewards:
        if body:
            body.append("")
        body.append("**Scope & rewards**")
        body.append("")
        body.extend(scope_rewards)
    for tb in table_blocks:
        body.append("")
        body.append(tb)

    # 3. Eligibility & safe harbor (omit unknown safe harbor; page callout states default).
    elig_block: list[str] = []
    if sh and sh != "unknown":
        elig_block.append(f"- Safe harbor: {esc_text(sh)} (verify on the platform)")
    if isinstance(e.get("managed"), bool):
        elig_block.append(f"- Managed: {'yes' if e['managed'] else 'no'}")
    elig_block.extend(elig_lines)
    if elig_block:
        body.append("")
        body.append("**Eligibility**")
        body.append("")
        body.extend(elig_block)

    # 4. Metadata, IDs, handles last.
    meta_block: list[str] = []
    cc = present_str(e.get("country_code"))
    if cc:
        cb = present_str(e.get("country_basis"))
        meta_block.append(f"- Country: {esc_text(cc)}" + (f" ({esc_text(cb)})" if cb else ""))
    if present_str(e.get("org_type")):
        meta_block.append(f"- Org type: {esc_text(e['org_type'])}")
    meta_block.extend(meta_lines)
    if meta_block:
        body.append("")
        body.append("**Metadata**")
        body.append("")
        body.extend(meta_block)
    return _fmt_panel(summary, body)


def render_external_entry(e: dict) -> str:
    """Collapsible panel for an external directory reference (English)."""
    name = str(e.get("name", "")).strip()
    cc = present_str(e.get("country_code"))
    policy = present_str(e.get("policy_url"))
    disclosure = present_str(e.get("disclosure_url"))
    email = present_str(e.get("contact_email"))

    # Summary order: name, listing type (unverified provenance), country, available links.
    summary = [f"<strong>{_esc_summary(name)}</strong>", "unverified external ref"]
    if cc and cc != "GLOBAL":
        summary.append(_esc_summary(cc))
    if policy:
        summary.append("policy")
    if disclosure and _norm_url(disclosure) != _norm_url(policy):
        summary.append("disclosure")
    if email:
        summary.append("contact")

    body: list[str] = []
    # 1. Links first, combining identical URLs.
    prog_url = present_str(e.get("program_url"))
    web_url = present_str(e.get("website"))
    if prog_url:
        body.append(f"- Program (external ref): {esc_text(prog_url)}")
    if web_url and _norm_url(web_url) != _norm_url(prog_url):
        body.append(f"- Website: {esc_text(web_url)}")
    if policy and disclosure and _norm_url(disclosure) == _norm_url(policy):
        body.append(f"- Policy / Disclosure: {esc_text(policy)}")
    else:
        if policy:
            body.append(f"- Policy: {esc_text(policy)}")
        if disclosure:
            body.append(f"- Disclosure: {esc_text(disclosure)}")
    if email:
        body.append(f"- Email: {esc_text(email)}")

    # 2. Classification.
    if cc:
        cb = present_str(e.get("country_basis"))
        body.append(f"- Country: {esc_text(cc)}" + (f" ({esc_text(cb)})" if cb else ""))
    if present_str(e.get("org_type")):
        body.append(f"- Org type: {esc_text(e['org_type'])}")

    # 3. IDs, handles & metadata last (dedup repeated name/handle, preserve distinct IDs).
    tb_blocks, r_lines, e_lines, m_lines = _fmt_platform_data_groups(
        e.get("platform_data"),
        dedup_external=True,
    )
    body.extend(r_lines)
    body.extend(e_lines)
    body.extend(m_lines)
    for tb in tb_blocks:
        body.append("")
        body.append(tb)
    return _fmt_panel(summary, body)
