#!/usr/bin/env python3
"""Builder for platform pages (directory/platforms/), using the shared renderer.

Platform listings and external references stay separate. Any platform
dataset over SPLIT_THRESHOLD records is split alphabetically: the legacy
page (e.g. ``hackerone-external.md``) becomes an index linking to
``<stem>-<letter>.md`` chunks, so old links keep working and no record is
lost. Smaller pages are never split.
"""
import pathlib
import string
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from dataset import EXTERNAL_PLATFORMS, PLATFORM_NAMES, load_platform_docs, load_platform_scopes  # noqa: E402,F401
from render import (  # noqa: E402
    alpha_anchor,
    alpha_nav,
    bucket_label,
    esc_text,
    render_alpha_index,
    render_external_entry,
    render_platform_entry,
)
from stats import compute_stats, fmt_num  # noqa: E402

SPLIT_THRESHOLD = 1000


def _chunk_key(name: str) -> str:
    ch = ((name or "").strip()[:1] or "#").upper()
    return ch.lower() if ch in string.ascii_uppercase else "other"


def _footer(base: str, stem: str | None = None, has_scopes: bool = False) -> list[str]:
    if stem:
        src = f"[`data/platforms/{stem}.json`]({base}data/platforms/{stem}.json)"
        if has_scopes:
            src += f" (scopes: [`data/platforms/scopes/{stem}.json`]({base}data/platforms/scopes/{stem}.json))"
    else:
        src = f"[`data/platforms/`]({base}data/platforms/)"
    return [
        "",
        "---",
        f"*Auto-generated from {src} via `vdp-atlas-scraper`. Do not edit manually.*",
        "",
    ]


def _render_platform_page(
    name: str,
    entries: list,
    synced_at: str,
    index_stem: str | None = None,
    *,
    scopes: dict | None = None,
    scope_sidecar_link: str = "",
) -> list[str]:
    nav = "[Back to Home](../../README.md#browse-directory) · [Guide](../../GUIDE.md) · [Platform Index](README.md)"
    if index_stem:
        nav += f" · [All letters]({index_stem}.md)"
    lines = [
        f"# {name} programs",
        "",
        nav,
        "",
        f"> [!NOTE]\n> **{fmt_num(len(entries))} public programs** synced from {esc_text(name)} (last synced `{synced_at}`). "
        "Entries are automated scraper listings for initial discovery only; verify live scope, rewards, "
        "eligibility, and safe harbor directly on the platform before testing. Safe harbor is omitted when unknown. "
        "Platform listings are not counted as hand-verified independent programs.",
        "",
    ]
    show_alpha = not index_stem and len(entries) >= 100
    if show_alpha:
        lines.append(f"**Jump to letter:** {alpha_nav([e.get('name', '') for e in entries])}")
        lines.append("")
    # Sort alphabetically with non-letter ('#') bucket last, matching alpha_nav.
    def _sort_key(e: dict) -> tuple[bool, str]:
        nm = str(e.get("name", "")).strip()
        is_non_alpha = not (nm and nm[0].isascii() and nm[0].isalpha())
        return (is_non_alpha, nm.lower())

    entries = sorted(entries, key=_sort_key)
    seen: set = set()
    for e in entries:
        if show_alpha:
            nm = str(e.get("name", "")).strip()
            ch = nm[0].upper() if nm and nm[0].isascii() and nm[0].isalpha() else "#"
            if ch not in seen:
                seen.add(ch)
                lines.append(alpha_anchor(nm))
                lines.append("")
        pid = str(e.get("id", ""))
        lines.append(render_platform_entry(
            e,
            scope_data=(scopes or {}).get(pid),
            scope_sidecar_link=scope_sidecar_link,
        ))
        lines.append("")
    return lines


def _render_external_page(name: str, entries: list, synced_at: str, index_stem: str | None = None) -> list[str]:
    nav = "[Back to Home](../../README.md#browse-directory) · [Guide](../../GUIDE.md) · [Platform Index](README.md)"
    if index_stem:
        nav += f" · [All letters]({index_stem}.md)"
    lines = [
        f"# {name}",
        "",
        nav,
        "",
        f"> [!NOTE]\n> **{fmt_num(len(entries))} external directory references** collected automatically from HackerOne (last synced `{synced_at}`). "
        "These entries are **not official HackerOne program listings** and have **not been verified by VDP Atlas**. They are "
        "**not counted as active VDPs**, and entries may duplicate records in the independent directory or "
        "other platforms. Always verify current policy, scope, submission status, rewards, and eligibility at the official source.",
        "",
    ]
    for e in entries:
        lines.append(render_external_entry(e))
        lines.append("")
    return lines


