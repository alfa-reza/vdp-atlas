# Platform Dataset Schemas (`schema/platforms/`)

VDP Atlas separates hand-verified self-hosted programs (`schema/self-hosted.schema.json`) from automated platform listings (`data/platforms/*.json`).

## Compact Schema vs. Per-Platform Schemas

During migration from the single compact schema to per-platform schemas, `scripts/validate_platforms.py` accepts both formats side by side:

- **Compact schema (`schema_version` omitted or `1`)**: Single compact schema in [`schema/platforms.schema.json`](../platforms.schema.json). Used by platforms that have not moved yet.
- **Per-platform schema (`schema_version: 2`)**: Composed from shared core definitions in [`core.schema.json`](core.schema.json) plus a per-platform schema (`schema/platforms/<platform>.schema.json`) validating `platform_data`, and a required scope sidecar file in `data/platforms/scopes/<platform>.json` (for hosted platforms) validated against [`scopes.schema.json`](scopes.schema.json).

## Layers

1. **Hosted common core** (`core.schema.json#/$defs/hosted_core`): Shared fields for cross-platform rendering, stats, and export, plus `platform_data`.
2. **External directory minimal core** (`core.schema.json#/$defs/external_core`): Used by `hackerone-external.schema.json`. Omits the 9 hosted-only fields (`offers_bounties`, `reward_min`, `reward_max`, `reward_currency`, `scope_in_count`, `scope_out_count`, `submission_state`, `safe_harbor`, `managed`) that are always null or constant on external directory references.
3. **Per-platform extensions** (`platform_data`): Structured public metadata unique to each platform (reward tables, eligibility flags, native IDs/slugs/handles, company handles, timestamps). Never includes full policy prose and never infers `safe_harbor` from prose.
4. **Scope asset sidecars** (`data/platforms/scopes/<platform>.json`): Required for hosted platforms using a per-platform schema, keyed by program `id` with sorted `in_scope` and `out_of_scope` arrays. Every hosted program with non-null `scope_in_count` or `scope_out_count` must have a matching sidecar entry; programs with both counts `null` (such as Bugcrowd catalog fallback records) must be omitted from the sidecar. Sidecars are currently data-only (linked from platform page footers and excluded from flat exports to keep `vdp-atlas.hosted.json` compact).

## Initial Per-Platform Schemas

Field selections and live-measured sidecar sizes are grounded in the [raw-data audit (`vdp-atlas-scraper/docs/raw-data-audit.md`)](https://github.com/alfa-reza/vdp-atlas-scraper/blob/10f1d4c91627f3e821ad02421136e6beca6fa934/docs/raw-data-audit.md):

- [`hackerone-hosted.schema.json`](hackerone-hosted.schema.json)
- [`hackerone-external.schema.json`](hackerone-external.schema.json)
- [`bugcrowd.schema.json`](bugcrowd.schema.json)
- [`intigriti.schema.json`](intigriti.schema.json)
- [`yeswehack.schema.json`](yeswehack.schema.json)

## Remaining Platforms (Compact Schema)

`bugbase`, `bugbop`, `bugbountych`, `gobugfree`, `hackenproof`, `immunefi`, `issuehunt`, `redstorm`, `secuna`, `standoff365`, `whitehub`.
