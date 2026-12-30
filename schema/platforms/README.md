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

## Field Selection

The per-platform schema files are the authoritative list of emitted fields. In general, structured public metadata that describes a program (state, eligibility, rewards, timestamps, company or organization metadata, and structured scope asset metadata) is emitted in `platform_data` or the scope sidecar, while policy prose, personal or user lists, and interface-only presentation fields are omitted. Safe harbor is never inferred from prose.

Constant fields: a field is not dropped only because current public listings happen to share one value. State and eligibility fields (for example visibility, state, and private or managed flags) are kept when they describe the program and could vary between listings. A field is omitted when it is constant by construction for every record of a platform and carries no program-level information, or when it is always null for that record type.

Logo fields: `logo_url` is modeled on every platform that publishes a program logo as a structured URL (Immunefi, HackenProof, BugBase, WhiteHub, and RedStorm). IssueHunt publishes an organization icon instead, modeled as `organization_icon`. Where no structured logo URL is part of the emitted record, the field is omitted rather than derived from page markup or guessed.

Emit and omit decisions for the platforms below. "Emitted" summarizes the structured metadata in the schema; it is not a replacement for the schema file.

| Platform | Emitted structured metadata | Omitted, with reason |
| --- | --- | --- |
| Immunefi | Eligibility criteria, proof-of-concept requirements by type and severity, primary payment wallet, logo, audits, known issues, reward rows, and scope asset id, added date, revision, and description | Policy and program description prose, because the directory stores structured fields only |
| HackenProof | Company links, company program and submission counts, company value and reward figures, company dates, program state and status, program flags, logo, focus area, and scope asset id, position, and target description | Policy and program description prose, for the same reason |
| Standoff 365 | Response, decision, and payout target times, program flags, contract and participation fields, participant count, program and vendor timestamps, and scope asset id and application type id | Program description and rules prose, for the same reason |
| IssueHunt | Organization icon, available content languages, test form id and title, and scope group descriptions | Content description and guidelines prose and test form description prose, because only the structured language and form metadata is stored |
| BugBase | Whitelist, campaign, vault, and VPN identifier lists, logo, and structured scope asset metadata such as name, labels, status, and submission counts | Policy prose; programs whose scope assets cannot be resolved keep null scope counts and no sidecar entry instead of guessed assets |
| Bug Bounty CH | Native id, organization name, state, type, dates, and scope count | Scope assets, because no public structured scope list is available; scope counts stay null and the sidecar map stays empty |
| GObugfree | Engagement identifiers, status and visibility, verification fields, bounty table, and scope groups with asset label and description | Policy prose, including safe harbor section text, which is not converted into a safe harbor claim |
| Bugbop | Access and bounty labels, bounty status, and paid bounty figures | Policy prose, including safe harbor section text, for the same reason |
| WhiteHub | Company, visibility and status labels, report counts, listing fields, logo, reward tiers, and scope assets with name and type label; asset `type` is a free string with known values documented in `scopes.schema.json` | Policy prose, because the directory stores structured fields only |
| RedStorm | Company, manager, logo, reward range label, and reward tiers | Policy prose, for the same reason |
| Secuna | Status and visibility labels, launch and update dates, asset types, report and hunter counts, and reward tiers | Policy prose; scope assets are emitted only when a structured domain list is published, otherwise scope counts stay null and the program is omitted from the sidecar |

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
