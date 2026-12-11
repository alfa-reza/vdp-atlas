# Czech Republic

[Back to Home](../../../README.md) · [Guide](../../../GUIDE.md)

**8 active VDPs/bounties** · **11 passive channels** · [National government (2)](#national-government-2) · [Subnational governments (1)](#subnational-governments-1) · [Companies & platforms (12)](#companies--platforms-12) · [Universities & institutions (4)](#universities--institutions-4)

## National government (2)

- [**NÚKIB / Národní úřad pro kybernetickou a informační bezpečnost**](https://nukib.gov.cz/) · `cvd@nukib.gov.cz` · **Safe harbor:** Explicit · CS/EN
  National cyber security authority and home of the governmental CERT, which is the national coordinator for coordinated vulnerability disclosure. The CVD policy for nukib.gov.cz offers a safe harbor; the public portal form and cvd@nukib.gov.cz accept vulnerability reports for any affected system, even anonymously. **Restriction:** The CVD policy's testing authorization covers the nukib.gov.cz website; vulnerabilities in other systems can be reported to the national CVD coordinator..
  <details><summary>Policy links</summary>

  - **Safe harbor quote:** "V případě, že objevitel zranitelnosti dodrží veškeré podmínky Politiky CVD, vzdávají se NÚKIB a společnost Active24, s.r.o., práva na náhradu škody vzniklé při objevování zranitelnosti, ledaže škoda byla způsobena hrubou nedbalostí nebo úmyslně."
  - **Submission URL:** https://portal.nukib.gov.cz/chci-vyridit/hlaseni-zranitelnosti

  </details>

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**NPI / mojeedu (National Pedagogical Institute of the Czech Republic)**](https://www.npi.cz/.well-known/security.txt) (`security@npi.cz`, EN/CS) - RFC 9116 file: "Security contact for the NPI / mojeedu platform... Report suspected vulnerabilities to the address below." Contact security@npi.cz; expires 2027-06-11. No policy or testing permission.

## Subnational governments (1)

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Statutární město Brno**](https://www.brno.cz/.well-known/security.txt) (`kybez@brno.cz`, EN/CS) - Contact kybez@brno.cz (city cyber-security unit); the file is expired, so treat the contact as best-effort. No policy or testing permission.

## Companies & platforms (12)

- [**Active24**](https://faq.active24.com/cz/933388-Hl%C3%A1%C5%A1en%C3%AD-bezpe%C4%8Dnostn%C3%ADch-zranitelnost%C3%AD) · `csirt@active24.cz` · **Safe harbor:** Unknown
  Czech hosting provider publishing a security vulnerability reporting FAQ.

- [**CSFD**](https://www.csfd.cz/vyvojari/) · `security@csfd.cz` · **Safe harbor:** Unknown
  Czech film database whose developer page carries security contact information for researchers.

- [**Kiwi.com**](https://www.kiwi.com/.well-known/security.txt) · **Safe harbor:** None · **Reward:** Paid bounty (HackerOne bug bounty; amounts not verified) · EN
  Czech online travel agency. Secondary paid target; HackerOne payout requires account and tax/payment data (payout abroad may apply). No participant limit stated. Additional official link: (policy link: https://www.kiwi.com/us/pages/security)

- [**Raiffeisenbank a.s. (Czech Republic)**](https://www.rb.cz/) · `csirt@rb.cz` · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · CS/EN
  Coordinated Vulnerability Disclosure policy of the Czech Raiffeisenbank. Reports by email to the CSIRT address in security.txt. Acknowledgement within 8 business days and assessment within 30 business days are promised; NUKIB is named as CVD coordinator. No bug bounty. **Restriction:** Testing is limited to the bank's own mobile applications and their APIs; third-party and cloud systems are out of scope..
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "If conditions are met according to the version of CVD policy in effect on the date the vulnerability was reported, Researcher acts in good faith and complies with applicable law: no civil claims, no criminal complaint filed."

  </details>

- [**Seznam.cz**](https://www.seznam.cz/.well-known/security-policy.html) · `csirt@firma.seznam.cz` · **Safe harbor:** Explicit · **Recognition:** Thank-you credit, Hall of Fame, Discretionary · **Reward:** Discretionary reward (Recognition for all contributions and possible rewards for high or critical issues, at Seznam's discretion.) · CS/EN/SK
  Application-level findings may be sent to bug.bounty@firma.seznam.cz; other reports go to the security.txt address. Scope covers domains registered by Seznam.cz, a.s. And IP ranges 2a02:0598::/32 and 77.75.72.0/20.
  <details><summary>Policy links</summary>

  - **Safe harbor quote:** "Authorized in view of any applicable laws, and we will not initiate or support legal action against you for accidental, good faith violations of this policy, and we will not bring a claim against you for circumvention of technology controls"
  - **Hall of Fame link:** https://www.seznam.cz/.well-known/security-hall-of-fame.html

  </details>

- [**T-Mobile Czech Republic**](https://www.t-mobile.cz/bug-bounty) · **Safe harbor:** None · **Recognition:** Hall of Fame · **Reward:** Paid bounty · CS
  T-Mobile Czech Republic's Czech bug bounty covers www.t-mobile.cz and muj.t-mobile.cz, pays up to CZK 40,000 for exploitable SQL injection or RCE and up to CZK 20,000 for authenticated CSRF, with reports by email and a hall of fame.

- [**Václav Havel Airport Prague / Letiště Praha**](https://www.prg.aero/en/vulnerability-disclosure-policy) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · EN/CS
  Airport operator (CSOC LKPR). Reports only in PDF; response within one working day; scope = all systems owned/operated by the company. 24/7 team, PGP key published. No participant limit stated.

### Passive reporting channels (5)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**CESNET**](https://csirt.cesnet.cz/en/vulnerability_report) - CSIRT CESNET is the security team of the Czech academic research network and it publishes a vulnerability reporting procedure.
- [**CSIRT.CZ / Národní CSIRT České republiky**](https://csirt.cz/) (CS/EN) - National CSIRT of the Czech Republic, operated by CZ.NIC. It accepts incident reports from the public and unregulated entities through a public form and publishes a security.txt (contact abuse@nic.cz)
- [**Komerční banka**](https://www.kb.cz/) (`itsoc@kb.cz`, EN/CS) - security.txt only (Contact itsoc@kb.cz, Expires 2030-12-31) with no policy link; recorded as a passive channel to the bank's IT security operations centre.
- [**O2 Czech Republic CERT**](https://www.o2.cz/soukromi/cert) (`cert@o2.cz`, CS/EN) - Telecom operator's CERT, accredited by Trusted Introducer since 2013. Incident reports go to abuse@o2.cz, routing issues to router@o2.cz and other security communication to cert@o2.cz (PGP supported); an RFC 2350 team description is published. The separate O2 bug bounty runs on HackerOne and is not listed here.
- [**Česká spořitelna**](https://www.csas.cz/) (`cdc@csas.cz`, CS/EN) - security.txt only (Contact cdc@csas.cz, Expires 2099-12-31) with no policy link; recorded as a passive channel to the bank's cyber defence centre.

## Universities & institutions (4)

### Passive reporting channels (4)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Charles University Prague**](https://cuni.cz/.well-known/security.txt) (`abuse@cuni.cz`, EN/CS) - Researcher recognition evidenced (security.txt program); ⚠️ SENSITIVE: Nov 2026 SIS incident under investigation; do not active-test; official policy page unverified.
- [**Masaryk University**](https://it.muni.cz/en/services/security-incidents-reporting) (`csirt@muni.cz`, EN/CS) - Practically community-limited; confirm foreign eligibility.
- [**Technická univerzita v Liberci**](https://www.tul.cz/) (`web@tul.cz`, CS/EN)
- [**Západočeská univerzita v Plzni**](https://zcu.cz/) (`abuse@zcu.cz`, CS)

---
*Auto-generated from [`data/`](../../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*
