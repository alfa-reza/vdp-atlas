# Saudi Arabia

[Back to Home](../../../README.md#browse-directory) · [Guide](../../../GUIDE.md) · [Bahasa Indonesia](../id/Saudi-Arabia.md)

**10 active VDPs/bounties** · **11 passive reporting channels**

[National government (4)](#national-government-4) · [Companies & platforms (10)](#companies--platforms-10) · [Universities & institutions (7)](#universities--institutions-7)

## National government (4)

### Passive reporting channels (4)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

<details>
<summary><strong>amanahs via NCA Haseen</strong> · self-hosted · passive</summary>

- Policy: https://nca.gov.sa/en/services/report-a-security-vulnerability/
- Email: Support@haseen.gov.sa
- Organization homepage: https://nca.gov.sa/

- Type: passive
- Category: National government
- Domains: nca.gov.sa
- Channels: email, form
- Languages: AR, EN
- Notes: 24/7 e-form; Support@haseen.gov.sa; passive findings only
- Source: vdp-atlas

</details>

<details>
<summary><strong>General Authority for Media Regulation (GAMR)</strong> · self-hosted · passive</summary>

- security.txt: https://gmedia.gov.sa/.well-known/security.txt
- Email: sec.dp@gmedia.gov.sa
- Organization homepage: https://gmedia.gov.sa/

- Type: passive
- Category: National government
- Domains: gmedia.gov.sa
- Channels: security_txt, email
- Languages: AR, EN
- Notes: The Saudi General Authority for Media Regulation publishes a security.txt at gmedia.gov.sa that directs vulnerability reports to sec.dp@gmedia.gov.sa, with Arabic and English preferred and an expiry in October 2027. The file names no policy page, safe harbor, recognition or reward.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Ministry of Tourism</strong> · self-hosted · passive</summary>

- security.txt: https://mt.gov.sa/.well-known/security.txt
- Organization homepage: https://mt.gov.sa/

- Type: passive
- Category: National government
- Domains: mt.gov.sa
- Channels: security_txt
- Languages: AR, EN
- Notes: Bare security.txt (expires 2027-11-05). No Policy field, scope or SLA. Saudi government sites are also covered by BugBounty.sa and NCA Haseen (Haseen already catalogued). Similar security.txt contacts exist at nelc.gov.sa, vision2030.gov.sa and gmedia.gov.sa but were not independently verified. Passive only.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Vision 2030 (Saudi Arabia)</strong> · self-hosted · passive</summary>

- security.txt: https://www.vision2030.gov.sa/.well-known/security.txt
- Email: c.h.muhammad@ceda.cm.gov.sa
- Organization homepage: https://www.vision2030.gov.sa/

- Type: passive
- Category: National government
- Domains: vision2030.gov.sa
- Channels: security_txt, email
- Languages: EN, AR
- Notes: The official Vision 2030 website publishes a minimal security.txt that sends reports to c.h.muhammad@ceda.cm.gov.sa, an address on the Council of Economic and Development Affairs domain, with an expiry in 2031. No policy page, safe harbor, recognition or reward is named.
- Source: vdp-atlas

</details>

## Companies & platforms (10)

<details>
<summary><strong>BugBounty.sa</strong> · self-hosted · active · Paid bounty</summary>

- Organization homepage: https://bugbounty.sa/

- Type: active
- Category: Companies & platforms
- Domains: bugbounty.sa
- Channels: portal
- Languages: EN, AR
- Reward: Paid bounty
- Reward details: per program; SAR 5M+ earned by researchers; quarterly SAR 5,000 prize
- Recognition: Hall of Fame, Swag
- Notes: National platform run by SAFCSP (since 2019), 300+ organizations and 15K+ researchers; public and private programs; VPN for internal environments. Distinct from NCA Haseen (already catalogued). Rewards and legal terms are set per program; platform terms were not reviewed.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Five Digital Solutions</strong> · self-hosted · active · Paid bounty · safe harbor: Explicit · restricted</summary>

- Policy: https://five.sa/bug-bounty
- security.txt: https://five.sa/.well-known/security.txt
- Email: security@five.sa
- Organization homepage: https://five.sa/
- Hall of Fame: https://five.sa/bug-bounty#hall

- Type: active
- Category: Companies & platforms
- Domains: five.sa, learn.sa
- Channels: email, form, security_txt
- Languages: AR, EN
- Safe harbor: Explicit
- Safe harbor evidence: If you follow this policy and act in good faith, we consider your research authorized. We won't take legal action against you for it or report you to anyone. If a third party takes action against you for research that followed this policy, we'll make it clear you were working under our program.
- Reward: Paid bounty
- Reward details: Paid bounty by CVSS 3.1 severity, in Saudi riyals: Low 60-150, Medium 150-600, High 600-1,500, Critical 1,500-3,000. Findings below Low receive Hall of Fame credit only.
- Recognition: Hall of Fame
- Restriction: other: Employees, contractors and their families cannot receive rewards.
- Notes: Five Digital Solutions, a Saudi technology company in Riyadh, runs a paid bug bounty for five.sa, learn.sa, their subdomains, its apps and platforms. Rewards range from SAR 60 to SAR 3,000 by CVSS severity with Hall of Fame credit below Low; reports go to security@five.sa or the pre-filled form. Employees, contractors and their families are excluded from rewards.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Jahez Group</strong> · self-hosted · active</summary>

- Contact: https://bughunters.jahezgroup.com/en
- Email: is@jahez.net
- Organization homepage: https://jahezgroup.com/

- Type: active
- Category: Companies & platforms
- Domains: jahez.net, jahezgroup.com
- Channels: email
- Languages: EN
- Notes: Jahez Group asks researchers to send reports to is@jahez.net using its template because the online form is temporarily unavailable. In scope are jahezgroup.com, jahez.net and subsidiary domains such as pik.sa, saned.io, marn.com, theco.sa, bluportal.net and blustore. No reward, recognition or safe harbor is published.
- Source: vdp-atlas

</details>

<details>
<summary><strong>PayTabs</strong> · self-hosted · active · Paid bounty · restricted</summary>

- Policy: https://ai.paytabs.com/en/paytabs-bug-bounty/
- Contact: https://sales.paytabs.com/t/icQVjQac2zus
- Organization homepage: https://paytabs.com/

- Type: active
- Category: Companies & platforms
- Domains: paytabs.com
- Channels: form
- Languages: EN, AR
- Reward: Paid bounty
- Reward details: USD 100 to USD 2,000 depending on severity, affected website and report quality; exceptional reports may receive more. Rewards are at PayTabs' sole discretion.
- Restriction: other: Coordinated disclosure only: findings may not be made public without PayTabs' prior written approval, and participants must agree to PayTabs' terms and conditions.
- Notes: PayTabs, a Saudi payment processor, runs a discretionary bug bounty covering its merchant dashboard (PT 2.0), Paymes, SoftPOS, mobile SDK, API and express checkout. Reports are submitted through the form linked on the bug bounty page, with rewards from USD 100 to USD 2,000 depending on severity and report quality. Public disclosure is prohibited without PayTabs' prior written approval.
- Source: vdp-atlas

</details>

<details>
<summary><strong>RatePro</strong> · self-hosted · active · Hall of Fame · safe harbor: Explicit</summary>

- Policy: https://www.ratepro-sa.com/marketing/security
- Organization homepage: https://www.ratepro-sa.com/

- Type: active
- Category: Companies & platforms
- Domains: ratepro-sa.com
- Channels: portal
- Languages: EN
- Safe harbor: Explicit
- Safe harbor evidence: We do not pursue legal action against researchers who follow responsible disclosure practices.
- Recognition: Hall of Fame
- Notes: Security Hall of Fame; ask scope in writing first
- Source: vdp-atlas

</details>

<details>
<summary><strong>ReWhats</strong> · self-hosted · active · Hall of Fame · safe harbor: Explicit</summary>

- Policy: https://rewhats.reit.sa/responsible-disclosure?lang=en
- Organization homepage: https://rewhats.reit.sa/

- Type: active
- Category: Companies & platforms
- Domains: rewhats.reit.sa
- Channels: portal
- Languages: AR, EN
- Safe harbor: Explicit
- Safe harbor evidence: Our commitment: Not to prosecute good-faith researchers, respond within 3-7 days, and acknowledge efforts (Hall of Fame).
- Recognition: Hall of Fame
- Notes: Hall of Fame (1 name); very narrow scope; confirm channel first
- Source: vdp-atlas

</details>

<details>
<summary><strong>SAHM</strong> · self-hosted · active · Thank-you credit · safe harbor: Explicit</summary>

- Policy: https://sahm.sa/security-policy
- Contact: https://sahm.sa/security-policy
- security.txt: https://sahm.sa/.well-known/security.txt
- Email: security@sahm.sa
- Organization homepage: https://sahm.sa/

- Type: active
- Category: Companies & platforms
- Domains: sahm.sa
- Channels: email, security_txt
- Languages: AR, EN
- Safe harbor: Explicit
- Safe harbor evidence: نلتزم بعدم اتخاذ أي إجراء قانوني ضد من يلتزم بهذه السياسة بحسن نية ولا يتجاوز الحد اللازم لإثبات الثغرة
- Recognition: Thank-you credit
- Notes: SAHM (EWAN) publishes a responsible disclosure policy and a security.txt naming security@sahm.sa as the reporting mailbox. It commits to no legal action against good-faith researchers who follow the policy and sets response targets (2 business days to acknowledge, 5 to triage, 30 days for critical fixes). No monetary reward is offered; credit is given on request.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Tarabut</strong> · self-hosted · active · restricted</summary>

- Policy: https://tarabut.com/sa/resources/vulnerability-disclosure-programme
- Email: vulnerability-disclosure@tarabut.com

- Type: active
- Category: Companies & platforms
- Domains: tarabut.com, tarabutgateway.io
- Channels: email
- Languages: EN
- Restriction: permission_first: Public disclosure requires explicit consent from Tarabut, even after a vulnerability is resolved.
- Notes: Tarabut, an open banking and embedded finance provider headquartered in Riyadh, publishes a vulnerability disclosure programme covering *.tarabut.com and *.tarabutgateway.io. Reports go to vulnerability-disclosure@tarabut.com; testing must be non-destructive and no reward or recognition scheme is stated. Public disclosure requires Tarabut's explicit consent.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Zid</strong> · self-hosted · active · Paid bounty</summary>

- Contact: https://bounty.zid.sa/
- Organization homepage: https://zid.sa/

- Type: active
- Category: Companies & platforms
- Domains: zid.sa, mazeed.sa
- Channels: portal
- Languages: EN
- Reward: Paid bounty
- Reward details: Bounties by CVSS severity: Low up to USD 150, Medium up to USD 300, High up to USD 500, Critical up to USD 1,000, plus bonuses for report quality and remediation suggestions.
- Notes: Zid runs a public vulnerability reward program on bounty.zid.sa covering zid.sa, dashboard.zid.sa, mazeed.sa, public APIs, its mobile apps and the Zid Cashier POS. Researchers register on the platform and submit reports there; rewards scale with CVSS severity, up to USD 1,000 for critical issues, with quality bonuses. No safe-harbor statement or acknowledgment program is published.
- Source: vdp-atlas

</details>

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

<details>
<summary><strong>Rekaz</strong> · self-hosted · passive</summary>

- Policy: https://rekaz.io/home/en/vulnerability-disclosure/
- Email: security@rekaz.io
- Organization homepage: https://rekaz.io/

- Type: passive
- Category: Companies & platforms
- Domains: rekaz.io
- Channels: email
- Languages: EN, AR
- Notes: Rekaz is a Saudi service-business platform. Its disclosure page provides a reporting channel only and does not grant authorization to access or test any system.
- Source: vdp-atlas

</details>

## Universities & institutions (7)

<details>
<summary><strong>Taibah University</strong> · self-hosted · active · safe harbor: Partial</summary>

- Contact: https://www.taibahu.edu.sa/information-security-alert
- Email: ISMS@taibahu.edu.sa
- Organization homepage: https://www.taibahu.edu.sa/

- Type: active
- Category: Universities & institutions
- Domains: taibahu.edu.sa
- Channels: email
- Languages: AR
- Safe harbor: Partial
- Safe harbor evidence: تقديم البلاغ عبر القنوات الرسمية المعتمدة لا يترتب عليه أي مسؤولية على مقدم البلاغ
- Notes: Taibah University's information security page explains what to report (phishing, malware, data breaches, social engineering) and asks reporters to send details by email to ISMS@taibahu.edu.sa (phone 0148618888 ext 2332). It states that reports sent through official channels carry no liability for the reporter, but it does not authorize testing, reward or recognize researchers.
- Source: vdp-atlas

</details>

### Passive reporting channels (6)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

<details>
<summary><strong>King Abdulaziz University</strong> · self-hosted · passive</summary>

- Contact: https://kau.edu.sa/ar/page/cybersecurity-center
- Email: cybersecurity@kau.edu.sa
- Organization homepage: https://kau.edu.sa/

- Type: passive
- Category: Universities & institutions
- Domains: kau.edu.sa
- Channels: email
- Languages: AR
- Notes: The Cybersecurity Center at King Abdulaziz University describes its role in policy, incident response and awareness, and gives cybersecurity@kau.edu.sa (phone 0126400000) as its contact. The page is a departmental contact rather than a formal disclosure program, and no reward, recognition or safe harbor is published.
- Source: vdp-atlas

</details>

<details>
<summary><strong>King Saud University</strong> · self-hosted · passive</summary>

- Contact: https://cyber.ksu.edu.sa/en/Reporting
- Organization homepage: https://ksu.edu.sa/

- Type: passive
- Category: Universities & institutions
- Domains: ksu.edu.sa
- Channels: form
- Languages: AR, EN
- Notes: King Saud University's General Department of Cybersecurity runs a public cyber incident report form that also covers vulnerabilities in university websites and applications, with selectable types such as SQL injection, XSS, CSRF, RCE, LFI/RFI, command injection, directory traversal, broken authentication, insecure deserialization and misconfiguration. The form asks for incident details, priority and a description. No policy, safe harbor, reward or recognition is published.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Najran University Cybersecurity Administration</strong> · self-hosted · passive</summary>

- Contact: https://portal.nu.edu.sa/en/w/report-a-security-vulnerability
- Email: care@nu.edu.sa

- Type: passive
- Category: Universities & institutions
- Domains: nu.edu.sa
- Channels: email, portal
- Languages: AR, EN
- Notes: Najran University service page for reporting security vulnerabilities or cyber incidents to the Cyber Security Administration. The target audience is listed as "Citizen"; the service is free and is delivered through the university web app, and the page also gives care@nu.edu.sa as contact email. No policy, safe harbor or reward is stated.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Qassim University</strong> · self-hosted · passive</summary>

- Contact: https://www.qu.edu.sa/en/managements/cybersecurity/ir-form/
- Email: IR@qu.edu.sa
- Organization homepage: https://www.qu.edu.sa/

- Type: passive
- Category: Universities & institutions
- Domains: qu.edu.sa
- Channels: email
- Languages: AR, EN
- Notes: Qassim University's Cybersecurity Management runs a vulnerability and incident reporting service with an email address (IR@qu.edu.sa), a hotline (0163022444) and an electronic reporting form. Reports should include the vulnerability location, risk level and a description. The page publishes no disclosure policy, safe harbor, recognition or reward.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Shaqra University Cybersecurity Incident Response</strong> · self-hosted · passive · restricted</summary>

- Contact: https://www.su.edu.sa/en/services/cybersecurity-incident-response

- Type: passive
- Category: Universities & institutions
- Domains: su.edu.sa
- Channels: portal
- Languages: AR, EN
- Restriction: students_staff: The service is limited to "Faculty Staff and Members" and is delivered through login to the Maak system.
- Notes: University service for reporting cybersecurity incidents or requesting closure of discovered security vulnerabilities. The page lists the targeted audience as "Faculty Staff and Members" and the only channel as the Maak system, so reporting requires a university login. No policy, safe harbor or reward is stated.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Taif University Cybersecurity Administration</strong> · self-hosted · passive · restricted</summary>

- Contact: https://www.tu.edu.sa/Ar/%D8%A5%D8%AF%D8%A7%D8%B1%D8%A9-%D8%A7%D9%84%D8%A3%D9%85%D9%86-%D8%A7%D9%84%D8%B3%D9%8A%D8%A8%D8%B1%D8%A7%D9%86%D9%8A-/334/Pages/23313/%E2%80%8B%E2%80%8B%E2%80%8B%E2%80%8B%E2%80%8B%E2%80%8B%D9%84%D9%84%D8%A5%D8%A8%D9%84%D8%A7%D8%BA-%D8%B9%D9%86-%D8%AD%D8%A7%D8%AF%D8%AB%D8%A9-%D8%B3%D9%8A%D8%A8%D8%B1%D8%A7%D9%86%D9%8A%D8%A9-%D8%A3%D9%88-%D8%AB%D8%BA%D8%B1%D8%A9-%D8%A3%D9%85%D9%86%D9%8A%D8%A9
- Email: ir@tu.edu.sa
- Organization homepage: https://www.tu.edu.sa/

- Type: passive
- Category: Universities & institutions
- Domains: tu.edu.sa
- Channels: email, form
- Languages: AR, EN
- Restriction: students_staff: The notice addresses Taif University affiliates only ("Dear members of Taif University").
- Notes: Taif University Cybersecurity Administration page for reporting a cyber incident or security vulnerability. It addresses "الأعزاء منسوبي جامعة الطائف" (dear members of Taif University), points to an incident report form and gives ir@tu.edu.sa as the email channel. No policy, safe harbor or reward is stated.
- Source: vdp-atlas

</details>

---
*Auto-generated from [`data/`](../../../data/) and validated against primary sources. Full metadata: [`data/self-hosted/sa.json`](../../../data/self-hosted/sa.json). See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*
