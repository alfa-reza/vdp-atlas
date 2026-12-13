# Ukraine

[Back to Home](../../../README.md) · [Guide](../../../GUIDE.md)

**4 active VDPs/bounties** · **1 passive channels** · [National government (2)](#national-government-2) · [Companies & platforms (2)](#companies--platforms-2) · [Universities & institutions (1)](#universities--institutions-1)

<details>
<summary><strong>Icon legend</strong></summary>

<img src="../../../assets/icons/banknote.svg" width="14" height="14" alt="monetary bounty"> Monetary bounty · <img src="../../../assets/icons/shield.svg" width="14" height="14" alt="safe harbor"> Safe harbor (as stated) · <img src="../../../assets/icons/trophy.svg" width="14" height="14" alt="Hall of Fame"> Hall of Fame · <img src="../../../assets/icons/certificate.svg" width="14" height="14" alt="certificate"> Certificate · <img src="../../../assets/icons/medal.svg" width="14" height="14" alt="public credit"> Public credit · <img src="../../../assets/icons/mail.svg" width="14" height="14" alt="appreciation letter"> Appreciation letter · <img src="../../../assets/icons/gift.svg" width="14" height="14" alt="swag"> Swag · <img src="../../../assets/icons/lock.svg" width="14" height="14" alt="restricted"> Restricted / invite-only · <img src="../../../assets/icons/inbox.svg" width="14" height="14" alt="passive reporting only"> Passive only

*Absence of an icon does not prove a feature is unavailable; always check the official policy.*

</details>

## National government (2)

- [High Qualification Commission of Judges of Ukraine](https://www.vkksu.gov.ua/.well-known/security.txt)
  <details>
  <summary>Additional information</summary>

  - Contact: `webmaster@vkksu.gov.ua`
  - Domains: `vkksu.gov.ua`
  - Channels: email
  - Ukrainian judicial qualification commission publishes an official security policy for vulnerability reports.

  </details>

### Passive reporting channels (1)

> [!WARNING]
> **No testing authorization or safe harbor.** Report only issues observed passively without scanning or probing.

- [CERT-UA (Computer Emergency Response Team of Ukraine)](https://cert.gov.ua/) <img src="../../../assets/icons/inbox.svg" width="14" height="14" alt="passive reporting only">
  <details>
  <summary>Additional information</summary>

  - Contact: `cert@cert.gov.ua`
  - Submission: https://cert.gov.ua/contact-us
  - security.txt: https://cert.gov.ua/.well-known/security.txt
  - PGP: https://cert.gov.ua/files/cert-ua-pub.asc
  - Languages: UK/EN
  - Domains: `cert.gov.ua`
  - Channels: email, security_txt
  - National CERT of Ukraine under the State Service of Special Communications and Information Protection. Its published security.txt lists cert@cert.gov.ua, telephone contacts and a PGP key; no disclosure policy or safe-harbor statement is published.

  </details>

## Companies & platforms (2)

- [MacPaw](https://macpaw.com/) <img src="../../../assets/icons/banknote.svg" width="14" height="14" alt="monetary bounty"> <img src="../../../assets/icons/shield-check.svg" width="14" height="14" alt="safe harbor"> <img src="../../../assets/icons/medal.svg" width="14" height="14" alt="public credit"> <img src="../../../assets/icons/lock.svg" width="14" height="14" alt="restricted"> Testing must use test accounts only; the bug bounty program itself is hosted on HackerOne.
  <details>
  <summary>Additional information</summary>

  - Contact: `security@macpaw.com`
  - Policy: https://macpaw.com/vulnerability-disclosure-policy
  - security.txt: https://macpaw.com/.well-known/security.txt
  - Safe harbor: Explicit
  - Safe harbor quote: "MacPaw pledges not to initiate any legal actions against researchers for penetrating or attempting to penetrate our systems as long as they adhere to this policy."
  - Recognition: Thank-you credit
  - Reward: Paid bounty (Reports are triaged and rewarded according to the rules of the MacPaw bug bounty program hosted on HackerOne; amounts are not published on the MacPaw policy page.)
  - Languages: EN
  - Domains: `macpaw.com`
  - Channels: security_txt, email
  - Ukrainian software developer (Kyiv). Self-published vulnerability disclosure policy with email intake at security@macpaw.com and explicit no-legal-action pledge. Rewards are handled by its HackerOne bug bounty program, which is separate from the email VDP. Prohibits testing with anything other than test accounts.

  </details>

- [PrivatBank BugBounty](https://privatbank.ua/informational-security) <img src="../../../assets/icons/banknote.svg" width="14" height="14" alt="monetary bounty"> <img src="../../../assets/icons/shield.svg" width="14" height="14" alt="safe harbor"> (partial) <img src="../../../assets/icons/lock.svg" width="14" height="14" alt="restricted"> Researchers must test only with their own (or authorized) accounts and notify the bank at least 3 days before testing.
  <details>
  <summary>Additional information</summary>

  - Submission: https://bugbounty.privatbank.ua/login
  - Safe harbor: Partial
  - Safe harbor quote: "Проведення будь-якого роду тестування вразливості (яка може вплинути на роботу комплексів банку , фін. операції і тд. ) повинно проходити виключно з попередженням банку через відповідний канал (канал пошуку ІТ вразливостей «Слабке місце» ) не менше ніж за 3 дні до проведення тесту."
  - Reward: Paid bounty (Rewards of up to USD 1,000 (paid in hryvnia equivalent) for confirmed and remediated vulnerabilities. The USD 1,000 limit is indicative; for systemic high-risk vulnerabilities the reward may exceed USD 1,000.)
  - Languages: UK
  - Domains: `privatbank.ua`, `pb.ua`, `privat24.ua`
  - Channels: form
  - Self-hosted bug bounty program run by PrivatBank (the portal is bugbounty.privatbank.ua, not a third-party platform). Public pages state rewards up to USD 1,000 and rules requiring researchers to use their own accounts and to notify the bank at least 3 days before testing.

  </details>

## Universities & institutions (1)

- [Kherson State University](https://kspu.edu/) <img src="../../../assets/icons/shield-check.svg" width="14" height="14" alt="safe harbor"> <img src="../../../assets/icons/medal.svg" width="14" height="14" alt="public credit">
  <details>
  <summary>Additional information</summary>

  - Contact: `webmaster@ksu.ks.ua`
  - Policy: https://kspu.edu/security
  - security.txt: https://kspu.edu/.well-known/security.txt
  - Safe harbor: Explicit
  - Safe harbor quote: "Якщо ви дієте в межах цієї політики, повідомляєте про знахідку нам і не завдаєте шкоди даним чи роботі сервісів, Університет не ініціюватиме проти вас дій через таке дослідження."
  - Recognition: Thank-you credit
  - Languages: UK/EN
  - Domains: `kspu.edu`
  - Channels: email, security_txt
  - Ukrainian-language vulnerability reporting page in force since 7 August 2026, with a machine-readable security.txt. It excludes social engineering, physical access and content modification, and says the university has no bug bounty but can publicly thank researchers on request.

  </details>

---
*Auto-generated from [`data/`](../../../data/) and validated against primary sources. See [CONTRIBUTING.md](../../../CONTRIBUTING.md) to suggest updates.*
