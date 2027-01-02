# Morocco

[Back to Home](../../../README.md#browse-directory) · [Guide](../../../GUIDE.md) · [Bahasa Indonesia](../id/Morocco.md)

**9 active VDPs/bounties** · **12 passive reporting channels**

[National government (2)](#national-government-2) · [Subnational governments (1)](#subnational-governments-1) · [Companies & platforms (18)](#companies--platforms-18)

## National government (2)

### Passive reporting channels (2)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

<details>
<summary><strong>CERT-BAM (Bank Al-Maghrib)</strong> · self-hosted · passive</summary>

- Policy: https://www.bkam.ma/fr/Cert-bam
- Organization homepage: https://www.bkam.ma/

- Type: passive
- Category: National government
- Domains: bkam.ma
- Channels: email
- Languages: FR, EN
- Notes: Central-bank CERT with PGP key (0xF4A63015). Incident reporting only; no public VDP, scope, recognition or SLA. maCERT (already catalogued) is the national channel.
- Source: vdp-atlas

</details>

<details>
<summary><strong>maCERT / DGSSI</strong> · self-hosted · passive</summary>

- Email: contact-macert@dgssi.gov.ma
- Organization homepage: https://www.dgssi.gov.ma/

- Type: passive
- Category: National government
- Domains: dgssi.gov.ma
- Channels: email
- Languages: FR
- Notes: no recognition promised; contact-macert@dgssi.gov.ma; active CVE bulletins; passive-findings channel
- Source: vdp-atlas

</details>

## Subnational governments (1)

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

<details>
<summary><strong>CARCS</strong> · self-hosted · passive</summary>

- security.txt: https://carcs.gov.ma/.well-known/security.txt
- Email: security@safe-hosting.net
- Organization homepage: https://carcs.gov.ma/

- Type: passive
- Category: Subnational governments
- Domains: carcs.gov.ma
- Channels: email, security_txt
- Notes: no recognition promised; passive-findings channel; one of only 3 Moroccan gov sites (of 195) with its own security.txt; contact is the hosting vendor (security@safe-hosting.net); institution identity unconfirmed (presumed regional agriculture chamber); passive findings only
- Source: vdp-atlas

</details>

## Companies & platforms (18)

<details>
<summary><strong>delaware Morocco</strong> · self-hosted · active · Thank-you credit · safe harbor: Explicit</summary>

- Policy: https://www.delaware.pro/en-ma/responsible-disclosure
- Organization homepage: https://www.delaware.pro/

- Type: active
- Category: Companies & platforms
- Domains: delaware.pro
- Channels: portal
- Languages: EN
- Safe harbor: Explicit
- Safe harbor evidence: If you did follow the instructions as mentioned here above, we will not take any legal action against you in regard to the report,
- Recognition: Thank-you credit
- Notes: finder name published; response in 5 workdays with evaluation + ETA; PGP available; IT-consulting group's Morocco entity (not Delaware, USA)
- Source: vdp-atlas

</details>

<details>
<summary><strong>KaperX (Kaper Group SARL)</strong> · self-hosted · active · Thank-you credit · safe harbor: Explicit</summary>

- Policy: https://kaperx.ma/en/securite/
- security.txt: https://kaperx.ma/.well-known/security.txt
- Email: securite@kaperx.ma
- Organization homepage: https://kaperx.ma/

- Type: active
- Category: Companies & platforms
- Domains: kaperx.ma
- Channels: email, security_txt
- Languages: EN, FR, AR
- Safe harbor: Explicit
- Safe harbor evidence: We take no legal action against good-faith research that follows the rules on this page.
- Recognition: Thank-you credit
- Notes: Moroccan digital services company (Kaper Group, Casablanca) with a public responsible disclosure policy, an RFC 9116 security.txt and an explicit no-legal-action commitment for good-faith research. No bug bounty and no payment; researchers may be credited by name.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Karizma Conseil / Karizma One</strong> · self-hosted · active · safe harbor: Explicit</summary>

- Policy: https://www.karizma.ma/centre-de-confiance
- Email: support@karizma.ma
- Organization homepage: https://www.karizma.ma/

- Type: active
- Category: Companies & platforms
- Domains: karizma.ma
- Channels: email
- Languages: FR, EN, AR
- Safe harbor: Explicit
- Safe harbor evidence: Nous ne poursuivons pas une recherche menée de bonne foi dans ces règles.
- Notes: ack + updates until fix (no HoF promised); ERP/Odoo scope (auth, per-record access, API); report to support@karizma.ma with subject [SECURITE]
- Source: vdp-atlas

</details>

<details>
<summary><strong>Pathé Cinémas Maroc</strong> · self-hosted · active · Discretionary reward · safe harbor: Explicit</summary>

- Policy: https://www.pathe.ma/fr/info/cvd
- Organization homepage: https://www.pathe.ma/

- Type: active
- Category: Companies & platforms
- Domains: pathe.ma
- Channels: portal
- Languages: FR
- Safe harbor: Explicit
- Safe harbor evidence: Nous n'engagerons aucune action en justice contre vous à propos du signalement dès lors que vous respectez nos conditions.
- Reward: Discretionary reward
- Recognition: Thank-you credit
- Notes: Group CVD shared across pathe.ma, s./c.pathe.ma and the common mobile apps, alongside France, Netherlands, Belgium, Switzerland, Senegal, Tunisia and Côte d'Ivoire. Response within 5 business days. No participant cap. No AI rules stated.
- Source: vdp-atlas

</details>

<details>
<summary><strong>SecureWeb</strong> · self-hosted · active · Hall of Fame</summary>

- Policy: https://secureweb.ma/secureweb-vulnerability-disclosure-program/
- security.txt: https://secureweb.ma/.well-known/security.txt
- Email: report@secureweb.ma
- Organization homepage: https://secureweb.ma/

- Type: active
- Category: Companies & platforms
- Domains: secureweb.ma
- Channels: email, security_txt
- Languages: EN
- Recognition: Hall of Fame
- Notes: Web security company. Its Vulnerability Disclosure Program covers secureweb.ma and hack.secureweb.ma, with email intake at report@secureweb.ma and acknowledgement within two business days. No monetary rewards; valid reports are meant to be listed in a Hall of Fame, although the acknowledgements URL published in security.txt returned HTTP 404 when checked.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Sentinel Studio</strong> · self-hosted · active · Hall of Fame · safe harbor: Explicit</summary>

- Policy: https://www.sentinelstudio.ma/security-policy
- Organization homepage: https://www.sentinelstudio.ma/

- Type: active
- Category: Companies & platforms
- Domains: sentinelstudio.ma
- Channels: portal
- Languages: EN
- Safe harbor: Explicit
- Safe harbor evidence: We will not pursue legal action against researchers who discover and report vulnerabilities in good faith, provided they adhere to the guidelines on this page.
- Recognition: Hall of Fame
- Notes: Security Acknowledgments for every valid report; ack 48h
- Source: vdp-atlas

</details>

<details>
<summary><strong>Sisal Jeux Maroc</strong> · self-hosted · active · Discretionary reward · safe harbor: Explicit · restricted</summary>

- Policy: https://www.coteetsport.ma/politique-divulgation-responsable
- Organization homepage: https://www.coteetsport.ma/

- Type: active
- Category: Companies & platforms
- Domains: coteetsport.ma
- Channels: portal
- Languages: EN, FR
- Safe harbor: Explicit
- Safe harbor evidence: Ne pas engager d'actions légales contre les chercheurs en sécurité qui signalent des vulnérabilités en suivant cette politique
- Reward: Discretionary reward
- Restriction: other: minimum age 18
- Notes: Manual testing preferred; automated tooling limited to 5 req/s. Broad web vulnerability classes in scope; DoS, social engineering and third-party services excluded. Initial response in "a few business days"; no fix SLA published. No foreign-researcher limit. No AI rules stated.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Skyline IS</strong> · self-hosted · active · Thank-you credit · safe harbor: Explicit</summary>

- Policy: https://www.skylineis.com/en/security
- Organization homepage: https://www.skylineis.com/

- Type: active
- Category: Companies & platforms
- Domains: skylineis.com
- Channels: portal
- Languages: EN, FR
- Safe harbor: Explicit
- Safe harbor evidence: We will not initiate legal action against you solely for activity that fully complies with its terms.
- Recognition: Thank-you credit
- Notes: public thanks with permission; explicitly no monetary reward; ack ≤3 workdays; AI/automated tools under same scope rules, no unbounded autonomous pentesting
- Source: vdp-atlas

</details>

<details>
<summary><strong>Webnox Gestion Cloud</strong> · self-hosted · active · safe harbor: Explicit</summary>

- Policy: https://www.webnox-gestion.com/mentions-legales
- Organization homepage: https://www.webnox-gestion.com/

- Type: active
- Category: Companies & platforms
- Domains: webnox-gestion.com
- Channels: portal
- Languages: FR
- Safe harbor: Explicit
- Safe harbor evidence: Aucune action légale ne sera engagée contre un chercheur agissant de bonne foi dans le cadre d'une divulgation responsable.
- Notes: no recognition promised; ack 48 working hours; small SaaS (invoicing/stock/CRM) with broad IDOR/business-logic surface; disclosure clause is section 9 of the legal notice
- Source: vdp-atlas

</details>

### Passive reporting channels (9)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

<details>
<summary><strong>datasouv.ma</strong> · self-hosted · passive</summary>

- security.txt: https://datasouv.ma/.well-known/security.txt
- Organization homepage: https://datasouv.ma/

- Type: passive
- Category: Companies & platforms
- Domains: datasouv.ma
- Channels: security_txt
- Languages: FR, EN, AR
- Notes: security.txt points its Policy field to a privacy-policy anchor (`#securite-divulgation-responsable`). No standalone VDP text, scope or SLA observed. Passive only.
- Source: vdp-atlas

</details>

<details>
<summary><strong>EDU-CERT / MARWAN</strong> · self-hosted · passive</summary>

- Organization homepage: https://www.educert.ma/

- Type: passive
- Category: Companies & platforms
- Domains: educert.ma
- Languages: FR, EN
- Notes: no recognition promised; academic CSIRT for MARWAN institutions; email/PGP not yet obtained; passive-findings channel
- Source: vdp-atlas

</details>

<details>
<summary><strong>EnvoiSMS.ma</strong> · self-hosted · passive</summary>

- Policy: https://envoisms.ma/en/security/
- Organization homepage: https://envoisms.ma/

- Type: passive
- Category: Companies & platforms
- Domains: envoisms.ma
- Channels: portal
- Languages: EN, FR
- Notes: no recognition promised; passive-findings channel; ack 24 working hours; CPaaS SMS/OTP/WhatsApp API surface; confirm safe harbor in the live security.txt Policy before active testing
- Source: vdp-atlas

</details>

<details>
<summary><strong>Harch Atelier</strong> · self-hosted · passive</summary>

- Policy: https://atelier.harchcorp.com/atelier/trust
- Organization homepage: https://atelier.harchcorp.com/

- Type: passive
- Category: Companies & platforms
- Domains: atelier.harchcorp.com
- Channels: portal
- Languages: FR
- Notes: no recognition promised; ack 24 work hours, critical first response 4 hours; confirm security email + authorization in writing before active testing
- Source: vdp-atlas

</details>

<details>
<summary><strong>Hisab.ma</strong> · self-hosted · passive</summary>

- Policy: https://hisab.ma/en/security
- Email: contact@hisab.ma
- Organization homepage: https://hisab.ma/

- Type: passive
- Category: Companies & platforms
- Domains: hisab.ma
- Channels: email
- Languages: EN
- Notes: no recognition promised; passive-findings channel; founder reads and answers reports personally (contact@hisab.ma); e-invoicing platform; start with passive findings
- Source: vdp-atlas

</details>

<details>
<summary><strong>KFC (kfc.ma)</strong> · self-hosted · passive · Thank-you credit</summary>

- Policy: https://www.kfc.ma/security

- Type: passive
- Category: Companies & platforms
- Domains: kfc.ma
- Channels: email
- Languages: EN
- Recognition: Thank-you credit
- Notes: The page describes an async decision/engineering product, not the restaurant chain. 72-hour acknowledgement target; no scope, SLA or legal protection. RFC 9116 contact details referenced. Passive only.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Sahha.ma</strong> · self-hosted · passive</summary>

- Policy: https://sahha.ma/en/securite
- Organization homepage: https://sahha.ma/

- Type: passive
- Category: Companies & platforms
- Domains: sahha.ma
- Channels: portal
- Languages: FR, EN
- Notes: no recognition promised; passive-findings channel; ack 48h, asks 90 days before disclosure; scope *.sahha.ma; ⚠️ health data; own account only, never touch other patients' data
- Source: vdp-atlas

</details>

<details>
<summary><strong>Tractis</strong> · self-hosted · passive</summary>

- Policy: https://tractis.ma/fr/securite
- security.txt: https://tractis.ma/.well-known/security.txt
- Email: support@tractis.ma
- Organization homepage: https://tractis.ma/

- Type: passive
- Category: Companies & platforms
- Domains: tractis.ma
- Channels: security_txt, email
- Languages: FR, AR, EN
- Notes: Moroccan public-procurement SaaS platform. Its RFC 9116 security.txt gives support@tractis.ma as the private reporting contact and points to the security and data-protection page; the file states that no bug bounty runs at this time and asks reporters to allow time for remediation before public disclosure.
- Source: vdp-atlas

</details>

<details>
<summary><strong>VEXT-CERT (Vext Labs / Best Partner SARL)</strong> · self-hosted · passive</summary>

- Policy: https://vext.ma/.well-known/rfc2350.txt
- Contact: https://vext.ma/security
- security.txt: https://vext.ma/.well-known/security.txt
- Email: cert@vext.ma
- Organization homepage: https://vext.ma/
- PGP key: https://vext.ma/pgp-key.txt

- Type: passive
- Category: Companies & platforms
- Domains: vext.ma
- Channels: security_txt, email, cert
- Languages: FR, EN, ES, AR, PT
- Notes: Moroccan cybersecurity provider and private CSIRT in Casablanca. Its RFC 9116 security.txt lists cert@vext.ma, security@vext.ma and abdel@vext.ma plus a PGP key, and its RFC 2350 document describes a coordinated disclosure policy with a 90-day remediation window. No safe harbor statement or reward is published.
- Source: vdp-atlas

</details>

---
*Auto-generated from [`data/`](../../../data/) and validated against primary sources. Full metadata: [`data/self-hosted/ma.json`](../../../data/self-hosted/ma.json). See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*
