<div align="center">

# VDP Atlas

**Direktori kurasi Vulnerability Disclosure Program (VDP), bug bounty publik, dan kontak keamanan resmi di 173 negara serta platform global.**

**Bahasa Indonesia** · [English](README.md)

![Total Entri](https://img.shields.io/badge/entri-3077-2563eb) ![VDP Aktif](https://img.shields.io/badge/VDP_aktif-1908-16a34a) ![Safe Harbor Eksplisit](https://img.shields.io/badge/safe_harbor_eksplisit-500-0d9488) [![CircleCI](https://dl.circleci.com/status-badge/img/circleci/Vudu9MpoarwXHDeg4LDXw7/FFbjtPzXd3m2tACKMordgH/tree/main.svg?style=svg)](https://dl.circleci.com/status-badge/redirect/circleci/Vudu9MpoarwXHDeg4LDXw7/FFbjtPzXd3m2tACKMordgH/tree/main)

</div>

---

> [!WARNING]
> **Selalu baca kebijakan resmi di situs target sebelum menguji sistem apa pun.**

> [!NOTE]
> Per **2026-12-10**, direktori ini menghimpun **3.077 entri** (**1.908 VDP & bug bounty aktif** dan **1.169 kontak pelaporan pasif**). PR pembaruan dari manusia sangat diterima.
> **Sumber Kebenaran Tunggal:** Berkas JSON terstruktur di [`data/`](data/) adalah sumber kebenaran tunggal; seluruh halaman `directory/` dan README dihasilkan secara otomatis.

## Navigasi Cepat

| Kebutuhan | Tautan |
|---|---|
| Mulai dari target aman di Indonesia | [Direktori Indonesia (88 VDP, 239 pasif)](directory/self-hosted/id/Indonesia.md) |
| Pahami arti label & etika pengujian aman | [Panduan Peneliti & Etika Pengujian](GUIDE-id.md) |
| Hindari target terlarang atau berisiko tinggi (79) | [Daftar Do-Not-Test](directory/do-not-test-id.md) |
| Jelajahi target global & open-source | [Program Global & Lintas Negara](directory/self-hosted/id/global.md) |
| Jelajahi program dari platform (hasil scraping otomatis) | [Program Platform](directory/platforms/README.md) |
| Kontribusi atau verifikasi program via GitHub | [Kontribusi / Verifikasi Program](CONTRIBUTING.md) |
| Ekspor JSON / SQLite / CSV / domain secara lokal | [Dataset & Otomasi](#dataset--otomasi) |

## Target Pilihan untuk Pemula

Seluruh **31 program** di bawah ini memiliki **jaminan *safe harbor* tertulis**, halaman kebijakannya telah diperiksa saat audit QA, serta menawarkan **apresiasi publik yang terverifikasi**.

| Program | Negara | Bentuk Apresiasi | Bahasa |
|---|---|---|---|
| [**2degrees Coordinated Vulnerability Disclosure**](https://www.2degrees.nz/termsofuse/general/coordinated-vulnerability-disclosure-policy) | [Selandia Baru](directory/self-hosted/id/New-Zealand.md) | Ucapan terima kasih | EN |
| [**airBaltic**](https://www.airbaltic.com/) | [Latvia](directory/self-hosted/id/Latvia.md) | Ucapan terima kasih | EN/LV |
| [**Astrum Company**](https://www.astrum.company/legal/seguridad/) | [Chili](directory/self-hosted/id/Chile.md) | Ucapan terima kasih | ES |
| [**Banda Aceh-CSIRT**](https://csirt.bandaacehkota.go.id/persyaratan-sertifikat-apresiasi.html) | [Indonesia](directory/self-hosted/id/Indonesia.md) | Sertifikat | ID |
| [**BlackDogs CSIRT Andorra (BD-CSIRT-AD)**](https://blackdogs.io/) | [Andorra](directory/self-hosted/id/Andorra.md) | Ucapan terima kasih | EN/ES/CA |
| [**Bookify Malta**](https://bookify.mt/legal/vulnerability-disclosure/) | [Malta](directory/self-hosted/id/Malta.md) | Ucapan terima kasih | EN |
| [**Canton of Jura / RCJU**](https://www.jura.ch/scripts/index.aspx?idn=12853) | [Swiss](directory/self-hosted/id/Switzerland.md) | Kredit CVE, Ucapan terima kasih | FR/EN |
| [**Cyprus Connect (Topify Consulting Ltd)**](https://cyprusconnect.net/legal/vulnerability-disclosure) | [Siprus](directory/self-hosted/id/Cyprus.md) | Ucapan terima kasih | EN/EL |
| [**Five Digital Solutions**](https://five.sa/bug-bounty) | [Arab Saudi](directory/self-hosted/id/Saudi-Arabia.md) | Hall of Fame | AR/EN |
| [**Global IT Firm**](https://www.globalitfirm.net/security.html) | [Liberia](directory/self-hosted/id/Liberia.md) | Ucapan terima kasih | EN |
| [**GovHunter VDP (CSIRT Diskominfo Kabupaten Madiun)**](https://govhunter.madiunkab.go.id/) | [Indonesia](directory/self-hosted/id/Indonesia.md) | Hall of Fame | ID |
| [**Hochschule Bremen (HSB)**](https://www.hs-bremen.de/) | [Jerman](directory/self-hosted/id/Germany.md) | Hall of Fame | DE/EN |
| [**Indiana University**](https://informationsecurity.iu.edu/personal-preparedness/disclosure-guidance.html) | [Amerika Serikat](directory/self-hosted/id/United-States.md) | Ucapan terima kasih | EN |
| [**KaperX (Kaper Group SARL)**](https://kaperx.ma/) | [Maroko](directory/self-hosted/id/Morocco.md) | Ucapan terima kasih | EN/FR/AR |
| [**Khepee**](https://khepee.com) | [Nepal](directory/self-hosted/id/Nepal.md) | Ucapan terima kasih | EN |
| [**Lexxen**](https://www.lexxen.com/pt-br/security) | [Brasil](directory/self-hosted/id/Brazil.md) | Surat apresiasi | PT/EN |
| [**MC (MCretail, SGPS, S.A. / Sonae MC)**](https://mc.sonae.pt/divulgacao-responsavel-de-vulnerabilidades/) | [Portugal](directory/self-hosted/id/Portugal.md) | Ucapan terima kasih | PT/EN |
| [**Neural Technology Solutions, SRL**](https://www.neural.com.do/vulnerability-disclosure/) | [Republik Dominika](directory/self-hosted/id/Dominican-Republic.md) | Ucapan terima kasih | EN/ES |
| [**ONGSEC**](https://www.ongsec.com/en/security.html) | [Turki](directory/self-hosted/id/Turkey.md) | Kredit CVE, Surat apresiasi, Ucapan terima kasih | TR/EN |
| [**Prendy (VENDLY S.A.S.)**](https://prendy.ec/es/security) | [Ekuador](directory/self-hosted/id/Ecuador.md) | Ucapan terima kasih | ES/EN |
| [**QUT - Queensland University of Technology**](https://cms.qut.edu.au/__data/assets/pdf_file/0018/1351323/vulnerability-disclosure-statement-2024.pdf) | [Australia](directory/self-hosted/id/Australia.md) | Hall of Fame | EN |
| [**Reserve Bank of New Zealand (RBNZ) Responsible Disclosure**](https://www.rbnz.govt.nz/about-our-site/responsible-disclosure-guidelines) | [Selandia Baru](directory/self-hosted/id/New-Zealand.md) | Surat apresiasi | EN |
| [**Saraf.tn**](https://www.saraf.tn/en/responsible-disclosure) | [Tunisia](directory/self-hosted/id/Tunisia.md) | Ucapan terima kasih | EN |
| [**Sekolah.mu**](https://vdp.sekolah.mu/) | [Indonesia](directory/self-hosted/id/Indonesia.md) | Hall of Fame | EN |
| [**SNCB-NMBS**](https://www.belgiantrain.be/en/support/customer-service/responsible-disclosure) | [Belgia](directory/self-hosted/id/Belgium.md) | Hall of Fame | FR/NL/EN |
| [**Súdwest-Fryslân**](https://sudwestfryslan.nl/responsible-disclosure/) | [Belanda](directory/self-hosted/id/Netherlands.md) | Hall of Fame | NL/EN |
| [**The Alan Turing Institute**](https://www.turing.ac.uk/turing-policy-statement-legal/vulnerability-disclosure-policy) | [Inggris](directory/self-hosted/id/United-Kingdom.md) | Hall of Fame | EN |
| [**TicketDaddy**](https://ticketdaddy.io/security/disclosure) | [Global](directory/self-hosted/id/global.md) | Hall of Fame, Surat apresiasi | EN |
| [**Treebo Hotels**](https://www.treebo.com) | [India](directory/self-hosted/id/India.md) | Ucapan terima kasih | EN |
| [**Verisure Perú**](https://www.verisure.pe/responsible-disclosure-policy) | [Peru](directory/self-hosted/id/Peru.md) | Ucapan terima kasih | ES |
| [**VF Empire Corp Ltd**](https://vfempire.com/legal/security-policy) | [Malta](directory/self-hosted/id/Malta.md) | Ucapan terima kasih | EN/MT/DE |

## Jelajahi per Negara

### Sorotan Populer

| Negara / Cakupan | VDP & Bounty Aktif | Kontak Pasif |
|---|---:|---:|
| [Indonesia](directory/self-hosted/id/Indonesia.md) | 88 | 239 |
| [Program Global & Lintas Negara](directory/self-hosted/id/global.md) | 641 | 26 |
| [Amerika Serikat](directory/self-hosted/id/United-States.md) | 322 | 72 |
| [Belanda](directory/self-hosted/id/Netherlands.md) | 163 | 13 |
| [Inggris](directory/self-hosted/id/United-Kingdom.md) | 91 | 36 |
| [India](directory/self-hosted/id/India.md) | 68 | 22 |
| [Jerman](directory/self-hosted/id/Germany.md) | 44 | 28 |
| [Australia](directory/self-hosted/id/Australia.md) | 39 | 23 |
| [Kanada](directory/self-hosted/id/Canada.md) | 18 | 8 |
| [Swiss](directory/self-hosted/id/Switzerland.md) | 17 | 13 |
| [Afrika Selatan](directory/self-hosted/id/South-Africa.md) | 15 | 10 |

<details><summary><strong>Semua negara dengan VDP & bounty aktif (111)</strong></summary>

| Negara | VDP & Bounty Aktif | Kontak Pasif |
|---|---:|---:|
| [Afrika Selatan](directory/self-hosted/id/South-Africa.md) | 15 | 10 |
| [Aljazair](directory/self-hosted/id/Algeria.md) | 1 | 5 |
| [Amerika Serikat](directory/self-hosted/id/United-States.md) | 322 | 72 |
| [Andorra](directory/self-hosted/id/Andorra.md) | 1 | 1 |
| [Arab Saudi](directory/self-hosted/id/Saudi-Arabia.md) | 10 | 10 |
| [Argentina](directory/self-hosted/id/Argentina.md) | 6 | 16 |
| [Australia](directory/self-hosted/id/Australia.md) | 39 | 23 |
| [Austria](directory/self-hosted/id/Austria.md) | 5 | 10 |
| [Azerbaijan](directory/self-hosted/id/Azerbaijan.md) | 3 | 3 |
| [Bahamas](directory/self-hosted/id/Bahamas.md) | 1 | 1 |
| [Bahrain](directory/self-hosted/id/Bahrain.md) | 2 | 1 |
| [Bangladesh](directory/self-hosted/id/Bangladesh.md) | 13 | 9 |
| [Belanda](directory/self-hosted/id/Netherlands.md) | 163 | 13 |
| [Belgia](directory/self-hosted/id/Belgium.md) | 13 | 3 |
| [Belize](directory/self-hosted/id/Belize.md) | 1 | 0 |
| [Bhutan](directory/self-hosted/id/Bhutan.md) | 1 | 1 |
| [Bolivia](directory/self-hosted/id/Bolivia.md) | 2 | 1 |
| [Brasil](directory/self-hosted/id/Brazil.md) | 6 | 39 |
| [Brunei](directory/self-hosted/id/Brunei.md) | 1 | 1 |
| [Bulgaria](directory/self-hosted/id/Bulgaria.md) | 2 | 1 |
| [Ceko](directory/self-hosted/id/Czech-Republic.md) | 8 | 11 |
| [Chili](directory/self-hosted/id/Chile.md) | 3 | 6 |
| [Denmark](directory/self-hosted/id/Denmark.md) | 6 | 8 |
| [Ekuador](directory/self-hosted/id/Ecuador.md) | 3 | 4 |
| [Estonia](directory/self-hosted/id/Estonia.md) | 2 | 4 |
| [Filipina](directory/self-hosted/id/Philippines.md) | 3 | 11 |
| [Finlandia](directory/self-hosted/id/Finland.md) | 3 | 8 |
| [Georgia](directory/self-hosted/id/Georgia.md) | 3 | 3 |
| [Guinea](directory/self-hosted/id/Guinea.md) | 1 | 1 |
| [Hongaria](directory/self-hosted/id/Hungary.md) | 1 | 1 |
| [India](directory/self-hosted/id/India.md) | 68 | 22 |
| [Indonesia](directory/self-hosted/id/Indonesia.md) | 88 | 239 |
| [Inggris](directory/self-hosted/id/United-Kingdom.md) | 91 | 36 |
| [Irak](directory/self-hosted/id/Iraq.md) | 3 | 4 |
| [Irlandia](directory/self-hosted/id/Ireland.md) | 1 | 1 |
| [Islandia](directory/self-hosted/id/Iceland.md) | 3 | 2 |
| [Israel](directory/self-hosted/id/Israel.md) | 4 | 3 |
| [Italia](directory/self-hosted/id/Italy.md) | 10 | 23 |
| [Jamaica](directory/self-hosted/id/Jamaica.md) | 2 | 3 |
| [Jepang](directory/self-hosted/id/Japan.md) | 4 | 50 |
| [Jerman](directory/self-hosted/id/Germany.md) | 44 | 28 |
| [Kamboja](directory/self-hosted/id/Cambodia.md) | 1 | 1 |
| [Kanada](directory/self-hosted/id/Canada.md) | 18 | 8 |
| [Kazakhstan](directory/self-hosted/id/Kazakhstan.md) | 4 | 4 |
| [Kenya](directory/self-hosted/id/Kenya.md) | 5 | 8 |
| [Kolombia](directory/self-hosted/id/Colombia.md) | 2 | 6 |
| [Korea Selatan](directory/self-hosted/id/South-Korea.md) | 7 | 4 |
| [Kroasia](directory/self-hosted/id/Croatia.md) | 2 | 2 |
| [Kuwait](directory/self-hosted/id/Kuwait.md) | 2 | 2 |
| [Latvia](directory/self-hosted/id/Latvia.md) | 9 | 2 |
| [Lesotho](directory/self-hosted/id/Lesotho.md) | 1 | 1 |
| [Liberia](directory/self-hosted/id/Liberia.md) | 1 | 0 |
| [Libya](directory/self-hosted/id/Libya.md) | 1 | 1 |
| [Lituania](directory/self-hosted/id/Lithuania.md) | 1 | 3 |
| [Luksemburg](directory/self-hosted/id/Luxembourg.md) | 2 | 1 |
| [Madagascar](directory/self-hosted/id/Madagascar.md) | 1 | 0 |
| [Makedonia Utara](directory/self-hosted/id/North-Macedonia.md) | 1 | 1 |
| [Maladewa](directory/self-hosted/id/Maldives.md) | 1 | 2 |
| [Malaysia](directory/self-hosted/id/Malaysia.md) | 8 | 12 |
| [Malta](directory/self-hosted/id/Malta.md) | 3 | 0 |
| [Maroko](directory/self-hosted/id/Morocco.md) | 9 | 12 |
| [Mauritius](directory/self-hosted/id/Mauritius.md) | 2 | 0 |
| [Meksiko](directory/self-hosted/id/Mexico.md) | 2 | 6 |
| [Mesir](directory/self-hosted/id/Egypt.md) | 7 | 5 |
| [Myanmar](directory/self-hosted/id/Myanmar.md) | 1 | 3 |
| [Namibia](directory/self-hosted/id/Namibia.md) | 1 | 2 |
| [Nepal](directory/self-hosted/id/Nepal.md) | 9 | 5 |
| [Nigeria](directory/self-hosted/id/Nigeria.md) | 5 | 8 |
| [Norwegia](directory/self-hosted/id/Norway.md) | 10 | 11 |
| [Oman](directory/self-hosted/id/Oman.md) | 4 | 2 |
| [Pakistan](directory/self-hosted/id/Pakistan.md) | 8 | 2 |
| [Palestina](directory/self-hosted/id/Palestine.md) | 1 | 1 |
| [Panama](directory/self-hosted/id/Panama.md) | 1 | 1 |
| [Pantai Gading](directory/self-hosted/id/Cote-d-Ivoire.md) | 2 | 3 |
| [Peru](directory/self-hosted/id/Peru.md) | 5 | 3 |
| [Polandia](directory/self-hosted/id/Poland.md) | 4 | 2 |
| [Portugal](directory/self-hosted/id/Portugal.md) | 5 | 9 |
| [Prancis](directory/self-hosted/id/France.md) | 9 | 30 |
| [Qatar](directory/self-hosted/id/Qatar.md) | 2 | 1 |
| [Republik Dominika](directory/self-hosted/id/Dominican-Republic.md) | 5 | 0 |
| [Romania](directory/self-hosted/id/Romania.md) | 4 | 4 |
| [Rusia](directory/self-hosted/id/Russia.md) | 1 | 0 |
| [Rwanda](directory/self-hosted/id/Rwanda.md) | 1 | 2 |
| [Selandia Baru](directory/self-hosted/id/New-Zealand.md) | 13 | 10 |
| [Senegal](directory/self-hosted/id/Senegal.md) | 2 | 5 |
| [Serbia](directory/self-hosted/id/Serbia.md) | 2 | 1 |
| [Singapura](directory/self-hosted/id/Singapore.md) | 7 | 9 |
| [Siprus](directory/self-hosted/id/Cyprus.md) | 1 | 2 |
| [Slovenia](directory/self-hosted/id/Slovenia.md) | 1 | 1 |
| [Slowakia](directory/self-hosted/id/Slovakia.md) | 1 | 2 |
| [Spanyol](directory/self-hosted/id/Spain.md) | 6 | 11 |
| [Sri Lanka](directory/self-hosted/id/Sri-Lanka.md) | 9 | 10 |
| [Sudan](directory/self-hosted/id/Sudan.md) | 1 | 4 |
| [Suriah](directory/self-hosted/id/Syria.md) | 1 | 1 |
| [Swedia](directory/self-hosted/id/Sweden.md) | 10 | 23 |
| [Swiss](directory/self-hosted/id/Switzerland.md) | 17 | 13 |
| [Taiwan](directory/self-hosted/id/Taiwan.md) | 9 | 7 |
| [Tanzania](directory/self-hosted/id/Tanzania.md) | 1 | 3 |
| [Thailand](directory/self-hosted/id/Thailand.md) | 4 | 17 |
| [Tiongkok](directory/self-hosted/id/China.md) | 5 | 4 |
| [Tunisia](directory/self-hosted/id/Tunisia.md) | 6 | 8 |
| [Turki](directory/self-hosted/id/Turkey.md) | 8 | 5 |
| [Ukraina](directory/self-hosted/id/Ukraine.md) | 4 | 1 |
| [Uni Emirat Arab](directory/self-hosted/id/United-Arab-Emirates.md) | 12 | 5 |
| [Uruguay](directory/self-hosted/id/Uruguay.md) | 4 | 3 |
| [Uzbekistan](directory/self-hosted/id/Uzbekistan.md) | 6 | 6 |
| [Vietnam](directory/self-hosted/id/Vietnam.md) | 5 | 7 |
| [Yordania](directory/self-hosted/id/Jordan.md) | 1 | 3 |
| [Yunani](directory/self-hosted/id/Greece.md) | 1 | 4 |
| [Zambia](directory/self-hosted/id/Zambia.md) | 2 | 0 |
| [Zimbabwe](directory/self-hosted/id/Zimbabwe.md) | 2 | 1 |

</details>

<details><summary><strong>Negara yang baru memiliki kontak pelaporan pasif (62 - tanpa izin menguji)</strong></summary>

| Negara | Kontak Pasif |
|---|---:|
| [Albania](directory/self-hosted/id/Albania.md) | 2 |
| [Antigua dan Barbuda](directory/self-hosted/id/Antigua-and-Barbuda.md) | 1 |
| [Armenia](directory/self-hosted/id/Armenia.md) | 3 |
| [Barbados](directory/self-hosted/id/Barbados.md) | 4 |
| [Benin](directory/self-hosted/id/Benin.md) | 3 |
| [Bosnia dan Herzegovina](directory/self-hosted/id/Bosnia-and-Herzegovina.md) | 1 |
| [Botswana](directory/self-hosted/id/Botswana.md) | 3 |
| [Burkina Faso](directory/self-hosted/id/Burkina-Faso.md) | 1 |
| [Chad](directory/self-hosted/id/Chad.md) | 1 |
| [Curaçao](directory/self-hosted/id/Curacao.md) | 1 |
| [Djibouti](directory/self-hosted/id/Djibouti.md) | 1 |
| [El Salvador](directory/self-hosted/id/El-Salvador.md) | 1 |
| [Eswatini](directory/self-hosted/id/Eswatini.md) | 1 |
| [Etiopia](directory/self-hosted/id/Ethiopia.md) | 3 |
| [Fiji](directory/self-hosted/id/Fiji.md) | 1 |
| [Gambia](directory/self-hosted/id/Gambia.md) | 1 |
| [Ghana](directory/self-hosted/id/Ghana.md) | 5 |
| [Grenada](directory/self-hosted/id/Grenada.md) | 1 |
| [Guatemala](directory/self-hosted/id/Guatemala.md) | 1 |
| [Guyana](directory/self-hosted/id/Guyana.md) | 2 |
| [Honduras](directory/self-hosted/id/Honduras.md) | 1 |
| [Hong Kong](directory/self-hosted/id/Hong-Kong.md) | 5 |
| [Iran](directory/self-hosted/id/Iran.md) | 1 |
| [Kamerun](directory/self-hosted/id/Cameroon.md) | 3 |
| [Kepulauan Cook](directory/self-hosted/id/Cook-Islands.md) | 1 |
| [Kepulauan Solomon](directory/self-hosted/id/Solomon-Islands.md) | 1 |
| [Komoro](directory/self-hosted/id/Comoros.md) | 1 |
| [Kongo](directory/self-hosted/id/Congo.md) | 3 |
| [Kosta Rika](directory/self-hosted/id/Costa-Rica.md) | 3 |
| [Kuba](directory/self-hosted/id/Cuba.md) | 1 |
| [Kyrgyzstan](directory/self-hosted/id/Kyrgyzstan.md) | 1 |
| [Laos](directory/self-hosted/id/Laos.md) | 1 |
| [Lebanon](directory/self-hosted/id/Lebanon.md) | 3 |
| [Liechtenstein](directory/self-hosted/id/Liechtenstein.md) | 1 |
| [Macau](directory/self-hosted/id/Macau.md) | 2 |
| [Malawi](directory/self-hosted/id/Malawi.md) | 2 |
| [Mali](directory/self-hosted/id/Mali.md) | 1 |
| [Moldova](directory/self-hosted/id/Moldova.md) | 3 |
| [Monaco](directory/self-hosted/id/Monaco.md) | 1 |
| [Mongolia](directory/self-hosted/id/Mongolia.md) | 4 |
| [Montenegro](directory/self-hosted/id/Montenegro.md) | 2 |
| [Mozambique](directory/self-hosted/id/Mozambique.md) | 5 |
| [Nikaragua](directory/self-hosted/id/Nicaragua.md) | 1 |
| [Papua Nugini](directory/self-hosted/id/Papua-New-Guinea.md) | 2 |
| [Paraguay](directory/self-hosted/id/Paraguay.md) | 3 |
| [RD Kongo](directory/self-hosted/id/DR-Congo.md) | 4 |
| [Samoa](directory/self-hosted/id/Samoa.md) | 1 |
| [Seychelles](directory/self-hosted/id/Seychelles.md) | 1 |
| [Sierra Leone](directory/self-hosted/id/Sierra-Leone.md) | 2 |
| [Somalia](directory/self-hosted/id/Somalia.md) | 1 |
| [Sudan Selatan](directory/self-hosted/id/South-Sudan.md) | 2 |
| [Suriname](directory/self-hosted/id/Suriname.md) | 1 |
| [Tajikistan](directory/self-hosted/id/Tajikistan.md) | 1 |
| [Tanjung Verde](directory/self-hosted/id/Cabo-Verde.md) | 2 |
| [Timor-Leste](directory/self-hosted/id/Timor-Leste.md) | 1 |
| [Togo](directory/self-hosted/id/Togo.md) | 2 |
| [Tonga](directory/self-hosted/id/Tonga.md) | 1 |
| [Trinidad dan Tobago](directory/self-hosted/id/Trinidad-and-Tobago.md) | 1 |
| [Uganda](directory/self-hosted/id/Uganda.md) | 6 |
| [Vanuatu](directory/self-hosted/id/Vanuatu.md) | 1 |
| [Venezuela](directory/self-hosted/id/Venezuela.md) | 2 |
| [Yaman](directory/self-hosted/id/Yemen.md) | 1 |

</details>

---

## Dataset & Otomasi

Data utama tersimpan di [`data/`](data/). Untuk ekspor lokal ke `dist/` (JSON, SQLite, CSV, JSONL, atau `domains.txt` dengan pilihan bahasa `all`/`en`/`id`), jalankan:

```bash
python3 scripts/export.py
```

## Kontribusi & Lisensi

- Baca [CONTRIBUTING.md (EN)](CONTRIBUTING.md) untuk menambah atau memperbarui entri via GitHub Issue maupun Pull Request.
- Dilisensikan di bawah [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](LICENSE).

[![CC BY-SA 4.0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/by-sa.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
