# Platform Dataset Schemas (`schema/platforms/`)

VDP Atlas separates hand-verified independent programs (`schema/independent.schema.json`) from automated platform listings (`data/platforms/*.json`).

## Compact Schema vs. Per-Platform Schemas

All 16 platform datasets have per-platform schemas. During the sync transition, `scripts/validate_platforms.py` continues to accept both formats:

- **Compact schema (`schema_version` omitted or `1`)**: Single compact schema in [`schema/platforms.schema.json`](../platforms.schema.json), kept temporarily so in-flight compact datasets remain valid until replaced by synced per-platform outputs.
- **Per-platform schema (`schema_version: 2`)**: Composed from shared core definitions in [`core.schema.json`](core.schema.json) plus a per-platform schema (`schema/platforms/<platform>.schema.json`) validating `platform_data`, and a required scope sidecar file in `data/platforms/scopes/<platform>.json` (for platform programs) validated against [`scopes.schema.json`](scopes.schema.json).
- **Reconciled initial platform schema (`schema_version: 3`)**: Applies to `hackerone-platform`, `hackerone-external`, `bugcrowd`, `intigriti`, and `yeswehack` after reconciling the deferred structured fields from the raw-data audit. `scripts/validate_platforms.py` continues to accept `schema_version: 2` for those five datasets until production sync writes their `schema_version: 3` payloads and sidecars (matching `sidecar.schema_version == primary.schema_version`).

## Layers

1. **Platform common core** (`core.schema.json#/$defs/platform_core`): Shared fields for cross-platform rendering, stats, and export, plus `platform_data`.
2. **External directory minimal core** (`core.schema.json#/$defs/external_core`): Used by `hackerone-external.schema.json`. Omits the 9 platform-only fields (`offers_bounties`, `reward_min`, `reward_max`, `reward_currency`, `scope_in_count`, `scope_out_count`, `submission_state`, `safe_harbor`, `managed`) that are always null or constant on external directory references.
3. **Per-platform extensions** (`platform_data`): Structured public metadata unique to each platform (reward tables, eligibility flags, native IDs/slugs/handles, company handles, timestamps). Never includes full policy prose and never infers `safe_harbor` from prose.
4. **Scope asset sidecars** (`data/platforms/scopes/<platform>.json`): Required for platform programs using a per-platform schema, keyed by program `id` with sorted `in_scope` and `out_of_scope` arrays. Every platform program with non-null `scope_in_count` or `scope_out_count` must have a matching sidecar entry; programs with both counts `null` (such as Bugcrowd catalog fallback records) must be omitted from the sidecar. Sidecars are currently data-only (linked from platform page footers and excluded from flat exports to keep `vdp-atlas.platform.json` compact).

## Field Selection

The per-platform schema files are the authoritative list of emitted fields. In general, structured public metadata that describes a program (state, eligibility, rewards, timestamps, company or organization metadata, and structured scope asset metadata) is emitted in `platform_data` or the scope sidecar, while policy prose, personal or user lists, and interface-only presentation fields are omitted. Safe harbor is never inferred from prose.

Constant fields: a field is not dropped only because current public listings happen to share one value. State and eligibility fields (for example visibility, state, and private or managed flags) are kept when they describe the program and could vary between listings. A field is omitted when it is constant by construction for every record of a platform and carries no program-level information, or when it is always null for that record type.

Intigriti's four previously flagged fields (`status`, `confidentiality_level`, `tac_required`, and `two_factor_required`) are **retained** under this policy: all four describe program state or eligibility and vary across Intigriti's public index (`open` vs `suspended`, `public` vs `application`, TAC/2FA required vs not), and `tac_required`/`two_factor_required` become `null` in Researcher API mode if Algolia metadata is unavailable. Eligibility filtering remains restricted to public, open, non-TAC/non-2FA programs because TAC/2FA public detail endpoints return HTTP 403.

Logo fields: `logo_url` is modeled on every platform that publishes a program logo as a structured HTTP(S) URL (HackerOne platform programs, HackerOne external references excluding default relative placeholders, Bugcrowd, YesWeHack, Immunefi, HackenProof, BugBase, WhiteHub, and RedStorm). IssueHunt publishes an organization icon instead, modeled as `organization_icon`. Intigriti exposes only an opaque bucket key (`logoId`), not a URL, so no URL is fabricated. Where no structured logo URL is part of the emitted record, the field is omitted rather than derived from page markup or guessed.

Emit and omit decisions for all sixteen platforms below. "Emitted" summarizes the structured metadata in the schema; it is not a replacement for the schema file.

