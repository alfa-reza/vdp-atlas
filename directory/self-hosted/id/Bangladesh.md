# Bangladesh

[Kembali ke Beranda](../../../README-id.md) · [Panduan](../../../GUIDE-id.md)

**13 VDP & bounty aktif** · **9 kontak pasif** · [Pemerintah pusat (6)](#pemerintah-pusat-6) · [Perusahaan & platform (13)](#perusahaan--platform-13) · [Universitas & institusi (3)](#universitas--institusi-3)

## Pemerintah pusat (6)

- [**NVDP - National Vulnerability Disclosure Program (BCSI)**](https://bcsi.gov.bd/nvdp/) · **Safe harbor:** Belum diketahui · **Imbalan:** Berbayar (likely paid) · EN
  Portal National Vulnerability Disclosure Program hanya dengan undangan, detail halaman langsung belum terverifikasi. **Batasan:** khusus undangan.

### Kontak pelaporan pasif (5)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**BGD e-GOV CIRT incident reporting**](https://cirt.gov.bd/report-incident) (EN/BN) - Formulir insiden daring CIRT Bangladesh Computer Council dengan data pelapor, domain/IP terdampak, unggahan bukti, dan jenis insiden. Tidak ada ketentuan pengungkapan kerentanan, safe harbor, Hall of Fame, atau hadiah.
- [**gems.gov.bd**](https://gems.gov.bd/.well-known/security.txt) - security.txt pemerintah, baru tercatat; situs pemerintah lain lewat BGD e-GOV CIRT.
- [**land.gov.bd**](https://land.gov.bd/.well-known/security.txt) (BN/EN) - security.txt kedaluwarsa; tanya dulu.
- [**ldtax**](https://ldtax.gov.bd/.well-known/security.txt) (BN/EN) - Layanan pajak tanah; kontak Gmail pengembang; temuan pasif saja; data warga; ekstra hati-hati.
- [**National Cyber Security Agency (NCSA) - Cyber Incident Reporting System (CIRS)**](https://ncsa.gov.bd/) (BN/EN) - Badan Keamanan Siber Nasional (penerus Badan Keamanan Digital) mengoperasikan Sistem Pelaporan Insiden Siber (CIRS) di report.ncsa.gov.bd, yang diluncurkan pada 4 Agustus 2026 untuk melaporkan insiden siber. Ini adalah saluran pelaporan insiden, bukan program pengungkapan kerentanan atau bug bounty. Situs lembaga ini memblokir sebagian jaringan datacenter, tetapi layanan CIRS ditautkan dari beranda resmi NCSA.

## Perusahaan & platform (13)

- [**AIHR BD**](https://aihrbd.com/vulnerability-disclosure) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame, Ucapan terima kasih · EN
  HoF + kredit advisory; ack 24 jam; permukaan auth/billing/API multi-tenant.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Research conducted in accordance with this policy is considered authorised. We will not pursue or support any legal action related to good-faith research, and we will work to make sure you are not penalised by anti-hacking laws or our Terms of Service for activity that complies with these rules."

  </details>

- [**BangladeshExport.com**](https://bangladeshexport.com/vdp) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · EN
  Halaman VDP resmi: safe harbor eksplisit (tidak menuntut peneliti itikad baik); ack ≤72 jam, triase & retest; pengakuan publik "Security Testing Helpers" (1 nama sejauh ini: Sh3kaf, lapor 2026-10-14, perbaikan terkonfirmasi 2026-11-05); eksplisit tanpa uang (platform beta)
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We will not pursue legal action against researchers who:"

  </details>

- [**civic.bd Vulnerability Disclosure Policy**](https://civic.bd/legal/vdp) · `security@civic.bd` · **Safe harbor:** Eksplisit · EN/BN
  civic.bd dijelaskan sebagai sistem operasi sipil digital nasional yang menangani data pengaduan warga. Cakupan: civic.bd dan *.civic.bd, permukaan terautentikasi maupun tidak; dependensi pihak ketiga dan sistem instansi yang dirutekan dikecualikan. Laporan ke security@civic.bd; target konfirmasi 72 jam. Safe harbor: tidak ada tindakan hukum bagi kepatuhan beriktikad baik. Dilarang mengungkap publik sebelum perbaikan; tidak ada Hall of Fame atau bounty.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If you make a good-faith effort to comply with this policy during your research, we will not pursue legal action."

  </details>

- [**GSMTEL Bangladesh**](https://gsmtel.com.bd/) · `support@gsmtel.com.bd` · **Safe harbor:** Eksplisit · EN
  Laporkan ke support@gsmtel.com.bd dengan subjek '[SECURITY DISCLOSURE]'. Uji hanya dengan akun milik sendiri; dilarang DoS, brute-force, rekayasa sosial, atau scraping massal.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "GSMTEL will acknowledge valid reports promptly, investigate and patch confirmed issues on priority, and refrain from legal action against researchers who follow this policy in good faith and allow reasonable remediation time before public disclosure."

  </details>

- [**MeetPure Bangladesh**](https://meetpure.com.bd/security) · `compliance@meetpure.com.bd` · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  Halaman keamanan dan security.txt sesuai RFC 9116 dengan kontak petugas kepatuhan. Halaman tersebut menjanjikan tidak ada tindakan hukum terhadap pelapor beritikad baik yang mengikuti panduan dan menawarkan kredit jika pelapor menginginkannya.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We will not pursue legal action against anyone who reports a vulnerability in good faith and follows these guidelines."

  </details>

- [**Oi Technologies**](https://oitech.com.bd/vulnerability-disclosure-program/) · `support@oitech.com.bd` · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame, Suvenir, Sertifikat, Surat apresiasi · **Imbalan:** Suvenir / poin (Tidak ada bug bounty berbayar. Laporan yang memenuhi syarat dapat memperoleh pengakuan Hall of Fame, swag Oi, serta sertifikat atau surat penghargaan.) · EN
  VDP yang diterbitkan sendiri dengan formulir laporan, kontak email, dan safe harbor eksplisit. Tidak ada imbalan uang, tetapi pengakuan mencakup Hall of Fame, swag, serta sertifikat atau surat penghargaan.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If you report a vulnerability to us in line with this Policy, we will not take legal action against you or ask law enforcement to investigate you, provided that you: Follow the guidelines in this Policy."

  </details>

- [**Pathao**](https://pathao.com/np/bug-bounty/) · `security@pathao.com` · **Safe harbor:** Belum diketahui · **Imbalan:** Berbayar
  Pathao adalah platform ride-sharing dan pengiriman asal Bangladesh dengan halaman bug bounty.

- [**ShopUp**](https://shopup.com.bd/web/vulnerability-disclosure-policy) · `security@shopup.org` · **Safe harbor:** Tidak ada · **Pengakuan:** Hall of Fame · **Imbalan:** Suvenir / poin · EN
  Hall of Fame + swag sesekali, eksplisit tanpa uang; konfirmasi safe harbor tertulis dulu (risiko DSA/CSA Bangladesh); akui ≤5 hari kerja; pemindai otomatis dilarang; disclosure publik dilarang.

- [**SOHUB Connect (Solution Hub Technologies)**](https://connect.sohub.com.bd/security) · `security@sohub.com.bd` · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN/BN
  Halaman keamanan dan security.txt sesuai RFC 9116 dengan kontak keamanan khusus. Halaman tersebut menyatakan bahwa riset dengan itikad baik tidak akan dituntut secara hukum dan menawarkan pengakuan publik dengan persetujuan peneliti.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We do not pursue legal action against good-faith security research"

  </details>

- [**Ucare**](https://ucare.com.bd/) · `it-security@ucare.com` · **Safe harbor:** Tidak ada · **Pengakuan:** Sertifikat · EN
  Tidak ada hadiah uang, tetapi sertifikat penghargaan ditawarkan; daftar Kontributor dipublikasikan. Tidak ada pernyataan safe harbor eksplisit.

- [**ZeroDay Test**](https://www.zerodaytest.com/contact) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · EN
  Hall of Fame global; "we will not take any legal action" untuk laporan sesuai kebijakan; cakupan terbatas *.zerodaytest.com; platform baru/niche, kompetisi rendah.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If you report a bug in accordance with our policy, we will not take any legal action against you."

  </details>

### Kontak pelaporan pasif (2)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Grameenphone**](https://www.grameenphone.com/.well-known/security.txt) (`informationsecurity@grameenphone.com`, EN) - security.txt sesuai RFC 9116 dengan kontak keamanan informasi khusus. Tanggal Expires (2025-12-29) sudah lewat sehingga berkas ini kedaluwarsa, tetapi masih disajikan secara aktif.
- [**SYSSOLUTION**](https://syssolution.com.bd/) (`security@syssolution.net`, EN) - Kebijakan keamanan mencakup bagian pengungkapan bertanggung jawab: laporan dikonfirmasi dalam 2 hari kerja dan dikoordinasikan. Tidak ada bug bounty berbayar.

## Universitas & institusi (3)

- [**NUSAIFA IT**](https://nusaifait.edu.bd/) · `info.nusaifaitbd@gmail.com` · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  Kirim email dengan subjek SECURITY; kredit diberikan kepada pelapor yang ingin disebutkan namanya. Jangan mengakses atau menghapus data institusi.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We will not pursue legal action against good-faith security research"

  </details>

### Kontak pelaporan pasif (2)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Bangladesh University**](https://bu.edu.bd/) (`security@bu.edu.bd`, BN/EN) - security.txt institusional dari Bangladesh University (Dhaka) dengan kotak surat keamanan khusus, bahasa Bengali dan Inggris sebagai bahasa pilihan, serta masa berlaku 2027. Tidak ada kebijakan yang ditautkan, sehingga ketentuan safe harbor dan imbalan tidak dipublikasikan.
- [**North South University**](https://northsouth.edu/.well-known/security.txt) (`infosec.it@northsouth.edu`, EN) - security.txt sesuai RFC 9116 dipublikasikan di /.well-known/security.txt dengan kontak infosec khusus; tidak ada teks kebijakan, safe harbor, atau imbalan yang dipublikasikan.

---
*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*
