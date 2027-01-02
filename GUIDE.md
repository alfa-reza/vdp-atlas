# Researcher Guide & Safety Rules

[Back to Home (EN)](README.md) · [Versi Bahasa Indonesia](GUIDE-id.md) · [Do-Not-Test Warnings](directory/do-not-test.md)

> [!NOTE]
> Always read the **live official policy** directly on the organization's website before testing any system.

## 30-Second Check: Can I Test This Target?

Every entry in the directory is described along two axes: **category** (what kind of organisation it is) and **program_type** (whether the program authorises active testing). Use the flowchart below to decide what you may do.

```mermaid
flowchart TD
    A[Pick a target] --> B{In Do-Not-Test list?}
    B -- Yes --> STOP1[STOP: Do not test]
    B -- No --> C{program_type = passive?}
    C -- Yes --> PASSIVE[Observe and report only: NO active scanning]
    C -- No --> D{Safe Harbor = Explicit?}
    D -- Yes --> GO[Open official page, read live rules & scope, then test strictly in-scope]
    D -- "Partial / None / Unknown" --> PERM[Read official page directly; get written permission first or report passive findings only]
```

> [!WARNING]
> **Passive programs (`program_type: "passive"`) are NOT authorization to test.** These are contact-only channels such as CSIRTs or `security.txt` entries with no VDP or bug bounty. Never scan or probe passive targets; report only vulnerabilities discovered incidentally.

### Independent Programs vs Platform Programs
**Independent Programs** (`directory/independent/`) are hand-verified programs and reporting channels that the organisation publishes and runs itself, whatever form it uses for report intake. **Platform Programs** are officially listed and operated through a third-party bug bounty or disclosure platform, which holds the official program listing, scope, and submission workflow without necessarily managing triage (such as **HackerOne (Platform)**, Bugcrowd, Intigriti, YesWeHack, and other platforms listed in `scripts/platforms.py`) and are listed separately under [`directory/platforms/`](directory/platforms/README.md) via automated daily staging and weekly publication from [`vdp-atlas-scraper`](https://github.com/alfa-reza/vdp-atlas-scraper). That index also separates unverified **External References** (such as **HackerOne (External Directory)**, automated reference links to external programs and security contacts that are not official HackerOne program listings, not counted as active VDPs, and may duplicate independent or platform entries; an external reference is never promoted to a platform program merely because it was scraped from a platform directory). For platform entries, `country_code` and `org_type` are domain-derived inferences for initial discovery only; always inspect the live official program page before testing. When an organisation-owned policy uses a platform solely for report intake, the program remains independent and the platform is recorded as a channel of type `portal` in `data/independent/` so the listing remains tied to the organisation's own page.

---

## Understanding Directory Labels

### 1. Safe Harbor Status
| Label | What the organization publicly states | What you should do |
|---|---|---|
| **Explicit** | Official page publicly states safe harbor or good-faith testing authorization | Open the official page, read the live rules and scope yourself, and stay strictly in-scope |
| **Partial** | Official page states conditional or narrow testing terms (e.g., local instance only) | Read the stated conditions on the official page; do not assume broad permission |
| **None** | No safe harbor statement published on the official page | Report incidental passive findings only, or obtain written permission first |
| **Unknown** | Safe harbor status is not yet confirmed from a readable public page | Open the official page directly and read its rules yourself before acting |

### 2. Rewards & Metadata
- **Paid bounty:** Monetary rewards when publicly offered; unmarked entries are unpaid VDPs or passive programs (`program_type: "passive"`).
- **Swag / points:** Non-monetary rewards like points or swag.
- **Discretionary reward:** Rewards given at program discretion.
- **Recognition:** Public credit options such as `Hall of Fame`, `Thank-you credit`, `Letter`, `Certificate`, `CVE credit`, `Leaderboard`, `Swag`, or `Discretionary`.
- **Language (`EN`, `ID`, etc.):** Accepted **report language**, which does not by itself restrict reporter nationality. Eligibility limits (e.g., local ID or student-only) are shown separately under **Restriction**.

---

## Rules of Engagement

| Do | Don't |
|---|---|
| Prioritize targets with **Explicit** safe harbor and `program_type: "active"` | Scan or probe **passive programs** or **Do-Not-Test** entries |
| Test strictly with your own accounts and stop at minimal PoC | Access, modify, or download other users' data |
| Follow per-program scanner, rate-limit, and AI policies | Submit raw automated scanner output or unverified AI reports |
| Respect confidentiality and disclosure embargoes | Publish vulnerability details without written permission |
| Use extra care on health, school, election, and payment targets | Rely on third-party blogs or aggregators instead of official terms |

See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute.
