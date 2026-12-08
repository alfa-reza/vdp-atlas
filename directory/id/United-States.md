# Amerika Serikat

[Kembali ke Beranda](../../README-id.md) · [Panduan](../../GUIDE-id.md)

**69 VDP & bounty aktif** · **17 kontak pasif** · [Pemerintah pusat (6)](#pemerintah-pusat-6) · [Pemerintah daerah (33)](#pemerintah-daerah-33) · [Perusahaan & platform (22)](#perusahaan--platform-22) · [Universitas & institusi (8)](#universitas--institusi-8) · [Kontak pelaporan pasif (17)](#kontak-pelaporan-pasif-17)

## Konteks Hukum

> [!NOTE]
> - **United States:** CFAA mengkriminalisasi akses tidak sah, sementara Justice Manual DOJ 9-48.000 (Mei 2022) mengarahkan jaksa federal untuk menolak penuntutan terhadap riset keamanan iktikad baik, meski bersifat panduan internal penuntutan dan bukan pembelaan hukum yang mengikat. ([Sumber resmi](https://www.justice.gov/jm/jm-9-48000-computer-fraud), dicek 2026-12-08)

## Pemerintah pusat (6)

- [**CISA CVD Program**](https://www.cisa.gov/resources-tools/programs/coordinated-vulnerability-disclosure-cvd-program) · **Safe harbor:** Tidak ada · **Pengakuan:** Kredit CVE · EN
  Terbuka untuk peneliti internasional. Lapor via VINCE; scope infrastruktur kritis (ICS/OT) dan vendor; pengakuan CVE/advisory; uji produk sendiri, bukan menguji operator infrastruktur kritis.

- [**Department of Defense VDP**](https://hackerone.com/deptofdefense) · **Safe harbor:** Eksplisit · EN
  Terbuka untuk peneliti internasional. Disclosure publik hanya dengan izin tertulis DoD; scope situs publik DoD, safe harbor beritikad baik.

- [**GSA VDP**](https://hackerone.com/gsa_vdp) · **Safe harbor:** Eksplisit · EN
  Terbuka untuk peneliti internasional. VDP HackerOne sesuai BOD 20-01, scope *.gsa.gov; kerahasiaan 90 hari.

- [**NASA VDP**](https://bugcrowd.com/engagements/nasa-vdp) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  Terbuka untuk peneliti internasional. Safe harbor beritikad baik (NASA tidak akan mengejar penuntutan CFAA/DMCA atas aktivitas dalam scope yang mematuhi aturan); terima kasih di halaman acknowledgments NASA.

- [**NCUA - National Credit Union Administration**](https://bugcrowd.com/engagements/ncua-vdp) · **Safe harbor:** Eksplisit · EN
  Terbuka untuk peneliti internasional. VDP Bugcrowd terverifikasi aktif (laporan Jul-Nov 2026 tertriase); ack ≤7 hari kerja; scope *.ncua.gov + *.mycreditunion.gov; tanpa Hall of Fame publik di halaman engagement saat ini (pengakuan via profil Bugcrowd/advisory terkoordinasi)

- [**U.S. National Park Service / NPS**](https://www.nps.gov/aboutus/vulnerability-disclosure-policy.htm) · **Safe harbor:** Eksplisit · EN
  Terbuka untuk peneliti internasional. Kebijakan mengizinkan pengujian beritikad baik atas *.nps.gov ("Anda BOLEH menguji…"); laporan via Bugcrowd (laporan anonim diperbolehkan); tanpa pengakuan terjanji (konfirmasi kredit profil Bugcrowd); ack ≤3 hari kerja; ⚠️ pembuatan akun uji dilarang; hanya pengujian unauthenticated di *.nps.gov; berhenti dan lapor segera bila menemukan paparan data nonpublik.

## Pemerintah daerah (33)

- [**Anne Arundel County**](https://www.aacounty.org/oit/vulnerability-disclosure-program) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  Terbuka untuk peneliti internasional. Kredit HackerOne; scope wildcard *.aacounty.org, safe harbor template federal; SLA portal HackerOne perlu cek live.

- [**California CDT**](https://bugcrowd.com/engagements/cdt-vdp-pro) · **Safe harbor:** Eksplisit · EN
  VDP badan teknologi negara bagian di Bugcrowd.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If you make a good faith effort to comply with this policy during your security research, we will consider your research to be authorized... and CDT will not recommend or pursue legal action related to your research."

  </details>

- [**California Lottery**](https://static.www.calottery.com/-/media/project/calottery/pws/pdfs/responsible-disclosure-policy/responsible-disclosure-policy.pdf?rev=-1) · **Safe harbor:** Eksplisit · EN
  Terbuka untuk peneliti internasional. Secara eksplisit tidak dibayar; anonim diizinkan; safe harbor penuh disertakan.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Good Faith Security Research conducted consistent with this policy is considered authorized."

  </details>

- [**City of O'Fallon**](https://www.ofallon.org/665/Computer-System-Vulnerability-Disclosure) · **Safe harbor:** Eksplisit · **Pengakuan:** Surat apresiasi · EN
  Terbuka untuk peneliti internasional. Pengakuan tertulis atas permintaan, tanpa HoF; kota kecil, 18 domain in-scope, ack ≤3 hari kerja, laporan anonim diterima.

- [**Cuyahoga County Vulnerability Disclosure Policy**](https://cuyahogacounty.gov/information-technology/security/disclosure) · **Safe harbor:** Eksplisit · **Pengakuan:** Surat apresiasi · EN
  Cakupan *.cuyahogacounty.us dan *.cuyahogacounty.gov; pengecualian efiling.cp.cuyahogacounty.gov, cpdocket.cp.cuyahogacounty.us, *.ccpoportal.us (cakupan diperbarui 5/12/2026). Otorisasi CFAA eksplisit, pengecualian DMCA, dan tidak ada tindakan hukum untuk riset iktikad baik. County mengakui pelapor pertama kerentanan unik bila laporan memicu perubahan kode/konfigurasi. Tidak ada bug bounty. Laporan anonim diperbolehkan; konfirmasi 3 hari kerja; pengungkapan terkoordinasi 90-120 hari. Email resmi salah ketik "secruity@" di halaman resmi.

- [**DC OCTO**](https://octo.dc.gov/publication/responsible-disclosure-policy) · **Safe harbor:** Eksplisit · **Pengakuan:** Surat apresiasi · EN
  Terbuka untuk peneliti internasional. Pengakuan tertulis atas permintaan, tanpa HoF; divulgación bertanggung jawab distrik-wide, ack ≤3 hari kerja; halaman ringkas lebih lemah dari kebijakan formal 2021; mulai konservatif dan minta konfirmasi tertulis.

- [**Delaware**](https://delaware.gov/freedom-of-information-act/PORTAL_GUIDES_DOMAIN/responsible-disclosure/) · **Safe harbor:** Tidak ada · EN
  Terbuka untuk peneliti internasional. Tanpa komitmen respons; pemindaian otomatis dilarang.

- [**Fairfax County Public Schools Vulnerability Disclosure Program**](https://www.fcps.edu/vulnerability-disclosure-program) · **Safe harbor:** Eksplisit · EN
  Cakupan seluruh sistem/layanan FCPS yang dapat diakses publik via internet, termasuk FCPS.edu dan fcpsschools.net. Laporan harus sampai ke FCPS IT Security Office dalam 72 jam. Kepatuhan membuat aktivitas "authorized" dan FCPS tidak akan memprakarsai/merekomendasikan tindakan hukum. Dilarang menguji dari jaringan FCPS. Pengungkapan publik hanya dengan izin tertulis. Konfirmasi tiga hari kerja; identitas pelapor tidak dibagikan tanpa izin. Tidak ada hadiah atau hall of fame.

- [**Idaho Secretary of State**](https://sos.idaho.gov/vulnerability-disclosure-policy/) · **Safe harbor:** Tidak ada · EN
  Terbuka untuk peneliti internasional. Ack ≤1 hari, validasi ≤5 hari.

- [**Iowa Secretary of State**](https://sos.iowa.gov/vulnerabilitydisclosureprogram.html) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  VDP sekretaris negara bagian dengan safe harbor.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Authorized in accordance with the Computer Fraud and Abuse Act (CFAA) (and/or similar state laws), and we will not initiate or support legal action against you for accidental, good faith violations of this policy (IOWA_SOS_VDP_Policy.pdf)."

  </details>

- [**Los Angeles**](https://hackerone.com/city_of_los_angeles_vdp/policy_scopes) · **Safe harbor:** Tidak ada · **Pengakuan:** Ucapan terima kasih · EN
  Terbuka untuk peneliti internasional. 299 hackers thanked; membahas temuan di luar program dilarang tanpa izin.

- [**Maryland**](https://doit.maryland.gov/services/cybersecurity/vulnerability_disclosure_program/Pages/default.aspx) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  VDP pemerintah negara bagian di Bugcrowd.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If DoIT and OSM determine that research is conducted in good faith, it will consider that security research to be authorized... and will not recommend legal action related to the security research."

  </details>

- [**MBTA - Massachusetts Bay Transportation Authority**](https://www.mbta.com/policies/vulnerability-disclosure-policy) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  Terbuka untuk peneliti internasional. Kredit publik eksplisit setelah validasi/perbaikan; respons dalam 5 hari kerja.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We will not recommend or pursue legal action related to your research."

  </details>

- [**Medina County Board of Elections**](https://www.boe.ohio.gov/medina/c/pdfs/VulnerabilityDisclosurePolicy.pdf) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  Terbuka untuk peneliti internasional. Kredit proses EI-ISAC, tanpa HoF; pola EI-ISAC sama seperti Wayne County; kehati-hatian data pemilih.

- [**Minnesota Secretary of State**](https://www.sos.mn.gov/about-the-office/about-the-office/vulnerability-disclosure-program/) · **Safe harbor:** Tidak ada · EN
  Terbuka untuk peneliti internasional. Ack ≤7 hari, remediasi 120 hari; scope pemilu/bisnis.

- [**MUSL Powerball**](https://www.powerball.com/vulnerability-disclosure-policy) · **Safe harbor:** Eksplisit · EN
  VDP perusahaan untuk lotere dengan safe harbor.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If you make a good faith effort to comply with this policy during your security research, we will consider your research to be authorized... and MUSL will not recommend or pursue legal action related to your research."

  </details>

- [**Nashville-Davidson Metro Government**](https://www.nashville.gov/sites/default/files/2021-11/ISM-19-Vulnerability-Disclosure-Policy.pdf?ct=1636139300) · `metroitshelpdesk@nashville.gov` · **Safe harbor:** Eksplisit · EN
  Terbuka untuk peneliti internasional. Konfirmasi dalam 5 hari kerja.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We will not recommend or pursue legal action against you related to your research."

  </details>

- [**New Hampshire Secretary of State VDP**](https://sos.nh.gov/) · **Safe harbor:** Tidak ada · EN
  Terbuka untuk peneliti internasional. Beranda resmi NH Secretary of State menautkan "Vulnerability Disclosure Program" (bagian Happening Now); dasar hukum HB 626 / RSA 652:23 II (efektif 15 Jul 2025) mewajibkan SOS menjalankan program pengungkapan kerentanan publik untuk sistem TI pemilu (termasuk basis data registrasi pemilih) mengikuti panduan CISA, dengan pengawasan komite penasihat siber RSA 21-R:16. Buka beranda di browser untuk menemukan URL VDP langsung sebelum pengujian apa pun; pengakuan belum terverifikasi.

- [**New York City**](https://nyc.responsibledisclosure.com/hc/en-us) · **Safe harbor:** Parsial · **Pengakuan:** Hall of Fame · EN
  VDP munisipal di Synack ResponsibleDisclosure.com dengan klausul non-tindakan bersyarat dalam Ketentuan Layanan Synack dan Hall of Fame.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Synack Terms of Service state: if we conclude, in our sole discretion, that a security vulnerability submitted through the Site complies with the Terms of Use and ROE, Synack will not bring a private action against you or refer the matter for public inquiry; sensitive data laws supersede VDP protections."

  </details>

- [**New York State ITS VDP**](https://its.ny.gov/vulnerability-disclosure) · **Safe harbor:** Eksplisit · EN
  VDP seluruh negara bagian dengan ketentuan safe harbor eksplisit.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Section 4.6: ITS will not recommend any law enforcement or civil actions related to such activities, and will take steps to make known its view that the researcher's activities were conducted pursuant to and in compliance with this policy."

  </details>

- [**Newcastle Municipal Services Commission**](https://newcastlemsc.delaware.gov/vulnerability-disclosure-policy/) · **Safe harbor:** Eksplisit · **Pengakuan:** Surat apresiasi · EN
  Terbuka untuk peneliti internasional. Pengakuan tertulis atas permintaan, tanpa HoF; utilitas listrik/air kota dengan VDP tertulis penuh (v1.0 Jun 2025), ack ≤3 hari kerja; hanya web/portal pembayaran; jangan sentuh OT.

- [**NJCCIC VDP - New Jersey**](https://www.cyber.nj.gov/report/vulnerability-disclosure) · **Safe harbor:** Tidak ada · **Pengakuan:** Hall of Fame · EN
  Terbuka untuk peneliti internasional. Halaman Acknowledgements, 7 nama; kompetisi sangat rendah.

- [**Ohio Attorney General**](https://bugbounty.fyi/programs/ohio-attorney-general-s-office-vulnerability-disclosure-engagement) · **Safe harbor:** Eksplisit · EN
  VDP jaksa agung negara bagian di platform.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Authorized in accordance with the Computer Fraud and Abuse Act (CFAA) (and/or similar state laws), and we will not initiate or support legal action against you for accidental, good faith violations of this policy (Bugcrowd via bugbounty.fyi)."

  </details>

- [**Ohio Secretary of State**](https://www.ohiosos.gov/vulnerability-disclosure) · **Safe harbor:** Eksplisit · EN
  VDP sekretaris negara bagian yang dihosting langsung di ohiosos.gov dengan safe harbor eksplisit.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If you make a good faith effort to comply with this policy during your security research, the Ohio Secretary of State's Office will consider your research authorized under this policy... and will not initiate or recommend legal action related to your research."

  </details>

- [**Seattle**](https://www.seattle.gov/tech/data-privacy/information-security) · **Safe harbor:** Tidak ada · EN
  Terbuka untuk peneliti internasional. Ack ≤3 hari kerja; scope *.seattle.gov.

- [**South Carolina Election Commission**](https://scvotes.gov/resources/vulnerability-disclosure-program/) · **Safe harbor:** Eksplisit · EN
  VDP komisi pemilihan yang dikoordinasikan melalui EI-ISAC.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If you make a good faith effort to comply with this Policy during your security research, we will consider your research to be authorized... and S.C. State Election Commission will not recommend or pursue legal action related to your research."

  </details>

- [**Tennessee Valley Authority**](https://hackerone.com/tennessee-valley-authority?type=team) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  Terbuka untuk peneliti internasional. HackerOne; konfirmasi dalam 3 hari kerja; infrastruktur kritis.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We will not bring a legal action against you for good faith research."

  </details>

- [**Texas A&M System**](https://www.cyber.tamus.edu/vulnerability-disclosure-policy/) · **Safe harbor:** Eksplisit · EN
  Secara eksplisit tidak ada hadiah uang atau sertifikat; otorisasi riset eksplisit dan pernyataan pembelaan pihak ketiga disertakan.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If you make a good faith effort to comply with this program policy during your security research, we will consider your research to be authorized and we will work with you to understand and resolve the issue quickly. Should legal action be initiated by a third party against you for activities that were conducted in accordance with this program policy, we will make this authorization known."

  </details>

- [**Town of Hampden, Maine**](https://www.hampdenmaine.gov/security) · **Safe harbor:** Eksplisit · EN
  Terbuka untuk peneliti internasional. Situs kota kecil; konfirmasi dalam 3 sampai 5 hari kerja.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We consider good faith security research conducted under this policy to be authorized."

  </details>

- [**Trumbull County Board of Elections**](https://boe.co.trumbull.oh.gov/pdfs/Trumbull%20Board%20of%20Elections%20VDP%20policy.pdf) · **Safe harbor:** Eksplisit · EN
  Terbuka untuk peneliti internasional. Selaras dengan EI-ISAC; konfirmasi dalam 1 hari kerja.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If you make a good faith effort to comply with this policy, we will consider your research authorized."

  </details>

- [**Tuscarawas County Board of Elections**](https://www.boe.ohio.gov/tuscarawas/c/pdf/VULNERABILITYDISCLOSUREPOLICY.pdf) · **Safe harbor:** Tidak ada · EN
  Terbuka untuk peneliti internasional. Tanpa HoF; scope jelas (mesin voting/pollbook/registrasi pemilih eksplisit out-of-scope); teks otorisasi penuh wajib dibaca live di PDF sebelum pengujian aktif.

- [**UMMC**](https://umc.edu/Information-Security-Privacy/Vulnerability-Disclosure.html) · **Safe harbor:** Tidak ada · **Pengakuan:** Ucapan terima kasih · EN
  Acknowledgment + kemungkinan ringkasan terkoordinasi; kesehatan; ekstra hati-hati data pasien.

- [**Wayne County Board of Elections**](https://www.waynecountyoh.gov/vulnerability/) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  Terbuka untuk peneliti internasional. Kredit proses EI-ISAC, tanpa HoF; ack ≤1 hari kerja, validasi ≤5 hari kerja, pseudonim boleh; data pemilih; PoC minimal saja.

## Perusahaan & platform (22)

- [**4leggedIT**](https://www.4leggedit.com/vulnerability-disclosure-policy) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · EN
  Hall of Fame rinci (narasi temuan + tindakan korektif; pengujian baik non-kerentanan dikreditkan sebagai Security Contributions); target ack ≤3 hari kerja, triase ≤7; volume laporan tinggi; temuan kelas header habis, gali lebih dalam; ambil email laporan persis dari halaman live.

- [**Achieva Credit Union**](https://www.achievacu.com/PDFs/AchievaCU-Vulnerability-Disclosure-Policy.pdf) · **Safe harbor:** Eksplisit · EN
  Credit union Florida; ruang lingkup www.achievacu.com. Aturan data ketat (hentikan pengujian saat menemukan PII/PHI). Tanpa batas peserta.

- [**AmTrust Financial Services**](https://www.amtrustfinancial.com/CMSPages/GetFile.aspx?guid=959245bc-4e7b-8403-79f6468ec672) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · EN
  Terbuka untuk peneliti internasional. Hall of Fame; akun uji saja; konfirmasi aset cakupan melalui email terlebih dahulu. Catatan: URL GetFile.aspx lama mengembalikan 404; PDF aktif ada di AmtrustFinancial/files/95/.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "AmTrust will not recommend or pursue legal action directly related to your research of the security vulnerability (verified on updated PDF amtrustfinancial.com/AmtrustFinancial/files/95/959245bc-4b85-4e7b-8403-79f6468ec672.pdf)."

  </details>

- [**Blackboard**](https://www.blackboard.com/trust-center/submit-a-vulnerability) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · EN
  Vendor EdTech/LMS. Kiriman anonim diterima tetapi tanpa pembaruan/pengakuan bila tanpa kontak. Hanya kerentanan reproducible dengan PoC; hasil scanner ditolak. Tanpa batas peserta.

- [**Boeing**](https://www.boeing.com/vulnerabilitydisclosure) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · EN
  Security Hall of Fame (6 entri, diskresioner); ack ≤3 hari kerja; scope kedirgantaraan sangat sensitif; temuan pasif saja; verifikasi email laporan lengkap secara live; cadangan perusahaan besar.

- [**Booksy**](https://booksy.com/es-gb/p/security) · **Safe harbor:** Parsial · **Pengakuan:** Hall of Fame · EN
  Terbuka untuk peneliti internasional. Hall of Fame untuk kerentanan berdampak tinggi; laporkan melalui Intigriti; tidak memiliki lencana Safe harbour tingkat program.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Intigriti program brief (app.intigriti.com/programs/booksy/booksyvdp/detail) lacks the 'Safe harbour for researchers is applied' badge and holds researchers liable for unauthorized disclosure of Confidential Information."

  </details>

- [**Cedars-Sinai**](https://hackerone.com/cedars-sinai) · **Safe harbor:** Parsial · **Pengakuan:** Ucapan terima kasih · EN
  Terbuka untuk peneliti internasional. Hanya kredit profil HackerOne; respons pertama 1 hari / triase 2 hari; Indonesia eligible (hanya negara sanksi dikecualikan); data kesehatan; PoC minimal, jangan akses data pasien nyata; baca teks safe harbor persis live.

- [**Cigna Healthcare**](https://www.cigna.com/legal/members/responsible-vulnerability-disclosure) · **Safe harbor:** Tidak ada · EN
  Asuransi kesehatan; hanya aplikasi buatan Cigna dan afiliasinya; kunci PGP tersedia; konfirmasi 7 hari kerja. Tanpa batas peserta.

- [**CommonSpirit Health**](https://www.commonspirit.org/legal-and-privacy-notices/responsible-disclosure-program-policy) · **Safe harbor:** Tidak ada · EN
  Sistem kesehatan Katolik nirlaba; konfirmasi 5 hari kerja; penanganan PHI ketat (hentikan riset dan hapus data bila menemukan data pasien). Tanpa batas peserta.

- [**CourseWise**](https://coursewise.pages.dev/legal/responsible-disclosure/) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame, Surat apresiasi · **Imbalan:** Suvenir / poin · EN
  Hall of Fame ditambah cendera mata dan surat penghargaan tertulis; pertimbangan data pendidikan FERPA berlaku.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Good faith research conducted under this policy is authorized."

  </details>

- [**Crestline Federal Credit Union**](https://www.crestlinefcun.com/report-a-vulnerability) · **Safe harbor:** Tidak ada · **Imbalan:** Imbalan opsional · EN
  Credit union kecil AS. Laporan harus lengkap dan rahasia; tanpa DoS atau gangguan data. Tanpa batas peserta.

- [**GIVE→ALIGN**](https://www.givealign.com/security/vdp) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · EN
  Hall of Fame diskresi penuh, eksplisit tidak dijamin (saat ini kosong); ack 3 hari kerja; negosiasikan pengakuan tertulis sejak awal; ⚠️ data donor/ledger pembayaran; bukti minimal saja.

- [**Guardian Life**](https://www.guardianlife.com/.well-known/security-vulnerability-reporting-process.txt) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  Pengakuan publik bila disepakati bersama (negosiasikan saat diterima); ack ≤5 hari kerja; laporan diterima dari siapa pun; permukaan unauthenticated realistis untuk peneliti asing.

- [**Instructure / Canvas**](https://www.instructure.com/trust-center/vulnerability-disclosure) · `security@instructure.com` · **Safe harbor:** Tidak ada · **Imbalan:** Berbayar (bug bounty Bugcrowd; nominal belum terverifikasi) · EN
  Vendor LMS Canvas. Peneliti harus mengirim email ke security@instructure.com dengan username Bugcrowd untuk ditambahkan ke tim riset. Target berbayar sekunder; pembayaran butuh akun Bugcrowd dan data pajak/pembayaran (payout ke luar negeri mungkin berlaku). Tanpa batas peserta.

- [**LMCU - Lake Michigan Credit Union**](https://www.lmcu.org/learn/security-center/responsible-disclosure/) · **Safe harbor:** Parsial · **Pengakuan:** Papan peringkat · EN
  Terbuka untuk peneliti internasional. Hanya reputasi HackerOne; divulgación publik dapat ditolak; kredit publik terbatas; baca teks safe harbor HackerOne yang mengikat live sebelum pengujian aktif.

- [**Mayo Clinic**](https://www.mayoclinic.org/about-this-site/coordinated-vulnerability-disclosure) · **Safe harbor:** Parsial · EN
  Sistem rumah sakit besar AS; ruang lingkup semua aplikasi, situs, subdomain, perangkat lunak atau perangkat milik Mayo. Hasil scanner otomatis, laporan best-practice dan DoS di luar lingkup. Pengungkapan terkoordinasi sebelum publikasi. Tanpa batas peserta.

- [**PG&E (Pacific Gas and Electric Company) Vulnerability Disclosure Policy**](https://www.pge.com/en/about/company-information/vulnerability-disclosure-policy.html) · **Safe harbor:** Eksplisit · EN
  Investor-owned utility. Scope: pge.com plus guide.pge.com, recreation.pge.com, esft.pge.com, lyncdiscover.pge.com, safetyactioncenter.pge.com, wbt.firstresponder.pge.com and *.pge.com. Good-faith compliance means the research is authorized and PG&E will not recommend legal action. No payment expectation; the submitter waives future pay claims. No recognition program is visible in the policy. Do not test vendor systems without the vendor's authorization.

- [**PJM Interconnection Vulnerability Disclosure Policy**](https://www.pjm.com/VDP/securityVDP-policy.pdf) · **Safe harbor:** Eksplisit · EN
  Organisasi transmisi regional sistem tenaga listrik. Cakupan: sistem PJM yang dapat diakses publik, termasuk www.pjm.com, dataviewer.pjm.com, dataminer2.pjm.com, accountmanager.pjm.com, bboard.pjm.com, gaspipe.pjm.com, powermeter.pjm.com, capacityexchange.pjm.com. Riset iktikad baik diotorisasi di bawah CFAA; PJM tidak akan merekomendasikan/menempuh tindakan hukum. Embargo 180 hari; konfirmasi lima hari kerja; peneliti dapat diakui publik atas permintaan. Tidak ada pembayaran.

- [**Rogue Credit Union**](https://www.roguecu.org/.well-known/security.txt) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · EN
  Terbuka untuk peneliti internasional. Hall of Fame; cakupan tanpa otentikasi saja; perbankan online di luar cakupan.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Compliance with this policy is considered authorized conduct."

  </details>

- [**Seenra**](https://seenra.com/trust) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · **Imbalan:** Suvenir / poin · EN
  HoF + swag (belum ada nama); konfirmasi scope aset dulu.

- [**SkillMonster**](https://skillmonster.us/security) · **Safe harbor:** Tidak ada · **Pengakuan:** Hall of Fame · EN
  Hall of Fame hanya untuk temuan signifikan; ⚠️ data anak COPPA; temuan pasif saja sampai safe harbor tertulis terkonfirmasi; prioritas rendah.

- [**SproutReady**](https://www.sproutready.org/trust/vulnerability-disclosure) · **Safe harbor:** Parsial · EN
  Tanpa HoF disebut; vendor edtech K-12; laporan iktikad baik "will not be pursued", ack ≤3 hari kerja; kehati-hatian data siswa.

## Universitas & institusi (8)

- [**Drexel University**](https://drexel.edu/it/security/services-processes/bug-bounty/) · **Safe harbor:** Tidak ada · **Pengakuan:** Hall of Fame, Surat apresiasi · EN
  Surat CISO + HoF temuan high-risk tervalidasi; XSS/clickjacking tidak lagi dikreditkan.

- [**Library of Congress**](https://www.loc.gov/legal/security-copyright-and-privacy/vulnerability-disclosure-program/) · **Safe harbor:** Eksplisit · EN
  Ruang lingkup *.loc.gov dan banyak properti .gov terkait (Congress.gov, Copyright.gov, dll.); bioguide.congress.gov dikecualikan; koordinasi 90 hari; konfirmasi penerimaan satu hari kerja. Tanpa batas peserta.

- [**Seton Hall University**](https://www.shu.edu/university-relations/disclosure-guidelines.html) · **Safe harbor:** Tidak ada · EN
  Terbuka untuk peneliti internasional. Peneliti eksternal eksplisit tercakup.

- [**Smithsonian Institution**](https://www.si.edu/vulnerability-disclosure-policy) · **Safe harbor:** Eksplisit · EN
  Ruang lingkup *.si.edu; lapor dalam 72 jam; tunggu 100 hari sebelum publikasi; laporan anonim diterima; konfirmasi 5 hari kerja. Tanpa batas peserta.

- [**Stanford University**](https://hackerone.com/stanford-university) · **Safe harbor:** Eksplisit · EN
  VDP kini tanpa reward.

- [**University of Illinois**](https://www.techservices.illinois.edu/cybersecurity/cybersecurity-vulnerability-disclosure/) · **Safe harbor:** Tidak ada · **Pengakuan:** Ucapan terima kasih · EN
  Kredit publik eksternal terbukti; berhenti setelah temuan pertama.

- [**University of Nebraska Vulnerability Disclosure Program**](https://nebraska.edu/offices/information-technology-services/vulnerability-disclosure-program/) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame, Suvenir · EN
  Scope *.nebraska.edu, *.unk.edu, *.unl.edu, *.unomaha.edu; vendor-hosted platforms excluded unless a University-specific misconfiguration is shown. Good-faith research is authorized and the university will not recommend or pursue legal action; it will make the authorization known if a third party sues. Anonymous reports accepted; acknowledgement within 3 business days; Hall of Fame updated within 10 business days of acknowledgement. No monetary rewards; digital badges. Medical data/services prohibited.

- [**UT Austin**](https://security.utexas.edu/hall-of-fame) · **Safe harbor:** Belum diketahui · **Pengakuan:** Hall of Fame · EN
  Hall of Fame yang sangat aktif sejak 2021; hubungi tim keamanan sebelum melakukan pengujian.

## Kontak pelaporan pasif (17)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Brevard County Supervisor of Elections**](https://votebrevard.gov/.well-known/security.txt) (EN) - Terbuka untuk peneliti internasional. Tanpa pengakuan dijanjikan; security.txt votebrevard.gov; sistem pemilu, temuan pasif saja.
- [**Champaign County**](https://champaigncountyil.gov/.well-known/security.txt) (EN) - Terbuka untuk peneliti internasional. Tanpa pengakuan dijanjikan; security.txt champaigncountyil.gov; baca live sebelum memakai.
- [**Douglas County**](https://douglascountyor.gov/.well-known/security.txt) (EN) - Terbuka untuk peneliti internasional. Tanpa pengakuan dijanjikan; security.txt douglascountyor.gov; baca live sebelum memakai.
- [**Duke University**](https://security.duke.edu/policies/responsible-disclosure/) (EN) - Izin tertulis wajib untuk scanning.
- [**ElementK12**](https://www.elementk12.com/security) (`security@elementk12.com`, EN) - Tanpa pengakuan dijanjikan; minta izin terlebih dahulu; hanya temuan pasif; vendor edtech K-12.
- [**Georgia Tech**](https://policylibrary.gatech.edu/book/export/html/1939) (EN) - Izin dulu; tanpa pengakuan dijanjikan.
- [**Humble, Texas**](https://www.cityofhumbletx.gov/report-a-security-vulnerability/) (EN) - Terbuka untuk peneliti internasional. Saluran pelaporan pasif tanpa izin pengujian eksplisit.
- [**Ironwood**](https://ironwoodmi.gov/.well-known/security.txt) (`ironwood@ironwoodmi.gov`, EN) - Terbuka untuk peneliti internasional. Tanpa pengakuan dijanjikan; security.txt ironwoodmi.gov; baca live sebelum memakai.
- [**North Carolina statewide VDP standard**](https://it.nc.gov/documents/digital-accessibility-usability-standard/open) (EN) - Terbuka untuk peneliti internasional. Tanpa pengakuan dijanjikan; standar 2025 mewajibkan tiap agensi negara bagian menjalankan VDP yang tidak menuntut iktikad baik; temukan dan konfirmasi kebijakan pengungkapan agensi target dulu (permission-first)
- [**Ocean County Board of Social Services**](https://ocbssnj.gov/.well-known/security.txt) (`domainsecurity@ocbssnj.gov`, EN) - Terbuka untuk peneliti internasional. Tanpa pengakuan dijanjikan; security.txt ocbssnj.gov; data layanan sosial sensitif, temuan pasif saja.
- [**Pierce**](https://piercecolo.gov/.well-known/security.txt) (EN) - Terbuka untuk peneliti internasional. Tanpa pengakuan dijanjikan; security.txt piercecolo.gov; baca live sebelum memakai.
- [**Sonoma County, California**](https://sonomacounty.gov/administrative-support-and-fiscal-services/information-systems/divisions/innovation-services-and-special-project/cybersecurity) (EN) - Terbuka untuk peneliti internasional. Kanal security.txt (terverifikasi sebagian; konfirmasi live)
- [**Stutsman County**](https://stutsmancounty.gov/.well-known/security.txt) (EN) - Terbuka untuk peneliti internasional. Tanpa pengakuan dijanjikan; security.txt stutsmancounty.gov; baca Contact/Expires/Policy live sebelum memakai.
- [**Town of Islip**](https://islipny.gov/.well-known/security.txt) (EN) - Terbuka untuk peneliti internasional. Tanpa pengakuan dijanjikan; security.txt islipny.gov; baca live sebelum memakai.
- [**TxDMV**](https://www.txdmv.gov/about-us) (EN) - Terbuka untuk peneliti internasional. Tanpa pengakuan dijanjikan; buka halaman resmi di browser untuk mendapatkan email Security Office.
- [**UNLV**](http://it.unlv.edu/cybersecurity/vulnerability-disclosure) (EN) - ⚠️ Pengujian dilarang; hanya temuan pasif/insidental; pemindaian aktif atau pentest dilarang.
- [**Zero Waste Sonoma**](https://zerowastesonoma.gov/.well-known/security.txt) (EN) - Terbuka untuk peneliti internasional. Tanpa pengakuan dijanjikan; security.txt zerowastesonoma.gov; periksa tumpang tindih scope dengan entri Sonoma County eksisting.

---
*Dibuat otomatis dari [`data/`](../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../CONTRIBUTING.md) untuk menyarankan pembaruan.*
