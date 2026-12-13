#!/usr/bin/env python3
"""Shared, compact Markdown renderer for every VDP Atlas dataset.

Principle: rich data, minimal presentation. Uninformative metadata
(null / unknown / none / empty) is omitted entirely at this layer; the JSON
sources are untouched. Safety-relevant state (paused/closed/invite-only,
restrictions, passive-only, unverified external) is never hidden in a fold.
"""
from __future__ import annotations

import re

from dataset import clean_display_name, clean_note_prose, is_uninformative, present_list, present_str

# Lucide icon name -> localized alt text. Icons are local SVG files under
# assets/icons/ (ISC license, see notice/README.md), referenced as
# <img> tags because GitHub strips inline <svg> from Markdown.
ICON_ALT = {
    "banknote": ("monetary bounty", "bounty berbayar"),
    "shield": ("safe harbor", "safe harbor"),
    "shield-check": ("safe harbor", "safe harbor"),
    "trophy": ("Hall of Fame", "Hall of Fame"),
    "certificate": ("certificate", "sertifikat"),
    "mail": ("appreciation letter", "surat apresiasi"),
    "gift": ("swag", "suvenir"),
    "medal": ("public credit", "kredit publik"),
    "file-badge": ("CVE credit", "kredit CVE"),
    "chart-column": ("leaderboard", "papan peringkat"),
    "lock": ("restricted", "terbatas"),
    "inbox": ("passive reporting only", "pelaporan pasif saja"),
}


def icon(name: str, lang: str = "en", base: str = "") -> str:
    alt = ICON_ALT.get(name, ("", ""))[1 if lang == "id" else 0]
    return f'<img src="{base}assets/icons/{name}.svg" width="14" height="14" alt="{alt}">'


