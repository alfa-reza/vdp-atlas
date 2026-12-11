# Argentina

[Back to Home](../../../README.md) · [Guide](../../../GUIDE.md)

**6 active VDPs/bounties** · **16 passive channels** · [National government (2)](#national-government-2) · [Subnational governments (6)](#subnational-governments-6) · [Companies & platforms (9)](#companies--platforms-9) · [Universities & institutions (5)](#universities--institutions-5)

## National government (2)

### Passive reporting channels (2)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**ARCA (Agencia de Recaudación y Control Aduanero): Vulnerability Disclosure Form**](https://servicioscf.arca.gob.ar/vdp/) (ES) - Minimal intake. The page only offers a vulnerability report form for ARCA services; anonymous reports are possible with an alias and an email. No scope, safe harbor, disclosure timeline or recognition is published. Treat as a notification channel, not an authorized testing program.
- [**CERT.ar**](https://www.argentina.gob.ar/jefatura/innovacion-publica/ssetic/direccion-nacional-ciberseguridad/cert-ar/reportar-un-incidente) (ES) - Public form accepts vulnerability findings, anonymous reporting possible; best government channel in South America track.

## Subnational governments (6)

- [**OsTigerLab**](https://ostigerlab.com/seguridad.php) · `security@ostigerlab.com` · **Safe harbor:** None · **Recognition:** Certificate, Hall of Fame, Letter, Thank-you credit · ES
  Official security policy with response SLAs and multiple recognition forms, but no explicit legal safe harbor clause.

### Passive reporting channels (5)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**BA-CSIRT CABA**](https://buenosaires.gob.ar/jefatura-de-gabinete/centro-de-ciberseguridad/quienes-somos-y-que-hacemos) (`ciberseguridad@ba-csirt.gob.ar`, ES) - Permission-first channel; passive findings only.
- [**CSIRT-NQN Neuquén**](https://csirt-nqn.neuquen.gov.ar/) (ES) - Incident form oriented to provincial agencies; permission-first channel.
- [**CSIRT-PBA Buenos Aires Province**](https://www.ciberseguridad.gba.gob.ar/) (ES) - Portal content unverified (429); permission-first channel.
- [**Entre Ríos - Dirección General de Informática**](https://portal.entrerios.gov.ar/modernizacion/informatica/ps/seguridad/1410) (ES) - Provincial, internally oriented; permission-first.
- [**Mendoza Province**](https://boe.mendoza.gov.ar/publico/pdf_pedido/2ca2e0a960c54303b4071b193e8a3b30131ab86d08) (ES) - ⚠️ Testing prohibited; channel not yet active. Program is not yet active (~13 Dec 2026) and no public reporting channel (form, email, or security.txt) is live yet; do not test.

## Companies & platforms (9)

- [**Cobratia**](https://cobratia.com/seguridad/) · **Safe harbor:** Explicit · **Recognition:** Letter · ES
  Request written credit; multi-tenant billing/CRM SaaS with security.txt; check security.txt live for SLA/recognition.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "No iniciamos acciones legales contra quien investigue siguiendo esta política."

  </details>

- [**InvGate**](https://www.invgate.com/vulnerability-disclosure) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · EN/ES
  Product-changelog credit; demo account provided; verify triage SLA live.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "To encourage security research and responsible disclosure of security-related vulnerabilities, hereby InvGate states that will not pursue civil or criminal action nor send notice to law enforcement forces for accidental or good faith violations of InvGate's Responsible Vulnerability Disclosure Program's Terms and Conditions ("the RVDP policy")."

  </details>

- [**RENOVA SA (Grupo Viterra)**](https://renova.com.ar/) · **Safe harbor:** Explicit · **Recognition:** Thank-you credit · ES
  RENOVA SA publishes its own responsible disclosure document as a PDF and routes submissions to a Zerocopter-hosted form. The policy commits to legal non-action when its guidelines are followed, allows anonymous reports, and offers public credit as a collaborator.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Nos comprometemos a no iniciar acciones legales si al momento de reportar las posibles vulnerabilidades se siguen estrictamente los lineamientos aquí expuestos, siempre en cumplimiento de la normativa aplicable."

  </details>

- [**Tech del Fuego**](https://www.techdelfuego.com/legal/divulgacion/) · **Safe harbor:** None · **Recognition:** Thank-you credit · ES
  Public recognition with consent; non-prosecution guarantee; ack ≤5 workdays.

- [**Vanthal**](https://vanthal.com/seguridad/divulgacion) · `contacto@vanthal.com` · **Safe harbor:** Unknown · ES/EN
  Argentine business management platform for SMEs with a Spanish-language disclosure page. Listed in diodb as full safe harbor (unverified)

### Passive reporting channels (4)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Boldt / B-Gaming**](https://www.boldt.com.ar/category/uncategorised/) (ES) - ⚠️ Testing prohibited; passive/incidental findings only. Passive findings only: vulnerability scanning explicitly out of scope, explicitly no economic reward; provincial lottery-systems operator; do not test actively.
- [**CSIRT Córdoba**](https://csirtcordoba.ar/) (ES) - Public email not found; permission-first channel.
- [**Flybondi**](https://flybondi.com) (`engineering-security@flybondi.com`, ES/EN) - Institutional RFC 9116 file served at /.well-known/security.txt with a real engineering security contact and preferred languages es, en. No public policy page was found. The Expires field (2025-12-02) is in the past, so the file is stale, but it is still served live.
- [**Lemon Cash**](https://lemon.me) (`cybersecuri@lemon.me`, EN) - Lemon Cash, an Argentine crypto wallet, publishes an institutional security.txt with an email contact and asks researchers to use the exclusive subject BugBounty. The file has no Policy or safe-harbor clause, so no testing authorization is claimed.

## Universities & institutions (5)

### Passive reporting channels (5)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**CERTUNLP (Universidad Nacional de La Plata): CSIRT**](https://www.cert.unlp.edu.ar/) (ES) - University CSIRT for unlp.edu.ar (IPv4 163.10.0.0/16, IPv6 2800:340::/32, ASN 5692). It accepts reports of vulnerabilities in software and protocols from anyone who believes they detected an incident. No VDP terms, scope authorization or safe harbor are published; this is a passive incident channel.
- [**Ciberseguridad UNCo (Universidad Nacional del Comahue)**](https://ciberseguridad.uncoma.edu.ar/) (`ciberseguridad@central.uncoma.edu.ar`, ES) - Cybersecurity area of the Universidad Nacional del Comahue. The site publishes security advisories and asks that computer incidents be reported to ciberseguridad@central.uncoma.edu.ar or by phone at +54 9299 4490317. No safe harbor, reward or recognition is stated.
- [**CSIRT de ARIU (Asociación de Redes de Interconexión Universitaria)**](https://riu.edu.ar/csirt-ciberseguridad/) (ES) - CSIRT of ARIU, the association that runs the EDU.AR domain and interconnects Argentine national universities. The CSIRT page says its target community is the education system using EDU.AR domains, national universities and organisations on AS4270; incident reports are filed through an access-request form on the reporte-incidente page. An RFC 2350 profile is linked. No safe harbor or reward is stated.
- [**CSIRT UNC (Universidad Nacional de Córdoba)**](https://csirt.unc.edu.ar/) (`incidentes@csirt.unc.edu.ar`, ES) - CSIRT of the Universidad Nacional de Córdoba. Its reporting page says anyone who believes they detected a cybersecurity incident linked to a UNC IT service can report it by email to incidentes@csirt.unc.edu.ar. No safe harbor, reward or recognition is stated.
- [**Universidad de San Andrés**](https://www.udesa.edu.ar/) (`dpizzoli@udesa.edu.ar`, ES) - Institutional security.txt (RFC 9116) published on the Universidad de San Andrés domain. It lists dpizzoli@udesa.edu.ar as the contact and expires on 2027-10-19. No policy, safe harbor, reward or recognition is stated.

---
*Auto-generated from [`data/`](../../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*
