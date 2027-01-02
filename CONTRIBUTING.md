# Contributing to VDP Atlas

Thanks for helping keep this directory accurate. Contributions go through [GitHub](https://github.com/alfa-reza/vdp-atlas) (GitLab/Codeberg are read-only mirrors).

**[Report a new program](https://github.com/alfa-reza/vdp-atlas/issues/new?template=new-vdp.md)** · **[Correct an entry](https://github.com/alfa-reza/vdp-atlas/issues/new?template=correction.md)** · [Submit a pull request](#submit-a-pull-request) · [Translate VDP Atlas](#translate-vdp-atlas) · [Fix a platform listing](#fix-a-platform-listing)

> [!WARNING]
> **Never hand-edit** `README.md`, `locales/<lang>/README.md`, `directory/`, or `data/platforms/*.json`: they are generated or synced automatically.

## Report a new program

No Git needed: open the [new-program form](https://github.com/alfa-reza/vdp-atlas/issues/new?template=new-vdp.md) and provide:

- Organisation name and country
- Link to the official policy page, on the organisation's **own domain**
- Whether it's **Active** (testing allowed) or **Passive** (contact only, no testing authorization; never scan or probe passive entries)
- Safe harbor status (below), the date you checked, and a short verbatim quote if you choose `explicit` or `partial`

Everything else in the form is optional; fill in what you can and a maintainer completes the rest.

**Safe harbor: `none` vs `unknown` is the part people get wrong:**

| Value | Use it when |
|---|---|
| `explicit` | The page promises safe harbor or authorizes good-faith testing (quote required) |
| `partial` | The page grants only limited or conditional protection (quote required) |
| `none` | **You read the page** and found no safe harbor statement |
| `unknown` | **You have not verified it**: didn't read, couldn't open, or no usable evidence |

If in doubt, choose `unknown`; never guess.

**We accept:** public VDPs/bounties with an own-domain policy page and intake channel · official passive CSIRT / `security.txt` contacts · verified do-not-test warnings with a primary source.

**We cannot accept:** rumors or unverified claims · private/invite-only programs without a public policy page · programs that exist only on a bug-bounty platform · default vendor `security.txt` files on client domains · bulk submissions without live source quotes.

## Correct an existing entry

Open the [correction form](https://github.com/alfa-reza/vdp-atlas/issues/new?template=correction.md) with the current value, the updated value, the official source, the date checked, and a direct quote or evidence.

## Submit a pull request

1. Fork and branch.
2. Edit only `data/self-hosted/<country>.json` (e.g. `nl.json`, `global.json`) or `data/do-not-test.json`; regenerate `data/manifest.json` with the build when the data changes. For do-not-test domains, add only verified lowercase hostnames; leave unknown domains absent rather than infer them from a third-party source URL.
3. Validate locally (below), run the builder, and commit generated pages together with the source changes before opening the PR. Rebase on current `main` and regenerate if CI reports stale output. Never edit generated output by hand.

**One rule to know before you start:** the `portal` channel only *labels* the reporting route. It never makes a platform URL acceptable. If reports go through HackerOne etc. but the policy page is organisation-owned, record `portal`, yet every URL field, `domains[]`, and the contact-email domain must still be the organisation's own, never a platform host.

**Language:** Data PRs under `data/` are **English-only**. Write canonical English strings directly in `notes`, `reward_details`, `restriction.description`, `countries.name`, and `do-not-test.summary`. Translations live separately under [`locales/<lang>/`](locales/README.md) and are completely optional in data PRs — untranslated entries automatically fall back to English until translated in a `locales/` PR using `scripts/i18n_sync.py`.

```bash
python3 scripts/validate.py data
python3 scripts/i18n_sync.py --lang all --check
python3 scripts/validate_platforms.py data
python3 scripts/build.py .
```

<details>
<summary><strong>JSON example: core fields</strong></summary>

```json
{
  "id": "nl-example-city",
  "name": "Example Municipality",
  "country_code": "NL",
  "category": "subnational_government",
  "program_type": "active",
  "organization_url": "https://example.nl/",
  "policy_url": "https://example.nl/security/policy",
  "program_url": null,
  "channels": ["email", "security_txt"],
  "safe_harbor": "explicit",
  "safe_harbor_evidence": "We will not pursue legal action against researchers who follow this policy.",
  "recognition": ["thanks"],
  "reward": "none",
  "languages": ["NL", "EN"],
  "source": "vdp-atlas",
  "notes": "Ack within 5 business days; 90-day disclosure window."
}
```

</details>

<details>
<summary><strong>Optional fields explained</strong></summary>

- URL fields you may add when they exist: `organization_url`, `policy_url`, `program_url`, `contact_url`, `contact_email`, `securitytxt_url`, `pgp_key_url`, `hall_of_fame_url`. Use `null` for ones you don't have. There is no `official_url` field: record each link under the role it actually serves.
- `organization_url` is the verified homepage of the organization named by the entry, for example `https://example.nl/`. It is optional and nullable. Never derive it by stripping a subdomain or path without checking that the result resolves and belongs to that organization: a CSIRT, faculty, subsidiary, or shared-hosting tenant may have its homepage on the subdomain itself, while a `security.` or `vdp.` host usually belongs to the parent organization. Leave it `null` when the homepage has not been verified. A homepage is not an authorized testing target; scope still comes only from the live policy.
- `policy_url` is a direct link to a known disclosure policy or policy document. `null` means no policy URL is recorded, not that it is stored in another field. A security.txt file, homepage, or contact page is not a policy URL merely because it is the only link available.
- `program_url` is an optional program landing page, only when a separate landing page is useful beside the policy or reporting page. Do not repeat the policy page here when the policy page itself is the program page.
- `contact_url` is the actual reporting or contact page. It may match `policy_url` only when the same page genuinely serves as both the policy and the reporting page.
- VDP Atlas is a discovery directory. Listed metadata and links do not replace the live program rules and do not grant permission to test; researchers must read the current policy themselves.
- `domains`: the organisation's own domains only, never a platform or shared-SaaS host. Leave empty rather than guess.
- `reward_details`: short English string explaining bounty/token details, or `null` when omitted.
- `restriction`: `{"type": "<enum>", "description": "<English explanation>"}` when participation is restricted, or `null` otherwise.
- `safe_harbor_evidence`: the verbatim quote behind `explicit`/`partial`. Include it even though the validator doesn't check this field, but reviewers require it.

</details>

<details>
<summary><strong>Field values</strong></summary>

Authoritative list: [`schema/self-hosted.schema.json`](schema/self-hosted.schema.json) (`validate.py` loads its enums from there and applies its own checks).

- `category`: `national_government` · `subnational_government` · `company` · `university` · `open_source`
- `program_type`: `active` · `passive`
- `channels` (at least one): `email` · `form` · `portal` · `security_txt` · `cert` · `other` · `unknown`; platform names are not valid tokens; use `portal` for platform-routed intake
- `safe_harbor`: see [Report a new program](#report-a-new-program)
- `recognition`: `hall_of_fame` · `thanks` · `letter` · `certificate` · `cve` · `leaderboard` · `swag` · `discretionary` · `none` · `unknown`
- `reward`: `none` · `token` · `discretionary` · `paid` · `unknown`
- `restriction.type` (when used): `local_only` · `students_staff` · `invite_only` · `id_required` · `permission_first` · `other` (with non-empty English `restriction.description`)
- Do-not-test entries: `category` ∈ `testing_prohibited`, `no_safe_harbor`, `active_incident`, `invite_only`, `vendor_default`, `closed_channel`, `policy_conflict`; plus an English `summary`, a valid `source_url`, and a `last_checked` date

</details>

<details>
<summary><strong>Validation details</strong></summary>

The failures reviewers see most often:

- `id` must match `^[a-z0-9-]+$` and be unique everywhere. Duplicate detection uses the full link set; a shared organization homepage, policy, or reporting portal alone is not a unique program identifier.
- Uppercase `country_code` must match the lowercase file name (`nl.json` → `"NL"`) and exist in [`data/countries.json`](data/countries.json).
- Platform hosts (authoritative list: [`scripts/platforms.py`](scripts/platforms.py)) are rejected in **every** URL field, in `domains[]`, and as the contact-email domain. The `portal` channel does not exempt any of these checks.
- Every entry needs at least one direct link: `policy_url`, `program_url`, `contact_url`, `securitytxt_url`, `contact_email`, or `organization_url`. Present URL values must be valid `https?://` URLs. `program_url` must not duplicate `policy_url`, `organization_url`, `contact_url`, or `securitytxt_url`; keep only the more specific field.
- `recognition` needs at least one value; `languages` items match `^([A-Z]{2,3}|unknown)$`; `source` ∈ `vdp-atlas`, `diodb`, `public-bugbounty-programs`, `lissy93-bug-bounties`, `merged`.
- `restriction.description` and do-not-test `summary` must be non-empty English strings; `notes` must be a string (may be empty `""`). Throughout `data/` JSON, use plain hyphens, never Unicode em-dashes.

</details>

<details>
<summary><strong>Dataset export (optional)</strong></summary>

`python3 scripts/export.py` writes JSON/SQLite/CSV/JSONL/`domains.txt` to `dist/` (gitignored). `--lang all|<locale>` selects multilingual (default, hydrated from `locales/`) or single-language output; `--source hosted|external|all` selects platform-hosted listings or external references; the default `self-hosted` output is unchanged, and platform/external records are never exported as active targets.

</details>

## Translate VDP Atlas

Translations live in sharded JSON overlays under `locales/<lang>/` (for example, `locales/id/`). To add or update translations:

1. Run `python3 scripts/i18n_sync.py --lang id --check` to list missing or stale entries (or `--extract worklist.json` to export them).
2. Edit only the relevant files under `locales/<lang>/` (never hand-edit `locales/<lang>/README.md` or `directory/`).
3. Run `python3 scripts/i18n_sync.py --lang id --update-hashes` so source hashes match the current English text.
4. Validate with `python3 scripts/validate.py data` and `python3 scripts/i18n_sync.py --lang id --check`, then run `python3 scripts/build.py .`, commit the generated files and open a PR.

See [`locales/README.md`](locales/README.md) for the full overlay format, hash tracking rules, and instructions for starting a new locale. Adding locale files alone enables generated self-hosted pages and exports; hosted platform and external reference Markdown stays English-only.

## Fix a platform listing

Please don't edit `data/platforms/*.json` here. Those listings stay synced from [`vdp-atlas-scraper`](https://github.com/alfa-reza/vdp-atlas-scraper). Open an issue in that repo naming the platform and program, the field that's wrong, and the platform page showing the correct value.

## Technical reference

- Schema: [`schema/self-hosted.schema.json`](schema/self-hosted.schema.json) · [`schema/platforms/README.md`](schema/platforms/README.md)
- Validators: [`scripts/validate.py`](scripts/validate.py) · [`scripts/validate_platforms.py`](scripts/validate_platforms.py)
- Localization: [`locales/README.md`](locales/README.md) · [`scripts/i18n_sync.py`](scripts/i18n_sync.py)
- Platform hosts: [`scripts/platforms.py`](scripts/platforms.py)
- Countries: [`data/countries.json`](data/countries.json)

## Automation

See the [automation flow](.circleci/README.md) for the responsibilities of each CI workflow.

Draft pull requests receive validation after they are marked ready for review.
