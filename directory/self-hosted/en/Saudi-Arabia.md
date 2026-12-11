# Saudi Arabia

[Back to Home](../../../README.md) · [Guide](../../../GUIDE.md)

**10 active VDPs/bounties** · **10 passive channels** · [National government (4)](#national-government-4) · [Companies & platforms (9)](#companies--platforms-9) · [Universities & institutions (7)](#universities--institutions-7)

## National government (4)

### Passive reporting channels (4)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**amanahs via NCA Haseen**](https://nca.gov.sa/en/services/report-a-security-vulnerability/) (`Support@haseen.gov.sa`, AR/EN) - 24/7 e-form; passive findings only.
- [**General Authority for Media Regulation (GAMR)**](https://gmedia.gov.sa/.well-known/security.txt) (`sec.dp@gmedia.gov.sa`, AR/EN) - The Saudi General Authority for Media Regulation publishes a security.txt at gmedia.gov.sa that directs vulnerability reports to sec.dp@gmedia.gov.sa, with Arabic and English preferred and an expiry in October 2027. The file names no policy page, safe harbor, recognition or reward.
- [**Ministry of Tourism**](https://mt.gov.sa/.well-known/security.txt) (AR/EN) - Bare security.txt (expires 2027-11-05). No Policy field, scope or SLA. Saudi government sites are also covered by BugBounty.sa and NCA Haseen (Haseen already catalogued). Similar security.txt contacts exist at nelc.gov.sa, vision2030.gov.sa and gmedia.gov.sa but were not independently verified. Passive only.
- [**Vision 2030 (Saudi Arabia)**](https://www.vision2030.gov.sa/.well-known/security.txt) (`c.h.muhammad@ceda.cm.gov.sa`, EN/AR) - The official Vision 2030 website publishes a minimal security.txt that sends reports to c.h.muhammad@ceda.cm.gov.sa, an address on the Council of Economic and Development Affairs domain, with an expiry in 2031. No policy page, safe harbor, recognition or reward is named.

## Companies & platforms (9)

- [**BugBounty.sa**](https://bugbounty.sa/) · **Safe harbor:** None · **Recognition:** Hall of Fame, Swag · **Reward:** Paid bounty (per program; SAR 5M+ earned by researchers; quarterly SAR 5,000 prize) · EN/AR
  National platform run by SAFCSP (since 2019), 300+ organizations and 15K+ researchers; public and private programs; VPN for internal environments. Distinct from NCA Haseen (already catalogued). Rewards and legal terms are set per program; platform terms were not reviewed.

- [**Five Digital Solutions**](https://five.sa/bug-bounty) · `security@five.sa` · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · **Reward:** Paid bounty (Paid bounty by CVSS 3.1 severity, in Saudi riyals: Low 60-150, Medium 150-600, High 600-1,500, Critical 1,500-3,000. Findings below Low receive Hall of Fame credit only.) · AR/EN
  Five Digital Solutions, a Saudi technology company in Riyadh, runs a paid bug bounty for five.sa, learn.sa, their subdomains, its apps and platforms. Rewards range from SAR 60 to SAR 3,000 by CVSS severity with Hall of Fame credit below Low; reports go to security@five.sa or the pre-filled form. Employees, contractors and their families are excluded from rewards. **Restriction:** Employees, contractors and their families cannot receive rewards..
  <details><summary>Policy links</summary>

  - **Safe harbor quote:** "If you follow this policy and act in good faith, we consider your research authorized. We won't take legal action against you for it or report you to anyone. If a third party takes action against you for research that followed this policy, we'll make it clear you were working under our program."
  - **Hall of Fame link:** https://five.sa/bug-bounty#hall

  </details>

- [**Jahez Group**](https://bughunters.jahezgroup.com/en) · `is@jahez.net` · **Safe harbor:** None · EN
  Jahez Group asks researchers to send reports to is@jahez.net using its template because the online form is temporarily unavailable. In scope are jahezgroup.com, jahez.net and subsidiary domains such as pik.sa, saned.io, marn.com, theco.sa, bluportal.net and blustore. No reward, recognition or safe harbor is published.

- [**PayTabs**](https://ai.paytabs.com/en/paytabs-bug-bounty/) · **Safe harbor:** None · **Reward:** Paid bounty (USD 100 to USD 2,000 depending on severity, affected website and report quality; exceptional reports may receive more. Rewards are at PayTabs' sole discretion.) · EN/AR
  PayTabs, a Saudi payment processor, runs a discretionary bug bounty covering its merchant dashboard (PT 2.0), Paymes, SoftPOS, mobile SDK, API and express checkout. Reports are submitted through the form linked on the bug bounty page, with rewards from USD 100 to USD 2,000 depending on severity and report quality. Public disclosure is prohibited without PayTabs' prior written approval. **Restriction:** Coordinated disclosure only: findings may not be made public without PayTabs' prior written approval, and participants must agree to PayTabs' terms and conditions..
  <details><summary>Policy links</summary>

  - **Submission URL:** https://sales.paytabs.com/t/icQVjQac2zus

  </details>

- [**RatePro**](https://www.ratepro-sa.com/marketing/security) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Security Hall of Fame; ask scope in writing first.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We do not pursue legal action against researchers who follow responsible disclosure practices."

  </details>

- [**ReWhats**](https://rewhats.reit.sa/responsible-disclosure?lang=en) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · AR/EN
  Hall of Fame (1 name); very narrow scope; confirm channel first.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Our commitment: Not to prosecute good-faith researchers, respond within 3-7 days, and acknowledge efforts (Hall of Fame)."

  </details>

- [**SAHM**](https://sahm.sa/security-policy) · `security@sahm.sa` · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · AR/EN
  SAHM (EWAN) publishes a responsible disclosure policy and a security.txt naming security@sahm.sa as the reporting mailbox. It commits to no legal action against good-faith researchers who follow the policy and sets response targets (2 business days to acknowledge, 5 to triage, 30 days for critical fixes). No monetary reward is offered; credit is given on request.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "نلتزم بعدم اتخاذ أي إجراء قانوني ضد من يلتزم بهذه السياسة بحسن نية ولا يتجاوز الحد اللازم لإثبات الثغرة"

  </details>

- [**Tarabut**](https://tarabut.com/sa/resources/vulnerability-disclosure-programme) · `vulnerability-disclosure@tarabut.com` · **Safe harbor:** None · EN
  Tarabut, an open banking and embedded finance provider headquartered in Riyadh, publishes a vulnerability disclosure programme covering *.tarabut.com and *.tarabutgateway.io. Reports go to vulnerability-disclosure@tarabut.com; testing must be non-destructive and no reward or recognition scheme is stated. Public disclosure requires Tarabut's explicit consent. **Restriction:** Public disclosure requires explicit consent from Tarabut, even after a vulnerability is resolved..

- [**Zid**](https://bounty.zid.sa/) · **Safe harbor:** None · **Reward:** Paid bounty (Bounties by CVSS severity: Low up to USD 150, Medium up to USD 300, High up to USD 500, Critical up to USD 1,000, plus bonuses for report quality and remediation suggestions.) · EN
  Zid runs a public vulnerability reward program on bounty.zid.sa covering zid.sa, dashboard.zid.sa, mazeed.sa, public APIs, its mobile apps and the Zid Cashier POS. Researchers register on the platform and submit reports there; rewards scale with CVSS severity, up to USD 1,000 for critical issues, with quality bonuses. No safe-harbor statement or acknowledgment program is published.

## Universities & institutions (7)

- [**Taibah University**](https://www.taibahu.edu.sa/information-security-alert) · `ISMS@taibahu.edu.sa` · **Safe harbor:** Partial · AR
  Taibah University's information security page explains what to report (phishing, malware, data breaches, social engineering) and asks reporters to send details by email to ISMS@taibahu.edu.sa (phone 0148618888 ext 2332). It states that reports sent through official channels carry no liability for the reporter, but it does not authorize testing, reward or recognize researchers.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "تقديم البلاغ عبر القنوات الرسمية المعتمدة لا يترتب عليه أي مسؤولية على مقدم البلاغ"

  </details>

### Passive reporting channels (6)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**King Abdulaziz University**](https://kau.edu.sa/ar/page/cybersecurity-center) (`cybersecurity@kau.edu.sa`, AR) - The Cybersecurity Center at King Abdulaziz University describes its role in policy, incident response and awareness, and gives cybersecurity@kau.edu.sa (phone 0126400000) as its contact. The page is a departmental contact rather than a formal disclosure program, and no reward, recognition or safe harbor is published.
- [**King Saud University**](https://cyber.ksu.edu.sa/en/Reporting) (AR/EN) - King Saud University's General Department of Cybersecurity runs a public cyber incident report form that also covers vulnerabilities in university websites and applications, with selectable types such as SQL injection, XSS, CSRF, RCE, LFI/RFI, command injection, directory traversal, broken authentication, insecure deserialization and misconfiguration. The form asks for incident details, priority and a description. No policy, safe harbor, reward or recognition is published.
- [**Najran University Cybersecurity Administration**](https://portal.nu.edu.sa/en/w/report-a-security-vulnerability) (`care@nu.edu.sa`, AR/EN) - Najran University service page for reporting security vulnerabilities or cyber incidents to the Cyber Security Administration. The target audience is listed as "Citizen"; the service is free and is delivered through the university web app, and the page also gives care@nu.edu.sa as contact email. No policy, safe harbor or reward is stated.
- [**Qassim University**](https://www.qu.edu.sa/en/managements/cybersecurity/ir-form/) (`IR@qu.edu.sa`, AR/EN) - Qassim University's Cybersecurity Management runs a vulnerability and incident reporting service with an email address (IR@qu.edu.sa), a hotline (0163022444) and an electronic reporting form. Reports should include the vulnerability location, risk level and a description. The page publishes no disclosure policy, safe harbor, recognition or reward.
- [**Shaqra University Cybersecurity Incident Response**](https://www.su.edu.sa/en/services/cybersecurity-incident-response) (AR/EN) - University service for reporting cybersecurity incidents or requesting closure of discovered security vulnerabilities. The page lists the targeted audience as "Faculty Staff and Members" and the only channel as the Maak system, so reporting requires a university login. No policy, safe harbor or reward is stated. **Restriction:** The service is limited to "Faculty Staff and Members" and is delivered through login to the Maak system..
- [**Taif University Cybersecurity Administration**](https://www.tu.edu.sa/Ar/%D8%A5%D8%AF%D8%A7%D8%B1%D8%A9-%D8%A7%D9%84%D8%A3%D9%85%D9%86-%D8%A7%D9%84%D8%B3%D9%8A%D8%A8%D8%B1%D8%A7%D9%86%D9%8A-/334/Pages/23313/%E2%80%8B%E2%80%8B%E2%80%8B%E2%80%8B%E2%80%8B%E2%80%8B%D9%84%D9%84%D8%A5%D8%A8%D9%84%D8%A7%D8%BA-%D8%B9%D9%86-%D8%AD%D8%A7%D8%AF%D8%AB%D8%A9-%D8%B3%D9%8A%D8%A8%D8%B1%D8%A7%D9%86%D9%8A%D8%A9-%D8%A3%D9%88-%D8%AB%D8%BA%D8%B1%D8%A9-%D8%A3%D9%85%D9%86%D9%8A%D8%A9) (`ir@tu.edu.sa`, AR/EN) - Taif University Cybersecurity Administration page for reporting a cyber incident or security vulnerability. It addresses "الأعزاء منسوبي جامعة الطائف" (dear members of Taif University), points to an incident report form and gives ir@tu.edu.sa as the email channel. No policy, safe harbor or reward is stated. **Restriction:** The notice addresses Taif University affiliates only ("Dear members of Taif University")..

---
*Auto-generated from [`data/`](../../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*
