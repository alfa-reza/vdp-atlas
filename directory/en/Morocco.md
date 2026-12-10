# Morocco

[Back to Home](../../README.md) · [Guide](../../GUIDE.md)

**7 active VDPs/bounties** · **10 passive channels** · [National government (2)](#national-government-2) · [Subnational governments (1)](#subnational-governments-1) · [Companies & platforms (14)](#companies--platforms-14)

## National government (2)

### Passive reporting channels (2)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**CERT-BAM (Bank Al-Maghrib)**](https://www.bkam.ma/fr/Cert-bam) (FR/EN) - Central-bank CERT with PGP key (0xF4A63015). Incident reporting only; no public VDP, scope, recognition or SLA. MaCERT (already catalogued) is the national channel.
- [**maCERT / DGSSI**](https://www.dgssi.gov.ma/) (`contact-macert@dgssi.gov.ma`, FR) - Active CVE bulletins.

## Subnational governments (1)

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**CARCS**](https://carcs.gov.ma/.well-known/security.txt) (`security@safe-hosting.net`) - One of only 3 Moroccan gov sites (of 195) with its own security.txt; contact is the hosting vendor (security@safe-hosting.net); institution identity unconfirmed (presumed regional agriculture chamber); passive findings only.

## Companies & platforms (14)

- [**delaware Morocco**](https://www.delaware.pro/en-ma/responsible-disclosure) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN
  Finder name published; response in 5 workdays with evaluation + ETA; PGP available; IT-consulting group's Morocco entity (not Delaware, USA)
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "If you did follow the instructions as mentioned here above, we will not take any legal action against you in regard to the report,"

  </details>

- [**Karizma Conseil / Karizma One**](https://www.karizma.ma/centre-de-confiance) · `support@karizma.ma` · **Safe harbor:** Explicit · FR/EN/AR
  Ack + updates until fix (no HoF promised); ERP/Odoo scope (auth, per-record access, API); report to support@karizma.ma with subject [SECURITE].
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Nous ne poursuivons pas une recherche menée de bonne foi dans ces règles."

  </details>

- [**Pathé Cinémas Maroc**](https://www.pathe.ma/fr/info/cvd) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · **Reward:** Discretionary reward · FR
  Group CVD shared across pathe.ma, s./c.pathe.ma and the common mobile apps, alongside France, Netherlands, Belgium, Switzerland, Senegal, Tunisia and Côte d'Ivoire. Response within 5 business days. No participant cap. No AI rules stated.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Nous n'engagerons aucune action en justice contre vous à propos du signalement dès lors que vous respectez nos conditions."

  </details>

- [**Sentinel Studio**](https://www.sentinelstudio.ma/security-policy) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame · EN
  Security Acknowledgments for every valid report; ack 48h.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We will not pursue legal action against researchers who discover and report vulnerabilities in good faith, provided they adhere to the guidelines on this page."

  </details>

- [**Sisal Jeux Maroc**](https://www.coteetsport.ma/politique-divulgation-responsable) · **Safe harbor:** Explicit · **Reward:** Discretionary reward · EN/FR
  Manual testing preferred; automated tooling limited to 5 req/s. Broad web vulnerability classes in scope; DoS, social engineering and third-party services excluded. Initial response in "a few business days"; no fix SLA published. No foreign-researcher limit. No AI rules stated. **Restriction:** minimum age 18.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Ne pas engager d'actions légales contre les chercheurs en sécurité qui signalent des vulnérabilités en suivant cette politique"

  </details>

- [**Skyline IS**](https://www.skylineis.com/en/security) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN/FR
  Public thanks with permission; explicitly no monetary reward; ack ≤3 workdays; AI/automated tools under same scope rules, no unbounded autonomous pentesting.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "We will not initiate legal action against you solely for activity that fully complies with its terms."

  </details>

- [**Webnox Gestion Cloud**](https://www.webnox-gestion.com/mentions-legales) · **Safe harbor:** Explicit · FR
  Ack 48 working hours; small SaaS (invoicing/stock/CRM) with broad IDOR/business-logic surface; disclosure clause is section 9 of the legal notice.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Aucune action légale ne sera engagée contre un chercheur agissant de bonne foi dans le cadre d'une divulgation responsable."

  </details>

### Passive reporting channels (7)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**datasouv.ma**](https://datasouv.ma/.well-known/security.txt) (FR/EN/AR) - security.txt points its Policy field to a privacy-policy anchor (`#securite-divulgation-responsable`). No standalone VDP text, scope or SLA observed. Passive only.
- [**EDU-CERT / MARWAN**](http://www.educert.ma/) (FR/EN) - Academic CSIRT for MARWAN institutions; email/PGP not yet obtained.
- [**EnvoiSMS.ma**](https://envoisms.ma/en/security/) (EN/FR) - Ack 24 working hours; CPaaS SMS/OTP/WhatsApp API surface; confirm safe harbor in the live security.txt Policy before active testing.
- [**Harch Atelier**](https://atelier.harchcorp.com/atelier/trust) (FR) - Ack 24 work hours, critical first response 4 hours; confirm security email + authorization in writing before active testing.
- [**Hisab.ma**](https://hisab.ma/en/security) (`contact@hisab.ma`, EN) - Founder reads and answers reports personally (contact@hisab.ma); e-invoicing platform; start with passive findings.
- [**KFC (kfc.ma)**](https://www.kfc.ma/security) (EN) - The page describes an async decision/engineering product, not the restaurant chain. 72-hour acknowledgement target; no scope, SLA or legal protection. RFC 9116 contact details referenced. Passive only.
- [**Sahha.ma**](https://sahha.ma/en/securite) (FR/EN) - Ack 48h, asks 90 days before disclosure; scope *.sahha.ma; ⚠️ health data; own account only, never touch other patients' data.

---
*Auto-generated from [`data/`](../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../CONTRIBUTING.md) to suggest updates.*
