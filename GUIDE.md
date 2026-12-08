# Researcher Guide & Safety Rules

[Back to Home (EN)](README.md) · [Versi Bahasa Indonesia](GUIDE-id.md) · [Do-Not-Test Warnings](directory/do-not-test.md)

> [!CAUTION]
> **Not legal advice or authorization to test.** Information in **Worldwide VDP** summarizes public pages and legislation for awareness only. Always read the **live official policy** before testing any system.

## 30-Second Check: Can I Test This Target?

```mermaid
flowchart TD
    A[Pick a target] --> B{In Do-Not-Test list?}
    B -- Yes --> STOP1[STOP: Do not test]
    B -- No --> C{Passive channel only?}
    C -- Yes --> PASSIVE[Observe and report only: NO active scanning]
    C -- No --> D{Safe Harbor = Explicit?}
    D -- Yes --> E{Live check needed?}
    E -- No --> GO[Read live policy, then test strictly in-scope]
    E -- Yes --> CHECK[Open official page in browser first before testing]
    D -- "Partial / None / Unknown" --> PERM[Get written permission first or report passive findings only]
```

> [!WARNING]
> **Passive reporting channels (`security.txt` or CSIRT contacts without a VDP) are NOT authorization to test.** Never scan or probe passive targets; report only vulnerabilities discovered incidentally, and check each country's **Legal Context** section inside [`directory/en/`](directory/en/) first.

---

## Understanding Directory Labels

### 1. Safe Harbor Status
| Label | What it means | What you should do |
|---|---|---|
| **Explicit** | Official policy states non-prosecution or explicit good-faith testing authorization | Read live scope and rules carefully, then stay strictly in-scope |
| **Partial** | Narrow or conditional wording (e.g., local dev instance only, or conditional platform terms) | Test only within stated conditions; do not assume broad permission |
| **None** | No written safe harbor promise found | Report incidental passive findings only, or obtain written permission first |
| **Unknown** | Not yet confirmed on a readable policy page | Treat as **None** until you read the live policy directly |

### 2. Verification & Rewards
- **Default entries (AI-checked):** Checked against the official page during automated and QA review; confirm terms live because policies change.
- **Needs live check:** Automated checks were blocked by JS, bot protection, rate limits, or an unavailable page. Open the official link manually in a browser before acting.
- **Paid bounty:** Monetary or token rewards when offered; unmarked entries are unpaid VDP or passive channels.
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
