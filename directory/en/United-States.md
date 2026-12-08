# United States

[Back to Home](../../README.md) · [Guide](../../GUIDE.md)

**69 active VDPs/bounties** · **17 passive channels** · [National government (6)](#national-government-6) · [Subnational governments (33)](#subnational-governments-33) · [Companies & platforms (22)](#companies--platforms-22) · [Universities & institutions (8)](#universities--institutions-8) · [Passive reporting channels (17)](#passive-reporting-channels-17)

## Legal Context

> [!NOTE]
> - **United States:** The Computer Fraud and Abuse Act criminalizes unauthorized access, while DOJ Justice Manual 9-48.000 (May 2022) directs federal prosecutors to decline prosecution for good-faith security research, though it is internal charging guidance rather than a binding legal defense. ([Primary source](https://www.justice.gov/jm/jm-9-48000-computer-fraud), checked 2026-12-08)

## National government (6)

- [**CISA CVD Program**](https://www.cisa.gov/resources-tools/programs/coordinated-vulnerability-disclosure-cvd-program) · **Safe harbor:** None · **Recognition:** CVE credit · EN
  Open to international researchers. Federal CVD coordination program (reports via the VINCE platform): CISA triages, mediates researcher-supplier communication, and publishes CVE records/advisories/CSAF as Top Level Root and CNA of Last Resort; critical-infrastructure scope (OT/ICS, IoT, medical devices, open source, AI, IT); this is a coordination route, not a VDP for CISA's own assets.

- [**Department of Defense VDP**](https://hackerone.com/deptofdefense) · **Safe harbor:** Explicit · EN
  Open to international researchers. HackerOne VDP for publicly accessible DoD information systems; DoD will not initiate or recommend law-enforcement/civil action against policy-compliant researchers (the policy is not a general access authorization); ack ≤1 workday; public disclosure only with written DoD permission.

- [**GSA VDP**](https://hackerone.com/gsa_vdp) · **Safe harbor:** Explicit · EN
  Open to international researchers. HackerOne VDP under BOD 20-01; GSA will not initiate or recommend law-enforcement/civil action for policy-compliant research; ack ≤2 workdays, patch commitment ≤90 days, 90-day confidentiality.

- [**NASA VDP**](https://bugcrowd.com/engagements/nasa-vdp) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Open to international researchers. Bugcrowd VDP for internet-accessible NASA-managed systems; explicit Authorization + Safe Harbor (good-faith in-scope research deemed authorized under the CFAA, DMCA/ToS exempt); ack ≤3 workdays, 90-day confidentiality; public disclosure only with explicit NASA permission; no compensation beyond gratitude.

- [**NCUA - National Credit Union Administration**](https://bugcrowd.com/engagements/ncua-vdp) · **Safe harbor:** Explicit · EN
  Open to international researchers. Bugcrowd VDP verified active (submissions accepted Jul-Nov 2026); good-faith research deemed authorized, NCUA will not recommend/pursue legal action; ack ≤7 workdays; scope *.ncua.gov + *.mycreditunion.gov; coordinated advisory on patch (credit not explicitly promised)

- [**U.S. National Park Service / NPS**](https://www.nps.gov/aboutus/vulnerability-disclosure-policy.htm) · **Safe harbor:** Explicit · EN
  Open to international researchers. Official VDP: "You MAY test internet-accessible NPS information systems" (*.nps.gov); reports via Bugcrowd (anonymous allowed); good-faith research deemed authorized and NPS will state that authorization if a third party sues; ack ≤3 workdays, 90-day embargo; no payment; ⚠️ creating test accounts banned; unauthenticated testing only; stop and report immediately on nonpublic-data exposure.

## Subnational governments (33)

- [**Anne Arundel County**](https://www.aacounty.org/oit/vulnerability-disclosure-program) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Open to international researchers. HackerOne credit; wildcard *.aacounty.org scope, federal-template safe harbor; SLA on HackerOne portal needs live check.

- [**California CDT**](https://bugcrowd.com/engagements/cdt-vdp-pro) · **Safe harbor:** Explicit · EN
  State technology agency VDP on Bugcrowd.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "If you make a good faith effort to comply with this policy during your security research, we will consider your research to be authorized... and CDT will not recommend or pursue legal action related to your research."

  </details>

- [**California Lottery**](https://static.www.calottery.com/-/media/project/calottery/pws/pdfs/responsible-disclosure-policy/responsible-disclosure-policy.pdf?rev=-1) · **Safe harbor:** Explicit · EN
  Open to international researchers. Explicitly unpaid; anonymous allowed; full safe harbor included.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Good Faith Security Research conducted consistent with this policy is considered authorized."

  </details>

- [**City of O'Fallon**](https://www.ofallon.org/665/Computer-System-Vulnerability-Disclosure) · **Safe harbor:** Explicit · **Recognition:** Letter · EN
  Open to international researchers. Written acknowledgment on request, no HoF; small city, 18 in-scope domains, ack ≤3 workdays, anonymous reports accepted.

- [**Cuyahoga County Vulnerability Disclosure Policy**](https://cuyahogacounty.gov/information-technology/security/disclosure) · **Safe harbor:** Explicit · **Recognition:** Letter · EN
  Scope *.cuyahogacounty.us and *.cuyahogacounty.gov; exclusions efiling.cp.cuyahogacounty.gov, cpdocket.cp.cuyahogacounty.us, *.ccpoportal.us (scope updated 5/12/2026). Explicit CFAA authorization, DMCA exemption and no legal action for good-faith research. The county recognizes the first reporter of a unique vulnerability when the report triggers a code or configuration change. No bug bounty. Anonymous reports allowed; acknowledgement within 3 business days; coordinated disclosure expected within 90-120 days. The published email is misspelled "secruity@" on the official page.

- [**DC OCTO**](https://octo.dc.gov/publication/responsible-disclosure-policy) · **Safe harbor:** Explicit · **Recognition:** Letter · EN
  Open to international researchers. Written acknowledgment on request, no HoF; district-wide responsible disclosure, ack ≤3 workdays; summary page is weaker than the formal 2021 policy; start conservative and request written confirmation.

- [**Delaware**](https://delaware.gov/freedom-of-information-act/PORTAL_GUIDES_DOMAIN/responsible-disclosure/) · **Safe harbor:** None · EN
  Open to international researchers. No response-time commitment; automated scanning banned.

- [**Fairfax County Public Schools Vulnerability Disclosure Program**](https://www.fcps.edu/vulnerability-disclosure-program) · **Safe harbor:** Explicit · EN
  Scope is all public-facing, internet-accessible FCPS systems and services, including FCPS.edu and fcpsschools.net. Reports must reach the FCPS IT Security Office within 72 hours of discovery. Compliance makes activity "authorized" and FCPS will not initiate or recommend law-enforcement or civil action. No testing on FCPS-provided networks. Public disclosure only with prior written approval. Acknowledgement within three business days; reporter identity is not shared without permission. No reward or hall of fame is documented.

- [**Idaho Secretary of State**](https://sos.idaho.gov/vulnerability-disclosure-policy/) · **Safe harbor:** None · EN
  Open to international researchers. Ack ≤1 day, validation ≤5 days.

- [**Iowa Secretary of State**](https://sos.iowa.gov/vulnerabilitydisclosureprogram.html) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  State secretary of state VDP with safe harbor.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Authorized in accordance with the Computer Fraud and Abuse Act (CFAA) (and/or similar state laws), and we will not initiate or support legal action against you for accidental, good faith violations of this policy (IOWA_SOS_VDP_Policy.pdf)."

  </details>

- [**Los Angeles**](https://hackerone.com/city_of_los_angeles_vdp/policy_scopes) · **Safe harbor:** None · **Recognition:** Thank-you credit · EN
  Open to international researchers. 299 hackers thanked; discussing findings outside the program banned without permission.

- [**Maryland**](https://doit.maryland.gov/services/cybersecurity/vulnerability_disclosure_program/Pages/default.aspx) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  State government VDP hosted on Bugcrowd.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "If DoIT and OSM determine that research is conducted in good faith, it will consider that security research to be authorized... and will not recommend legal action related to the security research."

  </details>

- [**MBTA - Massachusetts Bay Transportation Authority**](https://www.mbta.com/policies/vulnerability-disclosure-policy) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Open to international researchers. Explicit public credit after validation/fix; response within 5 workdays.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We will not recommend or pursue legal action related to your research."

  </details>

- [**Medina County Board of Elections**](https://www.boe.ohio.gov/medina/c/pdfs/VulnerabilityDisclosurePolicy.pdf) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Open to international researchers. EI-ISAC process credit, no HoF; same EI-ISAC pattern as Wayne County; voter data caution.

- [**Minnesota Secretary of State**](https://www.sos.mn.gov/about-the-office/about-the-office/vulnerability-disclosure-program/) · **Safe harbor:** None · EN
  Open to international researchers. Ack ≤7 days, 120-day remediation; election/business scope.

- [**MUSL Powerball**](https://www.powerball.com/vulnerability-disclosure-policy) · **Safe harbor:** Explicit · EN
  Corporate VDP for lotteries with safe harbor.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "If you make a good faith effort to comply with this policy during your security research, we will consider your research to be authorized... and MUSL will not recommend or pursue legal action related to your research."

  </details>

- [**Nashville-Davidson Metro Government**](https://www.nashville.gov/sites/default/files/2021-11/ISM-19-Vulnerability-Disclosure-Policy.pdf?ct=1636139300) · `metroitshelpdesk@nashville.gov` · **Safe harbor:** Explicit · EN
  Open to international researchers. Acknowledgment within 5 workdays.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We will not recommend or pursue legal action against you related to your research."

  </details>

- [**New Hampshire Secretary of State VDP**](https://sos.nh.gov/) · **Safe harbor:** None · EN
  Open to international researchers. The official NH Secretary of State homepage links a "Vulnerability Disclosure Program" (Happening Now section); statutory basis HB 626 / RSA 652:23 II (effective 15 Jul 2025) requires the SOS to run a public vulnerability-disclosure program for election IT systems (incl. the voter-registration database) following CISA guidance, overseen by the RSA 21-R:16 cybersecurity advisory committee. Open the homepage in a browser to locate the direct VDP URL before any testing; recognition unverified.

- [**New York City**](https://nyc.responsibledisclosure.com/hc/en-us) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · EN
  Municipal VDP hosted on Synack ResponsibleDisclosure.com with conditional Synack Terms of Service non-action clause and Hall of Fame.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Synack Terms of Service state: if we conclude, in our sole discretion, that a security vulnerability submitted through the Site complies with the Terms of Use and ROE, Synack will not bring a private action against you or refer the matter for public inquiry; sensitive data laws supersede VDP protections."

  </details>

- [**New York State ITS VDP**](https://its.ny.gov/vulnerability-disclosure) · **Safe harbor:** Explicit · EN
  Statewide VDP with explicit safe harbor provisions.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Section 4.6: ITS will not recommend any law enforcement or civil actions related to such activities, and will take steps to make known its view that the researcher's activities were conducted pursuant to and in compliance with this policy."

  </details>

- [**Newcastle Municipal Services Commission**](https://newcastlemsc.delaware.gov/vulnerability-disclosure-policy/) · **Safe harbor:** Explicit · **Recognition:** Letter · EN
  Open to international researchers. Written acknowledgment on request, no HoF; municipal electric/water utility with full written VDP (v1.0 Jun 2025), ack ≤3 workdays; web/payment portal only; never touch OT.

- [**NJCCIC VDP - New Jersey**](https://www.cyber.nj.gov/report/vulnerability-disclosure) · **Safe harbor:** None · **Recognition:** Hall of Fame · EN
  Open to international researchers. Acknowledgements page, 7 names; very low competition; confirm safe-harbor text live.

- [**Ohio Attorney General**](https://bugbounty.fyi/programs/ohio-attorney-general-s-office-vulnerability-disclosure-engagement) · **Safe harbor:** Explicit · EN
  State attorney general VDP on platform.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Authorized in accordance with the Computer Fraud and Abuse Act (CFAA) (and/or similar state laws), and we will not initiate or support legal action against you for accidental, good faith violations of this policy (Bugcrowd via bugbounty.fyi)."

  </details>

- [**Ohio Secretary of State**](https://www.ohiosos.gov/vulnerability-disclosure) · **Safe harbor:** Explicit · EN
  State Secretary of State VDP hosted directly on ohiosos.gov with explicit safe harbor.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "If you make a good faith effort to comply with this policy during your security research, the Ohio Secretary of State's Office will consider your research authorized under this policy... and will not initiate or recommend legal action related to your research."

  </details>

- [**Seattle**](https://www.seattle.gov/tech/data-privacy/information-security) · **Safe harbor:** None · EN
  Open to international researchers. Ack ≤3 workdays; scope *.seattle.gov.

- [**South Carolina Election Commission**](https://scvotes.gov/resources/vulnerability-disclosure-program/) · **Safe harbor:** Explicit · EN
  Election commission VDP coordinated via EI-ISAC.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "If you make a good faith effort to comply with this Policy during your security research, we will consider your research to be authorized... and S.C. State Election Commission will not recommend or pursue legal action related to your research."

  </details>

- [**Tennessee Valley Authority**](https://hackerone.com/tennessee-valley-authority?type=team) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Open to international researchers. HackerOne; acknowledgment within 3 workdays; critical infrastructure.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We will not bring a legal action against you for good faith research."

  </details>

- [**Texas A&M System**](https://www.cyber.tamus.edu/vulnerability-disclosure-policy/) · **Safe harbor:** Explicit · EN
  Explicitly no financial bounty or certificates offered; explicit research authorization and third-party defense statement included.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "If you make a good faith effort to comply with this program policy during your security research, we will consider your research to be authorized and we will work with you to understand and resolve the issue quickly. Should legal action be initiated by a third party against you for activities that were conducted in accordance with this program policy, we will make this authorization known."

  </details>

- [**Town of Hampden, Maine**](https://www.hampdenmaine.gov/security) · **Safe harbor:** Explicit · EN
  Open to international researchers. Small municipal site; acknowledgment within 3 to 5 workdays.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We consider good faith security research conducted under this policy to be authorized."

  </details>

- [**Trumbull County Board of Elections**](https://boe.co.trumbull.oh.gov/pdfs/Trumbull%20Board%20of%20Elections%20VDP%20policy.pdf) · **Safe harbor:** Explicit · EN
  Open to international researchers. EI-ISAC aligned; acknowledgment within 1 workday.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "If you make a good faith effort to comply with this policy, we will consider your research authorized."

  </details>

- [**Tuscarawas County Board of Elections**](https://www.boe.ohio.gov/tuscarawas/c/pdf/VULNERABILITYDISCLOSUREPOLICY.pdf) · **Safe harbor:** None · EN
  Open to international researchers. No HoF; scope clear (voting machines/pollbooks/voter registration explicitly out of scope); full authorization text must be read live in the PDF before active testing.

- [**UMMC**](https://umc.edu/Information-Security-Privacy/Vulnerability-Disclosure.html) · **Safe harbor:** None · **Recognition:** Thank-you credit · EN
  Acknowledgment + possible coordinated summary; healthcare; extra care with patient data.

- [**Wayne County Board of Elections**](https://www.waynecountyoh.gov/vulnerability/) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Open to international researchers. EI-ISAC process credit, no HoF; ack ≤1 workday, validation ≤5 workdays, pseudonyms allowed; voter data; minimal PoC only.

## Companies & platforms (22)

- [**4leggedIT**](https://www.4leggedit.com/vulnerability-disclosure-policy) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Detailed Hall of Fame (finding + corrective-action narratives; good-faith non-vuln testing credited as Security Contributions); ack target ≤3 workdays, triage ≤7; high report volume; header-class findings exhausted, go deeper; take exact report email from live page.

- [**Achieva Credit Union**](https://www.achievacu.com/PDFs/AchievaCU-Vulnerability-Disclosure-Policy.pdf) · **Safe harbor:** Explicit · EN
  Florida credit union; scope = www.achievacu.com. Strict data-handling rules (stop testing when PII/PHI is encountered). No participant limit. Official intake link: https://www.achievacu.com/Home/VulnerabilityDisclosure.

- [**AmTrust Financial Services**](https://www.amtrustfinancial.com/CMSPages/GetFile.aspx?guid=959245bc-4e7b-8403-79f6468ec672) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Open to international researchers. Hall of Fame; test accounts only; confirm scope assets by email first. Note original GetFile.aspx URL returns 404; active PDF is under AmtrustFinancial/files/95/.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "AmTrust will not recommend or pursue legal action directly related to your research of the security vulnerability (verified on updated PDF amtrustfinancial.com/AmtrustFinancial/files/95/959245bc-4b85-4e7b-8403-79f6468ec672.pdf)."

  </details>

- [**Blackboard**](https://www.blackboard.com/trust-center/submit-a-vulnerability) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  EdTech/LMS vendor. Anonymous submissions accepted but no updates/recognition without contact details. Reproducible vulnerabilities with PoC only; scanner output rejected. No participant limit.

- [**Boeing**](https://www.boeing.com/vulnerabilitydisclosure) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Security Hall of Fame (6 entries, discretionary); ack ≤3 workdays; aerospace scope highly sensitive; passive findings only; verify full report email live; large-company backup.

- [**Booksy**](https://booksy.com/es-gb/p/security) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · EN
  Open to international researchers. Hall of Fame for impactful vulnerabilities; report via Intigriti; lacks program-level Safe harbour badge.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Intigriti program brief (app.intigriti.com/programs/booksy/booksyvdp/detail) lacks the 'Safe harbour for researchers is applied' badge and holds researchers liable for unauthorized disclosure of Confidential Information."

  </details>

- [**Cedars-Sinai**](https://hackerone.com/cedars-sinai) · **Safe harbor:** Partial · **Recognition:** Thank-you credit · EN
  Open to international researchers. HackerOne profile credit only; first response 1 day / triage 2 days; Indonesia eligible (only sanctioned countries excluded); health data; minimal PoC, never access real patient data; read exact safe-harbor text live.

- [**Cigna Healthcare**](https://www.cigna.com/legal/members/responsible-vulnerability-disclosure) · **Safe harbor:** None · EN
  Health insurer; only applications built by Cigna and affiliates are in scope; PGP key published; acknowledgement within 7 business days. No participant limit.

- [**CommonSpirit Health**](https://www.commonspirit.org/legal-and-privacy-notices/responsible-disclosure-program-policy) · **Safe harbor:** None · EN
  Non-profit Catholic health system; acknowledgement within 5 business days; strict PHI handling (stop research and delete data if patient data is encountered). No participant limit.

- [**CourseWise**](https://coursewise.pages.dev/legal/responsible-disclosure/) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Letter · **Reward:** Swag / points · EN
  Hall of Fame plus swag and written commendation letter; FERPA education data considerations apply.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Good faith research conducted under this policy is authorized."

  </details>

- [**Crestline Federal Credit Union**](https://www.crestlinefcun.com/report-a-vulnerability) · **Safe harbor:** None · **Reward:** Discretionary reward · EN
  Small US credit union. Report must be complete and confidential; no DoS or data disruption. No participant limit.

- [**GIVE→ALIGN**](https://www.givealign.com/security/vdp) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Hall of Fame fully discretionary, explicitly not guaranteed (currently empty); ack 3 workdays; negotiate written recognition upfront; ⚠️ donor/payment-ledger data; proof-minimal only.

- [**Guardian Life**](https://www.guardianlife.com/.well-known/security-vulnerability-reporting-process.txt) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Public recognition if mutually agreed (negotiate on acceptance); ack ≤5 workdays; reports welcome from everyone; unauthenticated surface realistic for foreign researchers.

- [**Instructure / Canvas**](https://www.instructure.com/trust-center/vulnerability-disclosure) · `security@instructure.com` · **Safe harbor:** None · **Reward:** Paid bounty (Bugcrowd bug bounty; amounts not verified here) · EN
  LMS vendor behind Canvas. Researchers must email security@instructure.com with their Bugcrowd username to be added to the research team. Secondary paid target; payout requires Bugcrowd account and tax/payment details (payout abroad may apply). No participant limit stated.

- [**LMCU - Lake Michigan Credit Union**](https://www.lmcu.org/learn/security-center/responsible-disclosure/) · **Safe harbor:** Partial · **Recognition:** Leaderboard · EN
  Open to international researchers. HackerOne reputation only; public disclosure may be refused; limited public credit; read the binding HackerOne safe-harbor text live before active testing.

- [**Mayo Clinic**](https://www.mayoclinic.org/about-this-site/coordinated-vulnerability-disclosure) · **Safe harbor:** Partial · EN
  Large US hospital system; scope = any Mayo-owned application, website, subdomain, software or device. Automated scanner output, best-practice reports and DoS are out of scope. 90-day-style coordinated disclosure before publication. No participant limit.

- [**PG&E (Pacific Gas and Electric Company) Vulnerability Disclosure Policy**](https://www.pge.com/en/about/company-information/vulnerability-disclosure-policy.html) · **Safe harbor:** Explicit · EN
  Investor-owned utility. Scope: pge.com plus guide.pge.com, recreation.pge.com, esft.pge.com, lyncdiscover.pge.com, safetyactioncenter.pge.com, wbt.firstresponder.pge.com and *.pge.com. Good-faith compliance means the research is authorized and PG&E will not recommend legal action. No payment expectation; the submitter waives future pay claims. No recognition program is visible in the policy. Do not test vendor systems without the vendor's authorization.

- [**PJM Interconnection Vulnerability Disclosure Policy**](https://www.pjm.com/VDP/securityVDP-policy.pdf) · **Safe harbor:** Explicit · EN
  Regional transmission organization for the bulk power system. Scope: publicly accessible PJM systems, including www.pjm.com, dataviewer.pjm.com, dataminer2.pjm.com, accountmanager.pjm.com, bboard.pjm.com, gaspipe.pjm.com, powermeter.pjm.com, capacityexchange.pjm.com. Good-faith research is authorized under the CFAA; PJM will not recommend or pursue legal action. 180-day disclosure embargo; acknowledgement within five business days; researchers can be publicly recognized on request. No payment.

- [**Rogue Credit Union**](https://www.roguecu.org/.well-known/security.txt) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Open to international researchers. Hall of Fame; unauthenticated scope only; online banking out of scope.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Compliance with this policy is considered authorized conduct."

  </details>

- [**Seenra**](https://seenra.com/trust) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · **Reward:** Swag / points · EN
  HoF + swag (no names yet); confirm asset scope first.

- [**SkillMonster**](https://skillmonster.us/security) · **Safe harbor:** None · **Recognition:** Hall of Fame · EN
  Hall of Fame only for significant findings; ⚠️ COPPA/child data; passive findings only until written safe harbor confirmed; low priority.

- [**SproutReady**](https://www.sproutready.org/trust/vulnerability-disclosure) · **Safe harbor:** Partial · EN
  No HoF mentioned; K-12 edtech vendor; good-faith reports "will not be pursued", ack ≤3 workdays; student data caution.

## Universities & institutions (8)

- [**Drexel University**](https://drexel.edu/it/security/services-processes/bug-bounty/) · **Safe harbor:** None · **Recognition:** Hall of Fame, Letter · EN
  CISO letter + HoF for validated high-risk findings; XSS/clickjacking no longer credited.

- [**Library of Congress**](https://www.loc.gov/legal/security-copyright-and-privacy/vulnerability-disclosure-program/) · **Safe harbor:** Explicit · EN
  Scope = *.loc.gov and many related .gov properties (Congress.gov, Copyright.gov, etc.); bioguide.congress.gov excluded; 90-day coordination; receipt confirmed within one business day. No participant limit.

- [**Seton Hall University**](https://www.shu.edu/university-relations/disclosure-guidelines.html) · **Safe harbor:** None · EN
  Open to international researchers. External researchers explicitly covered.

- [**Smithsonian Institution**](https://www.si.edu/vulnerability-disclosure-policy) · **Safe harbor:** Explicit · EN
  Scope *.si.edu; report within 72 hours of discovery; 100-day disclosure wait; anonymous reports accepted; acknowledgement within 5 business days. No participant limit.

- [**Stanford University**](https://hackerone.com/stanford-university) · **Safe harbor:** Explicit · EN
  VDP now without reward.

- [**University of Illinois**](https://www.techservices.illinois.edu/cybersecurity/cybersecurity-vulnerability-disclosure/) · **Safe harbor:** None · **Recognition:** Thank-you credit · EN
  Proven external public credit; stop after first finding.

- [**University of Nebraska Vulnerability Disclosure Program**](https://nebraska.edu/offices/information-technology-services/vulnerability-disclosure-program/) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Swag · EN
  Scope *.nebraska.edu, *.unk.edu, *.unl.edu, *.unomaha.edu; vendor-hosted platforms excluded unless a University-specific misconfiguration is shown. Good-faith research is authorized and the university will not recommend or pursue legal action; it will make the authorization known if a third party sues. Anonymous reports accepted; acknowledgement within 3 business days; Hall of Fame updated within 10 business days of acknowledgement. No monetary rewards; digital badges. Medical data/services prohibited.

- [**UT Austin**](https://security.utexas.edu/hall-of-fame) · **Safe harbor:** Unknown · **Recognition:** Hall of Fame · EN
  Very active Hall of Fame since 2021; contact security before testing.

## Passive reporting channels (17)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Brevard County Supervisor of Elections**](https://votebrevard.gov/.well-known/security.txt) (EN) - Open to international researchers. votebrevard.gov security.txt; election systems, passive findings only.
- [**Champaign County**](https://champaigncountyil.gov/.well-known/security.txt) (EN) - Open to international researchers. champaigncountyil.gov security.txt; read live before use.
- [**Douglas County**](https://douglascountyor.gov/.well-known/security.txt) (EN) - Open to international researchers. douglascountyor.gov security.txt; read live before use.
- [**Duke University**](https://security.duke.edu/policies/responsible-disclosure/) (EN) - Written permission required for scanning.
- [**ElementK12**](https://www.elementk12.com/security) (`security@elementk12.com`, EN) - Permission-first; passive findings only; K-12 edtech vendor.
- [**Georgia Tech**](https://policylibrary.gatech.edu/book/export/html/1939) (EN) - Permission first.
- [**Humble, Texas**](https://www.cityofhumbletx.gov/report-a-security-vulnerability/) (EN) - Open to international researchers. Passive reporting channel without explicit testing authorization.
- [**Ironwood**](https://ironwoodmi.gov/.well-known/security.txt) (`ironwood@ironwoodmi.gov`, EN) - Open to international researchers. ironwoodmi.gov security.txt; read live before use.
- [**North Carolina statewide VDP standard**](https://it.nc.gov/documents/digital-accessibility-usability-standard/open) (EN) - Open to international researchers. 2025 standard requires every state agency to run a VDP that will not pursue legal action for good-faith compliance; find and confirm the target agency's own disclosure first (permission-first)
- [**Ocean County Board of Social Services**](https://ocbssnj.gov/.well-known/security.txt) (`domainsecurity@ocbssnj.gov`, EN) - Open to international researchers. ocbssnj.gov security.txt; sensitive social-services data, passive findings only.
- [**Pierce**](https://piercecolo.gov/.well-known/security.txt) (EN) - Open to international researchers. piercecolo.gov security.txt; read live before use.
- [**Sonoma County, California**](https://sonomacounty.gov/administrative-support-and-fiscal-services/information-systems/divisions/innovation-services-and-special-project/cybersecurity) (EN) - Open to international researchers. security.txt channel (partially verified; confirm live)
- [**Stutsman County**](https://stutsmancounty.gov/.well-known/security.txt) (EN) - Open to international researchers. stutsmancounty.gov security.txt; read Contact/Expires/Policy live before use.
- [**Town of Islip**](https://islipny.gov/.well-known/security.txt) (EN) - Open to international researchers. islipny.gov security.txt; read live before use.
- [**TxDMV**](https://www.txdmv.gov/about-us) (EN) - Open to international researchers. Open the live page in a browser to obtain the Security Office email.
- [**UNLV**](http://it.unlv.edu/cybersecurity/vulnerability-disclosure) (EN) - ⚠️ Testing prohibited; passive/incidental findings only; active scanning or pentesting banned.
- [**Zero Waste Sonoma**](https://zerowastesonoma.gov/.well-known/security.txt) (EN) - Open to international researchers. zerowastesonoma.gov security.txt; check scope overlap with the existing Sonoma County entry.

---
*Auto-generated from [`data/`](../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../CONTRIBUTING.md) to suggest updates.*
