# Global & Multi-Country Programs

[Back to Home](../../README.md) · [Guide](../../GUIDE.md)

**111 active VDPs/bounties** · **8 passive channels** · [National government (1)](#national-government-1) · [Companies & platforms (110)](#companies--platforms-110) · [Passive reporting channels (8)](#passive-reporting-channels-8)

## Legal Context

> [!NOTE]
> - **Balkans and Eastern Europe:** Countries across Eastern Europe and the Balkans party to the Budapest Convention criminalize unauthorized computer access and typically lack specific ethical hacking safe harbor legislation. ([Primary source](https://www.coe.int/en/web/cybercrime/the-budapest-convention), checked 2026-12-08)
> - **San Marino:** San Marino penalizes unauthorized access to protected systems under Article 182-bis and lacks an established public vulnerability disclosure framework. ([Primary source](https://www.consigliograndeegenerale.sm/on-line/documento17134228.html), checked 2026-12-08)
> - **Tajikistan:** Tajikistan criminalizes illegal access to computer systems under Article 298 of the Criminal Code and lacks published public vulnerability disclosure programs or official researcher channels. ([Primary source](https://www.coe.int/en/web/octopus/-/tajikist-1), checked 2026-12-08)
> - **Global:** Corporate vulnerability disclosure safe harbor terms do not override national cybercrime legislation outside the defined scope of a program. ([Primary source](https://nacta.gov.pk/wp-content/uploads/2017/08/Prevention-of-Electronic-Crimes-Act-2016.pdf), checked 2026-12-08)
> - **Cuba Targets:** National legal frameworks categorize unauthorized scanning and testing as security incidents carrying high risk. ([Primary source](https://www.gacetaoficial.gob.cu/es/resolucion-105-de-2021-de-ministerio-de-comunicaciones), checked 2026-12-08)
> - **Puerto Rico Targets:** United States federal computer crime statutes apply in the absence of public VDP frameworks. ([Primary source](https://uscode.house.gov/us/usc/t18/s1030/), checked 2026-12-08)
> - **Guatemala Targets:** National legislation protects security research only when predefined by formal written contract or legal convenio. ([Primary source](https://www.congreso.gob.gt/noticias_congreso/17514/2026/4), checked 2026-12-08)
> - **CERT.ao:** CERT.ao operates under Angola's National Cybersecurity Centre framework established by Presidential Decree 263/25, governing authorized incident reporting. ([Primary source](https://lex.ao/docs/presidente-da-republica/2025/decreto-presidencial-n-o-263-25-de-10-de-dezembro/), checked 2026-12-08)

## National government (1)

- [**European Commission VDP**](https://commission.europa.eu/legal-notice/vulnerability-disclosure-policy_en) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN/EU
  Open to international researchers. Finder credit by agreement; very broad scope.

## Companies & platforms (110)

- [**Adobe**](https://www.adobe.com/trust/security/bug-bounty.html) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · **Reward:** Paid bounty (bug bounty via Intigriti; ranges by severity/tier on program page) · EN
  Scope includes Adobe Commerce, Express, Stock, Acrobat Web, Firefly, ColdFusion, Lightroom Web, Photoshop Web. Email PGP submissions accepted. Very high competition. HQ: United States.

- [**Airbnb**](https://hackerone.com/airbnb) · **Safe harbor:** Partial · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty ($249-$250 low; $1,000-$5,000 medium; $10,000-$17,999 high; $18,000-$25,000 critical) · EN
  ~2h first response, <1d triage; very fast. Signal requirement 1.0. High competition. HQ: United States.

- [**Alibaba Security Response Center (ASRC)**](https://asrc.alibaba.com/) · `security@service.alibaba.com` · **Safe harbor:** Partial · **Recognition:** Hall of Fame · **Reward:** Discretionary reward · ZH/EN
  Covers Alibaba Group products; contact security@service.alibaba.com; very high competition. HQ: China (Hangzhou)

- [**Amazon Web Services (AWS VDP)**](https://aws.amazon.com/security/vulnerability-reporting/) · `aws-security@amazon.com` · **Safe harbor:** Partial · **Recognition:** CVE credit, Hall of Fame, Thank-you credit · EN
  AWS cloud services + AWS OSS; out-of-platform reports via aws-security@amazon.com (PGP). Amazon CNA issues CVEs. Pen-testing of AWS services allowed under separate policy. HQ: United States.

- [**APNIC**](https://www.apnic.net/community/security/apnic-vulnerability-reporting-program/) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Open to international researchers. Public "Thank you" section; registry surface; no registry data in PoCs.

- [**Apple (Apple Security Bounty)**](https://security.apple.com/bounty/) · **Safe harbor:** Explicit · **Recognition:** CVE credit, Hall of Fame, Thank-you credit · **Reward:** Paid bounty (up to $2,000,000 for exploit chains; over $5M with bonuses) · EN
  Categories for remote attacks, wireless proximity, physical access, app sandbox escape; Target Flags speed up confirmation. Very high barrier (deep Apple-platform expertise). HQ: United States.

- [**AT&T Bug Bounty**](https://hackerone.com/att) · **Safe harbor:** Partial · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (pay-per-vulnerability model; amounts not captured in fetched excerpt) · EN
  Websites, exposed APIs, mobile apps and devices; exclusions include SupplierGateway, Xandr, DIRECTV Latin America, WarnerMedia/HBO assets. HQ: United States (Dallas)

- [**Atlassian**](https://bugcrowd.com/atlassian) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · **Reward:** Paid bounty (avg payout $1,582.75 in last 3 months; 3,385 vulnerabilities rewarded) · EN
  Ongoing since Nov 2023; scope rating 4/4; 75% validated/rejected within ~2 months. Very high competition. HQ: Australia (Sydney)

- [**Baidu Security Response Center (BSRC)**](https://bsrc.baidu.com/) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · **Reward:** Discretionary reward · ZH/EN
  Collects vulnerabilities across Baidu product lines; community ranking by contribution. HQ: China (Beijing)

- [**Booking.com**](https://hackerone.com/bookingcom) · **Safe harbor:** Partial · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (avg $150 low; higher tiers not captured) · EN
  Managed by H1; near-zero first-response time, ~3.5d triage. High competition. HQ: Netherlands (Amsterdam)

- [**BookStack**](https://codeberg.org/bookstack/bookstack/releases) · **Safe harbor:** Partial · **Recognition:** Thank-you credit · EN
  Name and link in every security release; monthly security releases.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Test locally on own instances."

  </details>

- [**Bug Circuit**](http://bugcircuit.com/legal/disclosure) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN · *(Needs live check)*
  Public acknowledgements; ack ≤3 workdays, triage ≤10 workdays; explicitly no bounty; working PoC required; own systems only, not clients; base country to verify.

- [**ByteDance Security Response Center (ByteSRC)**](https://src.bytedance.com/) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · **Reward:** Paid bounty (SRC bounty table; e.g. severe high-coefficient ¥50,000, event range ¥30-¥100,000) · ZH/EN
  Security-report handling rules V6.0; AI-generated-report specification published; some business scopes excluded. Very high competition. HQ: China (Beijing)

- [**Cengage VDP**](https://bugcrowd.com/engagements/cengage-vdp) · **Safe harbor:** Unknown · **Recognition:** Hall of Fame · EN · *(Needs live check)*
  Open to international researchers. Bugcrowd VDP; brief requires login for direct verification of Safe Harbor status.

- [**Cisco**](https://sec.cloudapps.cisco.com/security/center/resources/cisco_bug_bounty_faq.html) · **Safe harbor:** Partial · **Recognition:** CVE credit, Thank-you credit · **Reward:** Discretionary reward · EN
  VDP plus optional bounty programs; some bounty engagements are private/invite-only. High competition. HQ: United States (San Jose)

- [**Cloudflare**](https://hackerone.com/cloudflare) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (avg $179 low / $476 medium / $1,254 high; critical average not captured) · EN
  Open scope (rewards all owned assets based on impact, even if not listed); ~11h first response. High competition. HQ: United States.

- [**Coinbase**](https://hackerone.com/coinbase) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (Bounty Policy; amounts not captured in fetched excerpt) · EN
  Major crypto exchange; managed by H1; top response efficiency. High competition. HQ: United States.

- [**Deedster**](https://deedster.com/security/) · **Safe harbor:** Explicit · EN
  Request written credit in first report; disclosure after 60 days; own test accounts only.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Deedster extends Safe Harbor to security research conducted in accordance with this policy."

  </details>

- [**Dell Technologies (Application Bug Bounty)**](https://bugcrowd.com/engagements/dell-com) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · **Reward:** Paid bounty (avg payout $1,105.71 in last 3 months; 3,409 vulnerabilities rewarded) · EN
  Started Jul 2019; limited to in-scope dell.com and delltechnologies.com pages; scope rating 2/4; 75% validated/rejected within ~2 months. HQ: United States (Round Rock)

- [**Delta Air Lines Vulnerability Disclosure Guidelines**](https://www.delta.com/us/en/legal/vulnerability-disclosure-guidelines) · **Safe harbor:** Partial · EN
  Delta Assets include website and mobile app; disclosure process outlined in the guidelines. HQ: United States (Atlanta)

- [**Deutsche Telekom Bug Bounty**](https://www.telekom.com/en/about-us/data-privacy-and-security/hacking-and-testing/bug-bounty) · **Safe harbor:** Partial · **Reward:** Paid bounty (P1 €5,000 / P2 €2,000 / P3 €1,000; private program has higher rewards) · EN
  Scope *.telekom.de, *.telekom.net, *.telekom.com, *.t-systems.com, *.open-telekom-cloud.com and OTC endpoints; T-Mobile US runs separately; PHP RCE CVEs excluded. HQ: Germany (Bonn)

- [**DHIS2**](https://dhis2.org/trust/vulnerability-policy/) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · EN
  Open-source health information system (HISP/University of Oslo). 10-working-day response aim. Scope: own private instances, open-source software, dhis2.org and apps.dhis2.org. Say YES/NO to accreditation. No participant limit.

- [**Dolibarr ERP CRM**](https://raw.githubusercontent.com/frederic34/dolibarr/develop/SECURITY.md) · **Safe harbor:** Partial · **Recognition:** CVE credit · EN/FR · *(Needs live check)*
  Commit-message credit possible without guarantee; researchers free to publish own CVE; ⚠️ bot reports get no credit/no answer; one vuln type per report; high volume (39 CVEs in 2026)

- [**DP World**](https://www.dpworld.com/en/vulnerability-disclosure-policy) · **Safe harbor:** None · EN
  Global port/terminal operator. Scope includes www.dpworld.com, *.dpwssa.com, *.imperial.co.za, *.imperiallogistics.com, *.parcelninja.com, *.mediqlive.co.za. No participant limit. Research only on listed assets. Official intake link: https://vdp.dpworld.com/.

- [**EU4UA**](https://www.eu4ua.org/en/responsible-disclosure-policy) · **Safe harbor:** None · EN
  Association helping Ukrainian refugees and hosts. Scope = all eu4ua.org assets except third-party ones. Requires `X-Bug-Hunter:` header and source IP in reports; delete PII after disclosure. No participant limit.

- [**EUROCONTROL (Europe)**](https://bugcrowd.com/engagements/eurocontrol-vdpc) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN/FR
  Gratitude only, no Hall of Fame promised; Bugcrowd; test systems only, never active test operational aviation.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Bugcrowd platform safe harbor terms apply."

  </details>

- [**European Broadcasting Union / EBU (Europe)**](https://www.ebu.ch/files/live/sites/ebu/files/About/EBU-Responsible_Vulnerability_Disclosure.pdf) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN · *(Needs live check)*
  Hall of Fame (usually requires actual critical impact); policy v1.1 Oct 2020; confirm program/HoF still active; max 2-3 records to prove IDOR/enumeration.

- [**Frappe / ERPNext**](https://frappe.io/security) · **Safe harbor:** Partial · **Recognition:** Thank-you credit · EN
  GitHub username credit in GHSA after fix; confirmation within 10 to 15 days.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Own test accounts and local bench testing only."

  </details>

- [**Gitea**](https://github.com/go-gitea/gitea/blob/main/SECURITY.md) · **Safe harbor:** None · **Recognition:** CVE credit, Thank-you credit · EN
  Self-hosted Git service. Only the latest major release and main branch are supported; one advisory per issue. No participant limit. Additional official link: (advisories: https://about.gitea.com/security)

- [**GitHub**](https://hackerone.com/github) · **Safe harbor:** Partial · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (avg $751 low / $4,208 medium / $7,917 high; critical average n/a) · EN
  Signal requirement 3.0 (steep); ~1 week first response, months to bounty. High competition. HQ: United States.

- [**GitLab**](https://hackerone.com/gitlab) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (avg $602 low / $1,385 medium / $10,589 high / $31,892 critical) · EN
  ~1h first response; managed by H1; includes GitLab products and services. All-remote company, HQ: United States.

- [**Gojek (GoTo Group)**](https://hackerone.com/gojek) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (Tier 1 assets: Low 00-300, Medium 00-1,500, High ,500-3,000, Critical ,000-5,000. Tier 2 assets: Low 0-150, Medium 50-500, High 00-1,000, Critical ,000-2,000.) · EN
  Public HackerOne bug bounty with explicit safe harbor. Operates in Indonesia, Singapore, Vietnam, and Thailand; an Indonesian phone number is needed for transfers. Testing traffic must carry the X-HackerOne-Research header. No swag, no pre-configured test accounts.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Any activities in relation to your participation in this program conducted in a manner with full submission and compliance with this Policy Page will be considered authorized conduct and we will not initiate or suggest legal action against you."

  </details>

- [**Google (Bug Hunters / VRP)**](https://bughunters.google.com/) · **Safe harbor:** Explicit · **Recognition:** CVE credit, Hall of Fame, Thank-you credit · **Reward:** Paid bounty (Google VRP; amounts by severity/product with bonus multipliers; Android and Chrome have dedicated reward schedules) · EN
  Google & Alphabet VRP covers most Google products; separate Android, Chrome, and open-source VRPs; patch-rewards for OSS. Very high competition (global leaderboard). HQ: United States. Payout via Bug Hunters portal.

- [**Grab**](https://hackerone.com/grab) · **Safe harbor:** Partial · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (Bounty Policy; amounts not captured in fetched excerpt) · EN
  ~4h first response, ~4d triage; Signal requirement 1.0; ride-hailing, delivery, payments. High competition. HQ: Singapore.

- [**Grafana Labs VDP**](https://app.intigriti.com/programs/grafanalabs/grafanalabsvdp/detail) · **Safe harbor:** None · **Recognition:** CVE credit, Hall of Fame · EN · *(Needs live check)*
  Open to international researchers. Security HoF + CVE; strong reports unlock VIP paid-program invites.

- [**Hanseong Revival Press**](https://www.hanseongrevival.org/p/hall-of-fame.html) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN · *(Needs live check)*
  Hall of Fame empty ("No honourees listed"); ack ≤7 workdays; narrow surface (own site + Blogger blog config only; Blogger platform flaws go to Google); low prestige, easy first credit; take exact emails from live page.

- [**HealthUnlocked**](https://support.healthunlocked.com/article/151-security) · **Safe harbor:** None · **Recognition:** Hall of Fame · EN · *(Needs live check)*
  Security Hall of Fame (~40 names); working PoC with concrete impact required (scanner/enumeration/header-only rejected); ⚠️ patient-community data; own test accounts only; confirm safe harbor in writing first.

- [**Home Assistant**](https://www.home-assistant.io/security) · **Safe harbor:** None · EN
  Smart-home platform. Do not open public issues. 7-day response aim; volunteer-run. No participant limit.

- [**HP (Coordinated Vulnerability Disclosure)**](https://enable.hp.com/potentialsecurityvulnerability-report) · **Safe harbor:** Partial · EN
  HP commits to acknowledge within two business days and to give status updates; coordinated disclosure. HQ: United States (Palo Alto)

- [**IBM**](https://hackerone.com/ibm) · **Safe harbor:** Explicit · **Recognition:** CVE credit, Thank-you credit · EN
  PSIRT handles products, offerings, services, websites; aims to respond within 7 business days; ~5,500 reports resolved since Sep 2018. Anonymous reporting form available. HQ: United States.

- [**IDCDC - Iranian Diaspora Cooperation & Development Council (Iranian diaspora)**](https://iranians.global/vulnerability-disclosure/) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN/FR · *(Needs live check)*
  Thanks-page naming after fix; ack ≤5 workdays, coordinated 90-day disclosure; diaspora org, not the Iranian state; ⚠️ registration jurisdiction unverified; confirm it sits outside Iran before any contact.

- [**Immich**](https://github.com/immich-app/immich/security/advisories/new) · **Safe harbor:** Partial · **Recognition:** Thank-you credit · EN
  GHSA reporter credit proven; strict LLM rules; self confirm on fresh instance.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Test on fresh local instance only."

  </details>

- [**Intel**](https://app.intigriti.com/programs/intel/intelvulnerabilitydisclosureprogram/detail) · **Safe harbor:** Partial · **Recognition:** CVE credit, Thank-you credit · EN
  CPUs, server products, wireless, Ethernet, memory/storage, chipsets, graphics, cloud services; all reports must go through Intigriti; testing resources self-supplied. HQ: United States.

- [**Jellyfin**](https://github.com/jellyfin/jellyfin-desktop/security) · **Safe harbor:** Partial · **Recognition:** CVE credit · EN · *(Needs live check)*
  GHSA credit proven, explicitly no bounty; ⚠️ AI/automated reports rejected; validate and write fully manually; confirm full policy details directly in a browser before testing.

- [**KDCDC - Kurdish Diaspora Cooperation & Development Council (Kurdish diaspora)**](https://kurds.global/legal/security/) · `legal@kurds.global` · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN · *(Needs live check)*
  Reporter credit + numbered-reference ack; diaspora organization in formation; not the KRG; no reward; verify legitimacy before investing effort; no exploit code/PII in first email (legal@kurds.global)

- [**Klarna**](https://hackerone.com/klarna) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (Bounty Policy; amounts not captured in fetched excerpt) · EN
  ~2h first response; Signal requirement 2.0. High competition. HQ: Sweden (Stockholm)

- [**LATAM Airlines**](https://hackerone.com/latamairlines) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Open to international researchers. Weak contractual recognition (HackerOne thanks in practice); first response 2 days.

- [**Lenovo (PSIRT Vulnerability Disclosure Policy)**](https://support.lenovo.com/us/en/product_security/ps500354-vulnerability-disclosure-policy) · **Safe harbor:** Explicit · EN
  Coordinated vulnerability disclosure; good-faith non-commercial testing authorized under the policy. HQ: China (Beijing) / United States (Morrisville)

- [**Liferay VDP**](https://app.intigriti.com/programs/liferay/liferay-vdp/detail) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Open to international researchers. HoF for first valid reports; path to paid DXP program.

- [**LimeSurvey**](https://bugs.limesurvey.org) · **Safe harbor:** Partial · **Recognition:** CVE credit · EN · *(Needs live check)*
  Public advisory after fix; researchers may publish own CVE with vendor technical support; ack ≤48h; 90-day CVD.

- [**LinkedIn**](https://hackerone.com/linkedin) · **Safe harbor:** Partial · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty ($250-$500 low; $500-$2,500 medium; $2,500-$5,000 high; $5,000-$15,000 critical) · EN
  ~3h first response; Signal 1.0. Owned by Microsoft. High competition. HQ: United States.

- [**Lufthansa**](https://hackerone.com/lufthansa) · **Safe harbor:** Partial · **Reward:** Discretionary reward · EN · *(Needs live check)*
  H1 page lists www.worldshop.eu and www.pre-flight-shopping.com and says there are no known reporting guidelines; Lufthansa Group was an early European airline bug-bounty adopter. HQ: Germany (Cologne/Frankfurt)

- [**MarketMind AI**](https://marketmindai.cloud/security/vdp) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · **Reward:** Swag / points · EN
  Hall of Fame credit and swag for accepted reports; acknowledgment within 48 hours.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We will not pursue legal action against security researchers who comply with our policy."

  </details>

- [**Mastercard Public Bug Bounty**](https://bugcrowd.com/engagements/mastercard) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · **Reward:** Paid bounty (avg payout $233.86 in last 3 months; 1,335 vulnerabilities rewarded) · EN
  Started Aug 2016; 75% validated/rejected within 17 days; scope rating 3/4. Good responsiveness, modest average payout. HQ: United States (Purchase)

- [**Mastodon**](https://github.com/mastodon/mastodon/security/policy) · **Safe harbor:** None · EN
  Decentralized social network; scope is the code distributed via the main repository, not individual installations. Supported versions listed (5.0/4.7/4.6/4.5). No participant limit.

- [**MercadoLibre**](https://hackerone.com/mercadolibre) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (Bounty Policy; fast payment within 1 month; amounts not captured) · EN
  Managed by H1; ~1h first response; fast-payment badge. High competition. HQ: Argentina (Buenos Aires)

- [**Meta (Meta Bug Bounty)**](https://bugbounty.meta.com/) · **Safe harbor:** Explicit · **Recognition:** CVE credit, Hall of Fame, Thank-you credit · **Reward:** Paid bounty (maximums per category up to $300,000; Hacker Plus bonuses up to 30%) · EN
  Covers Facebook, Instagram, WhatsApp, Messenger, Quest/Reality Labs and more; $8M+ paid to date per program page. High competition. HQ: United States.

- [**Microsoft (MSRC Bounty)**](https://www.microsoft.com/en-us/msrc/bounty) · **Safe harbor:** Explicit · **Recognition:** CVE credit, Hall of Fame, Thank-you credit · **Reward:** Paid bounty (per-program awards; each Microsoft bounty page lists its own amount ranges) · EN
  Many sub-programs with their own rules and ranges; coordinated disclosure required. Heavy competition from professional researchers. HQ: United States.

- [**Moodle HQ**](https://moodle.org/mod/page/view.php?id=8722&lang=br) · **Safe harbor:** Explicit · **Recognition:** CVE credit · EN
  Open to international researchers. First reporter always credited on CVE publication; test only on a local/test instance (credit to vendor)

- [**Mozilla**](https://www.mozilla.org/en-US/security/bug-bounty/) · **Safe harbor:** Partial · **Recognition:** CVE credit, Thank-you credit · **Reward:** Paid bounty (category-based bounty amounts listed on the program page) · EN
  Firefox, Thunderbird, web services; duplicates within 48h split bounty; internal-report rules apply. HQ: United States.

- [**MTN Group (pan-African, HackerOne)**](https://hackerone.com/mtn_group/updates) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · EN · *(Needs live check)*
  Open to international researchers. Hall of Fame attribution; recognition-only by default, response 5 workdays; ⚠️ automated scanning software banned; manual testing only; re-read live HackerOne policy.

- [**Netflix**](https://hackerone.com/netflix) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty ($300-$600 low, $600-$2,000 medium, $2,000-$5,000 high, $5,000-$25,000 critical on primary targets) · EN
  Primary targets = netflix.com user experience, mobile apps, corporate assets. ~1h first response, ~4d triage, ~1w bounty. Signal requirement 0.0. Award-winning fast triage; competition high but response excellent. HQ: United States.

- [**North Sea Port**](https://www.northseaport.com/en/responsible-disclosure) · **Safe harbor:** Explicit · EN
  Port operator spanning Terneuzen (NL) and Ghent (BE); 7-business-day response promise; no participant limit or country restriction stated; no AI rules mentioned. Low-competition infrastructure target.

- [**Nutro Cloud**](https://www.nutro.cloud/security-hall-of-fame) · **Safe harbor:** Explicit · **Recognition:** CVE credit, Hall of Fame · **Reward:** Swag / points · EN · *(Needs live check)*
  Hall of Fame (4 researchers/6 reports) + hosting credit up to Enterprise + CVE-submission recognition; tiered SLA claimed (Critical ack 24h); unproven, verify live incl. HoF name display; mass scanning banned.

- [**NVIDIA**](https://www.nvidia.com/en-us/product-security/report-vulnerability/) · **Safe harbor:** Partial · **Recognition:** CVE credit, Thank-you credit · EN · *(Needs live check)*
  Also accepts AI model/dataset concerns (prompt injection, data poisoning). Mellanox via separate form. Discrepancy between VDP page and FAQ should be checked. HQ: United States.

- [**OBS Studio / OBS Project**](https://github.com/obsproject/obs-studio/security) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Streaming/recording software. 72-hour initial confirmation commitment; 120 days before public disclosure. No participant limit.

- [**OCCRP: Organized Crime and Corruption Reporting Project**](https://www.occrp.org/en/responsible-disclosure) · **Safe harbor:** None · EN
  Investigative-journalism network. Use the "bugbounty_" username prefix for evaluation accounts. Strict rules on sensitive data (do not retain), no social engineering/phishing/physical attacks; violators may be banned. No participant limit.

- [**One Acre Fund**](https://oneacrefund.org/security/vulnerability-disclosure) · **Safe harbor:** Explicit · EN · *(Needs live check)*
  Agricultural NGO serving smallholder farmers. Scope = *.oneacrefund.org; third-party SaaS/cloud excluded. No participant limit.

- [**Open Source POS**](https://raw.githubusercontent.com/opensourcepos/opensourcepos/master/SECURITY.md) · **Safe harbor:** None · **Recognition:** CVE credit · EN · *(Needs live check)*
  Open to international researchers. CVE/GHSA credit explicit; ~14-day resolution; audit locally.

- [**Oracle**](https://www.oracle.com/corporate/security-practices/assurance/vulnerability/reporting/) · **Safe harbor:** Partial · **Recognition:** CVE credit, Thank-you credit · EN
  Customers/partners report via My Oracle Support; others email Security Alerts; PGP encouraged; no advance individual notification. HQ: United States.

- [**Orange Cyberdefense Vulnerability Disclosure Policy**](https://www.orangecyberdefense.com/be/vulnerability-disclosure-policy) · `vulnerability@orangecyberdefense.com` · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Public VDP for Orange Cyberdefense Group domains (vulnerability@orangecyberdefense.com; PGP available); *.orange.com and *.orange-business.com are out of scope. Policy commits to not pursuing legal action against good-faith researchers who follow its principles, acknowledges reports within 5 business days, and publicly recognizes contributions on request after fixes. No reward program. Distinct from the Orange CERT-CC incident channel and from Orange France's private YesWeHack bounty.

- [**PayPal**](https://hackerone.com/paypal) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (avg $604 low / $2,922 medium / $8,377 high; critical average not captured) · EN
  Brands in scope: PayPal, Venmo, Xoom, Braintree, Hyperwallet, Swift Financial/LoanBuilder. Target first response 2 business days, bounty 15-30 days. AI/ML products in scope. HQ: United States.

- [**Plausible Analytics**](https://plausible.io) · **Safe harbor:** Explicit · EN
  Public disclosure banned without permission; minimal public credit.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Any activities conducted in a manner consistent with this policy will be considered authorized conduct and we will not initiate legal action against you (plausible.io/vulnerability-disclosure-program)."

  </details>

- [**Protectstar**](https://www.protectstar.com/en/security) · **Safe harbor:** Explicit · **Recognition:** CVE credit, Hall of Fame · EN · *(Needs live check)*
  Hall of Fame + CVE-coordination review for product vulns; narrow initial scope (public web); get written scope confirmation for apps/APIs; response within a few workdays.

- [**Qantas Group VDP**](https://www.qantas.com/.well-known/security.txt) · `qantas-vdp-ess@submit.bugcrowd.com` · **Safe harbor:** Partial · EN
  Submit via qantas-vdp-ess@submit.bugcrowd.com; Bugcrowd account encouraged; strict prohibited-activity list. HQ: Australia (Sydney)

- [**Revive Adserver**](https://hackerone.com/revive_adserver/thanks) · **Safe harbor:** Partial · **Recognition:** Thank-you credit · EN
  HackerOne; CVE and advisory with named credit; high competition.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Source code scope; test locally without attacking third party instances."

  </details>

- [**Rocket.Chat**](https://developer.rocket.chat/docs/responsible-disclosure-policy) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · **Reward:** Swag / points · EN
  WhiteHat Hall of Fame and swag for high or critical; first response within 24 hours.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Own local install only; Community server testing banned."

  </details>

- [**Rynoh**](https://rynoh.com/responsible-disclosure/) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN · *(Needs live check)*
  Hall of Fame empty ("Be the first!"); niche real-estate closing SaaS; open the policy page directly in a browser to verify terms before reporting.

- [**Salesforce**](https://hackerone.com/salesforce) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Discretionary reward · EN
  Test on trial/Developer Edition where available; use demo accounts. High competition. HQ: United States.

- [**Samsung Mobile Security Rewards Program**](https://security.samsungmobile.com/rewardsProgram.smsb) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · **Reward:** Paid bounty (Samsung Mobile Security Rewards; amounts on program page) · EN
  Smartphones, tablets, wearables, PCs, services and apps; eligibility rules apply. Very high competition. HQ: South Korea (Suwon)

- [**SAP (Security Issue Management)**](https://www.sap.com/about/trust-center/security/incident-management.html) · **Safe harbor:** Partial · EN
  Customers report via support; non-customers can report vulnerabilities in SAP products and SAP-owned domains; monthly security patches. HQ: Germany (Walldorf)

- [**Sardine VDP**](https://bugcrowd.com/engagements/sardine-vdp-ess) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Open to international researchers. Bugcrowd HoF; strict PoC standards.

- [**SAS - Scandinavian Airlines**](https://www.sasgroup.net/contact/vulnerability-disclosure-policy/) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Discretionary private recognition; automated scanner output out of scope.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Good faith research consistent with policy is considered authorized."

  </details>

- [**Shopify**](https://hackerone.com/shopify) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (avg $605 low / $3,956 medium / $24,100 high / $134,797 critical) · EN
  ~3d first response; among the highest average critical bounties captured. High competition. HQ: Canada (Ottawa)

- [**Shout Me Crunch (country to verify)**](https://www.shoutmecrunch.com/security-hall-of-fame/) · **Safe harbor:** None · **Recognition:** Hall of Fame · EN · *(Needs live check)*
  Open to international researchers. Hall of Fame (4 researchers); explicitly "no paid bounty; public listing is the recognition"; cross-border researchers proven (India & Bangladesh listed); operator's base country to verify.

- [**Spotify**](https://hackerone.com/spotify) · **Safe harbor:** Partial · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (core $500 low / $700 medium / $4,000 high / $8,000 critical; non-core $100/$200/$400/$600) · EN
  ~13h first response, ~2 months to bounty. Signal requirement 2.0. High competition. HQ: Sweden (Stockholm)

- [**Stripe**](https://hackerone.com/stripe) · **Safe harbor:** Partial · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (Bounty Policy; amounts not captured in fetched excerpt) · EN
  Managed by H1; ~1h first response, ~1 week triage. High competition. HQ: United States.

- [**T-Mobile US Bug Bounty**](https://www.t-mobile.com/privacy-center/education/bug-bounty) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · **Reward:** Paid bounty (public Bugcrowd program relaunched 30 Aug 2023; amounts on Bugcrowd) · EN
  Subsidiary of Deutsche Telekom; scope and payout on the Bugcrowd resource page. HQ: United States (Bellevue)

- [**Telefónica**](https://www.telefonica.com/en/global-transparency-center/security/cybersecurity/) · **Safe harbor:** Partial · EN/ES
  Global vulnerability discovery program plus internal RedTeam and CSIRT; responsible disclosure to vendors/CERTs. HQ: Spain (Madrid)

- [**Tencent Security Response Center (TSRC)**](https://security.tencent.com/) · **Safe harbor:** Partial · **Recognition:** Hall of Fame · **Reward:** Discretionary reward · ZH/EN
  TSRC security-testing specification v2.0 published; covers Tencent products. HQ: China (Shenzhen)

- [**TicketDaddy**](https://ticketdaddy.io/security/disclosure) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Letter · EN
  Explicit letter of appreciation for public credit; acknowledgment within 24 hours.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "TicketDaddy commits that it will not initiate or recommend legal action against researchers."

  </details>

- [**TikTok**](https://hackerone.com/tiktok) · **Safe harbor:** Partial · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (Bounty Policy; ranges not captured in fetched excerpt) · EN
  Some assets temporarily excluded/paused (FBT platform reports after 13 May 2026; historical exclusions after 2023/2024). Parent ByteDance (China); TikTok HQ Singapore/Los Angeles. ~3h first response.

- [**Tiqets**](https://www.tiqets.com/en/responsible-disclosure/) · **Safe harbor:** Explicit · EN
  No Hall of Fame/recognition offered; weak public credit; publication needs ≥1 month notice + explicit consent to name Tiqets; don't place multiple unpaid orders.

- [**Traveloka VDP**](https://www.traveloka.com/en-en/vulnerability-disclosure-program) · **Safe harbor:** None · **Reward:** Paid bounty (Monetary rewards for valid vulnerabilities via Bugcrowd; no ranges published on the policy page.) · EN
  Travel platform VDP (policy last modified December 2023) accepting reports from all sources for any Traveloka digital asset, with monetary rewards via Bugcrowd. No safe harbor wording published.

- [**Twin Health**](https://usa.twinhealth.com/legal/twin-health-responsible-disclosure-policy) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · **Reward:** Discretionary reward · EN
  Digital diabetes/health platform; scope *.twinhealth.com web, mobile and APIs; third-party platforms, social engineering and DoS excluded. No participant limit stated.

- [**Uber**](https://hackerone.com/uber) · **Safe harbor:** Partial · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty ($300 low; $500-$2,500 medium; $4,000-$11,000 high; $11,000-$15,000 critical) · EN
  Managed by H1; strong response stats (~1d first response). Core ineligible findings excluded; scope focused on user-data impact. High competition. HQ: United States.

- [**UNDP Myanmar MSME eLearning (NGO)**](https://msmelearning.mm.undp.org/cybersecurity/vulnerability-hall-of-fame) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Open to international researchers. HoF (2 entries) + LinkedIn/GitHub links; single-portal scope.

- [**UNICEF Information Security Hall of Fame (NGO)**](https://www.unicef.org/digitalimpact/unicef-information-security-hall-fame) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Open to international researchers. Busy HoF (~50 entries Aug-Dec 2025); ack 3 workdays.

- [**United Airlines VDP**](https://www.united.com/en/us/fly/united-airlines-vulnerability-disclosure-program.html) · **Safe harbor:** Partial · **Recognition:** Thank-you credit · **Reward:** Discretionary reward · EN
  Covers websites, applications and digital platforms; rules on united.com are authoritative. Moderate competition. HQ: United States (Chicago)

- [**United Nations OICT**](https://unite.un.org/en/united-nations-responsible-disclosure-reporter-acknowledgment-policy) · **Safe harbor:** Partial · **Recognition:** Thank-you credit · EN · *(Needs live check)*
  Applies to publicly accessible UN ICT resources. 90-day confidentiality; UN assesses severity at its discretion; reporter name may be shared with affected vendors unless requested otherwise. No participant limit.

- [**Ushahidi**](https://www.ushahidi.com/security/) · **Safe harbor:** Explicit · EN
  Civic-tech/data-collection platform used in crisis mapping. Good-faith research, no privacy violations or service degradation. No participant limit.

- [**VF Corporation VDP**](https://hackerone.com/vf-corporation-vdp/policy_versions) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  HackerOne; e-commerce scope for Vans, The North Face, Timberland; public write-ups banned.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We will not bring any legal action against anyone for complying with this Policy in good faith."

  </details>

- [**Visa Vulnerability Disclosure Program**](https://www.visa.com/en-us/company/vulnerability-disclosure) · **Safe harbor:** Explicit · EN
  Program rules define authorized testing; Visa promises timely initial response and reasonable remediation. HQ: United States (San Francisco)

- [**VLC / VideoLAN**](https://www.videolan.org/security/) · **Safe harbor:** None · EN
  Media player. Security bulletins per release; third-party library issues should go upstream. No participant limit.

- [**Vodafone**](https://hackerone.com/vodafone) · **Safe harbor:** Partial · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Discretionary reward · EN
  ISP caution: many IP ranges belong to customers, so validate ownership before reporting; no permission to test third-party-hosted services. HQ: United Kingdom (Newbury/London)

- [**WeKan**](https://github.com/wekan/wekan/blob/main/SECURITY.md) · `security@wekan.fi` · **Safe harbor:** None · **Recognition:** CVE credit, Hall of Fame, Thank-you credit · EN
  FLOSS kanban. Do not email security@wekan.fi; use GitHub advisory so the maintainer can request a CVE. A GHSA with fix earns 5 stars, an email report with fix 3 stars. Public domains are out of scope (donated servers). No participant limit.

- [**WHO**](https://www.who.int/about/cybersecurity/vulnerability-hall-of-fame) · **Safe harbor:** None · **Recognition:** Hall of Fame · EN · *(Needs live check)*
  Website credit with description + LinkedIn/Twitter link; PGP-encrypted reports mandatory + phone contact required; 90-day confidentiality; first-reporter race vs internal team; automated-tool reports rejected; high prestige, high competition.

- [**Wikimedia Foundation**](https://security.wikimedia.org/hall-of-fame/) · **Safe harbor:** None · **Recognition:** CVE credit, Hall of Fame · EN · *(Needs live check)*
  Open to international researchers. Public HoF (reporter, product, description, CVE); open-source extensions auditable locally.

- [**X / xAI**](https://hackerone.com/x) · **Safe harbor:** Partial · **Recognition:** Hall of Fame, Thank-you credit · **Reward:** Paid bounty (avg $150 low / $1,016 medium / $4,000 high; critical avg n/a; e.g. Cursor Family $100-$150 low) · EN
  Covers X and xAI products; ~1d first response. Very high competition. HQ: United States.

- [**Zulip**](https://github.com/zulip/zulip/security) · **Safe harbor:** Partial · **Recognition:** Thank-you credit · EN
  Vendor issued CVE and release blog credit; acknowledgment within 2 workdays.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Test in own dev environment; pentesting third party production banned."

  </details>

## Passive reporting channels (8)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Airtel Africa (pan-African)**](https://www.airtel.co.tz/tz/personal/online-safety) (`security@africa.airtel.com`, EN) - Responsible disclosure to security@africa.airtel.com.
- [**Emirates Group**](https://www.emirates.com/english/information/cybersecurity/) (EN) - Security and privacy researchers email the CS team; automatic acknowledgement; no public bounty. HQ: UAE (Dubai)
- [**Orange CERT-CC (pan-African)**](https://www.orange.com/en/cert-orange) (`cert.cc@orange.com`, EN, needs live check) - Feedback within a reasonable timeframe; verify contact details directly in a browser (bot protection blocks automated checks)
- [**Singapore Airlines**](https://www.singaporeair.com/feedback-form/) (EN, needs live check) - The airline's security page points to the feedback form for vulnerability reports; no dedicated public VDP page was confirmed. HQ: Singapore.
- [**Standard Bank Group (multi-country)**](https://hackerone.com/standardbank) (`fulldisclosure@standardbank.co.za`, EN) - Email-only fulldisclosure@standardbank.co.za, response effort 30 days; ⚠️ banking; passive findings only.
- [**UWI Cave Hill (Caribbean)**](https://www.cavehill.uwi.edu/cits/information-security/home/) (`webmaster@uwi.edu`, EN) - Incident channel; passive findings only; Dec 2026: university warned of unauthorized site replication; report fake sites/comms to webmaster@uwi.edu (official domains .uwi.edu only; statement: http://global.uwi.edu/media/news/uwi-responding-unauthorised-website-replication); do not active-test during incident response.
- [**Verizon**](https://www.verizon.com/solutions-and-services/report-security-vulnerability/) (EN) - Passive channel: reports welcomed but testing is not authorized; CVE page and unsupported-device list provided. HQ: United States (New York / Basking Ridge)
- [**WACREN CSIRT (West Africa)**](https://wacren.net/en/news/wacren-ocf-sign-mou-develop-csirt-community-west-and-central-african-region/) (EN, needs live check) - Research/education-network CSIRT; no public researcher contact found.

---
*Auto-generated from [`data/`](../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../CONTRIBUTING.md) to suggest updates.*
