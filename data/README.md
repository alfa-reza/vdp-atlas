# VDP Atlas Dataset & Export Documentation

Structured JSON files in `data/` are the single source of truth for VDP Atlas. All Markdown pages in [`directory/`](../directory/), `README.md`, and `README-id.md` are generated deterministically from these files.

## Structure

- [`data/self-hosted/`](self-hosted/) — Hand-verified self-hosted VDPs, public bug bounties, and passive security reporting channels, split by country code (`global.json`, `id.json`, `us.json`, etc.).
- [`data/platforms/`](platforms/) — Automated daily platform syncs from `vdp-atlas-scraper` (hosted programs and external directory references). See [`data/platforms/README.md`](platforms/README.md).
- [`data/countries.json`](countries.json) — Country metadata (`country_code`, `name_en`, `name_id`, `slug`).
- [`data/do-not-test.json`](do-not-test.json) — Verified high-risk targets and explicit testing prohibitions.

## Schemas & Validation

Authoritative JSON schemas live in [`schema/`](../schema/):

- [`schema/self-hosted.schema.json`](../schema/self-hosted.schema.json)
- [`schema/platforms.schema.json`](../schema/platforms.schema.json)
- [`schema/countries.schema.json`](../schema/countries.schema.json)
- [`schema/do-not-test.schema.json`](../schema/do-not-test.schema.json)

Validate datasets locally:

```bash
python3 scripts/validate.py data
python3 scripts/validate_platforms.py data
```

## Build Markdown Pages

Regenerate `README.md`, `README-id.md`, and all `directory/` pages:

```bash
python3 scripts/build.py .
```

## Export

Export normalized datasets for downstream tools or websites:

```bash
python3 scripts/export.py                   # self-hosted (default)
python3 scripts/export.py --source hosted   # platform-hosted listings only
python3 scripts/export.py --source external # external references only
python3 scripts/export.py --source all      # self-hosted + hosted + external
```

`domains.txt` is generated only from self-hosted active programs; platform-hosted domains and external references are never exported as active targets.
