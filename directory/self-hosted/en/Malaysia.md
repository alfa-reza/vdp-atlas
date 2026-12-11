# Malaysia

[Back to Home](../../../README.md) · [Guide](../../../GUIDE.md)

**8 active VDPs/bounties** · **12 passive channels** · [National government (6)](#national-government-6) · [Subnational governments (4)](#subnational-governments-4) · [Companies & platforms (8)](#companies--platforms-8) · [Universities & institutions (2)](#universities--institutions-2)

## National government (6)

- [**MyCERT Coordinated Vulnerability Disclosure (CVD)**](https://www.mycert.org.my/portal/full?id=6ccc6fe0-f16e-4979-8bd4-17a25205ee1c) · `cvd@cybersecurity.my` · **Safe harbor:** None · EN
  National CERT (CyberSecurity Malaysia) coordinated disclosure. Reports go to cvd@cybersecurity.my with product/vendor details and an optional PGP key. No bounty, no safe-harbor statement and no HoF are published on this page; reporters may opt in or out of being named.

### Passive reporting channels (5)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Bank Negara Malaysia security.txt cluster**](https://aces.bnm.gov.my/.well-known/security.txt) (`csdstu@bnm.gov.my`) - Dozens of bnm.gov.my subdomains, csdstu@bnm.gov.my (representative URL, aggregator-sourced; verify live); central bank = critical financial infrastructure, passive findings only.
- [**Department of Fisheries**](https://dof.gov.my/.well-known/security.txt) (`webmaster@dof.gov.my`) - security.txt contact webmaster@dof.gov.my.
- [**JAKOA**](https://jakoa.gov.my/.well-known/security.txt) (`webmaster@jakoa.gov.my`) - security.txt contact webmaster@jakoa.gov.my.
- [**JMG CSIRT (Department of Mineral and Geoscience Malaysia) incident reporting**](https://www.jmg.gov.my/en/csirt.html) (`helpdesk@jmg.gov.my`, EN/MS) - Incidents involving JMG systems, accounts, websites and apps are reported to helpdesk@jmg.gov.my. No vulnerability disclosure terms, safe harbor, HoF or reward are stated; this is an incident-response contact.
- [**NACSA (National Cyber Security Agency) cyber security incident reporting**](https://www.nacsa.gov.my/incident_report_csirt.php) (EN) - Official incident report form of Malaysia's National Cyber Security Agency (NACSA) for non-NCII agencies; NCII agencies must report through the NC4 Portal. The site Security Policy states that attempts to break into or hack the portal are prohibited and an offence under the Computer Crimes Act 1997, so no testing authorisation is claimed.

## Subnational governments (4)

### Passive reporting channels (4)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**CSIRT Pahang (Pejabat Setiausaha Kerajaan Negeri Pahang)**](https://www.pahang.gov.my/sukpahang.php/pages/view/398) (`csirt@pahang.gov.my`, MS) - Cyber Security Incident Response Team of the Pahang state government. Incident reports are emailed to csirt@pahang.gov.my and recorded in the state ICT security system at cert.pahang.gov.my. No vulnerability disclosure policy or safe-harbor statement is published.
- [**CyberSarawak Helpdesk incident reporting**](https://www.cybersarawak.gov.my/web/subpage/online_form/1) (`cybersecurity@sma.gov.my`, EN) - CyberSarawak Helpdesk incident report form run by the Sarawak Multimedia Authority (SMA) Cyber Security Unit under the Sarawak state government; the form includes 'Vulnerabilities Report' among the incident types. No safe-harbour or testing authorisation is stated.
- [**Sabah DAVETSA**](https://exim.davetsa.sabah.gov.my/.well-known/security.txt) (`dvsskie@sabah.gov.my`, EN/MS) - Passive findings only.
- [**sgCSIRT (Sabah Government Cyber Security Incident Response Team)**](https://sgcsirt.org/?view=about) (`Keselamatan.JTDI@sabah.gov.my`, EN/MS) - Sabah state CSIRT under the Sabah Digital Technology and Innovation Department; handles incidents, vulnerabilities and artifacts for the state public sector. Reports to Keselamatan.JTDI@sabah.gov.my or +06 088 368890. No public VDP policy, safe harbor, HoF or reward.

## Companies & platforms (8)

- [**Funding Societies Malaysia**](https://fundingsocieties.com.my/vdp) · **Safe harbor:** None · **Recognition:** Hall of Fame · EN
  Hall of Fame for substantial contributors; sibling of Modalku Indonesia.

- [**idataraya**](https://idataraya.com/responsible-disclosure/) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Discretionary recognition only; partial safe harbor stated in policy (read live policy for scope and third-party terms); ack ≤5 workdays; production payment infrastructure out of scope; confirm the reporting email live.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "idataraya will not pursue or support legal action against you for security research and vulnerability reporting carried out in good faith, provided that you fully comply with these terms, including the Scope and Rules of Engagement above."

  </details>

- [**IntegraXor (SCADA)**](https://www.integraxor.com/integraxor-hmi-scada-bug-bounty-program/) · **Safe harbor:** Unknown · **Recognition:** Swag · **Reward:** Paid bounty
  IntegraXor, a SCADA product from Malaysia-based Ecava, publishes a dedicated bug bounty program page.
  <details><summary>Policy links</summary>

  - **Submission URL:** http://integraxor.com/support.htm

  </details>

- [**Lumos / SRKK**](https://www.prismlumos.com/responsible-disclosure.html) · `security@srkk.com` · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Open to international researchers. Security acknowledgements "planned for GA"; first-name opportunity; AI-safety vulnerability classes explicitly in scope (prompt injection, output-validation bypass, Atlas grounding bypass); explicitly not a paid bounty; anonymous reports accepted (no credit)
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Not pursue civil action against you for activities that are within scope and consistent with this policy"

  </details>

- [**OCBC Bank (Malaysia) Vulnerability Disclosure Policy**](https://www.ocbc.com.my/group/vdp) · **Safe harbor:** None · EN
  Policy published on OCBC Bank (Malaysia) Berhad's own site and covering OCBC Bank (Malaysia) Berhad and OCBC Al-Amin Bank Berhad; the report form redirects to the Bank's appointed vendor at vdp.ocbc.com. The policy lists restricted actions and states reports are made without expectation of reward.

- [**Peripamo**](https://www.peripamo.com/vulnerability-disclosure/) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  "Hall of thanks: to be populated"; still empty, credit at fix release; ack ≤3 workdays, triage ≤10 workdays; scanner-only reports without exploitable impact are out of scope; confirm the reporting email directly on the live page.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We will not pursue legal action against researchers who act in good faith, follow this policy, and give us a reasonable opportunity to remediate before any public disclosure."

  </details>

- [**TVH Malaysia Responsible Disclosure**](https://www.tvh.com/en-my/responsible-disclosure) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  TVH Malaysia publishes a public responsible disclosure policy that asks researchers to email findings directly, promises not to take legal action when the rules are followed, and offers Hall of Fame recognition.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "If you have followed the instructions above, we will not take any legal action against you in regard to the report"

  </details>

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**U Mobile**](https://www.u.com.my/en/about-us/our-company/corporate-governance/policy-statement-on-anti-corruption-policy1) (`Bugreport@u.com.my`, EN) - ⚠️ weak class: report rights assigned and even disclosing that you reported is banned; response not guaranteed; passive findings only in practice; Bugreport@u.com.my (official URL slug is misleading; page content verified as the VDP)

## Universities & institutions (2)

### Passive reporting channels (2)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**UMCert (University of Malaya) ICT security incident reporting**](https://it.um.edu.my/how-to-report) (`ictsecurity@um.edu.my`, EN) - UMCert reporting channel from University of Malaya's Department of Digital Technology: ICT security incidents must be reported by email to ictsecurity@um.edu.my with details of the incident. No VDP, reward or safe-harbour statement.
- [**Universiti Teknologi Malaysia security.txt**](https://www.utm.my) (`webmaster@utm.my`, EN) - RFC 9116 security.txt with Contact mailto:webmaster@utm.my, Expires 2027-11-01, Preferred-Languages en, ms and Canonical https://www.utm.my/.well-known/security.txt. No Policy field and no safe-harbour statement; the contact is a general webmaster mailbox.

---
*Auto-generated from [`data/`](../../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*