def _render_external_index(name: str, chunks: list[tuple[str, int]], total: int, synced_at: str, stem: str = "") -> list[str]:
    nav = "[Back to Home](../../README.md#browse-directory) · [Guide](../../GUIDE.md) · [Platform Index](README.md)"
    note = (
        f"**{fmt_num(total)} external directory references** (last synced `{synced_at}`), split alphabetically "
        "to keep each page readable. These entries are **not official HackerOne program listings**, have **not been verified "
        "by VDP Atlas**, and are **not counted as active VDPs**. They may duplicate independent records."
    )
    rows = [(key, fmt_num(count)) for key, count in chunks]
    return render_alpha_index(name, nav, note, stem, rows, ("Bucket", "References"))


def _render_platform_index(name: str, chunks: list[tuple[str, int]], total: int, synced_at: str, stem: str = "") -> list[str]:
    nav = "[Back to Home](../../README.md#browse-directory) · [Guide](../../GUIDE.md) · [Platform Index](README.md)"
    note = (
        f"**{fmt_num(total)} public programs** synced from {esc_text(name)} (last synced `{synced_at}`), split alphabetically "
        "to keep each page readable. Entries are automated scraper listings, unverified by VDP Atlas, and not "
        "counted as hand-verified independent programs."
    )
    rows = [(key, fmt_num(count)) for key, count in chunks]
    return render_alpha_index(f"{name} programs", nav, note, stem, rows, ("Bucket", "Programs"))


def _split_chunks(entries: list) -> list[tuple[str, list]]:
    """Alphabetical chunks (deterministic names, 'other' last).

    Chunk file names depend only on entry initials, so a routine scraper
    sync does not rename pages unless a letter appears/disappears entirely.
    """
    chunks: dict[str, list] = {}
    for e in entries:
        chunks.setdefault(_chunk_key(e.get("name", "")), []).append(e)
    return [
        (key, sorted(chunks[key], key=lambda e: str(e.get("name", "")).strip().lower()))
        for key in sorted(chunks, key=lambda k: (k == "other", k))
    ]


def _write_split(out_dir, stem: str, entries: list, active_stems: set, make_page, make_index, has_scopes: bool = False) -> None:
    """Write chunk pages plus the legacy stem page as their index."""
    chunk_rows = []
    for key, chunk_entries in _split_chunks(entries):
        chunk_rows.append((key, len(chunk_entries)))
        lines = make_page(key, chunk_entries)
        lines.extend(_footer("../../", stem, has_scopes=has_scopes))
        (out_dir / f"{stem}-{key}.md").write_text("\n".join(lines), encoding="utf-8")
        active_stems.add(f"{stem}-{key}")
    lines = make_index(chunk_rows, len(entries))
    lines.extend(_footer("../../", stem, has_scopes=has_scopes))
    (out_dir / f"{stem}.md").write_text("\n".join(lines), encoding="utf-8")


