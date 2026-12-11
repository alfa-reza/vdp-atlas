<div align="center">

# VDP Atlas

**Curated directory of Vulnerability Disclosure Programs (VDPs), public bug bounties, and official security contacts across 173 countries and global platforms.**

**English** · [Bahasa Indonesia](README-id.md)

![Entries](https://img.shields.io/badge/entries-3063-2563eb) ![Active VDPs](https://img.shields.io/badge/active_VDPs-1893-16a34a) ![Explicit Safe Harbor](https://img.shields.io/badge/explicit_safe_harbor-483-0d9488) [![License: CC BY-SA 4.0](https://img.shields.io/badge/license-CC_BY--SA_4.0-lightgrey.svg)](LICENSE)

</div>

---

> [!WARNING]
> **Always read the live official policy before touching any target.**

> [!NOTE]
> As of **2026-12-10**, this directory tracks **3,063 entries** (**1,893 active VDPs & bug bounties** and **1,170 passive reporting channels**). Human review PRs are welcome.
> **Single Source of Truth:** Structured JSON files in [`data/`](data/) are the single source of truth; all `directory/` pages and READMEs are auto-generated.

## Quick Links

| Purpose | Link |
|---|---|
| Learn what labels mean and safe testing rules | [Researcher Guide & Safety Rules](GUIDE.md) |
| Avoid prohibited, broken, or high-risk targets (79) | [Do-Not-Test Warnings](directory/do-not-test.md) |
| Browse global & open-source targets | [Global & Multi-Country Programs](directory/en/global.md) |
| Contribute or verify a program via GitHub | [Contribute / Verify a Program](CONTRIBUTING.md) |
| Export JSON / SQLite / CSV / domains locally | [Dataset & Automation](#dataset--automation) |

## Beginner-Friendly Targets

All **32 programs** below currently pass our stricter checks: **explicit written safe harbor**, **live-reviewed policy terms**, and **verified public recognition**.

| Program | Country | Recognition | Language |
|---|---|---|---|
| [**2degrees Coordinated Vulnerability Disclosure**](https://www.2degrees.nz/termsofuse/general/coordinated-vulnerability-disclosure-policy) | [New Zealand](directory/en/New-Zealand.md) | Thank-you credit | EN |
| [**airBaltic**](https://www.airbaltic.com/) | [Latvia](directory/en/Latvia.md) | Thank-you credit | EN/LV |
| [**Astrum Company**](https://www.astrum.company/legal/seguridad/) | [Chile](directory/en/Chile.md) | Thank-you credit | ES |
| [**Banda Aceh-CSIRT**](https://csirt.bandaacehkota.go.id/persyaratan-sertifikat-apresiasi.html) | [Indonesia](directory/en/Indonesia.md) | Certificate | ID |
| [**BlackDogs CSIRT Andorra (BD-CSIRT-AD)**](https://blackdogs.io/) | [Andorra](directory/en/Andorra.md) | Thank-you credit | EN/ES/CA |
| [**Bookify Malta**](https://bookify.mt/legal/vulnerability-disclosure/) | [Malta](directory/en/Malta.md) | Thank-you credit | EN |
| [**Canton of Jura / RCJU**](https://www.jura.ch/scripts/index.aspx?idn=12853) | [Switzerland](directory/en/Switzerland.md) | CVE credit, Thank-you credit | FR/EN |
| [**Cyprus Connect (Topify Consulting Ltd)**](https://cyprusconnect.net/legal/vulnerability-disclosure) | [Cyprus](directory/en/Cyprus.md) | Thank-you credit | EN/EL |
| [**Five Digital Solutions**](https://five.sa/bug-bounty) | [Saudi Arabia](directory/en/Saudi-Arabia.md) | Hall of Fame | AR/EN |
| [**Global IT Firm**](https://www.globalitfirm.net/security.html) | [Liberia](directory/en/Liberia.md) | Thank-you credit | EN |
| [**GovHunter VDP (CSIRT Diskominfo Kabupaten Madiun)**](https://govhunter.madiunkab.go.id/) | [Indonesia](directory/en/Indonesia.md) | Hall of Fame | ID |
| [**Hochschule Bremen (HSB)**](https://www.hs-bremen.de/) | [Germany](directory/en/Germany.md) | Hall of Fame | DE/EN |
| [**Indiana University**](https://informationsecurity.iu.edu/personal-preparedness/disclosure-guidance.html) | [United States](directory/en/United-States.md) | Thank-you credit | EN |
| [**KaperX (Kaper Group SARL)**](https://kaperx.ma/) | [Morocco](directory/en/Morocco.md) | Thank-you credit | EN/FR/AR |
| [**Khepee**](https://khepee.com) | [Nepal](directory/en/Nepal.md) | Thank-you credit | EN |
| [**Lexxen**](https://www.lexxen.com/pt-br/security) | [Brazil](directory/en/Brazil.md) | Letter | PT/EN |
| [**MC (MCretail, SGPS, S.A. / Sonae MC)**](https://mc.sonae.pt/divulgacao-responsavel-de-vulnerabilidades/) | [Portugal](directory/en/Portugal.md) | Thank-you credit | PT/EN |
| [**Neural Technology Solutions, SRL**](https://www.neural.com.do/vulnerability-disclosure/) | [Dominican Republic](directory/en/Dominican-Republic.md) | Thank-you credit | EN/ES |
| [**ONGSEC**](https://www.ongsec.com/en/security.html) | [Turkey](directory/en/Turkey.md) | CVE credit, Letter, Thank-you credit | TR/EN |
| [**Prendy (VENDLY S.A.S.)**](https://prendy.ec/es/security) | [Ecuador](directory/en/Ecuador.md) | Thank-you credit | ES/EN |
| [**QUT - Queensland University of Technology**](https://cms.qut.edu.au/__data/assets/pdf_file/0018/1351323/vulnerability-disclosure-statement-2024.pdf) | [Australia](directory/en/Australia.md) | Hall of Fame | EN |
| [**Reserve Bank of New Zealand (RBNZ) Responsible Disclosure**](https://www.rbnz.govt.nz/about-our-site/responsible-disclosure-guidelines) | [New Zealand](directory/en/New-Zealand.md) | Letter | EN |
| [**Saraf.tn**](https://www.saraf.tn/en/responsible-disclosure) | [Tunisia](directory/en/Tunisia.md) | Thank-you credit | EN |
| [**Sekolah.mu**](https://vdp.sekolah.mu/) | [Indonesia](directory/en/Indonesia.md) | Hall of Fame | EN |
| [**SNCB-NMBS**](https://www.belgiantrain.be/en/support/customer-service/responsible-disclosure) | [Belgium](directory/en/Belgium.md) | Hall of Fame | FR/NL/EN |
| [**Súdwest-Fryslân**](https://sudwestfryslan.nl/responsible-disclosure/) | [Netherlands](directory/en/Netherlands.md) | Hall of Fame | NL/EN |
| [**The Alan Turing Institute**](https://www.turing.ac.uk/turing-policy-statement-legal/vulnerability-disclosure-policy) | [United Kingdom](directory/en/United-Kingdom.md) | Hall of Fame | EN |
| [**TicketDaddy**](https://ticketdaddy.io/security/disclosure) | [Global](directory/en/global.md) | Hall of Fame, Letter | EN |
| [**Treebo Hotels**](https://www.treebo.com) | [India](directory/en/India.md) | Thank-you credit | EN |
| [**Verisure Perú**](https://www.verisure.pe/responsible-disclosure-policy) | [Peru](directory/en/Peru.md) | Thank-you credit | ES |
| [**VF Empire Corp Ltd**](https://vfempire.com/legal/security-policy) | [Malta](directory/en/Malta.md) | Thank-you credit | EN/MT/DE |
| [**Wave Mobile Money Responsible Disclosure**](https://wave.com) | [Senegal](directory/en/Senegal.md) | Thank-you credit | EN/FR |

## Browse by Country

### Top Hubs

| Country / Scope | Active VDPs & Bounties | Passive Channels |
|---|---:|---:|
| [Global & Multi-Country Programs](directory/en/global.md) | 625 | 26 |
| [United States](directory/en/United-States.md) | 322 | 73 |
| [Netherlands](directory/en/Netherlands.md) | 163 | 13 |
| [United Kingdom](directory/en/United-Kingdom.md) | 91 | 36 |
| [Indonesia](directory/en/Indonesia.md) | 88 | 239 |
| [India](directory/en/India.md) | 68 | 22 |
| [Germany](directory/en/Germany.md) | 44 | 28 |
| [Australia](directory/en/Australia.md) | 39 | 23 |
| [Canada](directory/en/Canada.md) | 18 | 8 |
| [Switzerland](directory/en/Switzerland.md) | 17 | 13 |
| [South Africa](directory/en/South-Africa.md) | 15 | 10 |

<details><summary><strong>All countries with active VDPs & bounties (111)</strong></summary>

| Country | Active VDPs & Bounties | Passive Channels |
|---|---:|---:|
| [Algeria](directory/en/Algeria.md) | 1 | 5 |
| [Andorra](directory/en/Andorra.md) | 1 | 1 |
| [Argentina](directory/en/Argentina.md) | 6 | 16 |
| [Australia](directory/en/Australia.md) | 39 | 23 |
| [Austria](directory/en/Austria.md) | 5 | 10 |
| [Azerbaijan](directory/en/Azerbaijan.md) | 3 | 3 |
| [Bahamas](directory/en/Bahamas.md) | 1 | 1 |
| [Bahrain](directory/en/Bahrain.md) | 2 | 1 |
| [Bangladesh](directory/en/Bangladesh.md) | 13 | 9 |
| [Belgium](directory/en/Belgium.md) | 13 | 3 |
| [Belize](directory/en/Belize.md) | 1 | 0 |
| [Bhutan](directory/en/Bhutan.md) | 1 | 1 |
| [Bolivia](directory/en/Bolivia.md) | 2 | 1 |
| [Brazil](directory/en/Brazil.md) | 6 | 39 |
| [Brunei](directory/en/Brunei.md) | 1 | 1 |
| [Bulgaria](directory/en/Bulgaria.md) | 2 | 1 |
| [Cambodia](directory/en/Cambodia.md) | 1 | 1 |
| [Canada](directory/en/Canada.md) | 18 | 8 |
| [Chile](directory/en/Chile.md) | 3 | 6 |
| [China](directory/en/China.md) | 5 | 4 |
| [Colombia](directory/en/Colombia.md) | 2 | 6 |
| [Croatia](directory/en/Croatia.md) | 2 | 2 |
| [Cyprus](directory/en/Cyprus.md) | 1 | 2 |
| [Czech Republic](directory/en/Czech-Republic.md) | 8 | 11 |
| [Côte d'Ivoire](directory/en/Cote-d-Ivoire.md) | 2 | 3 |
| [Denmark](directory/en/Denmark.md) | 6 | 8 |
| [Dominican Republic](directory/en/Dominican-Republic.md) | 5 | 0 |
| [Ecuador](directory/en/Ecuador.md) | 3 | 4 |
| [Egypt](directory/en/Egypt.md) | 7 | 5 |
| [Estonia](directory/en/Estonia.md) | 2 | 4 |
| [Finland](directory/en/Finland.md) | 3 | 8 |
| [France](directory/en/France.md) | 9 | 30 |
| [Georgia](directory/en/Georgia.md) | 3 | 3 |
| [Germany](directory/en/Germany.md) | 44 | 28 |
| [Greece](directory/en/Greece.md) | 1 | 4 |
| [Guinea](directory/en/Guinea.md) | 1 | 1 |
| [Hungary](directory/en/Hungary.md) | 1 | 1 |
| [Iceland](directory/en/Iceland.md) | 3 | 2 |
| [India](directory/en/India.md) | 68 | 22 |
| [Indonesia](directory/en/Indonesia.md) | 88 | 239 |
| [Iraq](directory/en/Iraq.md) | 3 | 4 |
| [Ireland](directory/en/Ireland.md) | 1 | 1 |
| [Israel](directory/en/Israel.md) | 4 | 3 |
| [Italy](directory/en/Italy.md) | 10 | 23 |
| [Jamaica](directory/en/Jamaica.md) | 2 | 3 |
| [Japan](directory/en/Japan.md) | 4 | 50 |
| [Jordan](directory/en/Jordan.md) | 1 | 3 |
| [Kazakhstan](directory/en/Kazakhstan.md) | 4 | 4 |
| [Kenya](directory/en/Kenya.md) | 5 | 8 |
| [Kuwait](directory/en/Kuwait.md) | 2 | 2 |
| [Latvia](directory/en/Latvia.md) | 9 | 2 |
| [Lesotho](directory/en/Lesotho.md) | 1 | 1 |
| [Liberia](directory/en/Liberia.md) | 1 | 0 |
| [Libya](directory/en/Libya.md) | 1 | 1 |
| [Lithuania](directory/en/Lithuania.md) | 1 | 3 |
| [Luxembourg](directory/en/Luxembourg.md) | 2 | 1 |
| [Madagascar](directory/en/Madagascar.md) | 1 | 0 |
| [Malaysia](directory/en/Malaysia.md) | 7 | 12 |
| [Maldives](directory/en/Maldives.md) | 1 | 2 |
| [Malta](directory/en/Malta.md) | 3 | 0 |
| [Mauritius](directory/en/Mauritius.md) | 2 | 0 |
| [Mexico](directory/en/Mexico.md) | 2 | 6 |
| [Morocco](directory/en/Morocco.md) | 9 | 12 |
| [Myanmar](directory/en/Myanmar.md) | 1 | 3 |
| [Namibia](directory/en/Namibia.md) | 1 | 2 |
| [Nepal](directory/en/Nepal.md) | 9 | 5 |
| [Netherlands](directory/en/Netherlands.md) | 163 | 13 |
| [New Zealand](directory/en/New-Zealand.md) | 13 | 10 |
| [Nigeria](directory/en/Nigeria.md) | 5 | 8 |
| [North Macedonia](directory/en/North-Macedonia.md) | 1 | 1 |
| [Norway](directory/en/Norway.md) | 10 | 11 |
| [Oman](directory/en/Oman.md) | 4 | 2 |
| [Pakistan](directory/en/Pakistan.md) | 8 | 2 |
| [Palestine](directory/en/Palestine.md) | 1 | 1 |
| [Panama](directory/en/Panama.md) | 1 | 1 |
| [Peru](directory/en/Peru.md) | 5 | 3 |
| [Philippines](directory/en/Philippines.md) | 3 | 11 |
| [Poland](directory/en/Poland.md) | 4 | 2 |
| [Portugal](directory/en/Portugal.md) | 5 | 9 |
| [Qatar](directory/en/Qatar.md) | 2 | 1 |
| [Romania](directory/en/Romania.md) | 4 | 4 |
| [Russia](directory/en/Russia.md) | 1 | 0 |
| [Rwanda](directory/en/Rwanda.md) | 1 | 2 |
| [Saudi Arabia](directory/en/Saudi-Arabia.md) | 10 | 10 |
| [Senegal](directory/en/Senegal.md) | 3 | 5 |
| [Serbia](directory/en/Serbia.md) | 2 | 1 |
| [Singapore](directory/en/Singapore.md) | 9 | 9 |
| [Slovakia](directory/en/Slovakia.md) | 1 | 2 |
| [Slovenia](directory/en/Slovenia.md) | 1 | 1 |
| [South Africa](directory/en/South-Africa.md) | 15 | 10 |
| [South Korea](directory/en/South-Korea.md) | 7 | 4 |
| [Spain](directory/en/Spain.md) | 6 | 11 |
| [Sri Lanka](directory/en/Sri-Lanka.md) | 9 | 10 |
| [Sudan](directory/en/Sudan.md) | 1 | 4 |
| [Sweden](directory/en/Sweden.md) | 10 | 23 |
| [Switzerland](directory/en/Switzerland.md) | 17 | 13 |
| [Syria](directory/en/Syria.md) | 1 | 1 |
| [Taiwan](directory/en/Taiwan.md) | 9 | 7 |
| [Tanzania](directory/en/Tanzania.md) | 1 | 3 |
| [Thailand](directory/en/Thailand.md) | 3 | 17 |
| [Tunisia](directory/en/Tunisia.md) | 6 | 8 |
| [Turkey](directory/en/Turkey.md) | 8 | 5 |
| [Ukraine](directory/en/Ukraine.md) | 4 | 1 |
| [United Arab Emirates](directory/en/United-Arab-Emirates.md) | 12 | 5 |
| [United Kingdom](directory/en/United-Kingdom.md) | 91 | 36 |
| [United States](directory/en/United-States.md) | 322 | 73 |
| [Uruguay](directory/en/Uruguay.md) | 4 | 3 |
| [Uzbekistan](directory/en/Uzbekistan.md) | 6 | 6 |
| [Vietnam](directory/en/Vietnam.md) | 5 | 7 |
| [Zambia](directory/en/Zambia.md) | 2 | 0 |
| [Zimbabwe](directory/en/Zimbabwe.md) | 2 | 1 |

</details>

<details><summary><strong>Countries with passive reporting channels only (62 - no testing authorization)</strong></summary>

| Country | Passive Channels |
|---|---:|
| [Albania](directory/en/Albania.md) | 2 |
| [Antigua and Barbuda](directory/en/Antigua-and-Barbuda.md) | 1 |
| [Armenia](directory/en/Armenia.md) | 3 |
| [Barbados](directory/en/Barbados.md) | 4 |
| [Benin](directory/en/Benin.md) | 3 |
| [Bosnia and Herzegovina](directory/en/Bosnia-and-Herzegovina.md) | 1 |
| [Botswana](directory/en/Botswana.md) | 3 |
| [Burkina Faso](directory/en/Burkina-Faso.md) | 1 |
| [Cabo Verde](directory/en/Cabo-Verde.md) | 2 |
| [Cameroon](directory/en/Cameroon.md) | 3 |
| [Chad](directory/en/Chad.md) | 1 |
| [Comoros](directory/en/Comoros.md) | 1 |
| [Cook Islands](directory/en/Cook-Islands.md) | 1 |
| [Costa Rica](directory/en/Costa-Rica.md) | 3 |
| [Cuba](directory/en/Cuba.md) | 1 |
| [Curaçao](directory/en/Curacao.md) | 1 |
| [Djibouti](directory/en/Djibouti.md) | 1 |
| [DR Congo](directory/en/DR-Congo.md) | 4 |
| [El Salvador](directory/en/El-Salvador.md) | 1 |
| [Eswatini](directory/en/Eswatini.md) | 1 |
| [Ethiopia](directory/en/Ethiopia.md) | 3 |
| [Fiji](directory/en/Fiji.md) | 1 |
| [Gambia](directory/en/Gambia.md) | 1 |
| [Ghana](directory/en/Ghana.md) | 5 |
| [Grenada](directory/en/Grenada.md) | 1 |
| [Guatemala](directory/en/Guatemala.md) | 1 |
| [Guyana](directory/en/Guyana.md) | 2 |
| [Honduras](directory/en/Honduras.md) | 1 |
| [Hong Kong](directory/en/Hong-Kong.md) | 5 |
| [Iran](directory/en/Iran.md) | 1 |
| [Kyrgyzstan](directory/en/Kyrgyzstan.md) | 1 |
| [Laos](directory/en/Laos.md) | 1 |
| [Lebanon](directory/en/Lebanon.md) | 3 |
| [Liechtenstein](directory/en/Liechtenstein.md) | 1 |
| [Macau](directory/en/Macau.md) | 2 |
| [Malawi](directory/en/Malawi.md) | 2 |
| [Mali](directory/en/Mali.md) | 1 |
| [Moldova](directory/en/Moldova.md) | 3 |
| [Monaco](directory/en/Monaco.md) | 1 |
| [Mongolia](directory/en/Mongolia.md) | 4 |
| [Montenegro](directory/en/Montenegro.md) | 2 |
| [Mozambique](directory/en/Mozambique.md) | 5 |
| [Nicaragua](directory/en/Nicaragua.md) | 1 |
| [Papua New Guinea](directory/en/Papua-New-Guinea.md) | 2 |
| [Paraguay](directory/en/Paraguay.md) | 3 |
| [Republic of the Congo](directory/en/Congo.md) | 3 |
| [Samoa](directory/en/Samoa.md) | 1 |
| [Seychelles](directory/en/Seychelles.md) | 1 |
| [Sierra Leone](directory/en/Sierra-Leone.md) | 2 |
| [Solomon Islands](directory/en/Solomon-Islands.md) | 1 |
| [Somalia](directory/en/Somalia.md) | 1 |
| [South Sudan](directory/en/South-Sudan.md) | 2 |
| [Suriname](directory/en/Suriname.md) | 1 |
| [Tajikistan](directory/en/Tajikistan.md) | 1 |
| [Timor-Leste](directory/en/Timor-Leste.md) | 1 |
| [Togo](directory/en/Togo.md) | 2 |
| [Tonga](directory/en/Tonga.md) | 1 |
| [Trinidad and Tobago](directory/en/Trinidad-and-Tobago.md) | 1 |
| [Uganda](directory/en/Uganda.md) | 6 |
| [Vanuatu](directory/en/Vanuatu.md) | 1 |
| [Venezuela](directory/en/Venezuela.md) | 2 |
| [Yemen](directory/en/Yemen.md) | 1 |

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
