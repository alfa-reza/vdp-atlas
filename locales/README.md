# VDP Atlas Localization (`locales/`)

VDP Atlas keeps canonical English data in [`data/`](../data/README.md) and stores translations in sharded JSON overlays under `locales/<lang>/`.

This separation lets data contributors submit English-only PRs without blocking on translations, while translators work independently with automated staleness tracking. Whenever a translation is missing or empty, [`scripts/i18n.py`](../scripts/i18n.py) automatically falls back to the canonical English text in `data/` (and UI strings fall back to `locales/en/ui.json`). Empty canonical `notes` (`""`) and `null` `reward_details` / `restriction` fields remain empty or `null`.

## Sharded Overlay Structure

```text
locales/
  README.md
  en/
    ui.json                     # Canonical English UI labels and page copy
  id/
    README.md                   # Generated Indonesian landing page (do not hand-edit)
    GUIDE.md                    # Hand-edited Indonesian researcher guide
    ui.json                     # Indonesian UI labels and page copy
    countries.json              # Localized country names, keyed by country_code
    do-not-test.json            # Localized do-not-test summaries, keyed by entry id
    self-hosted/
      <country_code>.json       # Mirrors data/self-hosted/<country_code>.json, keyed by program id
```

Sharding `self-hosted/` by lowercase country code mirrors `data/self-hosted/` so translation PRs stay small, focused, and easy to review without merge conflicts.

## Overlay Format & Schemas

Each data overlay file has three top-level keys (`_meta`, `entries`, and `_hashes`), validated against its corresponding schema in [`schema/`](../schema/):

- `locales/<lang>/self-hosted/<cc>.json` → `schema/locale-self-hosted.schema.json`
- `locales/<lang>/countries.json` → `schema/locale-countries.schema.json`
- `locales/<lang>/do-not-test.json` → `schema/locale-do-not-test.schema.json`
- `locales/<lang>/ui.json` → `schema/locale-ui.schema.json`

Example `locales/id/self-hosted/nl.json`:

```json
{
  "_meta": {
    "lang": "id",
    "schema_version": "1",
    "country_code": "NL"
  },
  "entries": {
    "nl-example-city": {
      "notes": "Konfirmasi dalam 5 hari kerja; jangka pengungkapan 90 hari."
    }
  },
  "_hashes": {
    "nl-example-city": {
      "notes": "a1b2c3d4"
    }
  }
}
```

- In `self-hosted/<cc>.json`, each `entries[id]` object holds optional translated strings for `notes`, `reward_details`, and `restriction` (matching `restriction.description` in `data/`).
- In `countries.json`, `entries[country_code]` maps each country code (e.g. `"NL"`) to its localized country name.
- In `do-not-test.json`, `entries[id]` maps each do-not-test `id` to its localized summary.

## Key Stability

Overlays join to `data/` strictly by canonical key (`program.id`, `country_code`, or `do-not-test.id`):

- Keep canonical IDs stable once published; renaming an ID orphans its translations across every locale.
- If a program moves between country files in `data/self-hosted/` (for example, from `global.json` to `us.json`), run `python3 scripts/i18n_sync.py --lang <lang> --reconcile-moves` to move its translation and hashes to the new shard automatically.

## Source Hash Tracking (`_hashes`)

For every translated field, `_hashes` stores an 8-character SHA-256 prefix (`sha256[:8]`) computed from the whitespace- and CRLF-normalized canonical English string (`short_hash()` in `scripts/i18n.py`).

- If the English text in `data/` is edited later, its current hash no longer matches `_hashes`, and `scripts/i18n_sync.py --check` flags that field as **stale**.
- After updating the translation to match the new English text, run `scripts/i18n_sync.py --lang <lang> --update-hashes` so `_hashes` records the new source hash.
- Every translated field must have a `_hashes` entry. A translation without one fails validation, because staleness could otherwise never be detected for it.

## Translator Workflow (`scripts/i18n_sync.py`)

`scripts/i18n_sync.py` uses only the Python 3 standard library.

1. **Check translation status** (reports missing, stale, orphan, and same-as-English fields):
   ```bash
   python3 scripts/i18n_sync.py --lang id --check
   ```
2. **Extract untranslated or stale entries** to a worklist JSON for batch translation:
   ```bash
   python3 scripts/i18n_sync.py --lang id --extract /tmp/id-worklist.json
   ```
3. **Edit the overlay files** under `locales/id/` (only translate non-empty fields; avoid copying English verbatim unless it is a proper noun or technical term).
4. **Refresh source hashes** after translating:
   ```bash
   python3 scripts/i18n_sync.py --lang id --update-hashes
   ```
5. **Reconcile shard moves or prune deleted entries** when needed:
   ```bash
   python3 scripts/i18n_sync.py --lang id --reconcile-moves
   python3 scripts/i18n_sync.py --lang id --prune-orphans
   ```
6. **Generate a Markdown coverage table** (optional):
   ```bash
   python3 scripts/i18n_sync.py --lang id --coverage-md
   ```
7. **Validate before opening a PR**:
   ```bash
   python3 scripts/validate.py data
   python3 scripts/i18n_sync.py --lang id --check
   python3 scripts/build.py .
   ```

> [!NOTE]
> Commit regenerated READMEs alongside translation changes. Never hand-edit generated output; do not commit `directory/` to `main`. The daily staging sync publishes the directory from the current data and translation overlays.

### Adding a New Locale

Bootstrap the directory layout and starter files for a new language code (for example, `ja` or `de`):

```bash
python3 scripts/i18n_sync.py --init-locale <lang>
```

Set `_meta.native_name` and `_meta.english_name` in `ui.json` (used for language navigation and the export wizard). Keep all English UI keys, including template placeholders, and translate the values; untranslated strings may remain English. Translate any available entries in `countries.json`, `do-not-test.json`, and `self-hosted/*.json`, update hashes, and open a PR. No Python or CI changes are needed.

A new locale automatically joins CI auditing, the export wizard, all multilingual exports, and generated Markdown:

- `locales/<lang>/README.md` and `directory/self-hosted/<lang>/` (index and country pages).
- `directory/do-not-test-<lang>.md` (English retains `directory/do-not-test.md`).
- Language navigation uses the discovered locales in canonical order: English, Indonesian, then other codes alphabetically. Untranslated entries fall back to English.
- A hand-edited `locales/<lang>/GUIDE.md` is optional. Links fall back to the English guide until one exists.
- Hosted platform and external reference pages under `directory/platforms/` intentionally remain English-only; raw platform data is not translated.
- When retiring a locale, remove its locale directory. The next daily staging build starts with an empty output directory, so retired pages disappear automatically. A local in-place preview reports stale locale pages rather than deleting them.

Use the exact locale code in `--lang`, including subtags (e.g. `pt-BR`). In SQLite, quote hyphenated column identifiers, e.g. `SELECT "notes_pt-BR" FROM programs;`. CSV and JSON preserve the code verbatim.

### CI Behavior

In `.github/workflows/validate.yml`, CI runs:

```bash
python3 scripts/i18n_sync.py --lang all --check --github-summary
```

Missing, stale, same-as-English, and orphan entries emit GitHub Actions warnings/notices and exit `0` so English data PRs are never blocked: deleting, moving, or clearing an entry in `data/` without touching `locales/` only produces orphan warnings from both `scripts/validate.py` and `scripts/i18n_sync.py --check`. Translators clean those up afterwards with `--reconcile-moves` and `--prune-orphans`. `--check` exits `1` only on structural errors (including a translation without a `_hashes` entry), or when `--fail-on-orphan` is passed explicitly, for example in a locale cleanup PR.
