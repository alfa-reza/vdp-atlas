# Contributing to Worldwide VDP

Contributions are welcome via **GitHub Issues** (no Git setup needed) or **Pull Requests**. Because **Worldwide VDP** summarizes testing permissions and legal safe-harbor terms, primary source evidence is mandatory.

## Ways to Contribute

### Option A: Open a GitHub Issue (Recommended if you don't use Git)
Use the [New VDP template](.github/ISSUE_TEMPLATE/new-vdp.md) or [Correction template](.github/ISSUE_TEMPLATE/correction.md) and include:
1. Organization & country
2. Live official policy URL (`https://...`)
3. Direct safe-harbor quote copied verbatim from that page + check date (`YYYY-MM-DD`)

---

### Option B: Edit JSON Directly via Pull Request

> [!IMPORTANT]
> **Never hand-edit** `README.md`, `README-id.md`, `dist/programs.sqlite`, `dist/programs.min.json`, or files under `directory/`. They are auto-generated from [`data/`](data/).

#### Accepted vs Rejected Submissions
| Accepted | Rejected |
|---|---|
| Public VDPs / bug bounties with an active official URL and intake channel | Unverified legal claims, rumors, or subjective/defamatory labels |
| Official passive CSIRTs or institutional `security.txt` tagged `passive_channel` | Private/invite-only programs without a public policy URL |
| Quoting `safe_harbor_evidence` after reading the live official page | Default vendor `security.txt` files (Moodle/Nextcloud/Atlassian on client domains) |
| Verified `do-not-test.json` warnings or country `legal_notes` with primary source URLs | Unreviewed AI-generated bulk PRs without live source quotes |

#### JSON Schema & Minimal Entry Example (`data/programs/<COUNTRY_CODE>.json`)
Each entry in `data/programs/<COUNTRY_CODE>.json` (e.g., `data/programs/NL.json`, `data/programs/ID.json`, `data/programs/GLOBAL.json`) is validated against [`schema/programs.schema.json`](schema/programs.schema.json) using [`scripts/validate.py`](scripts/validate.py):

```json
{
  "id": "nl-example-city",
  "name": "Example Municipality",
  "country_code": "NL",
  "category": "subnational_government",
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
  "safe_harbor_evidence": "We will not take legal action if you comply with this policy.",
  "recognition": ["thanks"],
  "reward": "none",
  "reward_details": null,
  "languages": ["NL", "EN"],
  "restriction": null,
  "source": "worldwide-vdp",
  "featured_beginner": false,
  "notes": {
    "en": "Ack within 5 business days; 90-day disclosure window.",
    "id": "Konfirmasi dalam 5 hari kerja; jangka pengungkapan 90 hari."
  }
}
```

Key enum rules (checked automatically by [`scripts/validate.py`](scripts/validate.py)):
- **`official_url` vs `contact_email`:** Every program requires a valid `https?://` `official_url`, or `null` when an email-only channel supplies `contact_email`.
- **`category`:** `national_government`, `subnational_government`, `company`, `university`, `open_source`, `passive_channel`.
- **`safe_harbor`:** `explicit`, `partial`, `none`, `unknown`.
- **Bilingual fields (`en` / `id`):** `notes`, `reward_details`, `restriction`, and `do-not-test.json` summaries (`summary_en`, `summary_id`) require both non-empty `en` and `id` strings. If you don't speak Indonesian, put English in `en`, draft `id`, and ask for Indonesian review in your PR. Use plain hyphens (`-`), never Unicode em-dashes (U+2014).

#### Local Validation & Rebuild
Run Python 3 (stdlib only, zero extra packages required):
```bash
python3 scripts/validate.py data
python3 scripts/build.py .
```
CI (`.github/workflows/validate.yml`) runs `validate.py` and `build.py` on every PR. **You only need to edit and commit `data/*.json` in your PR**; GitHub Actions automatically rebuilds and commits `README.md`, `README-id.md`, `directory/`, and `dist/` after merge to `main`.