RECOGNITION_ICONS = {
    "hall_of_fame": "trophy",
    "certificate": "certificate",
    "letter": "mail",
    "swag": "gift",
    "thanks": "medal",
    "cve": "file-badge",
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


def legend(lang: str = "en", icon_base: str = "") -> str:
    if lang == "id":
        title = "Legenda ikon"
        items = [
            ("banknote", "Bounty berbayar"), ("shield", "*Safe harbor* tertulis"),
            ("trophy", "Hall of Fame"), ("certificate", "Sertifikat"),
            ("medal", "Kredit publik"), ("mail", "Surat apresiasi"),
            ("gift", "Suvenir"), ("lock", "Terbatas/khusus undangan"),
            ("inbox", "Pasif saja"),
        ]
        note = "*Tidak adanya ikon bukan bukti bahwa fitur tersebut tidak tersedia; selalu periksa kebijakan resmi.*"
    else:
        title = "Icon legend"
        items = [
            ("banknote", "Monetary bounty"), ("shield", "Safe harbor (as stated)"),
            ("trophy", "Hall of Fame"), ("certificate", "Certificate"),
            ("medal", "Public credit"), ("mail", "Appreciation letter"),
            ("gift", "Swag"), ("lock", "Restricted / invite-only"),
            ("inbox", "Passive only"),
        ]
        note = "*Absence of an icon does not prove a feature is unavailable; always check the official policy.*"
    row = " · ".join(f"{icon(name, lang, icon_base)} {label}" for name, label in items)
    return "\n".join([
        "<details>",
        f"<summary><strong>{title}</strong></summary>",
        "",
        row,
        "",
        note,
        "",
        "</details>",
    ])


def _details_block(detail_lines: list[str], lang: str, indent: str = "  ") -> list[str]:
    detail_lines = [ln for ln in detail_lines if ln and ln.strip()]
    if not detail_lines:
        return []
    summary = "Informasi tambahan" if lang == "id" else "Additional information"
    out = [f"{indent}<details>", f"{indent}<summary>{summary}</summary>", ""]
    out.extend(f"{indent}{ln}" if not ln.startswith(indent) else ln for ln in detail_lines)
    out.extend(["", f"{indent}</details>"])
    return out


def _dedup_icons(icons: list[str]) -> list[str]:
    seen: list[str] = []
    for i in icons:
        if i and i not in seen:
            seen.append(i)
    return seen


def _reward_amount_text(e: dict) -> str:
    cur = present_str(e.get("reward_currency"))
    rmax, rmin = e.get("reward_max"), e.get("reward_min")
    def fmt(v):
        return f"{v:,.0f}" if isinstance(v, (int, float)) and not isinstance(v, bool) else ""
    if rmax is not None and fmt(rmax):
        return f"up to {fmt(rmax)} {cur}".strip()
    if rmin is not None and fmt(rmin):
        return f"from {fmt(rmin)} {cur}".strip()
    return ""


def render_self_entry(p: dict, country_en: str, is_global: bool, lang: str, icon_base: str = "") -> str:
    is_id = lang == "id"
    dname = clean_display_name(p["name"], country_en, is_global)
    url = present_str(p.get("official_url"))
    headline = link(dname, url)

    icons: list[str] = []
    suffix_bits: list[str] = []
    if p.get("program_type") == "passive":
        icons.append("inbox")
    if p.get("reward") == "paid":
        icons.append("banknote")
    sh = present_str(p.get("safe_harbor"))
    if sh == "explicit":
        icons.append("shield-check")
    elif sh == "partial":
        icons.append("shield")
        suffix_bits.append("(partial)" if not is_id else "(parsial)")
    for rec in present_list(p.get("recognition")):
        if rec in RECOGNITION_ICONS:
            icons.append(RECOGNITION_ICONS[rec])
    if p.get("reward") == "token":
        icons.append("gift")

    icons = _dedup_icons(icons)
    parts = [headline]
    if icons:
        parts.append(" ".join(icon(name, lang, icon_base) for name in icons))
    if suffix_bits:
        parts.append(" ".join(suffix_bits))

    # Eligibility restrictions stay visible, outside any fold.
    restr = p.get("restriction")
    restr_text = ""
    if isinstance(restr, dict):
        restr_text = present_str(restr.get(lang) or restr.get("en"))
    if restr_text:
        parts.append(f"{icon('lock', lang, icon_base)} {esc_text(restr_text)}")

    lines = ["- " + " ".join(parts)]

    # ---- details (only genuinely present values) ----
    det: list[str] = []
    official = present_str(p.get("official_url"))
    def add_url(label, value):
        v = present_str(value)
        if v and v != official:
            det.append(f"- {label}: {safe_url(v)}")
    if present_str(p.get("contact_email")):
        det.append(f"- {'Kontak' if is_id else 'Contact'}: `{esc_text(p['contact_email'])}`")
    add_url("Policy" if not is_id else "Kebijakan", p.get("policy_url"))
    add_url("Submission" if not is_id else "Pengajuan", p.get("contact_url"))
    add_url("security.txt", p.get("securitytxt_url"))
    add_url("PGP", p.get("pgp_key_url"))
    add_url("Hall of Fame", p.get("hall_of_fame_url"))

    if sh in SAFE_HARBOR_LABEL[lang]:
        lbl = "Safe harbor" if not is_id else "Safe harbor"
        det.append(f"- {lbl}: {SAFE_HARBOR_LABEL[lang][sh]}")
    ev = present_str(p.get("safe_harbor_evidence"))
    if ev and sh in ("explicit", "partial") and "without explicit" not in ev.lower():
        det.append(f"- {'Kutipan safe harbor' if is_id else 'Safe harbor quote'}: \"{esc_text(ev)}\"")

    recs = [RECOGNITION_LABEL[lang].get(r, r) for r in present_list(p.get("recognition"))]
    if recs:
        det.append(f"- {'Pengakuan' if is_id else 'Recognition'}: {', '.join(esc_text(r) for r in recs)}")

    rew = present_str(p.get("reward"))
    if rew in REWARD_LABEL[lang]:
        rdet = present_str((p.get("reward_details") or {}).get(lang) or (p.get("reward_details") or {}).get("en"))
        det.append(f"- {'Imbalan' if is_id else 'Reward'}: {REWARD_LABEL[lang][rew]}" + (f" ({esc_text(rdet)})" if rdet else ""))

    langs = present_list(p.get("languages"))
    if langs:
        det.append(f"- {'Bahasa' if is_id else 'Languages'}: {'/'.join(esc_text(x) for x in langs)}")
    domains = present_list(p.get("domains"))
    if domains:
        det.append(f"- {'Domain' if is_id else 'Domains'}: {', '.join('`' + esc_text(d) + '`' for d in domains)}")
    channels = present_list(p.get("channels"))
    if channels:
        det.append(f"- {'Kanal' if is_id else 'Channels'}: {', '.join(esc_text(c) for c in channels)}")

    notes = p.get("notes") or {}
    note = clean_note_prose(notes.get(lang) or notes.get("en") or "", p.get("contact_email"), lang)
    if note:
        det.append(f"- {esc_text(note)}")

    lines.extend(_details_block(det, lang))
    return "\n".join(lines)


# Backwards-compatible names (older imports/tests may reference them).
def format_active_card(p: dict, country_en: str, is_global: bool, lang: str, icon_base: str = "") -> str:
    return render_self_entry(p, country_en, is_global, lang, icon_base)


def format_passive_line(p: dict, country_en: str, is_global: bool, lang: str, icon_base: str = "") -> str:
    return render_self_entry(p, country_en, is_global, lang, icon_base)


def render_hosted_entry(e: dict, icon_base: str = "") -> str:
    headline = link(e.get("name", ""), e.get("program_url"))
    icons: list[str] = []
    if e.get("offers_bounties") is True:
        icons.append("banknote")
    sh = present_str(e.get("safe_harbor"))
    suffix: list[str] = []
    if sh in ("stated", "partial"):
        icons.append("shield")
    state = present_str(e.get("submission_state"))
    state_text = STATE_LABEL_EN.get(state, "")
    if state == "invite_only":
        icons.append("lock")
    parts = [headline]
    if _dedup_icons(icons):
        parts.append(" ".join(icon(name, "en", icon_base) for name in _dedup_icons(icons)))
    if sh == "partial":
        parts.append("(partial)")
    if state_text:
        parts.append(f"({state_text})")
    lines = ["- " + " ".join(parts)]

    det: list[str] = []
    if e.get("offers_bounties") is True:
        amt = _reward_amount_text(e)
        det.append(f"- Reward: paid bounty" + (f" ({esc_text(amt)})" if amt else ""))
    elif e.get("offers_bounties") is False:
        det.append("- Reward: VDP only, no monetary bounty listed on platform")
    if sh in ("stated", "partial"):
        # 'stated' from a scraper must never be presented as verified 'explicit'.
        det.append(f"- Safe harbor: {sh} by platform listing (not verified as explicit)")
    if state == "open":
        det.append("- Submission state: open")
    elif state_text:
        det.append(f"- Submission state: {state_text}")
    if e.get("scope_in_count") is not None:
        det.append(f"- In-scope assets: {e['scope_in_count']}")
    if e.get("scope_out_count") is not None:
        det.append(f"- Out-of-scope assets: {e['scope_out_count']}")
    cc = present_str(e.get("country_code"))
    if cc and cc != "GLOBAL":
        basis = present_str(e.get("country_basis"))
        note = " (inferred by scraper, unverified)" if basis else ""
        det.append(f"- Country: {esc_text(cc)}{note}")
    org = present_str(e.get("org_type"))
    if org:
        det.append(f"- Organisation type: {esc_text(org)}")
    if present_str(e.get("website")):
        det.append(f"- Website: {safe_url(e['website'])}")
    if present_str(e.get("policy_url")):
        det.append(f"- Policy: {safe_url(e['policy_url'])}")
    if present_str(e.get("disclosure_url")):
        det.append(f"- Disclosure: {safe_url(e['disclosure_url'])}")
    if present_str(e.get("contact_email")):
        det.append(f"- Contact: `{esc_text(e['contact_email'])}`")
    if e.get("managed") is True:
        det.append("- Platform-managed program")
    lines.extend(_details_block(det, "en"))
    return "\n".join(lines)


def render_external_entry(e: dict) -> str:
    headline = link(e.get("name", ""), e.get("program_url"))
    lines = [f"- {headline}"]
    # Unverified status is stated once, prominently, in the page header;
    # repeating it on every bullet would bury the useful links.
    det: list[str] = []
    if present_str(e.get("website")):
        det.append(f"- Website: {safe_url(e['website'])}")
    if present_str(e.get("policy_url")):
        det.append(f"- Policy: {safe_url(e['policy_url'])}")
    if present_str(e.get("disclosure_url")):
        det.append(f"- Disclosure / contact: {safe_url(e['disclosure_url'])}")
    if present_str(e.get("contact_email")):
        det.append(f"- Contact: `{esc_text(e['contact_email'])}`")
    cc = present_str(e.get("country_code"))
    if cc and cc != "GLOBAL":
        det.append(f"- Country: {esc_text(cc)} (inferred by scraper, unverified)")
    lines.extend(_details_block(det, "en"))
    return "\n".join(lines)
