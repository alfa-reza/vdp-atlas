# VDP Atlas Dataset & Export Documentation

Structured JSON files in `data/` are the canonical English single source of truth for VDP Atlas. Translations live separately in [`locales/`](../locales/), and all Markdown pages in [`directory/`](https://github.com/alfa-reza/vdp-atlas/tree/sync/platforms/directory/), `README.md`, and `locales/<lang>/README.md` are generated deterministically from `data/` and `locales/`.

## Structure

- [`data/self-hosted/`](self-hosted/) — Hand-verified self-hosted VDPs, public bug bounties, and passive security reporting channels, split by country code (`global.json`, `id.json`, `us.json`, etc.). Uses canonical flat English text fields.
- [`data/platforms/`](platforms/) — Weekly snapshot on `main` of automated daily platform syncs from `vdp-atlas-scraper` (hosted programs and external directory references). See [`data/platforms/README.md`](platforms/README.md).
- [`data/countries.json`](countries.json) — Country metadata (`country_code`, `name`, `slug`).
- [`data/do-not-test.json`](do-not-test.json) — Verified high-risk targets and explicit testing prohibitions (`summary` in English).

## Canonical English Schema & Breaking Changes

Raw JSON files under `data/` store **English-only** flat strings. Localized text is no longer embedded in `data/` JSON; it lives in sharded overlays under [`locales/<lang>/`](../locales/README.md).

If your scripts or pipelines read raw files in `data/` directly, update your field mappings as follows:

| File | Previous field (bilingual) | New canonical field (English) | Type |
|---|---|---|---|
| `data/self-hosted/*.json` | `notes.en` / `notes.id` | `notes` | `string` (may be `""`) |
| `data/self-hosted/*.json` | `reward_details.en` / `reward_details.id` | `reward_details` | `string \| null` |
| `data/self-hosted/*.json` | `restriction.en` / `restriction.id` | `restriction.description` (with `restriction.type`) | `string` (when `restriction` is non-null) |
| `data/countries.json` | `name_en` / `name_id` | `name` | `string` |
| `data/do-not-test.json` | `summary_en` / `summary_id` | `summary` | `string` |

**Multilingual consumers:** Do not rely on `data/` alone for non-English text. Either combine `data/` with the sharded overlays in [`locales/<lang>/`](../locales/README.md), or run `python3 scripts/export.py --lang all` (default) to generate hydrated multilingual JSON, SQLite, CSV, and JSONL outputs (`schema_version` `"3"`).

## Schemas & Validation

Authoritative JSON schemas live in [`schema/`](../schema/):

- [`schema/self-hosted.schema.json`](../schema/self-hosted.schema.json)
- [`schema/platforms.schema.json`](../schema/platforms.schema.json)
- [`schema/countries.schema.json`](../schema/countries.schema.json)
- [`schema/do-not-test.schema.json`](../schema/do-not-test.schema.json)
- Locale overlay schemas: `schema/locale-self-hosted.schema.json`, `schema/locale-countries.schema.json`, `schema/locale-do-not-test.schema.json`, `schema/locale-ui.schema.json`

Validate datasets and locale sync locally:

```bash
python3 scripts/validate.py data
python3 scripts/i18n_sync.py --lang id --check
python3 scripts/validate_platforms.py data
```

## Build Markdown Pages

Regenerate `README.md`, `locales/<lang>/README.md`, and all `directory/` pages for local preview:

```bash
python3 scripts/build.py .
```

Only commit the regenerated READMEs to `main`. The ignored `directory/` output is published daily to [`sync/platforms`](https://github.com/alfa-reza/vdp-atlas/tree/sync/platforms/directory). To render into a separate location, pass `--directory-output /path/to/directory`.

## Export

Export normalized datasets for downstream tools or websites:

```bash
python3 scripts/export.py                   # self-hosted, bilingual hydrated (--lang all, default)
python3 scripts/export.py --lang en         # self-hosted, English-only flat fields
python3 scripts/export.py --lang id         # self-hosted, Indonesian (with English fallback)
python3 scripts/export.py --source hosted   # platform-hosted listings only
python3 scripts/export.py --source external # external references only
python3 scripts/export.py --source all      # self-hosted + hosted + external
```

`domains.txt` is generated only from self-hosted active programs; platform-hosted domains and external references are never exported as active targets.
