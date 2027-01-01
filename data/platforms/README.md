# Platform Dataset (`data/platforms/`)

This directory holds automated platform listings (weekly snapshot on `main`, [daily snapshot on `sync/platforms`](https://github.com/alfa-reza/vdp-atlas/tree/sync/platforms/data/platforms)) synced daily from [`vdp-atlas-scraper`](https://github.com/alfa-reza/vdp-atlas-scraper) via CircleCI (`sync/platforms`).

> [!IMPORTANT]
> **Do not edit JSON files in `data/platforms/` manually.** Contributor pull requests touching `data/platforms/*.json` or `data/platforms/scopes/*.json` are rejected by CI and overwritten by automated syncs.
> - To fix a platform scraper or parser, open an issue or PR in [`vdp-atlas-scraper`](https://github.com/alfa-reza/vdp-atlas-scraper).
> - To submit or update a hand-verified self-hosted program, edit `data/self-hosted/<country_code>.json` (see [CONTRIBUTING.md](../../CONTRIBUTING.md)).

## Schema Notes

Each `<platform>.json` file is validated by [`scripts/validate_platforms.py`](../../scripts/validate_platforms.py):

- **Compact schema** (`schema_version` omitted or `1`): Validated against [`schema/platforms.schema.json`](../../schema/platforms.schema.json), kept temporarily so in-flight compact datasets remain valid until replaced by synced per-platform outputs. All platforms have per-platform schemas.
- **Per-platform schema** (`schema_version: 2`): Validated against [`schema/platforms/<platform>.schema.json`](../../schema/platforms/README.md) (shared hosted or minimal external core plus structured `platform_data`), paired with a scope asset sidecar at `data/platforms/scopes/<platform>.json` validated against [`schema/platforms/scopes.schema.json`](../../schema/platforms/scopes.schema.json) for hosted platforms.

Scope sidecars are currently data-only (linked from platform page footers and kept out of flat exports so `vdp-atlas.hosted.json` stays compact). Hosted platform datasets (`hackerone-hosted.json`, etc.) and external directory references (`hackerone-external.json`) are kept in separate files and displayed separately under [`directory/platforms/`](https://github.com/alfa-reza/vdp-atlas/blob/sync/platforms/directory/platforms/README.md).
