# Researcher Guide & Safety Rules

[Back to Home (EN)](README.md) · [Versi Bahasa Indonesia](GUIDE-id.md) · [Do-Not-Test Warnings](directory/do-not-test.md)

> [!NOTE]
> Always read the **live official policy** directly on the organization's website before testing any system.

## 30-Second Check: Can I Test This Target?

```mermaid
flowchart TD
    A[Pick a target] --> B{In Do-Not-Test list?}
    B -- Yes --> STOP1[STOP: Do not test]
    B -- No --> C{Passive channel only?}
    C -- Yes --> PASSIVE[Observe and report only: NO active scanning]
    C -- No --> D{Safe Harbor = Explicit?}
    D -- Yes --> GO[Open official page, read live rules & scope, then test strictly in-scope]
    D -- "Partial / None / Unknown" --> PERM[Read official page directly; get written permission first or report passive findings only]
```

> [!WARNING]
> **Passive reporting channels (`security.txt` or CSIRT contacts without a VDP) are NOT authorization to test.** Never scan or probe passive targets; report only vulnerabilities discovered incidentally.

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
- **Paid bounty:** Monetary rewards when publicly offered; unmarked entries are unpaid VDPs or passive channels.
- **Swag / points:** Non-monetary rewards like points or swag.
- **Discretionary reward:** Rewards given at program discretion.
- **Recognition:** Public credit options such as `Hall of Fame`, `Thank-you credit`, `Letter`, `Certificate`, `CVE credit`, `Leaderboard`, `Swag`, or `Discretionary`.
- **Language (`EN`, `ID`, etc.):** Accepted **report language**, which does not by itself restrict reporter nationality. Eligibility limits (e.g., local ID or student-only) are shown separately under **Restriction**.

---

## Rules of Engagement

| Do | Don't |
|---|---|
| Prioritize targets with **Explicit** safe harbor | Scan or probe **Passive channels** or **Do-Not-Test** entries |
| Test strictly with your own accounts and stop at minimal PoC | Access, modify, or download other users' data |
| Follow per-program scanner, rate-limit, and AI policies | Submit raw automated scanner output or unverified AI reports |
| Respect confidentiality and disclosure embargoes | Publish vulnerability details without written permission |
| Use extra care on health, school, election, and payment targets | Rely on third-party blogs or aggregators instead of official terms |

See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute.
