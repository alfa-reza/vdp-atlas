# Daftar Do-Not-Test & Kebijakan Berisiko Tinggi

[Kembali ke Beranda (ID)](../README-id.md) · [Panduan Peneliti](../GUIDE-id.md)

> [!CAUTION]
> **Jangan melakukan pengujian aktif terhadap entitas di bawah ini.** Daftar ini merangkum larangan pengujian eksplisit, insiden aktif, kebijakan restriktif tanpa *safe harbor*, atau kanal tertutup yang terverifikasi dari sumber publik (peninjauan terakhir **2026-12-10**).

## Insiden Aktif - Dilarang Menguji (3)

| Entitas (Sumber) | Negara | Alasan |
|---|---|---|
| [CHU de la Guadeloupe](https://www.guadeloupe.ars.sante.fr/cyberattaque-au-chu-de-guadeloupe-organisation-de-la-prise-en-charge-des-patients) | Prancis | CHU de la Guadeloupe mengalami gangguan operasional aktif, dan pengujian aktif dilarang keras selama penanganan insiden. |
| [CinetPay](https://www.aip.ci/cote-divoire-aip-fintech-le-pdg-de-cinetpay-sexprime-pour-la-premiere-fois-sur-une-cyberattaque/) | Pantai Gading | Entitas tidak mempublikasikan VDP publik dan baru mengalami insiden serangan siber aktif. |
| [Greek Government Ministries / gov.gr](https://cyber.gov.gr/eak-oi-aytomatopoiimenes-kyvernoepitheseis-me-chrisi-technitis-noimosynis-epanaprosdiorizoyn-tis-amynes/) | Yunani | Kementerian pemerintah Yunani dan infrastruktur gov.gr sedang dalam investigasi serangan siber aktif serta pemantauan ketat oleh otoritas keamanan siber nasional; pengujian aktif tanpa izin dilarang. |

## Pengujian Dilarang Secara Eksplisit (10)

| Entitas (Sumber) | Negara | Alasan |
|---|---|---|
| [APRA](https://www.apra.gov.au/security) | Australia | Australian Prudential Regulation Authority tidak mengizinkan pengujian keamanan eksternal pada sistem mereka. |
| [CSI3 Forensic Police](https://csi3.forensic.police.go.th/.well-known/security.txt) | Thailand | CSI3 Forensic Police hanya mempublikasikan kontak security.txt tanpa kebijakan pengungkapan kerentanan publik atau izin pengujian. |
| [GamSwitch](https://www.gamswitch.com/terms-of-use) | Gambia | Ketentuan infrastruktur pembayaran kritis melarang akses tanpa izin; pelaporan pasif hanya melalui CSIRT nasional. |
| [GovTech Singapore](https://www.tech.gov.sg/report-vulnerability/) | Singapura | GovTech Singapura hanya mengizinkan pelaporan pengamatan pasif dan secara eksplisit melarang pengujian aktif, tanpa safe harbor. |
| [Handshakes](https://www.handshakes.ai/report-vulnerability/) | Singapura | Handshakes tidak mengizinkan pengujian keamanan eksternal. |
| [HSE Ireland](https://www.rte.ie/news/ireland/2024/0313/1437740-hse-misconfigure-database/) | Irlandia | Health Service Executive di Irlandia tidak memiliki program pengungkapan kerentanan formal, dan pengujian aktif tidak disarankan. |
| [Intendencia de Montevideo](https://normativa.montevideo.gub.uy/articulo/54540) | Uruguay | Kebijakan kota Montevideo secara eksplisit melarang pengujian kerentanan tanpa izin. |
| [OIKN-CSIRT](https://csirt.ikn.go.id/file) | Indonesia | OIKN CSIRT mewajibkan izin tertulis atau perjanjian kerja sama sebelumnya untuk pengujian keamanan. |
| [Universitat Politècnica de València](https://www.upv.es/.well-known/policy.txt) | Spanyol | Kebijakan UPV secara tegas melarang pengujian kerentanan tanpa izin tertulis sebelumnya. |
| [DFI Nusantara](https://dfinusantara.co.id/terms-of-use/) | Indonesia | Ketentuan penggunaan menerima laporan kerentanan lewat email tetapi melarang pengujian: "You must not attempt to exfiltrate any data from our IT Infrastructure, publish any details of the suspected vulnerability, or take any actions to exploit, test or use any suspected vulnerability." Hanya laporan pasif. |

## Tanpa Safe Harbor / Ketentuan Restriktif (13)

| Entitas (Sumber) | Negara | Alasan |
|---|---|---|
| [Bajaj Life Insurance](https://www.bajajlifeinsurance.com/Responsible-disclosure-Security-bugs.html) | India | Daftar pengakuan tersedia tanpa ketentuan safe harbor dan dengan batasan ketat terkait tindakan eksploitasi. |
| [BukuWarung](https://www.bukuwarung.com/vulnerability-disclosure-program/) | Indonesia | Ketentuan program tidak mencantumkan safe harbor dan memberlakukan persyaratan kerahasiaan serta pemusnahan artifak yang ketat. |
| [Cricket Australia](https://www.cricket.com.au/vulnerability-disclosure-program) | Australia | Daftar pengakuan tersedia tanpa memberikan safe harbor eksplisit atau izin untuk pengujian aktif. |
| [Desjardins](https://www.desjardins.com/en/security/report-potential-vulnerability.html) | Kanada | Desjardins menyediakan halaman pelaporan kerentanan tanpa safe harbor dan melarang pengujian tanpa izin. |
| [DFI Nusantara](https://dfinusantara.co.id/terms-of-use/) | Indonesia | Kebijakan bertindak sebagai saluran pelaporan untuk dugaan masalah sambil secara tegas melarang eksploitasi atau pengujian aktif. |
| [Dubai Municipality](https://www.dm.gov.ae/website-policies/terms-and-conditions/) | Uni Emirat Arab | Ketentuan situs web Dubai Municipality tidak menyediakan VDP publik atau safe harbor, dan pengujian tanpa izin dilarang. |
| [DuckDuckGo](https://hackerone.com/duckduckgo) | Program Global & Lintas Negara | DuckDuckGo mengoperasikan program pengungkapan kerentanan di HackerOne tanpa komitmen safe harbor tertulis. |
| [Junta Central Electoral](https://proceso.com.do/wp-content/uploads/2026/11/Comunicado-JCE-10-11-26.pdf) | Republik Dominika | Dalam komunike resmi tanggal 10 November 2026, Junta Central Electoral menyatakan bahwa audit keamanan eksternal terhadap sistem identitas nasional tidak diizinkan. |
| [M-Pesa Africa](https://www.vodacom.co.ls/terms-conditions/mpesa-bug-bounty-policy/) | Kenya | Kebijakan program melarang pengungkapan publik atas temuan kerentanan. |
| [Qadaya Misr](https://www.qadayamisr.com/information-security-policy/) | Mesir | Kebijakan keamanan informasi secara tegas melarang pemindaian dan pengujian tanpa izin tertulis sebelumnya. |
| [TotalEnergies](https://totalenergies.com/cert) | Prancis | Kebijakan melarang pencarian kerentanan aktif, membatasi pengiriman pada penemuan pasif insidental. |
| [Ville de Strasbourg](https://www.strasbourg.eu/donnees-personnelles) | Prancis | Aset pemerintah lokal Strasbourg tidak memiliki kebijakan safe harbor tertulis bagi peneliti keamanan. |
| [XtraCRM](https://www.xtracrm.com/en/security-policy) | Program Global & Lintas Negara | XtraCRM mempublikasikan kebijakan keamanan dan manajemen kerentanan tanpa ketentuan bug bounty publik atau safe harbor, dan pengujian intrusif tidak diizinkan. |

## Ditutup, Dijeda, Khusus Undangan, atau Kanal Bawaan Vendor (13)

| Entitas (Sumber) | Negara | Alasan |
|---|---|---|
| [Afghanistan](https://mcit.gov.af/en/node/6938) | Program Global & Lintas Negara | Afghanistan tidak memiliki CERT nasional formal atau mekanisme pengungkapan kerentanan yang berfungsi. |
| [Bugcrowd Hack Me](https://www.bugcrowd.com/hackme-external-form/) | Program Global & Lintas Negara | Program Bugcrowd Hack Me adalah sandbox pengujian yang tidak dimonitor atau ditriase serta tidak memberikan kredit atau imbalan. Kerentanan platform yang sebenarnya harus dilaporkan melalui program bug bounty resmi Bugcrowd. |
| [Chapa](https://chapa.co/bug-bounty) | Etiopia | Kebijakan program membatasi pengiriman kerentanan hanya untuk penguji lokal, mengecualikan peneliti internasional. |
| [Department of Municipalities and Transport Abu Dhabi](https://www.dmt.gov.ae/en/adm/Terms-and-Conditions) | Uni Emirat Arab | DMT Abu Dhabi tidak mempublikasikan VDP publik, dan ketentuan portalnya menyatakan bahwa lalu lintas jaringan dipantau untuk mengidentifikasi upaya akses atau perubahan informasi tanpa izin. |
| [Ecobank](https://hackerone.com/groupecobank) | Togo | Saluran terbatas pada pelaporan penipuan pelanggan alih-alih pengungkapan kerentanan penelitian keamanan. |
| [Georgia State Operations Group](https://gta.georgia.gov/cybersecurity-1/governance-risk-and-compliance/vulnerability-disclosure-program) | Amerika Serikat | Partisipasi program memerlukan undangan dan pendaftaran nota kesepahaman formal, mengecualikan peneliti independen. |
| [Mozilla](https://www.mozilla.org/en-US/security/web-bug-bounty/) | Program Global & Lintas Negara | Program bug bounty keamanan web Mozilla untuk sementara dihentikan. |
| [Qarabug / Government of Azerbaijan](https://cert.gov.az/en/news/the-bug-bounty-program-was-successfully-completed) | Azerbaijan | Jendela pengujian Qarabug untuk domain `*.gov.az` telah berakhir pada Juli 2025. |
| [RDC Pass](https://rdcpass.gouv.cd/fr/politique-de-confidentialite/) | RD Kongo | RDCpass adalah platform identitas digital nasional Republik Demokratik Kongo yang tidak mempublikasikan kebijakan pengungkapan kerentanan publik atau izin pengujian peneliti; pengujian aktif dilarang. |
| [Tokopedia](https://bounty.tokopedia.net/) | Indonesia | Program Bug Bounty Tokopedia secara resmi ditutup untuk pengajuan baru. |
| [TRNC Entities](https://csirt.cy/en/about-us/mission) | Siprus | Ketiadaan program pengungkapan kerentanan publik di seluruh target municipal dan pendidikan lokal. |
| [Uganda Civil Aviation Authority](https://caa.go.ug/.well-known/security.txt) | Uganda | File security.txt pada caa.go.ug mencantumkan kontak Gmail eksternal alih-alih saluran keamanan institusional; pengujian aktif dilarang dan temuan pasif harus diteruskan melalui UG-CERT. |
| [Yemen Targets](https://cyberdatabase.unidir.org/en/entity/0mqgatsxrtxh/info) | Yaman | Ketiadaan struktur VDP formal dan kondisi konflik aktif mencegah pengujian kerentanan aktif. |

---
*Dibuat otomatis dari [`data/`](../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../CONTRIBUTING.md) untuk menyarankan pembaruan.*
