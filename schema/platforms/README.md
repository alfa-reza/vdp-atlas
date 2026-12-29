# Platform Dataset Schemas (`schema/platforms/`)

VDP Atlas separates hand-verified self-hosted programs (`schema/self-hosted.schema.json`) from automated platform listings (`data/platforms/*.json`).

## Compact Schema vs. Per-Platform Schemas

All 16 platform datasets have per-platform schemas. During the sync transition, `scripts/validate_platforms.py` continues to accept both formats:

- **Compact schema (`schema_version` omitted or `1`)**: Single compact schema in [`schema/platforms.schema.json`](../platforms.schema.json), kept temporarily so in-flight compact datasets remain valid until replaced by synced per-platform outputs.
- **Per-platform schema (`schema_version: 2`)**: Composed from shared core definitions in [`core.schema.json`](core.schema.json) plus a per-platform schema (`schema/platforms/<platform>.schema.json`) validating `platform_data`, and a required scope sidecar file in `data/platforms/scopes/<platform>.json` (for hosted platforms) validated against [`scopes.schema.json`](scopes.schema.json).

## Layers

1. **Hosted common core** (`core.schema.json#/$defs/hosted_core`): Shared fields for cross-platform rendering, stats, and export, plus `platform_data`.
2. **External directory minimal core** (`core.schema.json#/$defs/external_core`): Used by `hackerone-external.schema.json`. Omits the 9 hosted-only fields (`offers_bounties`, `reward_min`, `reward_max`, `reward_currency`, `scope_in_count`, `scope_out_count`, `submission_state`, `safe_harbor`, `managed`) that are always null or constant on external directory references.
3. **Per-platform extensions** (`platform_data`): Structured public metadata unique to each platform (reward tables, eligibility flags, native IDs/slugs/handles, company handles, timestamps). Never includes full policy prose and never infers `safe_harbor` from prose.
4. **Scope asset sidecars** (`data/platforms/scopes/<platform>.json`): Required for hosted platforms using a per-platform schema, keyed by program `id` with sorted `in_scope` and `out_of_scope` arrays. Every hosted program with non-null `scope_in_count` or `scope_out_count` must have a matching sidecar entry; programs with both counts `null` (such as Bugcrowd catalog fallback records) must be omitted from the sidecar. Sidecars are currently data-only (linked from platform page footers and excluded from flat exports to keep `vdp-atlas.hosted.json` compact).

## Per-Platform Schemas

Field selections and live-measured sidecar sizes were verified against live platform responses:

- [`hackerone-hosted.schema.json`](hackerone-hosted.schema.json)
- [`hackerone-external.schema.json`](hackerone-external.schema.json)
- [`bugcrowd.schema.json`](bugcrowd.schema.json)
- [`intigriti.schema.json`](intigriti.schema.json)
- [`yeswehack.schema.json`](yeswehack.schema.json)
- [`immunefi.schema.json`](immunefi.schema.json)
- [`hackenproof.schema.json`](hackenproof.schema.json)
- [`standoff365.schema.json`](standoff365.schema.json)
- [`issuehunt.schema.json`](issuehunt.schema.json)
- [`bugbase.schema.json`](bugbase.schema.json)
- [`bugbountych.schema.json`](bugbountych.schema.json)
- [`gobugfree.schema.json`](gobugfree.schema.json)
- [`bugbop.schema.json`](bugbop.schema.json)
- [`whitehub.schema.json`](whitehub.schema.json)
- [`redstorm.schema.json`](redstorm.schema.json)
- [`secuna.schema.json`](secuna.schema.json)

## Remaining Platforms (Compact Schema)

None. All platforms have per-platform schemas.
