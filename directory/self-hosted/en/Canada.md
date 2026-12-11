# Canada

[Back to Home](../../../README.md) · [Guide](../../../GUIDE.md)

**18 active VDPs/bounties** · **8 passive channels** · [National government (2)](#national-government-2) · [Subnational governments (7)](#subnational-governments-7) · [Companies & platforms (11)](#companies--platforms-11) · [Universities & institutions (5)](#universities--institutions-5) · [Open-source & infrastructure (1)](#open-source--infrastructure-1)

## National government (2)

- [**Canadian Digital Service**](https://articles.alpha.canada.ca/security-notice/) · `security+securite@cds-snc.ca` · **Safe harbor:** Partial · **Recognition:** Thank-you credit · EN/FR
  Open to international researchers. Official Security Notice advocating responsible disclosure (security+securite@cds-snc.ca, anonymous accepted); written investigation rules, ack ≤3 workdays, acknowledgements page for valid reports; no paid bug bounty.

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**CCCS - Canadian Centre for Cyber Security**](https://www.cyber.gc.ca/en/contact-cyber-centre) (EN/FR) - Incident/threat reporting only.

## Subnational governments (7)

- [**Alberta**](https://www.alberta.ca/vulnerability-reporting-program) · **Safe harbor:** Explicit · EN
  Alberta vulnerability reporting program featuring explicit safe harbor terms.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Unless required by law, if you make a good faith effort to comply with this standard during your security research, we will consider your research to be authorized."

  </details>

- [**Québec**](https://www.cyber.gouv.qc.ca/en/report/vulnerability-report-platform) · **Safe harbor:** Explicit · FR/EN
  Québec cybersecurity platform with strong explicit safe harbor commitments.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "The Québec government undertakes not to launch legal proceedings or file a complaint against you in connection with your report, provided that you comply with your undertaking (cyber.gouv.qc.ca/en/report/conditions-of-use)."

  </details>

- [**UBC Physics & Astronomy**](https://phas.ubc.ca/.well-known/security-policy.html) · **Safe harbor:** Explicit · EN
  Small department scope.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We will not take legal action towards those who discover and report security vulnerabilities in accordance with this Responsible Disclosure Policy."

  </details>

- [**University of Victoria**](https://www.uvic.ca/systems/infosec/report-an-incident/report-a-vulnerability/index.php) · `vulnerabilities@uvic.ca` · **Safe harbor:** None · **Recognition:** Thank-you credit · EN
  Open to international researchers. Official thank-you evidenced in practice (foreign researcher, Feb 2026), no HoF; explicitly unpaid; permission-first for active testing.

- [**Yukon Government Information Security**](https://yukon.ca/en/information-technology/information-security) · `itsecurity@yukon.ca` · **Safe harbor:** None · EN
  Government of Yukon publishes security.txt at https://www.yukon.ca/.well-known/security.txt (Contact: mailto:itsecurity@yukon.ca, mailto:thomas.dang@yukon.ca, Expires: 2027-06-01T00:00:00Z, Preferred-Languages: en). The information security page (https://yukon.ca/en/information-technology/information-security) was verified via webfetch to return HTTP 301 redirect to same URL; the content could not be fetched (HTTP 403 on direct access earlier). No explicit VDP/CVD policy page found; security.txt is the primary disclosure channel. No safe harbor language found on accessible pages. Yukon is an active member of Canadian Centre for Cyber Security. Verified 2026-12-10.

### Passive reporting channels (2)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**British Columbia Vulnerability and Risk Management (VRM)**](https://www2.gov.bc.ca/gov/content/governments/services-for-government/information-management-technology/information-security) (`VulnerabilityandRiskManagement@gov.bc.ca`, EN) - The B.C. Government Information Security Branch publishes VulnerabilityandRiskManagement@gov.bc.ca as the contact to report or discuss an IM/IT security vulnerability. No public testing invitation or safe harbor statement is published.
- [**City of Mississauga, Ontario**](https://mississauga.ca/.well-known/security.txt) (`vulnerability@mississauga.ca`, EN) - security.txt lists a dedicated vulnerability mailbox (vulnerability@mississauga.ca) expiring 2035-12-31; no public policy page and no testing authorization, so this is a passive-findings channel only.

## Companies & platforms (11)

- [**AIOrouter**](https://www.aiorouter.ca/docs/security/responsible-disclosure-policy) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN/FR
  Tiered HoF P0-P3; ack 48h + tracking ID.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "When conducting vulnerability research in accordance with this policy, we will not pursue legal action against you for:"

  </details>

- [**ATB Financial**](https://www.atb.com/company/privacy-and-security/report-vulnerability) · **Safe harbor:** Partial · EN
  No HoF; confirm written recognition; explicitly unpaid; in-policy research is "authorized conduct" but ATB "reserves all legal rights"

- [**Chit Chats**](https://admin.reinvent.com/security/security.policy.txt) · `security@reinvent.com` · **Safe harbor:** Unknown
  Chit Chats is a Canadian shipping platform owned by Reinvent, which hosts its security policy.

- [**Clinical Support Systems - cab.md/mend.md**](https://support.cab.md/en/articles/1836644-vulnerability-disclosure-policy) · `security@clinicalsupportsystems.com` · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Security Researcher Hall of Fame (1 entry); ack ≤72h; ⚠️ patient-management platform; unauthenticated surface first, redact all PII; GoSecure/OneID out of scope.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Do not pursue or support any legal action related to your research."

  </details>

- [**D2L Brightspace**](https://community.d2l.com/brightspace/kb/articles/23533-d2l-vulnerability-disclosure-policy) · **Safe harbor:** Explicit · **Reward:** Discretionary reward · EN
  LMS vendor. Scope: Brightspace/Course Merchant instances, supporting APIs and github.com/Brightspace. Customer instances require customer authorization. 3-business-day acknowledgement; no PGP. No participant limit.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "If you make a good faith effort to comply with this policy during your security research, we will consider your research to be authorized we will work with you to understand and resolve the issue quickly, and D2L will not recommend or pursue legal action related to your research."

  </details>

- [**Shakepay**](https://legal.shakepay.com/bug-bounty-program) · **Safe harbor:** None · **Reward:** Paid bounty · FR
  Shakepay's French bug bounty page covers shakepay.com, its API and mobile apps, pays up to CAD 4,000 for severe issues (CAD 5,000/month maximum) in Bitcoin or Interac, and takes reports at bugbounty@shakepay.com.

- [**Silvergoldbull**](https://silvergoldbull.com/bug-bounty/) · **Safe harbor:** Unknown · **Reward:** Paid bounty
  Canadian online bullion dealer with a bug bounty program. Listed in diodb as full safe harbor (unverified)

- [**SkilledHub**](https://skilledhub.com/responsible-disclosure-policy/) · `admin@skilledhub.com` · **Safe harbor:** Unknown
  Home improvement media and calculator site headquartered in Ottawa with a responsible disclosure policy.

- [**Tealyra**](https://www.tealyra.com/.well-known/policy.txt) · `c.rideron@gmail.com` · **Safe harbor:** Unknown
  Canadian tea retailer with a policy.txt disclosure file. Listed in diodb as full safe harbor (unverified)

- [**Vidéotron**](https://corpo.videotron.com/securite/vulnerabilite-web) · `declarationresponsable@videotron.com` · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · FR
  Acknowledgment for every report; request written credit; explicit safe harbor stated in policy, PGP requested but key not listed.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Nous n'engagerons ni ne soutiendrons aucune action en justice contre vous pour toute recherche de vulnérabilité conforme à cette politique ou pour toute violation accidentelle et de bonne foi de cette politique."

  </details>

- [**Whatbox**](https://whatbox.ca/policies/security) · `security@whatbox.ca` · **Safe harbor:** Unknown · **Recognition:** Hall of Fame · EN
  Whatbox is a Canadian hosting provider with a full security policy and hall of fame. Listed in diodb as full safe harbor (unverified)
  <details><summary>Policy links</summary>

  - **Hall of Fame link:** https://whatbox.ca/policies/security/hall_of_fame

  </details>

## Universities & institutions (5)

### Passive reporting channels (5)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**MacEwan University: security.txt**](https://www.macewan.ca/.well-known/security.txt) (EN) - Signed RFC 9116 file valid until 2027-03-01, with a PGP key. Policy: https://www.macewan.ca/c/policies/infosec_idm.pdf. No safe harbor or recognition is stated in the security.txt itself.
- [**UFV (University of the Fraser Valley): Report a Cybersecurity Concern**](https://www.ufv.ca/cybersecurity/report-incident/) (EN) - Accepts reports from anyone who finds a bug or vulnerability in a UFV system or website; the form is routed to the cybersecurity team. No VDP terms, authorization statement, reward or recognition are published. General inquiries: 604-864-4650.
- [**University of Guelph**](https://ithelp.uoguelph.ca/policy/responsible-disclosure-process) (EN) - Reporting channel (no public credit)
- [**University of Waterloo**](https://soc.uwaterloo.ca) (EN) - Reporting channel (no public credit)
- [**Vancouver Island University: security.txt**](https://www.viu.ca/.well-known/security.txt) (EN) - Signed RFC 9116 file valid until 2027-01-30, with a PGP key. It publishes only the security contact; no policy URL, safe harbor, reward or recognition.

## Open-source & infrastructure (1)

- [**DMOJ**](https://dmoj.ca/security/) · `security@dmoj.ca` · **Safe harbor:** Unknown
  Canadian open-source competitive programming judge with a dedicated security policy page.

---
*Auto-generated from [`data/`](../../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*
