# Do-Not-Test & High-Risk Targets

[Back to Home (EN)](../README.md) · [Researcher Guide](../GUIDE.md)

> [!CAUTION]
> **Do not perform active testing against any entity listed below.** Entries reflect explicit prohibitions, active security incidents, restrictive policies lacking safe harbor, or closed channels verified against public sources (last reviewed **2026-12-10**).

## Active Incidents - Do Not Test (3)

| Entity (Source) | Country | Reason |
|---|---|---|
| [CHU de la Guadeloupe](https://www.guadeloupe.ars.sante.fr/cyberattaque-au-chu-de-guadeloupe-organisation-de-la-prise-en-charge-des-patients) | France | CHU de la Guadeloupe experienced active operational disruptions, and active testing is strictly prohibited during incident response. |
| [CinetPay](https://www.aip.ci/cote-divoire-aip-fintech-le-pdg-de-cinetpay-sexprime-pour-la-premiere-fois-sur-une-cyberattaque/) | Côte d'Ivoire | Entity does not publish a public VDP and recently experienced an active cyberattack incident. |
| [Greek Government Ministries / gov.gr](https://cyber.gov.gr/eak-oi-aytomatopoiimenes-kyvernoepitheseis-me-chrisi-technitis-noimosynis-epanaprosdiorizoyn-tis-amynes/) | Greece | Greek government ministries and gov.gr infrastructure are under active cyberattack investigation and heightened monitoring by national cybersecurity authorities; unauthorized active testing is prohibited. |

## Testing Explicitly Prohibited (10)

| Entity (Source) | Country | Reason |
|---|---|---|
| [APRA](https://www.apra.gov.au/security) | Australia | The Australian Prudential Regulation Authority does not authorize external security testing on its systems. |
| [CSI3 Forensic Police](https://csi3.forensic.police.go.th/.well-known/security.txt) | Thailand | CSI3 Forensic Police publishes a security.txt contact without a public vulnerability disclosure policy or testing authorization. |
| [GamSwitch](https://www.gamswitch.com/terms-of-use) | Gambia | Critical payment infrastructure terms prohibit unauthorized access; passive reporting via national CSIRT only. |
| [GovTech Singapore](https://www.tech.gov.sg/report-vulnerability/) | Singapore | Singapore GovTech permits observe-and-report submissions only and explicitly prohibits active testing, without safe harbor. |
| [Handshakes](https://www.handshakes.ai/report-vulnerability/) | Singapore | Handshakes does not authorize external security testing. |
| [HSE Ireland](https://www.rte.ie/news/ireland/2024/0313/1437740-hse-misconfigure-database/) | Ireland | The Health Service Executive in Ireland lacks a formal vulnerability disclosure program, and active testing is discouraged. |
| [Intendencia de Montevideo](https://normativa.montevideo.gub.uy/articulo/54540) | Uruguay | Montevideo municipal policy explicitly prohibits unauthorized vulnerability testing. |
| [OIKN-CSIRT](https://csirt.ikn.go.id/file) | Indonesia | OIKN CSIRT requires prior written permission or a cooperation agreement before any security testing. |
| [Universitat Politècnica de València](https://www.upv.es/.well-known/policy.txt) | Spain | UPV policy explicitly prohibits unauthorized vulnerability testing without prior explicit authorization, rendering active scanning impermissible. |
| [DFI Nusantara](https://dfinusantara.co.id/terms-of-use/) | Indonesia | Terms of use accept vulnerability reports by email but forbid testing: "You must not attempt to exfiltrate any data from our IT Infrastructure, publish any details of the suspected vulnerability, or take any actions to exploit, test or use any suspected vulnerability." Passive reports only. |

## No Safe Harbor / Restrictive Policy (13)

| Entity (Source) | Country | Reason |
|---|---|---|
| [Bajaj Life Insurance](https://www.bajajlifeinsurance.com/Responsible-disclosure-Security-bugs.html) | India | Recognition list exists without safe harbor provisions and with restrictive terms regarding exploit actions. |
| [BukuWarung](https://www.bukuwarung.com/vulnerability-disclosure-program/) | Indonesia | Program terms lack formal safe harbor and impose strict confidentiality and artifact destruction requirements. |
| [Cricket Australia](https://www.cricket.com.au/vulnerability-disclosure-program) | Australia | Recognition register exists without providing explicit safe harbor or authorization for active hacking. |
| [Desjardins](https://www.desjardins.com/en/security/report-potential-vulnerability.html) | Canada | Desjardins provides a vulnerability reporting page without safe harbor and cautions against unauthorized testing. |
| [DFI Nusantara](https://dfinusantara.co.id/terms-of-use/) | Indonesia | Policy acts as a reporting channel for suspected issues while explicitly prohibiting active exploitation or testing. |
| [Dubai Municipality](https://www.dm.gov.ae/website-policies/terms-and-conditions/) | United Arab Emirates | Dubai Municipality website terms do not establish a public VDP or safe harbor, and unauthorized testing is prohibited. |
| [DuckDuckGo](https://hackerone.com/duckduckgo) | Global & Multi-Country Programs | DuckDuckGo operates a vulnerability disclosure program on HackerOne without a stated safe harbor commitment. |
| [Junta Central Electoral](https://proceso.com.do/wp-content/uploads/2026/11/Comunicado-JCE-10-11-26.pdf) | Dominican Republic | In a November 10, 2026 official communique, Junta Central Electoral stated that external security audits of national identity systems are not authorized. |
| [M-Pesa Africa](https://www.vodacom.co.ls/terms-conditions/mpesa-bug-bounty-policy/) | Kenya | Program policy prohibits public disclosure of vulnerability findings. |
| [Qadaya Misr](https://www.qadayamisr.com/information-security-policy/) | Egypt | Information security policy explicitly prohibits unauthorized scanning and testing without prior written authorization. |
| [TotalEnergies](https://totalenergies.com/cert) | France | Policy prohibits active vulnerability hunting, restricting submissions to incidental passive discoveries. |
| [Ville de Strasbourg](https://www.strasbourg.eu/donnees-personnelles) | France | Strasbourg local government assets lack a written safe harbor policy for security researchers. |
| [XtraCRM](https://www.xtracrm.com/en/security-policy) | Global & Multi-Country Programs | XtraCRM publishes security and vulnerability management policies without public bug bounty or safe harbor terms, and intrusive testing is not authorized. |

## Closed, Paused, Invite-Only, or Non-Institutional Channels (13)

| Entity (Source) | Country | Reason |
|---|---|---|
| [Afghanistan](https://mcit.gov.af/en/node/6938) | Global & Multi-Country Programs | Afghanistan lacks a formal national CERT or functional vulnerability disclosure mechanisms. |
| [Bugcrowd Hack Me](https://www.bugcrowd.com/hackme-external-form/) | Global & Multi-Country Programs | The Bugcrowd Hack Me program is an unmonitored testing sandbox that is not reviewed or triaged and yields no credits or rewards. Real platform vulnerabilities must be submitted through Bugcrowd's official bug bounty program. |
| [Chapa](https://chapa.co/bug-bounty) | Ethiopia | Program policy restricts vulnerability submissions to local testers only, excluding international researchers. |
| [Department of Municipalities and Transport Abu Dhabi](https://www.dmt.gov.ae/en/adm/Terms-and-Conditions) | United Arab Emirates | DMT Abu Dhabi does not publish a public VDP, and its portal terms state that network traffic is monitored to identify unauthorized attempts to access or modify information. |
| [Ecobank](https://hackerone.com/groupecobank) | Togo | Channels are restricted to customer fraud reporting rather than security research vulnerability disclosure. |
| [Georgia State Operations Group](https://gta.georgia.gov/cybersecurity-1/governance-risk-and-compliance/vulnerability-disclosure-program) | United States | Program participation requires invitation and formal memorandum of understanding registration, excluding independent researchers. |
| [Mozilla](https://www.mozilla.org/en-US/security/web-bug-bounty/) | Global & Multi-Country Programs | Mozilla's web security bug bounty program is temporarily paused. |
| [Qarabug / Government of Azerbaijan](https://cert.gov.az/en/news/the-bug-bounty-program-was-successfully-completed) | Azerbaijan | The Qarabug testing window for `*.gov.az` domains concluded in July 2025. Testing outside active program periods is unprotected. |
| [RDC Pass](https://rdcpass.gouv.cd/fr/politique-de-confidentialite/) | DR Congo | RDCpass is the Democratic Republic of the Congo national digital identity platform and does not publish a public vulnerability disclosure policy or researcher testing authorization; active testing is prohibited. |
| [Tokopedia](https://bounty.tokopedia.net/) | Indonesia | The Tokopedia Bug Bounty program is officially closed to new submissions as of May 2024. |
| [TRNC Entities](https://csirt.cy/en/about-us/mission) | Cyprus | Absence of public vulnerability disclosure programs across local municipal and educational targets. |
| [Uganda Civil Aviation Authority](https://caa.go.ug/.well-known/security.txt) | Uganda | The security.txt file on caa.go.ug lists an external Gmail contact rather than an institutional security channel; active testing is prohibited and passive findings should be routed via UG-CERT. |
| [Yemen Targets](https://cyberdatabase.unidir.org/en/entity/0mqgatsxrtxh/info) | Yemen | Absence of formal VDP structures and active conflict conditions preclude active vulnerability testing. |

---
*Auto-generated from [`data/`](../data/) and validated against primary sources. See [CONTRIBUTING.md](../CONTRIBUTING.md) to suggest updates.*
