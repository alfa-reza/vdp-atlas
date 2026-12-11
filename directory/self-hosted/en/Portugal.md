# Portugal

[Back to Home](../../../README.md) · [Guide](../../../GUIDE.md)

**5 active VDPs/bounties** · **9 passive channels** · [National government (1)](#national-government-1) · [Subnational governments (4)](#subnational-governments-4) · [Companies & platforms (4)](#companies--platforms-4) · [Universities & institutions (5)](#universities--institutions-5)

## National government (1)

- [**CERT.PT / CNCS**](http://www.cncs.gov.pt/docs/1782487642.pdf) · `cert@cert.pt` · **Safe harbor:** None · PT
  Open to international researchers. CERT.PT is Portugal's national CVD coordinator: accepts vulnerability notifications from anyone, acts as trusted intermediary with vendors/entities, anonymity on request, ack ≤72h, public disclosure after 90 days (software) / 180 days (hardware); public policy states safe harbor terms.

## Subnational governments (4)

- [**Universidade Politécnica da Guarda**](https://csirt.ipg.pt/vdp/) · **Safe harbor:** Explicit · **Recognition:** Hall of Fame, Letter · PT
  CSIRT vulnerability disclosure policy with explicit safe harbor and official recommendation letters.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "A UPG compromete-se a não encetar ações legais, civis ou criminais contra qualquer investigador que reporte vulnerabilidades em estrita conformidade com os termos desta política."

  </details>

### Passive reporting channels (3)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Açores SOC - Governo Regional dos Açores**](https://autarquias.azores.gov.pt/.well-known/security.txt) (`soc@azores.gov.pt`, PT/EN) - Open to international researchers. Regional security.txt covering autarquias + regional portals; ⚠️ security.txt expired 2025-11-27; confirm the mailbox is monitored before sending details.
- [**Madeira GCPD / Direção Regional de Informática**](https://www.madeira.gov.pt/gcpd/) (`gcpd@madeira.gov.pt`, PT) - Regional digital-compliance/cybersecurity office; weak channel; CERT.PT remains the main route.
- [**Município de Braga - CISIC**](https://form.jotform.com/231852291963361) (`tic.incidentes@cm-braga.pt`, PT) - Municipal incident-communication form; tic.incidentes@cm-braga.pt (from the official CISIC form PDF; linking page on cm-braga.pt not found; verify live)

## Companies & platforms (4)

- [**Altice Labs**](https://www.alticelabs.com/vdp/) · **Safe harbor:** None · EN
  Technology arm of the Altice group in Portugal (Aveiro). Coordinated Vulnerability Disclosure Policy covering products, software and services developed by Altice Labs; reports via the form at alticelabs.com/vdp-submit. The policy lists prohibited activities but makes no explicit safe-harbor commitment.
  <details><summary>Policy links</summary>

  - **Submission URL:** https://www.alticelabs.com/vdp-submit

  </details>

- [**MC (MCretail, SGPS, S.A. / Sonae MC)**](https://mc.sonae.pt/divulgacao-responsavel-de-vulnerabilidades/) · `rvd@mc.pt` · **Safe harbor:** Explicit · PT/EN
  Portuguese retail group (Continente supermarkets and other brands). Reports by email to rvd@mc.pt in Portuguese or English, PGP key available (fingerprint CFAD33CFBE9F567E6ABF60D6AF94843AA68B876E6). The policy explicitly states it is not a bug bounty programme. Scope covers the MC brand web services listed on the page.
  <details><summary>Safe harbor quote</summary>

  - **Safe harbor quote:** "Caso as atividades de descoberta de vulnerabilidades sejam realizadas de boa-fé e de acordo com as disposições e espírito do presente documento, a MC considerará as atividades como autorizadas e não recomendará ou perseguirá qualquer ação judicial contra os responsáveis, promovendo sim a colaboração por forma a perceber e remediar as vulnerabilidades reportadas."

  </details>

- [**NOS Comunicações S.A.**](https://www.nos.pt/en/institutional/sustainability/responsible-conduct/security-and-privacy/cybersecurity-responsible-disclosure-of-vulnerabilities) · `sec.rvd@nos.pt` · **Safe harbor:** Unknown · **Recognition:** Hall of Fame · EN/PT
  NOS Comunicações, a Portuguese media and telecommunications company, runs a public vulnerability disclosure program. Listed in diodb as partial safe harbor (unverified)
  <details><summary>Policy links</summary>

  - **Hall of Fame link:** https://www.nos.pt/en/institutional/sustainability/responsible-conduct/security-and-privacy/cybersecurity-responsible-disclosure-of-vulnerabilities/cybersecurity-and-recognition
  - **Submission URL:** https://www.nos.pt/.well-known/security.txt

  </details>

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**TAP Air Portugal**](https://www.flytap.com/) (`vdr@tap.pt`, EN/PT) - Portugal's flag carrier. Self-published VDP at flytap.com covering flytap.com, tapairportugal.com, tap.pt and related domains. Reports by email to vdr@tap.pt (PGP encouraged) or via the linked form. No financial rewards; TAP may name reporters as a reference with approval. No safe-harbor commitment.

## Universities & institutions (5)

### Passive reporting channels (5)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [**Instituto Politécnico de Bragança (IPB)**](https://ipb.pt) (`report.csirt@ipb.pt`, PT/EN) - The Polytechnic Institute of Bragança publishes a PGP-signed RFC 9116 security.txt: report.csirt@ipb.pt for incident response and csirt@ipb.pt as general contact, with a published encryption key. No policy page or safe harbor text is included.
- [**IPV Viseu**](https://www.ipv.pt/csirtipv) (`csirt@sc.ipv.pt`, PT) - Permission first.
- [**Universidade da Beira Interior**](https://ubi.pt) (`csirt@ubi.pt`, PT) - The University of Beira Interior publishes a minimal security.txt directing reports to its CSIRT at csirt@ubi.pt. No policy or safe harbor text is included.
- [**Universidade de Aveiro**](https://www.ua.pt) (`csirt@ua.pt`, PT/EN) - security.txt published by the University of Aveiro routes reports to its CSIRT at csirt@ua.pt, with a PGP encryption key and Portuguese/English as preferred languages. No policy page or safe harbor text is included.
- [**Universidade de Évora**](https://uevora.pt/.well-known/security.txt) (`csirt@uevora.pt`, EN/PT) - Contact csirt@uevora.pt; expires 2030-06-30. Contact channel only, no policy or testing permission.

---
*Auto-generated from [`data/`](../../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*
