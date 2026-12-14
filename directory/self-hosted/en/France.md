# France

[Back to Home](../../../README.md#browse-directory) · [Guide](../../../GUIDE.md) · [Bahasa Indonesia](../id/France.md)

**9 active VDPs/bounties** · **30 passive reporting channels** · [National government (3)](#national-government-3) · [Subnational governments (19)](#subnational-governments-19) · [Companies & platforms (8)](#companies--platforms-8) · [Universities & institutions (9)](#universities--institutions-9)

<details>
<summary><strong>Icon legend</strong></summary>

- <img src="../../../assets/icons/shield.svg" width="16" height="16" alt="Safe harbor: stated/partial (as stated, not verified)" title="Safe harbor: stated/partial (as stated, not verified)"> Safe harbor: stated/partial (as stated, not verified)
- <img src="../../../assets/icons/shield-check.svg" width="16" height="16" alt="Safe harbor: explicit (verified)" title="Safe harbor: explicit (verified)"> Safe harbor: explicit (verified)
- <img src="../../../assets/icons/trophy.svg" width="16" height="16" alt="Hall of Fame" title="Hall of Fame"> Hall of Fame
- <img src="../../../assets/icons/award.svg" width="16" height="16" alt="Public credit" title="Public credit"> Public credit
- <img src="../../../assets/icons/mail.svg" width="16" height="16" alt="Appreciation letter" title="Appreciation letter"> Appreciation letter
- <img src="../../../assets/icons/lock.svg" width="16" height="16" alt="Restricted or invite-only (see text)" title="Restricted or invite-only (see text)"> Restricted or invite-only (see text)
- <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization"> Passive reporting only, no testing authorization

*Absence of an icon does not prove a feature is unavailable; always check the official policy at the source.*

</details>

## National government (3)

### Passive reporting channels (3)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [ANSSI/CERT-FR](https://cert.ssi.gouv.fr/contact/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Languages: FR
  - Domains: `cert.ssi.gouv.fr`
  - National coordination channel for vulnerability reports to ANSSI; not a general testing authorization.

  </details>
- [CERT Santé](https://esante.gouv.fr/produits-services/cybersecurite/cert-sante) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Languages: FR
  - Domains: `esante.gouv.fr`
  - Health-sector CERT; escalation route for serious CHU/hôpital exposures; never access patient data, minimal passive evidence only.

  </details>
- [Musée du Louvre](https://www.louvre.fr/.well-known/security.txt) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Languages: FR/EN
  - Domains: `louvre.fr`
  - Channels: security_txt
  - Official security.txt is stale (Expires: 2024-01-01) but still published. Guidelines request reasonable remediation time and forbid DoS/DDoS, physical testing and social engineering. Passive channel; treat as low-reliability contact.

  </details>

## Subnational governments (19)

- [AP-HP Paris](https://www.aphp.fr/politique-en-matiere-de-divulgation-des-vulnerabilites) <img src="../../../assets/icons/trophy.svg" width="16" height="16" alt="Hall of Fame" title="Hall of Fame">
  <details>
  <summary>Additional information</summary>

  - Recognition: Hall of Fame
  - Languages: FR/EN
  - Domains: `aphp.fr`
  - Channels: portal
  - Open to international researchers. Official HoF with 1 entry; evaluation SLA 3 workdays; ⚠️ patient data.

  </details>

- [CHU Lyon](https://www.chu-lyon.fr/security-policy.html)
  <details>
  <summary>Additional information</summary>

  - Languages: EN
  - Domains: `chu-lyon.fr`
  - Channels: security_txt
  - Open to international researchers. Explicitly no bug bounty; ack within 2 weeks; ⚠️ health data; contact email in security.txt (verify live)

  </details>

- [Département de la Gironde](https://www.gironde.fr/linstitution/politique-de-divulgation-de-vulnerabilites) <img src="../../../assets/icons/shield.svg" width="16" height="16" alt="Safe harbor: stated/partial (as stated, not verified)" title="Safe harbor: stated/partial (as stated, not verified)"> <img src="../../../assets/icons/mail.svg" width="16" height="16" alt="Appreciation letter" title="Appreciation letter"> (partial)
  <details>
  <summary>Additional information</summary>

  - Contact: [vulnerabilites@gironde.fr](mailto:vulnerabilites@gironde.fr)
  - Safe harbor: Partial
  - Recognition: Appreciation letter
  - Languages: EN
  - Domains: `gironde.fr`
  - Channels: email
  - Policy updated 2026-07-02. Everyone is encouraged to report, including researchers, partners, CSIRT/CERT, residents and staff, OpenPGP supported. "Le Département s'efforcera de n'engager aucune action à l'encontre d'une personne soumettant des rapports en conformité avec la présente politique"; an effort commitment, not an absolute waiver. Reports and resulting implementations are accepted without compensation.

  </details>

- [Département des Bouches-du-Rhône - Politique de Divulgation de Vulnérabilités](https://www.bouchesseines.fr) <img src="../../../assets/icons/shield-check.svg" width="16" height="16" alt="Safe harbor: explicit (verified)" title="Safe harbor: explicit (verified)"> <img src="../../../assets/icons/award.svg" width="16" height="16" alt="Public credit" title="Public credit">
  <details>
  <summary>Additional information</summary>

  - Contact: [security@bouchesseines.fr](mailto:security@bouchesseines.fr)
  - [Policy](https://www.bouchesseines.fr/linstitution/politique-de-divulgation-de-vulnerabilites)
  - [Submission](https://www.bouchesseines.fr/linstitution/politique-de-divulgation-de-vulnerabilites)
  - Safe harbor: Explicit
  - Safe harbor quote: "Le Département des Bouches-du-Rhône invite les chercheurs en sécurité à signaler les vulnérabilités de manière responsable. En signe de bonne foi, le Département s'engage à ne pas prendre de mesures légales contre les chercheurs qui respectent cette politique."
  - Recognition: Thank-you credit
  - Languages: FR
  - Domains: `bouchesseines.fr`
  - Channels: email, form
  - The Département des Bouches-du-Rhône (departmental council, subnational government) publishes a Vulnerability Disclosure Policy page inviting responsible disclosure. It provides an explicit safe harbor commitment for good-faith researchers. Evidence was captured verbatim from the VDP page. Contact via security@bouchesseines.fr.

  </details>

### Passive reporting channels (15)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [Breizh Cyber](https://breizhcyber.bzh) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [contact@breizhcyber.bzh](mailto:contact@breizhcyber.bzh)
  - Languages: FR
  - Domains: `breizhcyber.bzh`
  - Channels: email
  - Brittany territorial CSIRT whose RFC 2350 lists external attack-surface vulnerability scanning; the most explicit alerting culture in metropolitan France.

  </details>
- [CSIRT Bourgogne-Franche-Comté](https://www.csirt-bfc.fr/transparence/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Languages: FR
  - Domains: `csirt-bfc.fr`
  - Channels: portal
  - CSIRT BFC transparency page for passive reporting requiring prior written authorization.

  </details>
- [CSIRT CyberCorsica](https://www.cyber.corsica) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [contact@cyber.corsica](mailto:contact@cyber.corsica)
  - Languages: FR
  - Domains: `cyber.corsica`
  - Channels: email
  - Corsica territorial CSIRT, operational since Apr 2024, strategy adopted Apr 2026; small island ecosystem still maturing; very low competition.

  </details>
- [CSIRT La Réunion / Cyber Réunion](https://www.cyber-reunion.fr/rfc-2350) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [csirt@cyber-reunion.fr](mailto:csirt@cyber-reunion.fr)
  - Languages: FR
  - Domains: `cyber-reunion.fr`
  - Channels: email
  - Most proactive French territorial CSIRT: continuous attack-surface monitoring of .re domains + RFC 2350/PGP; report Université de La Réunion / CHU Réunion findings through the CSIRT.

  </details>
- [CSIRT Pays de la Loire Cyber Assistance](https://cyberassistance.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization"> <img src="../../../assets/icons/lock.svg" width="16" height="16" alt="Restricted or invite-only (see text)" title="Restricted or invite-only (see text)"> Support is limited to organisations located in the Pays de la Loire region.
  <details>
  <summary>Additional information</summary>

  - Contact: [cyberassistance@paysdelaloire.fr](mailto:cyberassistance@paysdelaloire.fr)
  - [Policy](https://paysdelaloire.fr/sites/default/files/2023-10/CSIRT%20Pays%20de%20la%20Loire%20Cyber%20Assistance%20%E2%80%93%20RFC2350%20%281%29.pdf)
  - [Submission](https://cyberassistance.fr/contact/)
  - Languages: FR
  - Domains: `paysdelaloire.fr`, `cyberassistance.fr`
  - Channels: email, form, cert
  - Regional incident response CSIRT of the Pays de la Loire Region (Gigalis). The RFC 2350 says the beneficiaries are organisations located in Pays de la Loire (SMEs, mid-caps, local authorities, associations). Incident hotline 0 800 100 200, available 24/7 excluding holidays; PGP key 0x2C3D542D. No testing rules or safe harbor are stated.

  </details>
- [Cyber Assistance Auvergne-Rhône-Alpes](https://www.cyber-assistance-aura.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization"> <img src="../../../assets/icons/lock.svg" width="16" height="16" alt="Restricted or invite-only (see text)" title="Restricted or invite-only (see text)"> The service is aimed at organisations of the Auvergne-Rhône-Alpes territory.
  <details>
  <summary>Additional information</summary>

  - [Submission](https://www.cyber-assistance-aura.fr/contact)
  - Languages: FR
  - Domains: `cyber-assistance-aura.fr`
  - Channels: form, other
  - Regional cyber incident response centre (CSIRT territorial) for Auvergne-Rhône-Alpes, listed by CERT-FR. Incidents are reported on 04 72 40 56 56 or through the contact page; the site offers diagnosis and guidance in coordination with qualified experts. No testing rules or safe harbor are published.

  </details>
- [CybeRéponse - Centre-Val de Loire](https://www.cybereponse.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Languages: FR
  - Domains: `cybereponse.fr`
  - Channels: portal
  - Regional CSIRT (GIP RECIA) for PME/collectivités; regional escalation route for the Bourges area.

  </details>
- [Grand Lyon (Métropole de Lyon)](https://www.grandlyon.com) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [ssi@grandlyon.com](mailto:ssi@grandlyon.com)
  - [Policy](https://www.grandlyon.com/security.txt)
  - [security.txt](https://www.grandlyon.com/security.txt)
  - Languages: FR
  - Domains: `grandlyon.com`
  - Channels: email, security_txt
  - security.txt read directly on the official domain; contact ssi@grandlyon.com only, with no policy page, testing invitation or safe harbor promise in the file.

  </details>
- [Normandie Cyber](https://adnormandie.fr/normandie-cyber/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization"> <img src="../../../assets/icons/lock.svg" width="16" height="16" alt="Restricted or invite-only (see text)" title="Restricted or invite-only (see text)"> The service targets regional SMEs, mid-caps and intermediate-sized local authorities in Normandie.
  <details>
  <summary>Additional information</summary>

  - [Submission](https://adnormandie.fr/contactez-nous/)
  - Languages: FR
  - Domains: `adnormandie.fr`, `normandie.fr`
  - Channels: form, cert
  - Regional cyber emergency centre (CSIRT) for Normandie, operated by AD Normandie with the Région Normandie and ANSSI. It offers an incident hotline and first-level assistance to regional SMEs, mid-caps and local authorities. The page does not publish testing rules or safe harbor.

  </details>
- [SIPF / DSI Polynésie française](https://www.service-public.pf/dsi/category/securite/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Languages: FR
  - Domains: `service-public.pf`
  - Channels: portal
  - Territorial IT service with a dedicated security team; a CRC/CSIRT (Clusir Tahiti) is being set up ahead of the 2027 Pacific Games; early-mover window; report .pf passive findings politely in French.

  </details>
- [Urgence Cyber Région Sud](https://www.urgencecyber-regionsud.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [contact@urgencecyber-regionsud.fr](mailto:contact@urgencecyber-regionsud.fr)
  - Languages: FR
  - Domains: `urgencecyber-regionsud.fr`
  - Channels: email
  - PACA territorial CSIRT (Région Sud + ANSSI)

  </details>
- [Urgence Cyber Île-de-France](http://urgencecyber.iledefrance.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Languages: FR
  - Domains: `urgencecyber.iledefrance.fr`
  - Channels: portal
  - Île-de-France territorial CSIRT with PGP + proactive services; densest collectivité ecosystem in France, relatively higher researcher attention.

  </details>
- [Ville d'Albi](https://albi.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization"> <img src="../../../assets/icons/trophy.svg" width="16" height="16" alt="Hall of Fame" title="Hall of Fame"> <img src="../../../assets/icons/award.svg" width="16" height="16" alt="Public credit" title="Public credit">
  <details>
  <summary>Additional information</summary>

  - Contact: [dsi-securite@mairie-albi.fr](mailto:dsi-securite@mairie-albi.fr)
  - [security.txt](https://albi.fr/.well-known/security.txt)
  - [Hall of Fame](https://dsi-securite.mairie-albi.fr/hall-of-fame.txt)
  - Recognition: Hall of Fame, Thank-you credit
  - Languages: FR/EN
  - Domains: `albi.fr`, `mairie-albi.fr`
  - Channels: security_txt, email
  - security.txt published by the City of Albi: Contact mailto:dsi-securite@mairie-albi.fr, Preferred-Languages fr, en, Acknowledgments https://dsi-securite.mairie-albi.fr/hall-of-fame.txt. The hall of fame thanks named researchers for past reports. No policy page or safe harbor text is included.

  </details>
- [Ville d'Orléans / Orléans Métropole](https://www.orleans.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [security@orleans-metropole.fr](mailto:security@orleans-metropole.fr)
  - [security.txt](https://orleans.fr/.well-known/security.txt)
  - Languages: FR/EN
  - Domains: `orleans.fr`, `orleans-metropole.fr`
  - Channels: security_txt, email
  - security.txt published by the City of Orléans directs reports to security@orleans-metropole.fr, with French and English as preferred languages. No policy page or safe harbor text is included.

  </details>
- [Ville de Bourges](https://www.ville-bourges.fr/site/securite-informatique?accessibilite=0) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Languages: FR
  - Domains: `ville-bourges.fr`
  - Channels: portal
  - Ville de Bourges IT security reporting channel intended for passive findings without safe harbor.

  </details>

## Companies & platforms (8)

- [Aegirex](https://www.aegirex.eu/en-gb/securite) <img src="../../../assets/icons/shield-check.svg" width="16" height="16" alt="Safe harbor: explicit (verified)" title="Safe harbor: explicit (verified)"> <img src="../../../assets/icons/trophy.svg" width="16" height="16" alt="Hall of Fame" title="Hall of Fame">
  <details>
  <summary>Additional information</summary>

  - Safe harbor: Explicit
  - Safe harbor quote: "No legal action is taken against a researcher acting in good faith: respect of the announced scope, no exfiltration of third-party data, no voluntary denial of service, disclosure before going public."
  - Recognition: Hall of Fame
  - Languages: EN
  - Domains: `aegirex.eu`
  - Channels: portal
  - Public HoF (no names yet); AGPL; audit locally.

  </details>

- [ETSI](https://www.etsi.org/standards/coordinated-vulnerability-disclosure)
  <details>
  <summary>Additional information</summary>

  - Contact: [ETSI_CVD@etsi.org](mailto:ETSI_CVD@etsi.org)
  - Domains: `etsi.org`
  - Channels: email
  - European standards institute headquartered in France with a coordinated vulnerability disclosure policy. Listed in diodb as partial safe harbor (unverified)

  </details>

- [La Fabrique de la Cite](https://www.vinci.com/publi/vinci/cert/index-en.html)
  <details>
  <summary>Additional information</summary>

  - Contact: [cert@vinci.com](mailto:cert@vinci.com)
  - Domains: `vinci.com`
  - Channels: email
  - Vinci's CERT page covers La Fabrique de la Cité, a subsidiary of the French construction group.

  </details>

### Passive reporting channels (5)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [Centre Cyber du Pacifique](https://centrecyberpacifique.nc/qui-sommes-nous/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Languages: FR
  - Domains: `centrecyberpacifique.nc`
  - French territorial CSIRT (with ANSSI), hotline 505300; significant incidents route via CERT-FR; official page requires direct browser verification.

  </details>
- [CSIRT Hauts-de-France](https://csirt-hdf.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [urgence-cyber@csirt-hdf.fr](mailto:urgence-cyber@csirt-hdf.fr)
  - Languages: FR
  - Domains: `csirt-hdf.fr`
  - Channels: email
  - Territorial CSIRT with secure BlueFiles deposit; natural escalation partner for Université de Lille findings.

  </details>
- [CSIRT-ATLANTIC / ACCYB](https://www.accyb.org/fr/FindOutAtlantic) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Languages: FR
  - Domains: `accyb.org`
  - One door for Guadeloupe, Guyane, Martinique, Saint-Barthélemy, Saint-Martin, Saint-Pierre-et-Miquelon; ⚠️ RFC 2350 is stale (PGP key expired 30 Jun 2025); verify current contact before reporting.

  </details>
- [Cyber'Occ](https://cyberocc.com/nos-services/urgence-cyber-occitanie/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [urgence@cyberocc.fr](mailto:urgence@cyberocc.fr)
  - Languages: FR
  - Domains: `cyberocc.com`
  - Channels: email
  - ANSSI-recognized Occitanie territorial CSIRT.

  </details>
- [Grand Est Cybersécurité](https://www.cybersecurite.grandest.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Languages: FR
  - Domains: `cybersecurite.grandest.fr`
  - Channels: form
  - Grand Est territorial CSIRT (Région Grand Est), RFC 2350 published, 24/7 web hotline.

  </details>

## Universities & institutions (9)

- [Aix-Marseille Université (DIRCOM portals)](https://dircom-prod.univ-amu.fr/securite.html) <img src="../../../assets/icons/shield-check.svg" width="16" height="16" alt="Safe harbor: explicit (verified)" title="Safe harbor: explicit (verified)"> <img src="../../../assets/icons/mail.svg" width="16" height="16" alt="Appreciation letter" title="Appreciation letter">
  <details>
  <summary>Additional information</summary>

  - Contact: [dircom-digital@univ-amu.fr](mailto:dircom-digital@univ-amu.fr)
  - Safe harbor: Explicit
  - Safe harbor quote: "Un signalement effectué dans le respect de la présente politique est traité comme une démarche de bonne foi. Nous ne prenons aucune mesure à l'encontre des personnes qui la respectent, et nous vous informons que l'article 47 de la loi n° 2016-1321 pour une République numérique protège les personnes qui signalent de bonne foi une faille de sécurité à l'Agence nationale de la sécurité des systèmes d'information (ANSSI)."
  - Recognition: Appreciation letter
  - Languages: EN
  - Domains: `dircom-prod.univ-amu.fr`
  - Channels: email
  - Scope limited to DIRCOM digital tools: dircom-prod.univ-amu.fr, news.univ-amu.fr (amUNews), boutique.univ-amu.fr (amUBoutique) and their modules; other AMU services are out of scope ("adressez-vous au RSSI"). Report to dircom-digital@univ-amu.fr. Policy states "Nous ne prenons aucune mesure à l'encontre des personnes qui la respectent". No financial reward; name in acknowledgements at fix publication with consent. Policy dated 2026-09-04.

  </details>

- [CaenHackYou: Université de Caen Normandie](https://caenhackyou.fr/security/) <img src="../../../assets/icons/shield-check.svg" width="16" height="16" alt="Safe harbor: explicit (verified)" title="Safe harbor: explicit (verified)"> <img src="../../../assets/icons/trophy.svg" width="16" height="16" alt="Hall of Fame" title="Hall of Fame"> <img src="../../../assets/icons/lock.svg" width="16" height="16" alt="Restricted or invite-only (see text)" title="Restricted or invite-only (see text)"> Open only to students of Université de Caen Normandie reporting from an @etu.unicaen.fr address
  <details>
  <summary>Additional information</summary>

  - Safe harbor: Explicit
  - Safe harbor quote: "Elle s'engage à ne pas engager de poursuites civiles ou pénales et à ne pas signaler aux autorités toute personne agissant de bonne foi conformément à ces règles."
  - Recognition: Hall of Fame
  - Languages: EN
  - Domains: `caenhackyou.fr`
  - Channels: portal
  - "nous autorisons expressément les tests"; a practice ground for students, with defined rules (no third-party data access, no DoS, no social engineering, no persistence). Public Hall of Fame credit with consent; no monetary reward.

  </details>

### Passive reporting channels (7)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [Université Bordeaux Montaigne](https://etu.u-bordeaux-montaigne.fr/fr/aide/declarer-un-incident-de-securite-informatique.html) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [rssi@u-bordeaux-montaigne.fr](mailto:rssi@u-bordeaux-montaigne.fr)
  - Languages: FR
  - Domains: `etu.u-bordeaux-montaigne.fr`
  - Channels: email
  - rssi@u-bordeaux-montaigne.fr for security incidents (incident-phishing@ for phishing); mid-size humanities university; classic rarely-known target.

  </details>
- [Université de La Rochelle](https://services-numeriques.univ-larochelle.fr/conseil-en-securite-informatique) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [rssi@univ-lr.fr](mailto:rssi@univ-lr.fr)
  - Languages: FR
  - Domains: `services-numeriques.univ-larochelle.fr`
  - Channels: email
  - Small-mid Atlantic-coast university; rssi@univ-lr.fr + abuse@univ-lr.fr; smaller web surface, very low competition.

  </details>
- [Université de Lille](https://ssi.univ-lille.fr/plan-et-contact) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [rssi@univ-lille.fr](mailto:rssi@univ-lille.fr)
  - Languages: FR
  - Domains: `ssi.univ-lille.fr`
  - Channels: email
  - Request written acknowledgment; the one French university explicitly routing "tout visiteur externe" (any external visitor) incident reports to a named service (copy rssi@univ-lille.fr); large university, very low external-researcher competition.

  </details>
- [Université de Lorraine](https://numerique.univ-lorraine.fr/organisation/securite-des-systemes-dinformation) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [rssi@univ-lorraine.fr](mailto:rssi@univ-lorraine.fr)
  - Languages: FR
  - Domains: `numerique.univ-lorraine.fr`
  - Channels: email
  - Mature SSI governance (three named RSSI + per-component CSSI, escalation to CERT-RENATER)

  </details>
- [Université de Montpellier](https://numerique.umontpellier.fr/assistance-aux-usagers/foire-aux-questions/que-faire-si-je-suis-victime-dun-incident-de-securite-avere-comme-la-compromission-dun-serveur-de-services-externes-ou-un-vol-de-donnees/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [contact-rssi@umontpellier.fr](mailto:contact-rssi@umontpellier.fr)
  - Languages: FR
  - Domains: `numerique.umontpellier.fr`
  - Channels: email
  - Official FAQ routes server compromise/data theft to contact-rssi@umontpellier.fr; large research university.

  </details>
- [Université de Strasbourg](https://www.unistra.fr/.well-known/policy.txt) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization"> <img src="../../../assets/icons/trophy.svg" width="16" height="16" alt="Hall of Fame" title="Hall of Fame">
  <details>
  <summary>Additional information</summary>

  - Recognition: Hall of Fame
  - Languages: EN
  - Domains: `unistra.fr`
  - Channels: security_txt
  - University of Strasbourg security.txt explicitly warns of prosecution without testing safe harbor.

  </details>
- [Université Gustave Eiffel](https://nouveaux-arrivants.univ-eiffel.fr/informatique-1) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Passive reporting only, no testing authorization" title="Passive reporting only, no testing authorization">
  <details>
  <summary>Additional information</summary>

  - Contact: [protectiondesdonneesdpo@univeiffel.fr](mailto:protectiondesdonneesdpo@univeiffel.fr)
  - Languages: FR
  - Domains: `nouveaux-arrivants.univ-eiffel.fr`
  - Channels: email
  - Data-compromising incidents must be reported to the RSSI and DPO (named contacts on the official LCS page); use the institutional RSSI address and copy the DPO for personal-data findings;. The DPO address appears in two variants in snippets (protectiondesdonneesdpo@univeiffel.fr / protectiondesdonnees-dpo@univ-eiffel.fr); confirm live before sending.

  </details>

---
*Auto-generated from [`data/`](../../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*
