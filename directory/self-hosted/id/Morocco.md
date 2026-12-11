# Maroko

[Kembali ke Beranda](../../../README-id.md) · [Panduan](../../../GUIDE-id.md)

**9 VDP & bounty aktif** · **12 kontak pasif** · [Pemerintah pusat (2)](#pemerintah-pusat-2) · [Pemerintah daerah (1)](#pemerintah-daerah-1) · [Perusahaan & platform (18)](#perusahaan--platform-18)

## Pemerintah pusat (2)

### Kontak pelaporan pasif (2)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**CERT-BAM (Bank Al-Maghrib)**](https://www.bkam.ma/fr/Cert-bam) (FR/EN) - CERT bank sentral dengan kunci PGP (0xF4A63015). Hanya pelaporan insiden; tanpa VDP publik, cakupan, pengakuan, atau SLA. MaCERT (sudah terkatalog) adalah saluran nasional.
- [**maCERT / DGSSI**](https://www.dgssi.gov.ma/) (`contact-macert@dgssi.gov.ma`, FR) - Buletin CVE aktif.

## Pemerintah daerah (1)

### Kontak pelaporan pasif (1)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**CARCS**](https://carcs.gov.ma/.well-known/security.txt) (`security@safe-hosting.net`) - Satu dari hanya 3 situs pemerintah Maroko (dari 195) dengan security.txt sendiri; kontaknya vendor hosting (security@safe-hosting.net); identitas institusi belum terkonfirmasi (dugaan kamar pertanian regional); temuan pasif saja.

## Perusahaan & platform (18)

- [**delaware Morocco**](https://www.delaware.pro/en-ma/responsible-disclosure) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  Nama penemu dipublikasikan; respons 5 hari kerja berisi evaluasi + perkiraan resolusi; PGP tersedia; entitas Maroko grup konsultan IT (bukan Delaware, AS)
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If you did follow the instructions as mentioned here above, we will not take any legal action against you in regard to the report,"

  </details>

- [**KaperX (Kaper Group SARL)**](https://kaperx.ma/) · `securite@kaperx.ma` · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN/FR/AR
  Perusahaan layanan digital Maroko (Kaper Group, Casablanca) dengan kebijakan pengungkapan bertanggung jawab yang publik, security.txt sesuai RFC 9116, dan komitmen eksplisit untuk tidak menempuh jalur hukum bagi riset niat baik. Tidak ada bug bounty dan tidak ada pembayaran; peneliti dapat dicantumkan namanya.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We take no legal action against good-faith research that follows the rules on this page."

  </details>

- [**Karizma Conseil / Karizma One**](https://www.karizma.ma/centre-de-confiance) · `support@karizma.ma` · **Safe harbor:** Eksplisit · FR/EN/AR
  Ack + update sampai perbaikan (tanpa HoF yang dijanjikan); scope ERP/Odoo (auth, akses per-record, API); lapor ke support@karizma.ma subjek [SECURITE].
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Nous ne poursuivons pas une recherche menée de bonne foi dans ces règles."

  </details>

- [**Pathé Cinémas Maroc**](https://www.pathe.ma/fr/info/cvd) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · **Imbalan:** Imbalan opsional · FR
  CVD grup Pathé yang dipakai bersama untuk pathe.ma, s./c.pathe.ma dan aplikasi mobile umum, bersama Prancis, Belanda, Belgia, Swiss, Senegal, Tunisia dan Pantai Gading. Respons dalam 5 hari kerja. Tanpa batas peserta. Belum ada aturan AI.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Nous n'engagerons aucune action en justice contre vous à propos du signalement dès lors que vous respectez nos conditions."

  </details>

- [**SecureWeb**](https://secureweb.ma/) · `report@secureweb.ma` · **Safe harbor:** Tidak ada · **Pengakuan:** Hall of Fame · EN
  Perusahaan keamanan web. Program Pengungkapan Kerentanannya mencakup secureweb.ma dan hack.secureweb.ma, dengan pelaporan lewat email report@secureweb.ma dan konfirmasi dalam dua hari kerja. Tidak ada imbalan uang; laporan yang valid dimaksudkan masuk Hall of Fame, tetapi URL pengakuan yang tercantum di security.txt mengembalikan HTTP 404 saat diperiksa.

- [**Sentinel Studio**](https://www.sentinelstudio.ma/security-policy) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · EN
  Security Acknowledgments untuk setiap laporan valid; ack 48 jam.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We will not pursue legal action against researchers who discover and report vulnerabilities in good faith, provided they adhere to the guidelines on this page."

  </details>

- [**Sisal Jeux Maroc**](https://www.coteetsport.ma/politique-divulgation-responsable) · **Safe harbor:** Eksplisit · **Imbalan:** Imbalan opsional · EN/FR
  Pengujian manual diutamakan; alat otomatis dibatasi 5 req/detik. Kelas kerentanan web yang luas masuk cakupan; DoS, rekayasa sosial dan layanan pihak ketiga dikecualikan. Respons awal "beberapa hari kerja"; SLA perbaikan tidak dipublikasikan. Tanpa batas peneliti asing. Belum ada aturan AI. **Batasan:** usia minimum 18 tahun.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Ne pas engager d'actions légales contre les chercheurs en sécurité qui signalent des vulnérabilités en suivant cette politique"

  </details>

- [**Skyline IS**](https://www.skylineis.com/en/security) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN/FR
  Terima kasih publik dengan izin; eksplisit tanpa reward uang; ack ≤3 hari kerja; alat AI/otomatis tunduk aturan scope yang sama, tanpa pentest otonom tak terbatas.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We will not initiate legal action against you solely for activity that fully complies with its terms."

  </details>

- [**Webnox Gestion Cloud**](https://www.webnox-gestion.com/mentions-legales) · **Safe harbor:** Eksplisit · FR
  Ack 48 jam kerja; SaaS kecil (faktur/stok/CRM) dengan permukaan IDOR/logika bisnis luas; klausul disclosure ada di bagian 9 mentions légales.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Aucune action légale ne sera engagée contre un chercheur agissant de bonne foi dans le cadre d'une divulgation responsable."

  </details>

### Kontak pelaporan pasif (9)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**datasouv.ma**](https://datasouv.ma/.well-known/security.txt) (FR/EN/AR) - security.txt mengarahkan kolom Policy ke bagian kebijakan privasi (`#securite-divulgation-responsable`). Tidak ada teks VDP mandiri, cakupan, atau SLA. Pasif saja.
- [**EDU-CERT / MARWAN**](http://www.educert.ma/) (FR/EN) - CSIRT akademik untuk institusi MARWAN; email/PGP belum didapat.
- [**EnvoiSMS.ma**](https://envoisms.ma/en/security/) (EN/FR) - Ack 24 jam kerja; permukaan API CPaaS SMS/OTP/WhatsApp; konfirmasi safe harbor di Policy security.txt live sebelum uji aktif.
- [**Harch Atelier**](https://atelier.harchcorp.com/atelier/trust) (FR) - Ack 24 jam kerja, respons awal kritis 4 jam; konfirmasi email keamanan + otorisasi tertulis sebelum pengujian aktif.
- [**Hisab.ma**](https://hisab.ma/en/security) (`contact@hisab.ma`, EN) - Founder membaca dan membalas laporan sendiri (contact@hisab.ma); platform e-invoicing; mulai dari temuan pasif.
- [**KFC (kfc.ma)**](https://www.kfc.ma/security) (EN) - Halaman ini menjelaskan produk pengambilan keputusan/engineering asinkron, bukan jaringan restoran. Target konfirmasi 72 jam; tanpa cakupan, SLA, atau perlindungan hukum. Detail kontak RFC 9116 dirujuk. Pasif saja.
- [**Sahha.ma**](https://sahha.ma/en/securite) (FR/EN) - Ack 48 jam, minta 90 hari sebelum disclosure; scope *.sahha.ma; ⚠️ data kesehatan; akun sendiri saja, jangan sentuh data pasien lain.
- [**Tractis**](https://tractis.ma/) (`support@tractis.ma`, FR/AR/EN) - Platform SaaS pengadaan publik Maroko. security.txt sesuai RFC 9116 mencantumkan support@tractis.ma sebagai kontak pelaporan privat dan mengarah ke halaman keamanan serta perlindungan data; berkas itu menyatakan belum ada bug bounty saat ini dan meminta pelapor memberi waktu perbaikan sebelum pengungkapan publik.
- [**VEXT-CERT (Vext Labs / Best Partner SARL)**](https://vext.ma/) (`cert@vext.ma`, FR/EN/ES/AR/PT) - Penyedia keamanan siber Maroko dan CSIRT swasta di Casablanca. security.txt sesuai RFC 9116 mencantumkan cert@vext.ma, security@vext.ma, dan abdel@vext.ma beserta kunci PGP, dan dokumen RFC 2350-nya menjelaskan kebijakan pengungkapan terkoordinasi dengan tenggat perbaikan 90 hari. Tidak ada pernyataan safe harbor atau imbalan yang dipublikasikan.

---
*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*
