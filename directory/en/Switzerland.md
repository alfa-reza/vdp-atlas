# Switzerland

[Back to Home](../../README.md) · [Guide](../../GUIDE.md)

**16 active VDPs/bounties** · **2 passive channels** · [National government (1)](#national-government-1) · [Subnational governments (7)](#subnational-governments-7) · [Companies & platforms (7)](#companies--platforms-7) · [Universities & institutions (1)](#universities--institutions-1) · [Passive reporting channels (2)](#passive-reporting-channels-2)

## National government (1)

- [**Swiss National Cyber Security Center (NCSC.ch)**](https://www.bacs.admin.ch/en/reporting-a-vulnerability) · `vulnerability@ncsc.ch` · **Safe harbor:** Unknown
  Swiss federal cyber security center with an official vulnerability reporting page for IT specialists.
  <details><summary>Policy links</summary>

  - **Submission URL:** https://www.ncsc.admin.ch/ncsc/en/home/infos-fuer/infos-it-spezialisten/themen/schwachstelle-melden.html

  </details>

## Subnational governments (7)

- [**Canton of Aargau**](https://www.ag.ch/en/vdp) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Canton-level VDP welcoming international researchers.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We will not take civil action or file a complaint with law enforcement authorities against participants for accidental, good faith violations of this policy."

  </details>

- [**Canton of Bern KAIO**](https://www.kaio.fin.be.ch/de/start/dienstleistungen/sicherheit/melden-einer-schwachstelle--cvd-.html) · **Safe harbor:** Explicit · DE
  Open to international researchers. Official KAIO CVD page with reporting form; rules page (…/rahmenbedingungen-und-regeln--cvd-.html): explicit safe harbor (no civil/criminal steps when the rules are followed), no compensation, anonymous allowed; fastest DACH SLA (ack ≤3 workdays, triage ≤5 workdays, solution coordination ≤60 days); no HoF.

- [**Canton of Geneva**](https://www.ge.ch/en/report-online-security-breach/how-report-vulnerability) · **Safe harbor:** None · **Recognition:** Thank-you credit · EN/FR
  Official disclosure policy (FR: https://www.ge.ch/signaler-faille-securite/comment-signaler-vulnerabilite): allow a reasonable time to fix before disclosure, do not disclose to third parties before the fix; scope = Geneva cantonal administration services; aimed at cybersecurity specialists and vigilant citizens; acknowledgement with estimated processing time ≤3 workdays; no safe-harbor promise.

- [**Canton of Jura / RCJU**](https://www.jura.ch/scripts/index.aspx?idn=12853) · **Safe harbor:** Explicit · **Recognition:** CVE credit, Thank-you credit · **Reward:** Discretionary reward · FR/EN
  Open to international researchers. Name credit with consent + CVE coordination; formal bilingual CVD: ack ≤5 workdays, triage ≤10, remediation coordination ≤60 days; anonymous allowed; small French-speaking canton, very low competition; possible reward eligibility via Bug Bounty Switzerland (see PAID)

- [**Canton of Valais**](https://vs.ch/vdp) · `security-incidents@vs.ch` · **Safe harbor:** None · EN
  Open to international researchers. No credit promised; ask explicitly; official VDP for all cantonal digital assets, 90-day publication embargo; test very conservatively, no non-prosecution clause.

- [**City of Zürich**](https://www.stadt-zuerich.ch/de/service/vulnerability-disclosure-program.html) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Municipal VDP with explicit safe harbor stated in policy.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We will not take civil action or file a complaint with law enforcement authorities against participants for accidental, good faith violations of this policy."

  </details>

- [**University of Basel**](https://app.intigriti.com/programs/universityofbasel/universityofbaselvdp/detail) · **Safe harbor:** None · EN
  New Intigriti program 2026; avoid Reflected XSS (known)

## Companies & platforms (7)

- [**Aargau Verkehr AG**](https://www.aargauverkehr.ch/vdp) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN/DE
  Regional rail/bus operator (AVA) and subsidiaries, Aargau. Swiss FADP data rules; no phishing, spam, brute force or DoS. Water/operational assets not mentioned. No participant limit stated.

- [**Authress**](https://authress.io/app/#/disclosure) · **Safe harbor:** Unknown
  Swiss authorization SaaS headquartered in Winterthur with a disclosure page and security.txt. Listed in diodb as partial safe harbor (unverified)

- [**ea-foundation.org**](https://ea-foundation.org/security-policy/) · `security@ea-foundation.org` · **Safe harbor:** Unknown
  The Effective Altruism Foundation is a nonprofit headquartered in Basel, Switzerland. Listed in diodb as full safe harbor (unverified)

- [**exoscale.ch**](https://www.exoscale.com/security/) · `security@exoscale.com` · **Safe harbor:** Unknown
  Swiss cloud provider Exoscale maintains a security page for vulnerability reporting.

- [**Swisscom**](https://www.swisscom.ch/en/about/company/portrait/network/security/bug-bounty.html) · `bug.bounty@swisscom.com` · **Safe harbor:** Unknown · **Reward:** Paid bounty
  Swiss telecom operator with a dedicated bug bounty page.

- [**switch.ch**](https://portal.switch.ch/export/sites/default/pub/Switch-CERT/rfc2350_SWITCH.txt) · **Safe harbor:** Unknown
  Swiss academic network foundation SWITCH and its SWITCH-CERT security contact.
  <details><summary>Policy links</summary>

  - **Submission URL:** https://www.switch.ch/security/contact/

  </details>

- [**Universitätsspital Zürich / USZ**](https://app.intigriti.com/programs/universitatsspitalzurich/usz-vdp/detail) · **Safe harbor:** Explicit · **Recognition:** Leaderboard · **Reward:** Discretionary reward · EN/DE
  Hospital VDP hosted on Intigriti with leaderboard.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Safe harbour for researchers is applied (Intigriti program brief)."

  </details>

## Universities & institutions (1)

- [**ETH Zurich**](https://www.ethz.ch/.well-known/security.txt) · `security@ethz.ch` · **Safe harbor:** None · EN/DE
  Reclassified from passive: the official security.txt (expires 2028-01-31) invites reports ("we encourage you to report it to us") under a Vulnerability Disclosure Policy (https://www.ethz.ch/content/dam/ethz/associates/services/Service/IT-Services/files/documents/eth-disclosure-policy-en.pdf) run by the CISEC unit; explicitly no bug bounties and no accreditation offered. Confirm the policy's safe-harbor wording live before active testing.

## Passive reporting channels (2)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Kanton Schwyz**](https://www.sz.ch/.well-known/security.txt) (`incidents.afi@sz.ch`, EN/DE) - Open to international researchers. Official cantonal security.txt (incidents.afi@sz.ch), expires 2026-12-31; re-check before use.
- [**Kanton St. Gallen**](https://www.sg.ch/.well-known/security.txt) (`cms.sk@sg.ch`, EN/DE/FR) - Open to international researchers. Appreciation only, explicitly no monetary compensation; official cantonal security.txt (cms.sk@sg.ch), valid to 2027-11-01; this security.txt route grants no testing permission and no safe harbor. Separately, the canton runs paid bug-bounty programs for critical applications (e.g. E-Login, VOTING suite via Abraxas) with safe harbor terms: https://www.sg.ch/wirtschaft-arbeit/informatik/bugbounty.html.

---
*Auto-generated from [`data/`](../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../CONTRIBUTING.md) to suggest updates.*
