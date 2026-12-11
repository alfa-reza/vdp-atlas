<div align="center">

# VDP Atlas

**Curated directory of Vulnerability Disclosure Programs (VDPs), public bug bounties, and official security contacts across 173 countries and global platforms.**

**English** · [Bahasa Indonesia](README-id.md)

![Entries](https://img.shields.io/badge/entries-3077-2563eb) ![Active VDPs](https://img.shields.io/badge/active_VDPs-1908-16a34a) ![Explicit Safe Harbor](https://img.shields.io/badge/explicit_safe_harbor-500-0d9488) [![CircleCI](https://dl.circleci.com/status-badge/img/circleci/Vudu9MpoarwXHDeg4LDXw7/FFbjtPzXd3m2tACKMordgH/tree/main.svg?style=svg)](https://dl.circleci.com/status-badge/redirect/circleci/Vudu9MpoarwXHDeg4LDXw7/FFbjtPzXd3m2tACKMordgH/tree/main)

</div>

---

> [!WARNING]
> **Always read the live official policy before touching any target.**

> [!NOTE]
> As of **2026-12-10**, this directory tracks **3,077 entries** (**1,908 active VDPs & bug bounties** and **1,169 passive reporting channels**). Human review PRs are welcome.
> **Single Source of Truth:** Structured JSON files in [`data/`](data/) are the single source of truth; all `directory/` pages and READMEs are auto-generated.

## Quick Links

| Purpose | Link |
|---|---|
| Learn what labels mean and safe testing rules | [Researcher Guide & Safety Rules](GUIDE.md) |
| Avoid prohibited, broken, or high-risk targets (79) | [Do-Not-Test Warnings](directory/do-not-test.md) |
| Browse global & open-source targets | [Global & Multi-Country Programs](directory/self-hosted/en/global.md) |
| Browse automated platform-hosted listings (unverified) | [Platform Programs](directory/platforms/README.md) |
| Contribute or verify a program via GitHub | [Contribute / Verify a Program](CONTRIBUTING.md) |
| Export JSON / SQLite / CSV / domains locally | [Dataset & Automation](#dataset--automation) |

## Beginner-Friendly Targets

All **31 programs** below currently pass our stricter checks: **explicit written safe harbor**, **live-reviewed policy terms**, and **verified public recognition**.

| Program | Country | Recognition | Language |
|---|---|---|---|
| [**2degrees Coordinated Vulnerability Disclosure**](https://www.2degrees.nz/termsofuse/general/coordinated-vulnerability-disclosure-policy) | [New Zealand](directory/self-hosted/en/New-Zealand.md) | Thank-you credit | EN |
| [**airBaltic**](https://www.airbaltic.com/) | [Latvia](directory/self-hosted/en/Latvia.md) | Thank-you credit | EN/LV |
| [**Astrum Company**](https://www.astrum.company/legal/seguridad/) | [Chile](directory/self-hosted/en/Chile.md) | Thank-you credit | ES |
| [**Banda Aceh-CSIRT**](https://csirt.bandaacehkota.go.id/persyaratan-sertifikat-apresiasi.html) | [Indonesia](directory/self-hosted/en/Indonesia.md) | Certificate | ID |
| [**BlackDogs CSIRT Andorra (BD-CSIRT-AD)**](https://blackdogs.io/) | [Andorra](directory/self-hosted/en/Andorra.md) | Thank-you credit | EN/ES/CA |
| [**Bookify Malta**](https://bookify.mt/legal/vulnerability-disclosure/) | [Malta](directory/self-hosted/en/Malta.md) | Thank-you credit | EN |
| [**Canton of Jura / RCJU**](https://www.jura.ch/scripts/index.aspx?idn=12853) | [Switzerland](directory/self-hosted/en/Switzerland.md) | CVE credit, Thank-you credit | FR/EN |
| [**Cyprus Connect (Topify Consulting Ltd)**](https://cyprusconnect.net/legal/vulnerability-disclosure) | [Cyprus](directory/self-hosted/en/Cyprus.md) | Thank-you credit | EN/EL |
| [**Five Digital Solutions**](https://five.sa/bug-bounty) | [Saudi Arabia](directory/self-hosted/en/Saudi-Arabia.md) | Hall of Fame | AR/EN |
| [**Global IT Firm**](https://www.globalitfirm.net/security.html) | [Liberia](directory/self-hosted/en/Liberia.md) | Thank-you credit | EN |
| [**GovHunter VDP (CSIRT Diskominfo Kabupaten Madiun)**](https://govhunter.madiunkab.go.id/) | [Indonesia](directory/self-hosted/en/Indonesia.md) | Hall of Fame | ID |
| [**Hochschule Bremen (HSB)**](https://www.hs-bremen.de/) | [Germany](directory/self-hosted/en/Germany.md) | Hall of Fame | DE/EN |
| [**Indiana University**](https://informationsecurity.iu.edu/personal-preparedness/disclosure-guidance.html) | [United States](directory/self-hosted/en/United-States.md) | Thank-you credit | EN |
| [**KaperX (Kaper Group SARL)**](https://kaperx.ma/) | [Morocco](directory/self-hosted/en/Morocco.md) | Thank-you credit | EN/FR/AR |
| [**Khepee**](https://khepee.com) | [Nepal](directory/self-hosted/en/Nepal.md) | Thank-you credit | EN |
| [**Lexxen**](https://www.lexxen.com/pt-br/security) | [Brazil](directory/self-hosted/en/Brazil.md) | Letter | PT/EN |
| [**MC (MCretail, SGPS, S.A. / Sonae MC)**](https://mc.sonae.pt/divulgacao-responsavel-de-vulnerabilidades/) | [Portugal](directory/self-hosted/en/Portugal.md) | Thank-you credit | PT/EN |
| [**Neural Technology Solutions, SRL**](https://www.neural.com.do/vulnerability-disclosure/) | [Dominican Republic](directory/self-hosted/en/Dominican-Republic.md) | Thank-you credit | EN/ES |
| [**ONGSEC**](https://www.ongsec.com/en/security.html) | [Turkey](directory/self-hosted/en/Turkey.md) | CVE credit, Letter, Thank-you credit | TR/EN |
| [**Prendy (VENDLY S.A.S.)**](https://prendy.ec/es/security) | [Ecuador](directory/self-hosted/en/Ecuador.md) | Thank-you credit | ES/EN |
| [**QUT - Queensland University of Technology**](https://cms.qut.edu.au/__data/assets/pdf_file/0018/1351323/vulnerability-disclosure-statement-2024.pdf) | [Australia](directory/self-hosted/en/Australia.md) | Hall of Fame | EN |
| [**Reserve Bank of New Zealand (RBNZ) Responsible Disclosure**](https://www.rbnz.govt.nz/about-our-site/responsible-disclosure-guidelines) | [New Zealand](directory/self-hosted/en/New-Zealand.md) | Letter | EN |
| [**Saraf.tn**](https://www.saraf.tn/en/responsible-disclosure) | [Tunisia](directory/self-hosted/en/Tunisia.md) | Thank-you credit | EN |
| [**Sekolah.mu**](https://vdp.sekolah.mu/) | [Indonesia](directory/self-hosted/en/Indonesia.md) | Hall of Fame | EN |
| [**SNCB-NMBS**](https://www.belgiantrain.be/en/support/customer-service/responsible-disclosure) | [Belgium](directory/self-hosted/en/Belgium.md) | Hall of Fame | FR/NL/EN |
| [**Súdwest-Fryslân**](https://sudwestfryslan.nl/responsible-disclosure/) | [Netherlands](directory/self-hosted/en/Netherlands.md) | Hall of Fame | NL/EN |
| [**The Alan Turing Institute**](https://www.turing.ac.uk/turing-policy-statement-legal/vulnerability-disclosure-policy) | [United Kingdom](directory/self-hosted/en/United-Kingdom.md) | Hall of Fame | EN |
| [**TicketDaddy**](https://ticketdaddy.io/security/disclosure) | [Global](directory/self-hosted/en/global.md) | Hall of Fame, Letter | EN |
| [**Treebo Hotels**](https://www.treebo.com) | [India](directory/self-hosted/en/India.md) | Thank-you credit | EN |
| [**Verisure Perú**](https://www.verisure.pe/responsible-disclosure-policy) | [Peru](directory/self-hosted/en/Peru.md) | Thank-you credit | ES |
| [**VF Empire Corp Ltd**](https://vfempire.com/legal/security-policy) | [Malta](directory/self-hosted/en/Malta.md) | Thank-you credit | EN/MT/DE |

## Browse by Country

### Top Hubs

| Country / Scope | Active VDPs & Bounties | Passive Channels |
|---|---:|---:|
| [Global & Multi-Country Programs](directory/self-hosted/en/global.md) | 641 | 26 |
| [United States](directory/self-hosted/en/United-States.md) | 322 | 72 |
| [Netherlands](directory/self-hosted/en/Netherlands.md) | 163 | 13 |
| [United Kingdom](directory/self-hosted/en/United-Kingdom.md) | 91 | 36 |
| [Indonesia](directory/self-hosted/en/Indonesia.md) | 88 | 239 |
| [India](directory/self-hosted/en/India.md) | 68 | 22 |
| [Germany](directory/self-hosted/en/Germany.md) | 44 | 28 |
| [Australia](directory/self-hosted/en/Australia.md) | 39 | 23 |
| [Canada](directory/self-hosted/en/Canada.md) | 18 | 8 |
| [Switzerland](directory/self-hosted/en/Switzerland.md) | 17 | 13 |
| [South Africa](directory/self-hosted/en/South-Africa.md) | 15 | 10 |

<details><summary><strong>All countries with active VDPs & bounties (111)</strong></summary>

| Country | Active VDPs & Bounties | Passive Channels |
|---|---:|---:|
| [Algeria](directory/self-hosted/en/Algeria.md) | 1 | 5 |
| [Andorra](directory/self-hosted/en/Andorra.md) | 1 | 1 |
| [Argentina](directory/self-hosted/en/Argentina.md) | 6 | 16 |
| [Australia](directory/self-hosted/en/Australia.md) | 39 | 23 |
| [Austria](directory/self-hosted/en/Austria.md) | 5 | 10 |
| [Azerbaijan](directory/self-hosted/en/Azerbaijan.md) | 3 | 3 |
| [Bahamas](directory/self-hosted/en/Bahamas.md) | 1 | 1 |
| [Bahrain](directory/self-hosted/en/Bahrain.md) | 2 | 1 |
| [Bangladesh](directory/self-hosted/en/Bangladesh.md) | 13 | 9 |
| [Belgium](directory/self-hosted/en/Belgium.md) | 13 | 3 |
| [Belize](directory/self-hosted/en/Belize.md) | 1 | 0 |
| [Bhutan](directory/self-hosted/en/Bhutan.md) | 1 | 1 |
| [Bolivia](directory/self-hosted/en/Bolivia.md) | 2 | 1 |
| [Brazil](directory/self-hosted/en/Brazil.md) | 6 | 39 |
| [Brunei](directory/self-hosted/en/Brunei.md) | 1 | 1 |
| [Bulgaria](directory/self-hosted/en/Bulgaria.md) | 2 | 1 |
| [Cambodia](directory/self-hosted/en/Cambodia.md) | 1 | 1 |
| [Canada](directory/self-hosted/en/Canada.md) | 18 | 8 |
| [Chile](directory/self-hosted/en/Chile.md) | 3 | 6 |
| [China](directory/self-hosted/en/China.md) | 5 | 4 |
| [Colombia](directory/self-hosted/en/Colombia.md) | 2 | 6 |
| [Croatia](directory/self-hosted/en/Croatia.md) | 2 | 2 |
| [Cyprus](directory/self-hosted/en/Cyprus.md) | 1 | 2 |
| [Czech Republic](directory/self-hosted/en/Czech-Republic.md) | 8 | 11 |
| [Côte d'Ivoire](directory/self-hosted/en/Cote-d-Ivoire.md) | 2 | 3 |
| [Denmark](directory/self-hosted/en/Denmark.md) | 6 | 8 |
| [Dominican Republic](directory/self-hosted/en/Dominican-Republic.md) | 5 | 0 |
| [Ecuador](directory/self-hosted/en/Ecuador.md) | 3 | 4 |
| [Egypt](directory/self-hosted/en/Egypt.md) | 7 | 5 |
| [Estonia](directory/self-hosted/en/Estonia.md) | 2 | 4 |
| [Finland](directory/self-hosted/en/Finland.md) | 3 | 8 |
| [France](directory/self-hosted/en/France.md) | 9 | 30 |
| [Georgia](directory/self-hosted/en/Georgia.md) | 3 | 3 |
| [Germany](directory/self-hosted/en/Germany.md) | 44 | 28 |
| [Greece](directory/self-hosted/en/Greece.md) | 1 | 4 |
| [Guinea](directory/self-hosted/en/Guinea.md) | 1 | 1 |
| [Hungary](directory/self-hosted/en/Hungary.md) | 1 | 1 |
| [Iceland](directory/self-hosted/en/Iceland.md) | 3 | 2 |
| [India](directory/self-hosted/en/India.md) | 68 | 22 |
| [Indonesia](directory/self-hosted/en/Indonesia.md) | 88 | 239 |
| [Iraq](directory/self-hosted/en/Iraq.md) | 3 | 4 |
| [Ireland](directory/self-hosted/en/Ireland.md) | 1 | 1 |
| [Israel](directory/self-hosted/en/Israel.md) | 4 | 3 |
| [Italy](directory/self-hosted/en/Italy.md) | 10 | 23 |
| [Jamaica](directory/self-hosted/en/Jamaica.md) | 2 | 3 |
| [Japan](directory/self-hosted/en/Japan.md) | 4 | 50 |
| [Jordan](directory/self-hosted/en/Jordan.md) | 1 | 3 |
| [Kazakhstan](directory/self-hosted/en/Kazakhstan.md) | 4 | 4 |
| [Kenya](directory/self-hosted/en/Kenya.md) | 5 | 8 |
| [Kuwait](directory/self-hosted/en/Kuwait.md) | 2 | 2 |
| [Latvia](directory/self-hosted/en/Latvia.md) | 9 | 2 |
| [Lesotho](directory/self-hosted/en/Lesotho.md) | 1 | 1 |
| [Liberia](directory/self-hosted/en/Liberia.md) | 1 | 0 |
| [Libya](directory/self-hosted/en/Libya.md) | 1 | 1 |
| [Lithuania](directory/self-hosted/en/Lithuania.md) | 1 | 3 |
| [Luxembourg](directory/self-hosted/en/Luxembourg.md) | 2 | 1 |
| [Madagascar](directory/self-hosted/en/Madagascar.md) | 1 | 0 |
| [Malaysia](directory/self-hosted/en/Malaysia.md) | 8 | 12 |
| [Maldives](directory/self-hosted/en/Maldives.md) | 1 | 2 |
| [Malta](directory/self-hosted/en/Malta.md) | 3 | 0 |
| [Mauritius](directory/self-hosted/en/Mauritius.md) | 2 | 0 |
| [Mexico](directory/self-hosted/en/Mexico.md) | 2 | 6 |
| [Morocco](directory/self-hosted/en/Morocco.md) | 9 | 12 |
| [Myanmar](directory/self-hosted/en/Myanmar.md) | 1 | 3 |
| [Namibia](directory/self-hosted/en/Namibia.md) | 1 | 2 |
| [Nepal](directory/self-hosted/en/Nepal.md) | 9 | 5 |
| [Netherlands](directory/self-hosted/en/Netherlands.md) | 163 | 13 |
| [New Zealand](directory/self-hosted/en/New-Zealand.md) | 13 | 10 |
| [Nigeria](directory/self-hosted/en/Nigeria.md) | 5 | 8 |
| [North Macedonia](directory/self-hosted/en/North-Macedonia.md) | 1 | 1 |
| [Norway](directory/self-hosted/en/Norway.md) | 10 | 11 |
| [Oman](directory/self-hosted/en/Oman.md) | 4 | 2 |
| [Pakistan](directory/self-hosted/en/Pakistan.md) | 8 | 2 |
| [Palestine](directory/self-hosted/en/Palestine.md) | 1 | 1 |
| [Panama](directory/self-hosted/en/Panama.md) | 1 | 1 |
| [Peru](directory/self-hosted/en/Peru.md) | 5 | 3 |
| [Philippines](directory/self-hosted/en/Philippines.md) | 3 | 11 |
| [Poland](directory/self-hosted/en/Poland.md) | 4 | 2 |
| [Portugal](directory/self-hosted/en/Portugal.md) | 5 | 9 |
| [Qatar](directory/self-hosted/en/Qatar.md) | 2 | 1 |
| [Romania](directory/self-hosted/en/Romania.md) | 4 | 4 |
| [Russia](directory/self-hosted/en/Russia.md) | 1 | 0 |
| [Rwanda](directory/self-hosted/en/Rwanda.md) | 1 | 2 |
| [Saudi Arabia](directory/self-hosted/en/Saudi-Arabia.md) | 10 | 10 |
| [Senegal](directory/self-hosted/en/Senegal.md) | 2 | 5 |
| [Serbia](directory/self-hosted/en/Serbia.md) | 2 | 1 |
| [Singapore](directory/self-hosted/en/Singapore.md) | 7 | 9 |
| [Slovakia](directory/self-hosted/en/Slovakia.md) | 1 | 2 |
| [Slovenia](directory/self-hosted/en/Slovenia.md) | 1 | 1 |
| [South Africa](directory/self-hosted/en/South-Africa.md) | 15 | 10 |
| [South Korea](directory/self-hosted/en/South-Korea.md) | 7 | 4 |
| [Spain](directory/self-hosted/en/Spain.md) | 6 | 11 |
| [Sri Lanka](directory/self-hosted/en/Sri-Lanka.md) | 9 | 10 |
| [Sudan](directory/self-hosted/en/Sudan.md) | 1 | 4 |
| [Sweden](directory/self-hosted/en/Sweden.md) | 10 | 23 |
| [Switzerland](directory/self-hosted/en/Switzerland.md) | 17 | 13 |
| [Syria](directory/self-hosted/en/Syria.md) | 1 | 1 |
| [Taiwan](directory/self-hosted/en/Taiwan.md) | 9 | 7 |
| [Tanzania](directory/self-hosted/en/Tanzania.md) | 1 | 3 |
| [Thailand](directory/self-hosted/en/Thailand.md) | 4 | 17 |
| [Tunisia](directory/self-hosted/en/Tunisia.md) | 6 | 8 |
| [Turkey](directory/self-hosted/en/Turkey.md) | 8 | 5 |
| [Ukraine](directory/self-hosted/en/Ukraine.md) | 4 | 1 |
| [United Arab Emirates](directory/self-hosted/en/United-Arab-Emirates.md) | 12 | 5 |
| [United Kingdom](directory/self-hosted/en/United-Kingdom.md) | 91 | 36 |
| [United States](directory/self-hosted/en/United-States.md) | 322 | 72 |
| [Uruguay](directory/self-hosted/en/Uruguay.md) | 4 | 3 |
| [Uzbekistan](directory/self-hosted/en/Uzbekistan.md) | 6 | 6 |
| [Vietnam](directory/self-hosted/en/Vietnam.md) | 5 | 7 |
| [Zambia](directory/self-hosted/en/Zambia.md) | 2 | 0 |
| [Zimbabwe](directory/self-hosted/en/Zimbabwe.md) | 2 | 1 |

</details>

<details><summary><strong>Countries with passive reporting channels only (62 - no testing authorization)</strong></summary>

| Country | Passive Channels |
|---|---:|
| [Albania](directory/self-hosted/en/Albania.md) | 2 |
| [Antigua and Barbuda](directory/self-hosted/en/Antigua-and-Barbuda.md) | 1 |
| [Armenia](directory/self-hosted/en/Armenia.md) | 3 |
| [Barbados](directory/self-hosted/en/Barbados.md) | 4 |
| [Benin](directory/self-hosted/en/Benin.md) | 3 |
| [Bosnia and Herzegovina](directory/self-hosted/en/Bosnia-and-Herzegovina.md) | 1 |
| [Botswana](directory/self-hosted/en/Botswana.md) | 3 |
| [Burkina Faso](directory/self-hosted/en/Burkina-Faso.md) | 1 |
| [Cabo Verde](directory/self-hosted/en/Cabo-Verde.md) | 2 |
| [Cameroon](directory/self-hosted/en/Cameroon.md) | 3 |
| [Chad](directory/self-hosted/en/Chad.md) | 1 |
| [Comoros](directory/self-hosted/en/Comoros.md) | 1 |
| [Cook Islands](directory/self-hosted/en/Cook-Islands.md) | 1 |
| [Costa Rica](directory/self-hosted/en/Costa-Rica.md) | 3 |
| [Cuba](directory/self-hosted/en/Cuba.md) | 1 |
| [Curaçao](directory/self-hosted/en/Curacao.md) | 1 |
| [Djibouti](directory/self-hosted/en/Djibouti.md) | 1 |
| [DR Congo](directory/self-hosted/en/DR-Congo.md) | 4 |
| [El Salvador](directory/self-hosted/en/El-Salvador.md) | 1 |
| [Eswatini](directory/self-hosted/en/Eswatini.md) | 1 |
| [Ethiopia](directory/self-hosted/en/Ethiopia.md) | 3 |
| [Fiji](directory/self-hosted/en/Fiji.md) | 1 |
| [Gambia](directory/self-hosted/en/Gambia.md) | 1 |
| [Ghana](directory/self-hosted/en/Ghana.md) | 5 |
| [Grenada](directory/self-hosted/en/Grenada.md) | 1 |
| [Guatemala](directory/self-hosted/en/Guatemala.md) | 1 |
| [Guyana](directory/self-hosted/en/Guyana.md) | 2 |
| [Honduras](directory/self-hosted/en/Honduras.md) | 1 |
| [Hong Kong](directory/self-hosted/en/Hong-Kong.md) | 5 |
| [Iran](directory/self-hosted/en/Iran.md) | 1 |
| [Kyrgyzstan](directory/self-hosted/en/Kyrgyzstan.md) | 1 |
| [Laos](directory/self-hosted/en/Laos.md) | 1 |
| [Lebanon](directory/self-hosted/en/Lebanon.md) | 3 |
| [Liechtenstein](directory/self-hosted/en/Liechtenstein.md) | 1 |
| [Macau](directory/self-hosted/en/Macau.md) | 2 |
| [Malawi](directory/self-hosted/en/Malawi.md) | 2 |
| [Mali](directory/self-hosted/en/Mali.md) | 1 |
| [Moldova](directory/self-hosted/en/Moldova.md) | 3 |
| [Monaco](directory/self-hosted/en/Monaco.md) | 1 |
| [Mongolia](directory/self-hosted/en/Mongolia.md) | 4 |
| [Montenegro](directory/self-hosted/en/Montenegro.md) | 2 |
| [Mozambique](directory/self-hosted/en/Mozambique.md) | 5 |
| [Nicaragua](directory/self-hosted/en/Nicaragua.md) | 1 |
| [Papua New Guinea](directory/self-hosted/en/Papua-New-Guinea.md) | 2 |
| [Paraguay](directory/self-hosted/en/Paraguay.md) | 3 |
| [Republic of the Congo](directory/self-hosted/en/Congo.md) | 3 |
| [Samoa](directory/self-hosted/en/Samoa.md) | 1 |
| [Seychelles](directory/self-hosted/en/Seychelles.md) | 1 |
| [Sierra Leone](directory/self-hosted/en/Sierra-Leone.md) | 2 |
| [Solomon Islands](directory/self-hosted/en/Solomon-Islands.md) | 1 |
| [Somalia](directory/self-hosted/en/Somalia.md) | 1 |
| [South Sudan](directory/self-hosted/en/South-Sudan.md) | 2 |
| [Suriname](directory/self-hosted/en/Suriname.md) | 1 |
| [Tajikistan](directory/self-hosted/en/Tajikistan.md) | 1 |
| [Timor-Leste](directory/self-hosted/en/Timor-Leste.md) | 1 |
| [Togo](directory/self-hosted/en/Togo.md) | 2 |
| [Tonga](directory/self-hosted/en/Tonga.md) | 1 |
| [Trinidad and Tobago](directory/self-hosted/en/Trinidad-and-Tobago.md) | 1 |
| [Uganda](directory/self-hosted/en/Uganda.md) | 6 |
| [Vanuatu](directory/self-hosted/en/Vanuatu.md) | 1 |
| [Venezuela](directory/self-hosted/en/Venezuela.md) | 2 |
| [Yemen](directory/self-hosted/en/Yemen.md) | 1 |

</details>

---

## Dataset & Automation

Canonical JSON lives in [`data/`](data/). To export locally to `dist/` (JSON, SQLite, CSV, JSONL, or `domains.txt`, with `all`/`en`/`id` language options), run:

```bash
python3 scripts/export.py
```

## Contributing & License

- See [CONTRIBUTING.md](CONTRIBUTING.md) to add or verify a program via GitHub Issues or Pull Requests.
- Licensed under [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](LICENSE).

[![CC BY-SA 4.0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/by-sa.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
