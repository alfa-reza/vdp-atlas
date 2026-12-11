# Contributing to VDP Atlas

> [!NOTE]
> **Primary Repository:** All contributions, issues, and pull requests must be submitted on **GitHub** at [https://github.com/alfa-reza/vdp-atlas](https://github.com/alfa-reza/vdp-atlas). The **GitLab** and **Codeberg** repositories are read-only mirrors synced daily from GitHub.

Contributions are welcome via **GitHub Issues** (no Git setup needed) or **Pull Requests** at [https://github.com/alfa-reza/vdp-atlas](https://github.com/alfa-reza/vdp-atlas). Primary source URLs are mandatory.

## Ways to Contribute

### Option A: Open a GitHub Issue (Recommended if you don't use Git)
Use the [New VDP template](.github/ISSUE_TEMPLATE/new-vdp.md) or [Correction template](.github/ISSUE_TEMPLATE/correction.md) and include:
1. Organization & country
2. Live official policy URL (`https://...`)
3. Safe harbor status from that page: **Explicit**, **Partial**, **None**, or **Unknown** + check date (`YYYY-MM-DD`)

---

### Option B: Edit JSON Directly via Pull Request

> [!IMPORTANT]
> **Never hand-edit** `README.md`, `README-id.md`, `directory/`, or `data/platforms/*.json`.
> - `README*.md` and `directory/` are auto-generated from [`data/`](data/).
> - `data/platforms/*.json` is synced automatically from [`vdp-atlas-scraper`](https://github.com/alfa-reza/vdp-atlas-scraper); contributor PRs touching `data/platforms/` are rejected by CI. To fix a platform scraper, open an issue/PR in `vdp-atlas-scraper`.

#### Accepted vs Rejected Submissions
| Accepted | Rejected |
|---|---|
| Public VDPs / bug bounties with an active official URL and intake channel | Unverified claims, rumors, or subjective labels |
| Official passive CSIRTs or institutional `security.txt` tagged `program_type: "passive"` (contact only, no testing authorization) | Private/invite-only programs without a public policy URL |
| Programs whose official URL is the organisation's own page (even if intake also runs through a platform, recorded as channel `portal`) | Programs hosted entirely on a third-party bug bounty platform (HackerOne, Bugcrowd, Intigriti, YesWeHack, HackenProof, and other platforms listed in `scripts/platforms.py`) with no organisation-owned disclosure page |
| Setting `safe_harbor` after reading the live official page | Default vendor `security.txt` files (Moodle/Nextcloud/Atlassian on client domains) |
| Verified `do-not-test.json` warnings with primary source URLs | Unreviewed AI-generated bulk PRs without live source quotes |

#### JSON Schema & Minimal Entry Example (`data/self-hosted/<country_code>.json`)
Each entry in `data/self-hosted/<country_code>.json` (e.g., `data/self-hosted/nl.json`, `data/self-hosted/id.json`, `data/self-hosted/global.json`) is validated against [`schema/self-hosted.schema.json`](schema/self-hosted.schema.json) using [`scripts/validate.py`](scripts/validate.py):

```json
{
  "id": "nl-example-city",
  "name": "Example Municipality",
  "country_code": "NL",
  "category": "subnational_government",
  "program_type": "active",
  "official_url": "https://example.nl/security",
  "policy_url": "https://example.nl/security",
  "contact_url": null,
  "contact_email": "security@example.nl",
  "securitytxt_url": "https://example.nl/.well-known/security.txt",
  "pgp_key_url": null,
  "hall_of_fame_url": null,
  "domains": ["example.nl"],
  "channels": ["email", "security_txt"],
  "safe_harbor": "explicit",
  "safe_harbor_evidence": null,
  "recognition": ["thanks"],
  "reward": "none",
  "reward_details": null,
  "languages": ["NL", "EN"],
  "restriction": null,
  "source": "vdp-atlas",
  "featured_beginner": false,
  "notes": {
    "en": "Ack within 5 business days; 90-day disclosure window.",
    "id": "Konfirmasi dalam 5 hari kerja; jangka pengungkapan 90 hari."
  }
}
```

Key enum rules (checked automatically by [`scripts/validate.py`](scripts/validate.py)):
- **`official_url` vs `contact_email`:** Every program requires a valid `https?://` `official_url`, or `null` when an email-only channel supplies `contact_email`.
- **`category`:** the organisation type. One of five values: `national_government`, `subnational_government`, `company`, `university`, `open_source`. This field no longer carries passive-reporting semantics (those moved to `program_type`).
- **`program_type`:** whether the program authorises active testing. One of two values:
  - `"active"`: a public VDP or bug bounty that allows good-faith testing (the default for most entries).
  - `"passive"`: a contact-only channel such as a CSIRT or `security.txt` with no testing authorization. Passive entries are for reporting incidental findings only; never scan or probe them.
- **`channels`:** how intake is received. Platform-specific tokens (`hackerone`, `bugcrowd`, `intigriti`, `yeswehack`, `hackenproof`) are no longer accepted. When a program's only intake runs through a third-party platform and there is no organisation-owned channel, use `portal` to record that the reporting path goes via the platform. Use `email`, `form`, `security_txt`, `cert`, or `other` for direct organisation channels.
- **`safe_harbor`:** use exactly one of four values, based on the live official page:
  - `explicit`: the page states safe harbor or authorizes good-faith testing.
  - `partial`: the page grants only conditional or narrow permission.
  - `none`: the page was read and has no safe harbor statement.
  - `unknown`: the page was not read, could not be opened, or has no usable evidence.
- **Bilingual fields (`en` / `id`):** `notes`, `reward_details`, `restriction`, and `do-not-test.json` summaries (`summary_en`, `summary_id`) require both non-empty `en` and `id` strings. If you don't speak Indonesian, put English in `en`, draft `id`, and ask for Indonesian review in your PR. Use plain hyphens (`-`), never Unicode em-dashes (U+2014).

#### Local Validation, Rebuild & Export
Run Python 3 (stdlib only, zero extra packages required):
```bash
python3 scripts/validate.py data
python3 scripts/validate_platforms.py data
python3 scripts/build.py .
python3 scripts/export.py   # interactive local export to dist/ (gitignored)
```
CI (`.github/workflows/validate.yml`) runs `validate.py`, `validate_platforms.py`, and `build.py` on every PR. **You only need to edit and commit `data/self-hosted/*.json` or `data/do-not-test.json` in your PR**; GitHub Actions automatically rebuilds and commits `README.md`, `README-id.md`, and `directory/` after merge to `main`. Exported datasets in `dist/` are generated locally on demand via `scripts/export.py` and are intentionally ignored by Git.
