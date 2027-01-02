# Platform Dataset (`data/platforms/`)

This directory holds automated platform listings synced daily from [`vdp-atlas-scraper`](https://github.com/alfa-reza/vdp-atlas-scraper) via CircleCI (`sync/platforms`).

> [!IMPORTANT]
> **Do not edit JSON files in `data/platforms/` manually.** Contributor pull requests touching `data/platforms/*.json` or `data/platforms/scopes/*.json` are rejected by CI and overwritten by automated syncs.
> - To fix a platform scraper or parser, open an issue or PR in [`vdp-atlas-scraper`](https://github.com/alfa-reza/vdp-atlas-scraper).
> - To submit or update a hand-verified independent program, edit `data/independent/<country_code>.json` (see [CONTRIBUTING.md](../../CONTRIBUTING.md)).

## Schema Notes

Each `<platform>.json` file is validated by [`scripts/validate_platforms.py`](../../scripts/validate_platforms.py):

- **Compact schema** (`schema_version` omitted or `1`): Validated against [`schema/platforms.schema.json`](../../schema/platforms.schema.json), kept temporarily so in-flight compact datasets remain valid until replaced by synced per-platform outputs. All platforms have per-platform schemas.
- **Per-platform schema** (`schema_version: 2`): Validated against [`schema/platforms/<platform>.schema.json`](../../schema/platforms/README.md) (shared platform-program or minimal external-reference core plus structured `platform_data`), paired with a scope asset sidecar at `data/platforms/scopes/<platform>.json` validated against [`schema/platforms/scopes.schema.json`](../../schema/platforms/scopes.schema.json) for platform programs.

The original program listing, including `platform_data`, is preserved in JSON/JSONL as `platform_listing` and in CSV/SQLite as `platform_listing_json`. Scope sidecars remain data-only (linked from platform page footers and kept out of exports so `vdp-atlas.platform.json` stays compact). Platform-program datasets (`hackerone-platform.json`, etc.) and external directory references (`hackerone-external.json`) are kept in separate files and displayed separately under [`directory/platforms/`](../../directory/platforms/README.md).
