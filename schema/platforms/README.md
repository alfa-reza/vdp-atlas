# Platform Dataset Schemas (`schema/platforms/`)

VDP Atlas separates hand-verified self-hosted programs (`schema/self-hosted.schema.json`) from automated platform listings (`data/platforms/*.json`).

## Schema Versions

During migration from the legacy compact schema to per-platform schemas, `scripts/validate_platforms.py` accepts both versions side by side:

- **v1 (legacy, `schema_version` omitted or `1`)**: Single compact schema in [`schema/platforms.schema.json`](../platforms.schema.json). Used by unmigrated platforms.
- **v2 (`schema_version: 2`)**: Composed from shared core definitions in [`core.schema.json`](core.schema.json) plus a per-platform schema (`schema/platforms/<platform>.schema.json`) validating `platform_data`, and an optional scope sidecar file in `data/platforms/scopes/<platform>.json` validated against [`scopes.schema.json`](scopes.schema.json).

## Layers

1. **Hosted common core** (`core.schema.json#/$defs/hosted_core`): Shared fields for cross-platform rendering, stats, and export, plus `platform_data`.
2. **External directory minimal core** (`core.schema.json#/$defs/external_core`): Used by `hackerone-external.schema.json`. Drops the 9 hosted-only fields (`offers_bounties`, `reward_min`, `reward_max`, `reward_currency`, `scope_in_count`, `scope_out_count`, `submission_state`, `safe_harbor`, `managed`) that are always null or constant on external directory references.
3. **Per-platform extensions** (`platform_data`): Structured public metadata unique to each platform (reward tables, eligibility flags, native IDs/slugs/handles, company handles, dates). Never includes full policy prose and never infers `safe_harbor` from prose.
4. **Scope asset sidecars** (`data/platforms/scopes/<platform>.json`): Keyed by program `id` with sorted `in_scope` and `out_of_scope` arrays, keeping high-volume scope lists (66k+ assets across platforms) out of the compact program index and exports.

## Wave 1 Migrated Schemas

- [`hackerone-hosted.schema.json`](hackerone-hosted.schema.json)
- [`hackerone-external.schema.json`](hackerone-external.schema.json)
- [`bugcrowd.schema.json`](bugcrowd.schema.json)
- [`intigriti.schema.json`](intigriti.schema.json)
- [`yeswehack.schema.json`](yeswehack.schema.json)