def build_platforms(root: pathlib.Path) -> int:
    out_dir = root / "directory" / "platforms"
    out_dir.mkdir(parents=True, exist_ok=True)
    docs = load_platform_docs(root)
    try:
        countries = __import__("dataset").load_countries(root)
    except Exception:
        countries = []
    stats = compute_stats([], docs, countries)

    active_stems: set[str] = set()
    platform_rows: list[str] = []
    external_rows: list[str] = []

    for doc in docs:
        stem, name, entries, synced_at = doc["stem"], doc["name"], doc["entries"], doc["synced_at"]
        has_scopes = bool(doc.get("has_scopes"))
        active_stems.add(stem)
        # Remove stale split chunks from previous runs before rewriting.
        for old_chunk in out_dir.glob(f"{stem}-*.md"):
            old_chunk.unlink()

        # Pages over SPLIT_THRESHOLD records are split alphabetically into
        # deterministic chunk files; the legacy stem page becomes the index
        # so existing URLs keep working. Small pages are never split.
        if doc["kind"] == "external":
            external_rows.append(f"| [{esc_text(name)}]({stem}.md) | {fmt_num(len(entries))} | `{synced_at}` |")
            if len(entries) > SPLIT_THRESHOLD:
                def make_external_page(key, chunk_entries, _name=name, _stem=stem, _synced=synced_at):
                    lines = _render_external_page(_name, chunk_entries, _synced, index_stem=_stem)
                    lines[0] = f"# {_name}: {bucket_label(key)} ({fmt_num(len(chunk_entries))})"
                    return lines
                _write_split(out_dir, stem, entries, active_stems, make_external_page,
                             lambda rows, total, _n=name, _s=synced_at, _stem=stem: _render_external_index(_n, rows, total, _s, _stem),
                             has_scopes=has_scopes)
            else:
                lines = _render_external_page(name, entries, synced_at)
                lines.extend(_footer("../../", stem, has_scopes=has_scopes))
                (out_dir / f"{stem}.md").write_text("\n".join(lines), encoding="utf-8")
        else:
            scopes = load_platform_scopes(root, stem) if has_scopes else {}
            sidecar_link = f"../../data/platforms/scopes/{stem}.json" if has_scopes else ""
            platform_rows.append(f"| [{esc_text(name)}]({stem}.md) | {fmt_num(len(entries))} | `{synced_at}` |")
            if len(entries) > SPLIT_THRESHOLD:
                def make_platform_page(key, chunk_entries, _name=name, _stem=stem, _synced=synced_at, _sc=scopes, _sl=sidecar_link):
                    lines = _render_platform_page(_name, chunk_entries, _synced, index_stem=_stem, scopes=_sc, scope_sidecar_link=_sl)
                    lines[0] = f"# {_name} programs: {bucket_label(key)} ({fmt_num(len(chunk_entries))})"
                    return lines
                _write_split(out_dir, stem, entries, active_stems, make_platform_page,
                             lambda rows, total, _n=name, _s=synced_at, _stem=stem: _render_platform_index(_n, rows, total, _s, _stem),
                             has_scopes=has_scopes)
            else:
                lines = _render_platform_page(name, entries, synced_at, scopes=scopes, scope_sidecar_link=sidecar_link)
                lines.extend(_footer("../../", stem, has_scopes=has_scopes))
                (out_dir / f"{stem}.md").write_text("\n".join(lines), encoding="utf-8")

    for old_md in out_dir.glob("*.md"):
        if old_md.name != "README.md" and old_md.stem not in active_stems:
            old_md.unlink()

    index = [
        "# Platform Programs",
        "",
        "[Back to Home](../../README.md) · [Researcher Guide](../../GUIDE.md)",
        "",
        f"> [!NOTE]\n> **{fmt_num(stats['platform_total'])} public programs** run on third-party bug bounty and disclosure platforms, synced automatically from [`vdp-atlas-scraper`](https://github.com/alfa-reza/vdp-atlas-scraper). These are separate from the hand-verified [independent directory](../independent/en/global.md) and are not counted as verified independent programs.",
        "",
    ]
    if platform_rows:
        index.extend([
            "## Platform Programs",
            "",
            "| Platform | Programs | Last synced |",
            "|---|---:|---|",
            *platform_rows,
            "",
        ])
    else:
        index.append("No platform-program datasets synced yet. Automated sync runs daily via CircleCI (`sync/platforms`).\n")

    if external_rows:
        index.extend([
            "## External Directories (Unverified References)",
            "",
            "> [!WARNING]",
            f"> External Directory lists **{fmt_num(stats['external_total'])} program and security-contact references** collected automatically from third-party directories. These entries are **not official HackerOne program listings**, have **not been verified by VDP Atlas**, are **not counted as active VDPs**, and may overlap or duplicate entries in the independent directory or other platforms.",
            "",
            "| Directory | Reference entries | Last synced |",
            "|---|---:|---|",
            *external_rows,
            "",
        ])

    (out_dir / "README.md").write_text("\n".join(index), encoding="utf-8")
    print(f"Built platform pages for {stats['platform_total']} platform programs and {stats['external_total']} external references.")
    return stats["platform_total"] + stats["external_total"]