| Platform | Emitted structured metadata | Omitted, with reason |
| --- | --- | --- |
| HackerOne (Platform) | `currency`, launch/accept dates (`started_accepting_at`, `launched_at`), response efficiency (`percentage`, `indicator`), `resolved_report_count`, `allows_bounty_splitting`, `allows_private_disclosure`, `offers_swag`, top bounty bounds, min/max bounty table values, `bounty_table_use_range`, `bounty_table_updated_at`, `logo_url`, `bounty_table[]` row `id` and `*_minimum` bounds, and sidecar asset `id`, `max_severity`, CIA requirements, `created_at`, and `updated_at` | `bounty_table.description`, row `description`, `structured_scopes.instruction`, and policy text (prose); non-existent public `Team` fields (`fast_payments`, `gold_standard_safe_harbor`, `ibb`, `avg_bounty_*`, `last_program_activity_at`, `default_currency`, `open_scope`, `allows_external_collaborators`); private/UI/user-list fields on `Team` and `StructuredScope` |
| HackerOne (External) | Native team and external program identifiers, `offers_rewards`, `thanks_url` (normalized to HTTP(S) or null), and `logo_url` (excluding HackerOne's relative default placeholder image) | `about` and `policy` (prose); `team` back-reference (redundant with `team_*` fields); scope sidecar (external directory references have no HackerOne platform-program structured scopes) |
| Bugcrowd | Core `managed` derived from catalog `serviceLevel` (`Self-managed` -> `false`); `brief_id`, `engagement_id`, `bounty_id`, `engagement_code`, `starts_at`, `ends_at`, `collaboration_enabled`, `safe_harbor_label`, `industry_name`, `industry_tag_id`, `is_demo`, `scope_rank`, `service_level`, `engagement_type_label`, `engagement_type_icon`, `access_status`, `logo_url`, `participation`, `crowd_selection_strategy`, `reward_summary`, `reward_ranges[]` with `group_index`/`group_id`/`group_name`, and sidecar asset `group_index`, `id`, `uri`, `name`, `ip_address`, and `tags` | `brief.description`, `additionalInformation`, `tagline`, `targetsOverview`, `safeHarborStatus.description`, scope group descriptions, and `target.description` (prose/HTML/marketing blurbs); `rewardRange` in cents (duplicate of `rewardRangeData`); `backgroundColor`, `badgeVariant`, `isFollowing`, `subscriptionUrl`, `paymentAllocationUrl`, `isBanned`, `isPrivate` (UI-only, user-specific, or constant-by-construction on the public catalog). Note: neither catalog nor brief JSON exposes a currency field, so core `reward_currency: "USD"` remains an unverified default |
| Intigriti | Core `safe_harbor` mapped from `rulesOfEngagements[].content.content.safeHarbour` on both Researcher API and public scope paths; `company_name`, `company_sustainable`, `industry`, `industry_name`, `program_type`, `created_at`, `last_submission_at`, `last_updated_at`, `scope_updated_at`, `allow_collaboration`, `skip_triage`, `award_rep`, `has_updates`, `average_payout`, `total_payout`, `accepted_submission_count`, `submission_count`, `testing_requirements` (`automated_tooling`, `intigriti_me`, `request_header`, `user_agent`), `bounty_tables[]` (CVSS-scored ranges), the four retained state/eligibility fields (`status`, `confidentiality_level`, `tac_required`, `two_factor_required`), and sidecar asset `bounty_tier`, `id`, `company_asset_id`, `required_skills`, and `source` (app store URLs) | `description`, `outOfScopes`, `faqs`, `severityAssessments`, `rulesOfEngagements` prose, `bountyTables[].content.rewardPolicy`, and `assets[].description` (prose/HTML); `lastActivity` and `lastContributors` (user lists); `logoId` (opaque bucket key, not a URL); `nameRank`, `objectID`, `_highlightResult`, `maxBountyValue` (search-ranking/duplicate fields); `isKickbackEnabled` (always false or null on live listings) |
| YesWeHack | `bounty` and `vdp` booleans (preferring non-null list/detail values so `vdp-in-app` programs remain accurate), `program_type`, `average_first_response_time`, `supported_languages`, `hunter_audience`, `report_collaboration_active`, `report_count_per_scope`, `report_submission_cost`, `scopes_count`, `systemic_issue_rule_enabled`, `leakage_rule_enabled`, `user_agent`, `qualifying_vulnerabilities`, `non_qualifying_vulnerabilities`, `logo_url` (`thumbnail.url`), `stats` (note: YesWeHack reports `average_reward` and `max_reward` in minor currency units where populated), `reward_grid` (`default`, `very_low`, `low`, `medium`, `high`, `critical`), and sidecar asset `scope_type_name` and `asset_value` (joining directly to `reward_grid`) | `rules`, `rules_html`, `account_access`, `account_access_html`, `business_unit.description`, and `disable_message` (prose/HTML); `banner` and `business_unit.logo` (secondary media; program logo is `logo_url`); `leakage_rule_grid_*` and `systemic_issue_rule_grid` (internal triage rule matrices; top-level `*_enabled` booleans are kept); constant-by-construction/UI fields (`archived`, `demo`, `disabled`, `hacktivity`, `public`, `secured`, `status`, `vpn_active`, `videos_attachments_enabled`, `rights`, `already_activate_product`, `pending_hunter_suggestions_count`, `has_history`) and always-null fields (`attachments`, `credit_balance*`, `disclose_bounty_*`, `event`, `has_pending_version`, `hunter_message_enabled`, `id`, `last_program_version`, `max_credential_pool_number`, `pentest_campaign_status`, `pid`, `report_import_*`, `reports_imported_count`, `restricted_ips`, `send_hunter_message_validation_required`, `sla_*`, `tags`, `triaged`, `vpn_*`, `ywh_triager_user_agent`, `scopes[].report_count`, `program_metrics.*`) |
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

- [`hackerone-platform.schema.json`](hackerone-platform.schema.json) (`schema_version: 3`)
- [`hackerone-external.schema.json`](hackerone-external.schema.json) (`schema_version: 3`)
- [`bugcrowd.schema.json`](bugcrowd.schema.json) (`schema_version: 3`)
- [`intigriti.schema.json`](intigriti.schema.json) (`schema_version: 3`)
- [`yeswehack.schema.json`](yeswehack.schema.json) (`schema_version: 3`)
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

## Validator Code

`scripts/validate_platforms.py` is the entry point; the implementation is the `scripts/platform_validators/` package — a shared engine in `core.py` (record checks, scope sidecars, field-group helpers) plus one module per platform mirroring this directory (for example `scripts/platform_validators/bugcrowd.py` for `bugcrowd.schema.json`).

- **Add a field to a platform:** update its schema here, then add the field to the `REQUIRED` set and the matching field group in that platform's module. Nothing else changes.
- **Add a platform:** add its schema here plus one module in `scripts/platform_validators/` and register it in that package's `__init__.py`.
