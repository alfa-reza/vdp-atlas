<div align="center">

# VDP Atlas

**Direktori kurasi Vulnerability Disclosure Program (VDP), bug bounty publik, dan kontak keamanan resmi di 173 negara serta platform global.**

**Bahasa Indonesia** · [English](README.md)

![Total Entri](https://img.shields.io/badge/entri-3063-2563eb) ![VDP Aktif](https://img.shields.io/badge/VDP_aktif-1893-16a34a) ![Safe Harbor Eksplisit](https://img.shields.io/badge/safe_harbor_eksplisit-483-0d9488) [![Lisensi: CC BY-SA 4.0](https://img.shields.io/badge/lisensi-CC_BY--SA_4.0-lightgrey.svg)](LICENSE)

</div>

---

> [!WARNING]
> **Selalu baca kebijakan resmi di situs target sebelum menguji sistem apa pun.**

> [!NOTE]
> Per **2026-12-10**, direktori ini menghimpun **3.063 entri** (**1.893 VDP & bug bounty aktif** dan **1.170 kontak pelaporan pasif**). PR pembaruan dari manusia sangat diterima.
> **Sumber Kebenaran Tunggal:** Berkas JSON terstruktur di [`data/`](data/) adalah sumber kebenaran tunggal; seluruh halaman `directory/` dan README dihasilkan secara otomatis.

## Navigasi Cepat

| Kebutuhan | Tautan |
|---|---|
| Mulai dari target aman di Indonesia | [Direktori Indonesia (88 VDP, 239 pasif)](directory/id/Indonesia.md) |
| Pahami arti label & etika pengujian aman | [Panduan Peneliti & Etika Pengujian](GUIDE-id.md) |
| Hindari target terlarang atau berisiko tinggi (79) | [Daftar Do-Not-Test](directory/do-not-test-id.md) |
| Jelajahi target global & open-source | [Program Global & Lintas Negara](directory/id/global.md) |
| Kontribusi atau verifikasi program via GitHub | [Kontribusi / Verifikasi Program](CONTRIBUTING.md) |
| Ekspor JSON / SQLite / CSV / domain secara lokal | [Dataset & Otomasi](#dataset--otomasi) |

## Target Pilihan untuk Pemula

Seluruh **32 program** di bawah ini memiliki **jaminan *safe harbor* tertulis**, halaman kebijakannya telah diperiksa saat audit QA, serta menawarkan **apresiasi publik yang terverifikasi**.

| Program | Negara | Bentuk Apresiasi | Bahasa |
|---|---|---|---|
| [**2degrees Coordinated Vulnerability Disclosure**](https://www.2degrees.nz/termsofuse/general/coordinated-vulnerability-disclosure-policy) | [Selandia Baru](directory/id/New-Zealand.md) | Ucapan terima kasih | EN |
| [**airBaltic**](https://www.airbaltic.com/) | [Latvia](directory/id/Latvia.md) | Ucapan terima kasih | EN/LV |
| [**Astrum Company**](https://www.astrum.company/legal/seguridad/) | [Chili](directory/id/Chile.md) | Ucapan terima kasih | ES |
| [**Banda Aceh-CSIRT**](https://csirt.bandaacehkota.go.id/persyaratan-sertifikat-apresiasi.html) | [Indonesia](directory/id/Indonesia.md) | Sertifikat | ID |
| [**BlackDogs CSIRT Andorra (BD-CSIRT-AD)**](https://blackdogs.io/) | [Andorra](directory/id/Andorra.md) | Ucapan terima kasih | EN/ES/CA |
| [**Bookify Malta**](https://bookify.mt/legal/vulnerability-disclosure/) | [Malta](directory/id/Malta.md) | Ucapan terima kasih | EN |
| [**Canton of Jura / RCJU**](https://www.jura.ch/scripts/index.aspx?idn=12853) | [Swiss](directory/id/Switzerland.md) | Kredit CVE, Ucapan terima kasih | FR/EN |
| [**Cyprus Connect (Topify Consulting Ltd)**](https://cyprusconnect.net/legal/vulnerability-disclosure) | [Siprus](directory/id/Cyprus.md) | Ucapan terima kasih | EN/EL |
| [**Five Digital Solutions**](https://five.sa/bug-bounty) | [Arab Saudi](directory/id/Saudi-Arabia.md) | Hall of Fame | AR/EN |
| [**Global IT Firm**](https://www.globalitfirm.net/security.html) | [Liberia](directory/id/Liberia.md) | Ucapan terima kasih | EN |
| [**GovHunter VDP (CSIRT Diskominfo Kabupaten Madiun)**](https://govhunter.madiunkab.go.id/) | [Indonesia](directory/id/Indonesia.md) | Hall of Fame | ID |
| [**Hochschule Bremen (HSB)**](https://www.hs-bremen.de/) | [Jerman](directory/id/Germany.md) | Hall of Fame | DE/EN |
| [**Indiana University**](https://informationsecurity.iu.edu/personal-preparedness/disclosure-guidance.html) | [Amerika Serikat](directory/id/United-States.md) | Ucapan terima kasih | EN |
| [**KaperX (Kaper Group SARL)**](https://kaperx.ma/) | [Maroko](directory/id/Morocco.md) | Ucapan terima kasih | EN/FR/AR |
| [**Khepee**](https://khepee.com) | [Nepal](directory/id/Nepal.md) | Ucapan terima kasih | EN |
| [**Lexxen**](https://www.lexxen.com/pt-br/security) | [Brasil](directory/id/Brazil.md) | Surat apresiasi | PT/EN |
| [**MC (MCretail, SGPS, S.A. / Sonae MC)**](https://mc.sonae.pt/divulgacao-responsavel-de-vulnerabilidades/) | [Portugal](directory/id/Portugal.md) | Ucapan terima kasih | PT/EN |
| [**Neural Technology Solutions, SRL**](https://www.neural.com.do/vulnerability-disclosure/) | [Republik Dominika](directory/id/Dominican-Republic.md) | Ucapan terima kasih | EN/ES |
| [**ONGSEC**](https://www.ongsec.com/en/security.html) | [Turki](directory/id/Turkey.md) | Kredit CVE, Surat apresiasi, Ucapan terima kasih | TR/EN |
| [**Prendy (VENDLY S.A.S.)**](https://prendy.ec/es/security) | [Ekuador](directory/id/Ecuador.md) | Ucapan terima kasih | ES/EN |
| [**QUT - Queensland University of Technology**](https://cms.qut.edu.au/__data/assets/pdf_file/0018/1351323/vulnerability-disclosure-statement-2024.pdf) | [Australia](directory/id/Australia.md) | Hall of Fame | EN |
| [**Reserve Bank of New Zealand (RBNZ) Responsible Disclosure**](https://www.rbnz.govt.nz/about-our-site/responsible-disclosure-guidelines) | [Selandia Baru](directory/id/New-Zealand.md) | Surat apresiasi | EN |
| [**Saraf.tn**](https://www.saraf.tn/en/responsible-disclosure) | [Tunisia](directory/id/Tunisia.md) | Ucapan terima kasih | EN |
| [**Sekolah.mu**](https://vdp.sekolah.mu/) | [Indonesia](directory/id/Indonesia.md) | Hall of Fame | EN |
| [**SNCB-NMBS**](https://www.belgiantrain.be/en/support/customer-service/responsible-disclosure) | [Belgia](directory/id/Belgium.md) | Hall of Fame | FR/NL/EN |
| [**Súdwest-Fryslân**](https://sudwestfryslan.nl/responsible-disclosure/) | [Belanda](directory/id/Netherlands.md) | Hall of Fame | NL/EN |
| [**The Alan Turing Institute**](https://www.turing.ac.uk/turing-policy-statement-legal/vulnerability-disclosure-policy) | [Inggris](directory/id/United-Kingdom.md) | Hall of Fame | EN |
| [**TicketDaddy**](https://ticketdaddy.io/security/disclosure) | [Global](directory/id/global.md) | Hall of Fame, Surat apresiasi | EN |
| [**Treebo Hotels**](https://www.treebo.com) | [India](directory/id/India.md) | Ucapan terima kasih | EN |
| [**Verisure Perú**](https://www.verisure.pe/responsible-disclosure-policy) | [Peru](directory/id/Peru.md) | Ucapan terima kasih | ES |
| [**VF Empire Corp Ltd**](https://vfempire.com/legal/security-policy) | [Malta](directory/id/Malta.md) | Ucapan terima kasih | EN/MT/DE |
| [**Wave Mobile Money Responsible Disclosure**](https://wave.com) | [Senegal](directory/id/Senegal.md) | Ucapan terima kasih | EN/FR |

## Jelajahi per Negara

### Sorotan Populer

| Negara / Cakupan | VDP & Bounty Aktif | Kontak Pasif |
|---|---:|---:|
| [Indonesia](directory/id/Indonesia.md) | 88 | 239 |
| [Program Global & Lintas Negara](directory/id/global.md) | 625 | 26 |
| [Amerika Serikat](directory/id/United-States.md) | 322 | 73 |
| [Belanda](directory/id/Netherlands.md) | 163 | 13 |
| [Inggris](directory/id/United-Kingdom.md) | 91 | 36 |
| [India](directory/id/India.md) | 68 | 22 |
| [Jerman](directory/id/Germany.md) | 44 | 28 |
| [Australia](directory/id/Australia.md) | 39 | 23 |
| [Kanada](directory/id/Canada.md) | 18 | 8 |
| [Swiss](directory/id/Switzerland.md) | 17 | 13 |
| [Afrika Selatan](directory/id/South-Africa.md) | 15 | 10 |

<details><summary><strong>Semua negara dengan VDP & bounty aktif (111)</strong></summary>

| Negara | VDP & Bounty Aktif | Kontak Pasif |
|---|---:|---:|
| [Afrika Selatan](directory/id/South-Africa.md) | 15 | 10 |
| [Aljazair](directory/id/Algeria.md) | 1 | 5 |
| [Amerika Serikat](directory/id/United-States.md) | 322 | 73 |
| [Andorra](directory/id/Andorra.md) | 1 | 1 |
| [Arab Saudi](directory/id/Saudi-Arabia.md) | 10 | 10 |
| [Argentina](directory/id/Argentina.md) | 6 | 16 |
| [Australia](directory/id/Australia.md) | 39 | 23 |
| [Austria](directory/id/Austria.md) | 5 | 10 |
| [Azerbaijan](directory/id/Azerbaijan.md) | 3 | 3 |
| [Bahamas](directory/id/Bahamas.md) | 1 | 1 |
| [Bahrain](directory/id/Bahrain.md) | 2 | 1 |
| [Bangladesh](directory/id/Bangladesh.md) | 13 | 9 |
| [Belanda](directory/id/Netherlands.md) | 163 | 13 |
| [Belgia](directory/id/Belgium.md) | 13 | 3 |
| [Belize](directory/id/Belize.md) | 1 | 0 |
| [Bhutan](directory/id/Bhutan.md) | 1 | 1 |
| [Bolivia](directory/id/Bolivia.md) | 2 | 1 |
| [Brasil](directory/id/Brazil.md) | 6 | 39 |
| [Brunei](directory/id/Brunei.md) | 1 | 1 |
| [Bulgaria](directory/id/Bulgaria.md) | 2 | 1 |
| [Ceko](directory/id/Czech-Republic.md) | 8 | 11 |
| [Chili](directory/id/Chile.md) | 3 | 6 |
| [Denmark](directory/id/Denmark.md) | 6 | 8 |
| [Ekuador](directory/id/Ecuador.md) | 3 | 4 |
| [Estonia](directory/id/Estonia.md) | 2 | 4 |
| [Filipina](directory/id/Philippines.md) | 3 | 11 |
| [Finlandia](directory/id/Finland.md) | 3 | 8 |
| [Georgia](directory/id/Georgia.md) | 3 | 3 |
| [Guinea](directory/id/Guinea.md) | 1 | 1 |
| [Hongaria](directory/id/Hungary.md) | 1 | 1 |
| [India](directory/id/India.md) | 68 | 22 |
| [Indonesia](directory/id/Indonesia.md) | 88 | 239 |
| [Inggris](directory/id/United-Kingdom.md) | 91 | 36 |
| [Irak](directory/id/Iraq.md) | 3 | 4 |
| [Irlandia](directory/id/Ireland.md) | 1 | 1 |
| [Islandia](directory/id/Iceland.md) | 3 | 2 |
| [Israel](directory/id/Israel.md) | 4 | 3 |
| [Italia](directory/id/Italy.md) | 10 | 23 |
| [Jamaica](directory/id/Jamaica.md) | 2 | 3 |
| [Jepang](directory/id/Japan.md) | 4 | 50 |
| [Jerman](directory/id/Germany.md) | 44 | 28 |
| [Kamboja](directory/id/Cambodia.md) | 1 | 1 |
| [Kanada](directory/id/Canada.md) | 18 | 8 |
| [Kazakhstan](directory/id/Kazakhstan.md) | 4 | 4 |
| [Kenya](directory/id/Kenya.md) | 5 | 8 |
| [Kolombia](directory/id/Colombia.md) | 2 | 6 |
| [Korea Selatan](directory/id/South-Korea.md) | 7 | 4 |
| [Kroasia](directory/id/Croatia.md) | 2 | 2 |
| [Kuwait](directory/id/Kuwait.md) | 2 | 2 |
| [Latvia](directory/id/Latvia.md) | 9 | 2 |
| [Lesotho](directory/id/Lesotho.md) | 1 | 1 |
| [Liberia](directory/id/Liberia.md) | 1 | 0 |
| [Libya](directory/id/Libya.md) | 1 | 1 |
| [Lituania](directory/id/Lithuania.md) | 1 | 3 |
| [Luksemburg](directory/id/Luxembourg.md) | 2 | 1 |
| [Madagascar](directory/id/Madagascar.md) | 1 | 0 |
| [Makedonia Utara](directory/id/North-Macedonia.md) | 1 | 1 |
| [Maladewa](directory/id/Maldives.md) | 1 | 2 |
| [Malaysia](directory/id/Malaysia.md) | 7 | 12 |
| [Malta](directory/id/Malta.md) | 3 | 0 |
| [Maroko](directory/id/Morocco.md) | 9 | 12 |
| [Mauritius](directory/id/Mauritius.md) | 2 | 0 |
| [Meksiko](directory/id/Mexico.md) | 2 | 6 |
| [Mesir](directory/id/Egypt.md) | 7 | 5 |
| [Myanmar](directory/id/Myanmar.md) | 1 | 3 |
| [Namibia](directory/id/Namibia.md) | 1 | 2 |
| [Nepal](directory/id/Nepal.md) | 9 | 5 |
| [Nigeria](directory/id/Nigeria.md) | 5 | 8 |
| [Norwegia](directory/id/Norway.md) | 10 | 11 |
| [Oman](directory/id/Oman.md) | 4 | 2 |
| [Pakistan](directory/id/Pakistan.md) | 8 | 2 |
| [Palestina](directory/id/Palestine.md) | 1 | 1 |
| [Panama](directory/id/Panama.md) | 1 | 1 |
| [Pantai Gading](directory/id/Cote-d-Ivoire.md) | 2 | 3 |
| [Peru](directory/id/Peru.md) | 5 | 3 |
| [Polandia](directory/id/Poland.md) | 4 | 2 |
| [Portugal](directory/id/Portugal.md) | 5 | 9 |
| [Prancis](directory/id/France.md) | 9 | 30 |
| [Qatar](directory/id/Qatar.md) | 2 | 1 |
| [Republik Dominika](directory/id/Dominican-Republic.md) | 5 | 0 |
| [Romania](directory/id/Romania.md) | 4 | 4 |
| [Rusia](directory/id/Russia.md) | 1 | 0 |
| [Rwanda](directory/id/Rwanda.md) | 1 | 2 |
| [Selandia Baru](directory/id/New-Zealand.md) | 13 | 10 |
| [Senegal](directory/id/Senegal.md) | 3 | 5 |
| [Serbia](directory/id/Serbia.md) | 2 | 1 |
| [Singapura](directory/id/Singapore.md) | 9 | 9 |
| [Siprus](directory/id/Cyprus.md) | 1 | 2 |
| [Slovenia](directory/id/Slovenia.md) | 1 | 1 |
| [Slowakia](directory/id/Slovakia.md) | 1 | 2 |
| [Spanyol](directory/id/Spain.md) | 6 | 11 |
| [Sri Lanka](directory/id/Sri-Lanka.md) | 9 | 10 |
| [Sudan](directory/id/Sudan.md) | 1 | 4 |
| [Suriah](directory/id/Syria.md) | 1 | 1 |
| [Swedia](directory/id/Sweden.md) | 10 | 23 |
| [Swiss](directory/id/Switzerland.md) | 17 | 13 |
| [Taiwan](directory/id/Taiwan.md) | 9 | 7 |
| [Tanzania](directory/id/Tanzania.md) | 1 | 3 |
| [Thailand](directory/id/Thailand.md) | 3 | 17 |
| [Tiongkok](directory/id/China.md) | 5 | 4 |
| [Tunisia](directory/id/Tunisia.md) | 6 | 8 |
| [Turki](directory/id/Turkey.md) | 8 | 5 |
| [Ukraina](directory/id/Ukraine.md) | 4 | 1 |
| [Uni Emirat Arab](directory/id/United-Arab-Emirates.md) | 12 | 5 |
| [Uruguay](directory/id/Uruguay.md) | 4 | 3 |
| [Uzbekistan](directory/id/Uzbekistan.md) | 6 | 6 |
| [Vietnam](directory/id/Vietnam.md) | 5 | 7 |
| [Yordania](directory/id/Jordan.md) | 1 | 3 |
| [Yunani](directory/id/Greece.md) | 1 | 4 |
| [Zambia](directory/id/Zambia.md) | 2 | 0 |
| [Zimbabwe](directory/id/Zimbabwe.md) | 2 | 1 |

</details>

<details><summary><strong>Negara yang baru memiliki kontak pelaporan pasif (62 - tanpa izin menguji)</strong></summary>

| Negara | Kontak Pasif |
|---|---:|
| [Albania](directory/id/Albania.md) | 2 |
| [Antigua dan Barbuda](directory/id/Antigua-and-Barbuda.md) | 1 |
| [Armenia](directory/id/Armenia.md) | 3 |
| [Barbados](directory/id/Barbados.md) | 4 |
| [Benin](directory/id/Benin.md) | 3 |
| [Bosnia dan Herzegovina](directory/id/Bosnia-and-Herzegovina.md) | 1 |
| [Botswana](directory/id/Botswana.md) | 3 |
| [Burkina Faso](directory/id/Burkina-Faso.md) | 1 |
| [Chad](directory/id/Chad.md) | 1 |
| [Curaçao](directory/id/Curacao.md) | 1 |
| [Djibouti](directory/id/Djibouti.md) | 1 |
| [El Salvador](directory/id/El-Salvador.md) | 1 |
| [Eswatini](directory/id/Eswatini.md) | 1 |
| [Etiopia](directory/id/Ethiopia.md) | 3 |
| [Fiji](directory/id/Fiji.md) | 1 |
| [Gambia](directory/id/Gambia.md) | 1 |
| [Ghana](directory/id/Ghana.md) | 5 |
| [Grenada](directory/id/Grenada.md) | 1 |
| [Guatemala](directory/id/Guatemala.md) | 1 |
| [Guyana](directory/id/Guyana.md) | 2 |
| [Honduras](directory/id/Honduras.md) | 1 |
| [Hong Kong](directory/id/Hong-Kong.md) | 5 |
| [Iran](directory/id/Iran.md) | 1 |
| [Kamerun](directory/id/Cameroon.md) | 3 |
| [Kepulauan Cook](directory/id/Cook-Islands.md) | 1 |
| [Kepulauan Solomon](directory/id/Solomon-Islands.md) | 1 |
| [Komoro](directory/id/Comoros.md) | 1 |
| [Kongo](directory/id/Congo.md) | 3 |
| [Kosta Rika](directory/id/Costa-Rica.md) | 3 |
| [Kuba](directory/id/Cuba.md) | 1 |
| [Kyrgyzstan](directory/id/Kyrgyzstan.md) | 1 |
| [Laos](directory/id/Laos.md) | 1 |
| [Lebanon](directory/id/Lebanon.md) | 3 |
| [Liechtenstein](directory/id/Liechtenstein.md) | 1 |
| [Macau](directory/id/Macau.md) | 2 |
| [Malawi](directory/id/Malawi.md) | 2 |
| [Mali](directory/id/Mali.md) | 1 |
| [Moldova](directory/id/Moldova.md) | 3 |
| [Monaco](directory/id/Monaco.md) | 1 |
| [Mongolia](directory/id/Mongolia.md) | 4 |
| [Montenegro](directory/id/Montenegro.md) | 2 |
| [Mozambique](directory/id/Mozambique.md) | 5 |
| [Nikaragua](directory/id/Nicaragua.md) | 1 |
| [Papua Nugini](directory/id/Papua-New-Guinea.md) | 2 |
| [Paraguay](directory/id/Paraguay.md) | 3 |
| [RD Kongo](directory/id/DR-Congo.md) | 4 |
| [Samoa](directory/id/Samoa.md) | 1 |
| [Seychelles](directory/id/Seychelles.md) | 1 |
| [Sierra Leone](directory/id/Sierra-Leone.md) | 2 |
| [Somalia](directory/id/Somalia.md) | 1 |
| [Sudan Selatan](directory/id/South-Sudan.md) | 2 |
| [Suriname](directory/id/Suriname.md) | 1 |
| [Tajikistan](directory/id/Tajikistan.md) | 1 |
| [Tanjung Verde](directory/id/Cabo-Verde.md) | 2 |
| [Timor-Leste](directory/id/Timor-Leste.md) | 1 |
| [Togo](directory/id/Togo.md) | 2 |
| [Tonga](directory/id/Tonga.md) | 1 |
| [Trinidad dan Tobago](directory/id/Trinidad-and-Tobago.md) | 1 |
| [Uganda](directory/id/Uganda.md) | 6 |
| [Vanuatu](directory/id/Vanuatu.md) | 1 |
| [Venezuela](directory/id/Venezuela.md) | 2 |
| [Yaman](directory/id/Yemen.md) | 1 |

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
