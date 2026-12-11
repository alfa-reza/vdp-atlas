# Denmark

[Back to Home](../../../README.md) · [Guide](../../../GUIDE.md)

**6 active VDPs/bounties** · **8 passive channels** · [National government (1)](#national-government-1) · [Subnational governments (6)](#subnational-governments-6) · [Companies & platforms (5)](#companies--platforms-5) · [Universities & institutions (2)](#universities--institutions-2)

## National government (1)

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Styrelsen for Samfundssikkerhed (SAMSIK)**](https://www.sikkerdigital.dk/virksomhed/naar-skaden-er-sket/indberet-en-sikkerhedshaendelse) (DA/EN) - SAMSIK is Denmark's national cyber and societal security authority (formerly CFCS); the linked page directs organisations to the shared virk.dk security-incident reporting solution.

## Subnational governments (6)

### Passive reporting channels (6)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Aalborg Kommune**](https://www.aalborg.dk/.well-known/security.txt) (`sikkerhed@aalborg.dk`, EN/DA) - Contact addresses sikkerhed@aalborg.dk and security@aalborg.dk. No published policy or testing rules in the file.
- [**Gladsaxe Kommune**](https://gladsaxe.dk/) (`security@gladsaxe.dk`, DA/EN) - The Policy URL in security.txt (https://gladsaxe.dk/sikkerhedsproblem, titled Indberetning af sikkerhedsproblem); only the security.txt contact was verified.
- [**Københavns Kommune**](https://www.kk.dk/.well-known/security.txt) (`security@kk.dk`, EN) - City of Copenhagen publishes security@kk.dk and a borger.dk reporting form. An independent scan (2026-11-26) found no coordinated vulnerability disclosure policy on the domain; treat as a contact channel only.
- [**Lolland Kommune**](https://www.lolland.dk/.well-known/security.txt) (EN/DA) - security.txt says it is for "security findings only" and warns vendors that sales mail will be marked spam. "Lolland Kommune does not have a bug bounty/reward program and will therefore not offer paid bug/security rewards. We might however offer a token of our appreciation..." No testing permission or safe-harbor language; expires 2026-12-31.
- [**Varde Kommune**](https://varde.dk/) (`infrastruktur@varde.dk`, DA/EN) - The security.txt is PGP-signed and is past its Expires date (2025-11-19)
- [**Viborg Kommune**](https://viborg.dk/) (`security_txt1@viborg.dk`, DA/EN)

## Companies & platforms (5)

- [**Danske Bank**](https://danskebank.com/responsible-disclosure) · `soc_itops@danskebank.com` · **Safe harbor:** Unknown
  Danish bank with a responsible disclosure policy.

- [**DFDS**](https://www.dfds.com/en/legal/responsible-disclosure-policy) · `security@dfds.com` · **Safe harbor:** None · EN
  No HoF promised; request written credit; coordinated disclosure welcomed; response ≤5 workdays, triage ≤15; ask permission before active testing; high-intensity scanning banned.

- [**Enkelt Overblik**](https://enkeltoverblik.dk/security) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN/DA
  Name/alias credit after fix on request; good-faith research under the policy is treated as authorized (no civil action, no police referral by Enkelt Overblik); ack ≤3 workdays, assessment ≤10, 90-day embargo; housing-association platform (not a kommune); ask for a test account in the first message; scanner output without CIA impact rejected.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "If you follow this policy in good faith, we will treat your research as authorised by Enkelt Overblik. We will not bring a civil claim against you for that research, and we will not ask the police or a prosecutor to pursue you for it."

  </details>

- [**Punktum dk - .dk registry**](https://punktum.dk/samfundsansvar/et-sikkert-dk/hos-os/haandtering-af-sikkerhedsfejl) · `disclosure@punktum.dk` · **Safe harbor:** Partial · **Recognition:** Thank-you credit · DA
  Name credit on request in an agreed publication; reply ≤1 workday, investigation result ≤5 workdays, fix always ≤3 months; page is Danish only; English acceptance not stated in writing.

- [**Saxo Bank / Saxo Group**](https://www.home.saxo/en-sg/legal/vulnerability-disclosure-policy/vulnerability-disclosure-policy) · `security@saxobank.com` · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Hall of Fame for first reporter triggering a fix; confirmation ≤72h, patch target ≤90 days; Simulation SaxoInvestor/Trader/OpenAPI in scope; test trading/API flows without real funds; scanner results not accepted.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Not pursue or support any legal action related to your research"

  </details>

## Universities & institutions (2)

- [**IT University of Copenhagen (ITU)**](https://www.itu.dk/) · `it@itu.dk` · **Safe harbor:** None · DA/EN
  ITU publishes its Vulnerability Disclosure Policy as a well-known text file. It asks reporters to act in good faith, excludes social engineering, phishing and physical attacks, and explicitly states there is no bug bounty and no monetary compensation.

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Aarhus University**](https://au.dk/.well-known/security.txt) (`security@au.dk`, EN/DA) - Contact security@au.dk and the @aarhusunicyber X account; expires 2027-11-24. Contact channel only; the university's "Report security breach" page is incident guidance, not a testing program.

---
*Auto-generated from [`data/`](../../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*
