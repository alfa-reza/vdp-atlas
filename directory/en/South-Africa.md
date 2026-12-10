# South Africa

[Back to Home](../../README.md) · [Guide](../../GUIDE.md)

**12 active VDPs/bounties** · **6 passive channels** · [National government (1)](#national-government-1) · [Subnational governments (1)](#subnational-governments-1) · [Companies & platforms (14)](#companies--platforms-14) · [Universities & institutions (2)](#universities--institutions-2)

## National government (1)

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**CSHUB-CSIRT Report an Incident**](https://www.cybersecurityhub.gov.za/report-an-incident) (EN) - South Africa's national CSIRT (Cybersecurity Hub). Coordinates incidents for constituents; some support levels are defined in MOUs. No VDP policy, scope, reward or safe harbor is published. Passive channel.

## Subnational governments (1)

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Ndlambe Local Municipality**](https://ndlambe.gov.za/.well-known/security.txt) (EN) - Security contact.

## Companies & platforms (14)

- [**Capitec Vulnerability Disclosure Policy**](https://www.capitecbank.co.za/globalassets/pages/documents-library/vulnerability-disclosure.pdf) · **Safe harbor:** None · EN
  Bank VDP PDF on Capitec's own domain. Rules: act in good faith, do not exfiltrate data, no social engineering, no automated scanners, stop after the first finding and request permission to continue. Capitec commits to investigate, patch and keep the reporter updated. No geographic restriction stated.

- [**Electrum**](http://electrum.co.za/policies/vulnerability-disclosure) · `vulnerability@electrum.co.za` · **Safe harbor:** Explicit · EN
  Recognition unstated; request credit explicitly (full policy PDF unread); public payment-tech surface; customer-device testing needs customer permission; very low competition.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Electrum will not engage in legal action against security researchers or individuals who:"

  </details>

- [**Hozit Responsible Vulnerability Disclosure**](https://www.hozit.co.za/) · `security@hozit.co.za` · **Safe harbor:** None · EN
  Hozit Domain Hosting in Sandton publishes a responsible vulnerability disclosure policy with testing guidelines, prohibited activities and an email intake at security@hozit.co.za. A security.txt points to the policy. The policy sets conditions for research and does not grant a legal safe harbour; it explicitly does not authorise unlawful access.

- [**Kief Skole**](https://app.kiefskole.co.za/responsible-disclosure) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Letter · **Reward:** Swag / points · EN
  HoF + letter of appreciation + premium account; ⚠️ child data; stop at minimal proof.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "When conducting vulnerability research according to this policy, we consider the following activities to be authorized and will not initiate legal action against you or report you to law enforcement:"

  </details>

- [**MultiChoice Responsible Disclosure Policy**](https://www.dstv.com/business/en-sn/legal/multichoice-responsible-disclosure-policy/) · **Safe harbor:** Explicit · EN
  DStv/MultiChoice (pan-African broadcaster, South African HQ). Only own accounts may be tested; no DoS, malware or third-party services. MultiChoice commits to acknowledge, give an estimated resolution timetable and notify when fixed. No participant limit stated.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We won’t take legal action against or suspend or terminate access to the Service of those who discover and report security vulnerabilities in accordance with this Responsible Disclosure Policy (This document)."

  </details>

- [**Naspers Responsible Disclosure**](https://www.naspers.com/site-services/security) · `cyber@naspers.com` · **Safe harbor:** Explicit · EN
  Media/tech group. Security contacts listed for subsidiaries: Prosus, Takealot, Superbalist, Mr D, Media24, Property24, Autotrader. Reports via Bugcrowd disclosure form or cyber@naspers.com. No geographic restriction stated.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We are part of the Safe Harbour project. Therefore any vulnerability reported to us in good faith will not be penalised."

  </details>

- [**Paystack**](https://paystack.com/vulnerability-disclosure) · **Safe harbor:** Partial · **Recognition:** Thank-you credit · EN
  Public VDP hosted on HackerOne with clear terms.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Paystack runs a public vulnerability disclosure program through HackerOne. Valid and in-scope reports might be eligible for rewards."

  </details>

- [**Penlabs Responsible Disclosure**](https://penlabs.co.za/) · `security@penlabs.co.za` · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  South African security company Penlabs publishes a responsible disclosure policy for its own website and systems. Reports go by email to security@penlabs.co.za, with acknowledgement targeted within 3 business days. No monetary rewards; credit is offered with permission. The published text still contains a few template placeholders, but the safe harbour section is explicit. The policy mentions a security.txt, which could not be read from outside.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "If you make a good-faith effort to comply with this policy during your research, we will consider your research authorised, we'll work with you to understand and resolve the issue quickly, and we will not pursue or recommend legal action against you in connection with it."

  </details>

- [**skillSYMS**](https://skillsyms.com/legal/security) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Letter · EN
  Hall of Fame + letter of appreciation on request; ack 24h.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We will not pursue legal action against researchers acting in good faith"

  </details>

- [**Small Enterprise Foundation**](https://security.sef.co.za) · **Safe harbor:** None · **Recognition:** Hall of Fame · EN
  Public Security Hall of Fame (still empty); microfinance NGO; verify report channel, safe harbor, scope + SLA on program page before active testing.

- [**Take A Lot**](https://www.takealot.com/help/responsible-disclosure-policy) · `security@takealot.com` · **Safe harbor:** Unknown
  South African e-commerce retailer with a responsible disclosure policy. Listed in diodb as partial safe harbor (unverified)

### Passive reporting channels (3)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Bob Shop (bidorbuy) Vulnerability Disclosure**](https://www.bobshop.co.za) (`tech+vulnerability@bobshop.co.za`, EN) - Bob Shop (formerly bidorbuy), a South African marketplace run by Bob Group. The security.txt served at bidorbuy.co.za names tech+vulnerability@bobshop.co.za, a PGP key and a vulnerability disclosure policy on bobshop.co.za; the policy page sits behind a bot wall, so safe harbor could not be read.
- [**SANReN CSIRT / TENET (South Africa)**](https://csirt.sanren.ac.za/) (`csirt@sanren.ac.za`, EN) - Education-network coordination channel (not open testing); RFC 2350 at https://csirt.ac.za/rfc_2350/ (charter v2.4, updated 2026-04-20); csirt@sanren.ac.za for proactive matters, csirt@tenet.ac.za for incident response; the previously noted expired-2024 security.txt is superseded by the active CSIRT site.
- [**Yoco**](https://www.yoco.com/) (`security-tracker@yoco.com`, EN) - Yoco is a South African card payments company. Its RFC 9116 security.txt lists security-tracker@yoco.com and an OpenPGP key at /.well-known/pgp-key.txt. No policy page, scope or safe harbour statement is published in the file.

## Universities & institutions (2)

- [**Walter Sisulu University BrandShop Responsible Disclosure**](https://brandshop.wsu.ac.za/ecommerce/public/docs/page.php?slug=responsible-disclosure) · **Safe harbor:** Explicit · EN
  Policy effective July 2026, issued by WSU BrandShop (retail channel of Walter Sisulu University). Acknowledgement within 5 business days; remediation timeline shared confidentially. No participant limit stated.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Good-faith research without data exfiltration, service disruption or privacy violation will not attract legal action."

  </details>

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**UCT CSIRT - University of Cape Town**](https://csirt.uct.ac.za/report-incident) (EN) - FIRST-member campus CSIRT (PGP published); constituency staff/students/approved affiliates; permission-first.

---
*Auto-generated from [`data/`](../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../CONTRIBUTING.md) to suggest updates.*
