# France

[Back to Home](../../../README.md) · [Guide](../../../GUIDE.md)

**9 active VDPs/bounties** · **30 passive channels** · [National government (3)](#national-government-3) · [Subnational governments (19)](#subnational-governments-19) · [Companies & platforms (8)](#companies--platforms-8) · [Universities & institutions (9)](#universities--institutions-9)

## National government (3)

### Passive reporting channels (3)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**ANSSI/CERT-FR**](https://cert.ssi.gouv.fr/contact/) (FR) - National coordination channel for vulnerability reports to ANSSI; not a general testing authorization.
- [**CERT Santé**](https://esante.gouv.fr/produits-services/cybersecurite/cert-sante) (FR) - Health-sector CERT; escalation route for serious CHU/hôpital exposures; never access patient data, minimal passive evidence only.
- [**Musée du Louvre**](https://www.louvre.fr/.well-known/security.txt) (FR/EN) - Official security.txt is stale (Expires: 2024-01-01) but still published. Guidelines request reasonable remediation time and forbid DoS/DDoS, physical testing and social engineering. Passive channel; treat as low-reliability contact.

## Subnational governments (19)

- [**AP-HP Paris**](https://www.aphp.fr/politique-en-matiere-de-divulgation-des-vulnerabilites) · **Safe harbor:** None · **Recognition:** Hall of Fame · FR/EN
  Open to international researchers. Official HoF with 1 entry; evaluation SLA 3 workdays; ⚠️ patient data.

- [**CHU Lyon**](https://www.chu-lyon.fr/security-policy.html) · **Safe harbor:** None · EN
  Open to international researchers. Explicitly no bug bounty; ack within 2 weeks; ⚠️ health data; contact email in security.txt (verify live)

- [**Département de la Gironde**](https://www.gironde.fr/linstitution/politique-de-divulgation-de-vulnerabilites) · `vulnerabilites@gironde.fr` · **Safe harbor:** Partial · **Recognition:** Letter · EN
  Policy updated 2026-07-02. Everyone is encouraged to report, including researchers, partners, CSIRT/CERT, residents and staff, OpenPGP supported. "Le Département s'efforcera de n'engager aucune action à l'encontre d'une personne soumettant des rapports en conformité avec la présente politique"; an effort commitment, not an absolute waiver. Reports and resulting implementations are accepted without compensation.

- [**Département des Bouches-du-Rhône - Politique de Divulgation de Vulnérabilités**](https://www.bouchesseines.fr) · `security@bouchesseines.fr` · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · FR
  The Département des Bouches-du-Rhône (departmental council, subnational government) publishes a Vulnerability Disclosure Policy page inviting responsible disclosure. It provides an explicit safe harbor commitment for good-faith researchers. Evidence was captured verbatim from the VDP page. Contact via security@bouchesseines.fr.
  <details><summary>Policy links</summary>

  - **Safe harbor quote:** "Le Département des Bouches-du-Rhône invite les chercheurs en sécurité à signaler les vulnérabilités de manière responsable. En signe de bonne foi, le Département s'engage à ne pas prendre de mesures légales contre les chercheurs qui respectent cette politique."
  - **Submission URL:** https://www.bouchesseines.fr/linstitution/politique-de-divulgation-de-vulnerabilites

  </details>

### Passive reporting channels (15)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Breizh Cyber**](https://breizhcyber.bzh) (`contact@breizhcyber.bzh`, FR) - Brittany territorial CSIRT whose RFC 2350 lists external attack-surface vulnerability scanning; the most explicit alerting culture in metropolitan France.
- [**CSIRT Bourgogne-Franche-Comté**](https://www.csirt-bfc.fr/transparence/) (FR) - CSIRT BFC transparency page for passive reporting requiring prior written authorization.
- [**CSIRT CyberCorsica**](https://www.cyber.corsica) (`contact@cyber.corsica`, FR) - Corsica territorial CSIRT, operational since Apr 2024, strategy adopted Apr 2026; small island ecosystem still maturing; very low competition.
- [**CSIRT La Réunion / Cyber Réunion**](https://www.cyber-reunion.fr/rfc-2350) (`csirt@cyber-reunion.fr`, FR) - Most proactive French territorial CSIRT: continuous attack-surface monitoring of .re domains + RFC 2350/PGP; report Université de La Réunion / CHU Réunion findings through the CSIRT.
- [**CSIRT Pays de la Loire Cyber Assistance**](https://cyberassistance.fr) (`cyberassistance@paysdelaloire.fr`, FR) - Regional incident response CSIRT of the Pays de la Loire Region (Gigalis). The RFC 2350 says the beneficiaries are organisations located in Pays de la Loire (SMEs, mid-caps, local authorities, associations). Incident hotline 0 800 100 200, available 24/7 excluding holidays; PGP key 0x2C3D542D. No testing rules or safe harbor are stated. **Restriction:** Support is limited to organisations located in the Pays de la Loire region..
- [**Cyber Assistance Auvergne-Rhône-Alpes**](https://www.cyber-assistance-aura.fr) (FR) - Regional cyber incident response centre (CSIRT territorial) for Auvergne-Rhône-Alpes, listed by CERT-FR. Incidents are reported on 04 72 40 56 56 or through the contact page; the site offers diagnosis and guidance in coordination with qualified experts. No testing rules or safe harbor are published. **Restriction:** The service is aimed at organisations of the Auvergne-Rhône-Alpes territory..
- [**CybeRéponse - Centre-Val de Loire**](https://www.cybereponse.fr) (FR) - Regional CSIRT (GIP RECIA) for PME/collectivités; regional escalation route for the Bourges area.
- [**Grand Lyon (Métropole de Lyon)**](https://www.grandlyon.com) (`ssi@grandlyon.com`, FR) - security.txt read directly on the official domain; contact ssi@grandlyon.com only, with no policy page, testing invitation or safe harbor promise in the file.
- [**Normandie Cyber**](https://adnormandie.fr/normandie-cyber/) (FR) - Regional cyber emergency centre (CSIRT) for Normandie, operated by AD Normandie with the Région Normandie and ANSSI. It offers an incident hotline and first-level assistance to regional SMEs, mid-caps and local authorities. The page does not publish testing rules or safe harbor. **Restriction:** The service targets regional SMEs, mid-caps and intermediate-sized local authorities in Normandie..
- [**SIPF / DSI Polynésie française**](https://www.service-public.pf/dsi/category/securite/) (FR) - Territorial IT service with a dedicated security team; a CRC/CSIRT (Clusir Tahiti) is being set up ahead of the 2027 Pacific Games; early-mover window; report .pf passive findings politely in French.
- [**Urgence Cyber Région Sud**](https://www.urgencecyber-regionsud.fr) (`contact@urgencecyber-regionsud.fr`, FR) - PACA territorial CSIRT (Région Sud + ANSSI)
- [**Urgence Cyber Île-de-France**](http://urgencecyber.iledefrance.fr) (FR) - Île-de-France territorial CSIRT with PGP + proactive services; densest collectivité ecosystem in France, relatively higher researcher attention.
- [**Ville d'Albi**](https://albi.fr) (`dsi-securite@mairie-albi.fr`, FR/EN) - security.txt published by the City of Albi: Contact mailto:dsi-securite@mairie-albi.fr, Preferred-Languages fr, en, Acknowledgments https://dsi-securite.mairie-albi.fr/hall-of-fame.txt. The hall of fame thanks named researchers for past reports. No policy page or safe harbor text is included.
- [**Ville d'Orléans / Orléans Métropole**](https://www.orleans.fr) (`security@orleans-metropole.fr`, FR/EN) - security.txt published by the City of Orléans directs reports to security@orleans-metropole.fr, with French and English as preferred languages. No policy page or safe harbor text is included.
- [**Ville de Bourges**](https://www.ville-bourges.fr/site/securite-informatique?accessibilite=0) (FR) - Ville de Bourges IT security reporting channel intended for passive findings without safe harbor.

## Companies & platforms (8)

- [**Aegirex**](https://www.aegirex.eu/en-gb/securite) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Public HoF (no names yet); AGPL; audit locally.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "No legal action is taken against a researcher acting in good faith: respect of the announced scope, no exfiltration of third-party data, no voluntary denial of service, disclosure before going public."

  </details>

- [**ETSI**](https://www.etsi.org/standards/coordinated-vulnerability-disclosure) · `ETSI_CVD@etsi.org` · **Safe harbor:** Unknown
  European standards institute headquartered in France with a coordinated vulnerability disclosure policy. Listed in diodb as partial safe harbor (unverified)

- [**La Fabrique de la Cite**](https://www.vinci.com/publi/vinci/cert/index-en.html) · `cert@vinci.com` · **Safe harbor:** Unknown
  Vinci's CERT page covers La Fabrique de la Cité, a subsidiary of the French construction group.

### Passive reporting channels (5)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Centre Cyber du Pacifique**](https://centrecyberpacifique.nc/qui-sommes-nous/) (FR) - French territorial CSIRT (with ANSSI), hotline 505300; significant incidents route via CERT-FR; official page requires direct browser verification.
- [**CSIRT Hauts-de-France**](https://csirt-hdf.fr) (`urgence-cyber@csirt-hdf.fr`, FR) - Territorial CSIRT with secure BlueFiles deposit; natural escalation partner for Université de Lille findings.
- [**CSIRT-ATLANTIC / ACCYB**](https://www.accyb.org/fr/FindOutAtlantic) (FR) - One door for Guadeloupe, Guyane, Martinique, Saint-Barthélemy, Saint-Martin, Saint-Pierre-et-Miquelon; ⚠️ RFC 2350 is stale (PGP key expired 30 Jun 2025); verify current contact before reporting.
- [**Cyber'Occ**](https://cyberocc.com/nos-services/urgence-cyber-occitanie/) (`urgence@cyberocc.fr`, FR) - ANSSI-recognized Occitanie territorial CSIRT.
- [**Grand Est Cybersécurité**](https://www.cybersecurite.grandest.fr) (FR) - Grand Est territorial CSIRT (Région Grand Est), RFC 2350 published, 24/7 web hotline.

## Universities & institutions (9)

- [**Aix-Marseille Université (DIRCOM portals)**](https://dircom-prod.univ-amu.fr/securite.html) · `dircom-digital@univ-amu.fr` · **Safe harbor:** Explicit · **Recognition:** Letter · EN
  Scope limited to DIRCOM digital tools: dircom-prod.univ-amu.fr, news.univ-amu.fr (amUNews), boutique.univ-amu.fr (amUBoutique) and their modules; other AMU services are out of scope ("adressez-vous au RSSI"). Report to dircom-digital@univ-amu.fr. Policy states "Nous ne prenons aucune mesure à l'encontre des personnes qui la respectent". No financial reward; name in acknowledgements at fix publication with consent. Policy dated 2026-09-04.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Un signalement effectué dans le respect de la présente politique est traité comme une démarche de bonne foi. Nous ne prenons aucune mesure à l'encontre des personnes qui la respectent, et nous vous informons que l'article 47 de la loi n° 2016-1321 pour une République numérique protège les personnes qui signalent de bonne foi une faille de sécurité à l'Agence nationale de la sécurité des systèmes d'information (ANSSI)."

  </details>

- [**CaenHackYou: Université de Caen Normandie**](https://caenhackyou.fr/security/) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  "nous autorisons expressément les tests"; a practice ground for students, with defined rules (no third-party data access, no DoS, no social engineering, no persistence). Public Hall of Fame credit with consent; no monetary reward. **Restriction:** Open only to students of Université de Caen Normandie reporting from an @etu.unicaen.fr address.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Elle s'engage à ne pas engager de poursuites civiles ou pénales et à ne pas signaler aux autorités toute personne agissant de bonne foi conformément à ces règles."

  </details>

### Passive reporting channels (7)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Université Bordeaux Montaigne**](https://etu.u-bordeaux-montaigne.fr/fr/aide/declarer-un-incident-de-securite-informatique.html) (`rssi@u-bordeaux-montaigne.fr`, FR) - rssi@u-bordeaux-montaigne.fr for security incidents (incident-phishing@ for phishing); mid-size humanities university; classic rarely-known target.
- [**Université de La Rochelle**](https://services-numeriques.univ-larochelle.fr/conseil-en-securite-informatique) (`rssi@univ-lr.fr`, FR) - Small-mid Atlantic-coast university; rssi@univ-lr.fr + abuse@univ-lr.fr; smaller web surface, very low competition.
- [**Université de Lille**](https://ssi.univ-lille.fr/plan-et-contact) (`rssi@univ-lille.fr`, FR) - Request written acknowledgment; the one French university explicitly routing "tout visiteur externe" (any external visitor) incident reports to a named service (copy rssi@univ-lille.fr); large university, very low external-researcher competition.
- [**Université de Lorraine**](https://numerique.univ-lorraine.fr/organisation/securite-des-systemes-dinformation) (`rssi@univ-lorraine.fr`, FR) - Mature SSI governance (three named RSSI + per-component CSSI, escalation to CERT-RENATER)
- [**Université de Montpellier**](https://numerique.umontpellier.fr/assistance-aux-usagers/foire-aux-questions/que-faire-si-je-suis-victime-dun-incident-de-securite-avere-comme-la-compromission-dun-serveur-de-services-externes-ou-un-vol-de-donnees/) (`contact-rssi@umontpellier.fr`, FR) - Official FAQ routes server compromise/data theft to contact-rssi@umontpellier.fr; large research university.
- [**Université de Strasbourg**](https://www.unistra.fr/.well-known/policy.txt) (EN) - University of Strasbourg security.txt explicitly warns of prosecution without testing safe harbor.
- [**Université Gustave Eiffel**](https://nouveaux-arrivants.univ-eiffel.fr/informatique-1) (`protectiondesdonneesdpo@univeiffel.fr`, FR) - Data-compromising incidents must be reported to the RSSI and DPO (named contacts on the official LCS page); use the institutional RSSI address and copy the DPO for personal-data findings;. The DPO address appears in two variants in snippets (protectiondesdonneesdpo@univeiffel.fr / protectiondesdonnees-dpo@univ-eiffel.fr); confirm live before sending.

---
*Auto-generated from [`data/`](../../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*
