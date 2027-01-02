# Colombia

[Back to Home](../../../README.md#browse-directory) · [Guide](../../../GUIDE.md) · [Bahasa Indonesia](../id/Colombia.md)

**2 active VDPs/bounties** · **6 passive reporting channels**

[National government (1)](#national-government-1) · [Subnational governments (1)](#subnational-governments-1) · [Companies & platforms (4)](#companies--platforms-4) · [Universities & institutions (2)](#universities--institutions-2)

## National government (1)

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

<details>
<summary><strong>ColCERT</strong> · self-hosted · passive</summary>

- Contact: https://www.colcert.gov.co/800/articles-282135_Infografia_Procedimiento_Gestion_de_Incidentes_de_Seguridad_Digital_COLCERT_V2.pdf
- Email: contacto@colcert.gov.co
- Organization homepage: https://www.colcert.gov.co/

- Type: passive
- Category: National government
- Domains: colcert.gov.co
- Channels: email
- Languages: ES
- Notes: no recognition promised; passive-findings channel; contacto@colcert.gov.co, single national contact point
- Source: vdp-atlas

</details>

## Subnational governments (1)

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

<details>
<summary><strong>Bogotá CSIRT Distrital</strong> · self-hosted · passive</summary>

- Policy: https://tic.bogota.gov.co/
- Organization homepage: https://bogota.gov.co/

- Type: passive
- Category: Subnational governments
- Domains: tic.bogota.gov.co
- Channels: portal
- Languages: ES
- Notes: new 2026 structure; permission-first channel; passive findings only
- Source: vdp-atlas

</details>

## Companies & platforms (4)

<details>
<summary><strong>Starkapital</strong> · self-hosted · active · Thank-you credit · safe harbor: Partial</summary>

- Policy: https://starkapital.com/legal/divulgacion-de-vulnerabilidades/
- security.txt: https://starkapital.com/.well-known/security.txt
- Email: security@starkapital.com
- Organization homepage: https://starkapital.com/

- Type: active
- Category: Companies & platforms
- Domains: starkapital.com
- Channels: email, security_txt
- Languages: ES, EN
- Safe harbor: Partial
- Safe harbor evidence: Starkapital no iniciará acciones legales contra quien reporte una vulnerabilidad de buena fe y dentro de estas reglas
- Recognition: Thank-you credit
- Notes: Colombian fintech (vehicle credit) in Bogota. Publishes a vulnerability disclosure policy and an RFC 9116 security.txt pointing to security@starkapital.com. The policy page is labeled a structured draft pending legal review, but it is live and states that good-faith research within its rules is authorized and will not be treated as abusive access. No monetary rewards; public thanks offered after the fix. The policy page currently labels itself a structured draft pending legal validation, so the no-legal-action commitment is recorded as partial.
- Source: vdp-atlas

</details>

<details>
<summary><strong>ZATO I.A SAS</strong> · self-hosted · active · Appreciation letter · safe harbor: Explicit</summary>

- Policy: https://zatoautopilotbot.com/security.html
- Organization homepage: https://zatoautopilotbot.com/

- Type: active
- Category: Companies & platforms
- Domains: zatoautopilotbot.com
- Channels: portal
- Languages: ES
- Safe harbor: Explicit
- Safe harbor evidence: ZATO no emprenderá acciones legales contra investigadores que actúen de buena fe conforme a este proceso.
- Recognition: Appreciation letter
- Notes: request written credit; ack ≤2 workdays, progress updates ≤15 workdays; verify exact reporting email live
- Source: vdp-atlas

</details>

### Passive reporting channels (2)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

<details>
<summary><strong>CSIRT LumaCloud (Grupo Luma)</strong> · self-hosted · passive</summary>

- Policy: https://lumacloud.co/csirt/rfc-2350
- Program: https://lumacloud.co/csirt
- Contact: https://forms.zohopublic.com/lumasas/form/ReportarIncidente/formperma/nc_7REjF1UvcGo_QcqOH9F7lkXiFMCh0vkoxn1BRN6k
- Email: csirt@lumacloud.co
- Organization homepage: https://lumacloud.co/

- Type: passive
- Category: Companies & platforms
- Domains: lumacloud.co
- Channels: form, email, cert
- Languages: ES, EN
- Notes: Colombian cybersecurity and cloud provider in Bogota operating a CSIRT with an RFC 2350 policy. Incidents or vulnerabilities can be reported through a public Zoho form or csirt@lumacloud.co, 24/7; the page says you do not need to be a customer when urgency warrants. No safe-harbor authorization or reward is stated.
- Source: vdp-atlas

</details>

<details>
<summary><strong>SkyFall IT Security</strong> · self-hosted · passive</summary>

- Policy: https://www.skyfallitsecurity.com.co/reporte-vulnerabilidades
- Organization homepage: https://www.skyfallitsecurity.com.co/

- Type: passive
- Category: Companies & platforms
- Domains: skyfallitsecurity.com.co
- Channels: portal
- Languages: ES
- Notes: ⚠️ No testing authorization; written permission first / channel not yet active. recognition only if agreed beforehand; permission-first pure: policy explicitly states it is NOT a testing authorization; ack target ≤5 workdays
- Source: vdp-atlas

</details>

## Universities & institutions (2)

### Passive reporting channels (2)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

<details>
<summary><strong>UNAD CSIRT Académico (Universidad Nacional Abierta y a Distancia)</strong> · self-hosted · passive</summary>

- Policy: https://selloeditorial.unad.edu.co/images/Documentos/ciberseguridad/Vulnerabilidades-Ciberseguridad.pdf
- Organization homepage: https://selloeditorial.unad.edu.co/

- Type: passive
- Category: Universities & institutions
- Domains: selloeditorial.unad.edu.co
- Channels: email
- Languages: ES
- Notes: Guide "Gestión de Vulnerabilidades de Ciberseguridad" v1.0 (17/06/2024). It describes user detection/reporting, ticket creation, communication to the asset owner and validation of the fix. Web: https://csirt.unad.edu.co. No public safe harbor, reward or recognition.
- Source: vdp-atlas

</details>

<details>
<summary><strong>Universidad Mariana</strong> · self-hosted · passive</summary>

- security.txt: https://www.umariana.edu.co/.well-known/security.txt
- Email: seguridad@umariana.edu.co
- Organization homepage: https://www.umariana.edu.co/

- Type: passive
- Category: Universities & institutions
- Domains: umariana.edu.co
- Channels: email, security_txt
- Languages: ES
- Notes: Institutional security.txt from Universidad Mariana in Popayán (Colombia) with a dedicated security mailbox and a 2027 expiry. The file links no policy, so no safe-harbor or reward terms are published.
- Source: vdp-atlas

</details>

---
*Auto-generated from [`data/`](../../../data/) and validated against primary sources. Full metadata: [`data/self-hosted/co.json`](../../../data/self-hosted/co.json). See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*
