# Maroko

[Kembali ke Beranda](../../../locales/id/README.md#browse-directory) · [Panduan](../../../locales/id/GUIDE.md) · [English](../en/Morocco.md)

**9 VDP & bounty aktif** · **12 kontak pelaporan pasif**

[Pemerintah pusat (2)](#pemerintah-pusat-2) · [Pemerintah daerah (1)](#pemerintah-daerah-1) · [Perusahaan & platform (18)](#perusahaan--platform-18)

## Pemerintah pusat (2)

### Kontak pelaporan pasif (2)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

<details>
<summary><strong>CERT-BAM (Bank Al-Maghrib)</strong> · self-hosted · pasif</summary>

- Kebijakan: https://www.bkam.ma/fr/Cert-bam
- Situs organisasi: https://www.bkam.ma/

- Tipe: pasif
- Kategori: Pemerintah pusat
- Domain: bkam.ma
- Kanal: email
- Bahasa: FR, EN
- Catatan: CERT bank sentral dengan kunci PGP (0xF4A63015). Hanya pelaporan insiden; tanpa VDP publik, cakupan, pengakuan, atau SLA. maCERT (sudah terkatalog) adalah saluran nasional.
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>maCERT / DGSSI</strong> · self-hosted · pasif</summary>

- Email: contact-macert@dgssi.gov.ma
- Situs organisasi: https://www.dgssi.gov.ma/

- Tipe: pasif
- Kategori: Pemerintah pusat
- Domain: dgssi.gov.ma
- Kanal: email
- Bahasa: FR
- Catatan: tanpa pengakuan yang dijanjikan; contact-macert@dgssi.gov.ma; buletin CVE aktif; kanal temuan pasif
- Sumber: vdp-atlas

</details>

## Pemerintah daerah (1)

### Kontak pelaporan pasif (1)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

<details>
<summary><strong>CARCS</strong> · self-hosted · pasif</summary>

- security.txt: https://carcs.gov.ma/.well-known/security.txt
- Email: security@safe-hosting.net
- Situs organisasi: https://carcs.gov.ma/

- Tipe: pasif
- Kategori: Pemerintah daerah
- Domain: carcs.gov.ma
- Kanal: email, security_txt
- Catatan: tanpa pengakuan yang dijanjikan; kanal temuan pasif; satu dari hanya 3 situs pemerintah Maroko (dari 195) dengan security.txt sendiri; kontaknya vendor hosting (security@safe-hosting.net); identitas institusi belum terkonfirmasi (dugaan kamar pertanian regional); temuan pasif saja
- Sumber: vdp-atlas

</details>

## Perusahaan & platform (18)

<details>
<summary><strong>delaware Morocco</strong> · self-hosted · aktif · Ucapan terima kasih · safe harbor: Eksplisit</summary>

- Kebijakan: https://www.delaware.pro/en-ma/responsible-disclosure
- Situs organisasi: https://www.delaware.pro/

- Tipe: aktif
- Kategori: Perusahaan & platform
- Domain: delaware.pro
- Kanal: portal
- Bahasa: EN
- Safe harbor: Eksplisit
- Bukti safe harbor: If you did follow the instructions as mentioned here above, we will not take any legal action against you in regard to the report,
- Pengakuan: Ucapan terima kasih
- Catatan: nama penemu dipublikasikan; respons 5 hari kerja berisi evaluasi + perkiraan resolusi; PGP tersedia; entitas Maroko grup konsultan IT (bukan Delaware, AS)
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>KaperX (Kaper Group SARL)</strong> · self-hosted · aktif · Ucapan terima kasih · safe harbor: Eksplisit</summary>

- Kebijakan: https://kaperx.ma/en/securite/
- security.txt: https://kaperx.ma/.well-known/security.txt
- Email: securite@kaperx.ma
- Situs organisasi: https://kaperx.ma/

- Tipe: aktif
- Kategori: Perusahaan & platform
- Domain: kaperx.ma
- Kanal: email, security_txt
- Bahasa: EN, FR, AR
- Safe harbor: Eksplisit
- Bukti safe harbor: We take no legal action against good-faith research that follows the rules on this page.
- Pengakuan: Ucapan terima kasih
- Catatan: Perusahaan layanan digital Maroko (Kaper Group, Casablanca) dengan kebijakan pengungkapan bertanggung jawab yang publik, security.txt sesuai RFC 9116, dan komitmen eksplisit untuk tidak menempuh jalur hukum bagi riset niat baik. Tidak ada bug bounty dan tidak ada pembayaran; peneliti dapat dicantumkan namanya.
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>Karizma Conseil / Karizma One</strong> · self-hosted · aktif · safe harbor: Eksplisit</summary>

- Kebijakan: https://www.karizma.ma/centre-de-confiance
- Email: support@karizma.ma
- Situs organisasi: https://www.karizma.ma/

- Tipe: aktif
- Kategori: Perusahaan & platform
- Domain: karizma.ma
- Kanal: email
- Bahasa: FR, EN, AR
- Safe harbor: Eksplisit
- Bukti safe harbor: Nous ne poursuivons pas une recherche menée de bonne foi dans ces règles.
- Catatan: ack + update sampai perbaikan (tanpa HoF yang dijanjikan); scope ERP/Odoo (auth, akses per-record, API); lapor ke support@karizma.ma subjek [SECURITE]
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>Pathé Cinémas Maroc</strong> · self-hosted · aktif · Imbalan opsional · safe harbor: Eksplisit</summary>

- Kebijakan: https://www.pathe.ma/fr/info/cvd
- Situs organisasi: https://www.pathe.ma/

- Tipe: aktif
- Kategori: Perusahaan & platform
- Domain: pathe.ma
- Kanal: portal
- Bahasa: FR
- Safe harbor: Eksplisit
- Bukti safe harbor: Nous n'engagerons aucune action en justice contre vous à propos du signalement dès lors que vous respectez nos conditions.
- Imbalan: Imbalan opsional
- Pengakuan: Ucapan terima kasih
- Catatan: CVD grup Pathé yang dipakai bersama untuk pathe.ma, s./c.pathe.ma dan aplikasi mobile umum, bersama Prancis, Belanda, Belgia, Swiss, Senegal, Tunisia dan Pantai Gading. Respons dalam 5 hari kerja. Tanpa batas peserta. Belum ada aturan AI.
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>SecureWeb</strong> · self-hosted · aktif · Hall of Fame</summary>

- Kebijakan: https://secureweb.ma/secureweb-vulnerability-disclosure-program/
- security.txt: https://secureweb.ma/.well-known/security.txt
- Email: report@secureweb.ma
- Situs organisasi: https://secureweb.ma/

- Tipe: aktif
- Kategori: Perusahaan & platform
- Domain: secureweb.ma
- Kanal: email, security_txt
- Bahasa: EN
- Pengakuan: Hall of Fame
- Catatan: Perusahaan keamanan web. Program Pengungkapan Kerentanannya mencakup secureweb.ma dan hack.secureweb.ma, dengan pelaporan lewat email report@secureweb.ma dan konfirmasi dalam dua hari kerja. Tidak ada imbalan uang; laporan yang valid dimaksudkan masuk Hall of Fame, tetapi URL pengakuan yang tercantum di security.txt mengembalikan HTTP 404 saat diperiksa.
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>Sentinel Studio</strong> · self-hosted · aktif · Hall of Fame · safe harbor: Eksplisit</summary>

- Kebijakan: https://www.sentinelstudio.ma/security-policy
- Situs organisasi: https://www.sentinelstudio.ma/

- Tipe: aktif
- Kategori: Perusahaan & platform
- Domain: sentinelstudio.ma
- Kanal: portal
- Bahasa: EN
- Safe harbor: Eksplisit
- Bukti safe harbor: We will not pursue legal action against researchers who discover and report vulnerabilities in good faith, provided they adhere to the guidelines on this page.
- Pengakuan: Hall of Fame
- Catatan: Security Acknowledgments untuk setiap laporan valid; ack 48 jam
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>Sisal Jeux Maroc</strong> · self-hosted · aktif · Imbalan opsional · safe harbor: Eksplisit · terbatas</summary>

- Kebijakan: https://www.coteetsport.ma/politique-divulgation-responsable
- Situs organisasi: https://www.coteetsport.ma/

- Tipe: aktif
- Kategori: Perusahaan & platform
- Domain: coteetsport.ma
- Kanal: portal
- Bahasa: EN, FR
- Safe harbor: Eksplisit
- Bukti safe harbor: Ne pas engager d'actions légales contre les chercheurs en sécurité qui signalent des vulnérabilités en suivant cette politique
- Imbalan: Imbalan opsional
- Pembatasan: other: usia minimum 18 tahun
- Catatan: Pengujian manual diutamakan; alat otomatis dibatasi 5 req/detik. Kelas kerentanan web yang luas masuk cakupan; DoS, rekayasa sosial dan layanan pihak ketiga dikecualikan. Respons awal "beberapa hari kerja"; SLA perbaikan tidak dipublikasikan. Tanpa batas peneliti asing. Belum ada aturan AI.
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>Skyline IS</strong> · self-hosted · aktif · Ucapan terima kasih · safe harbor: Eksplisit</summary>

- Kebijakan: https://www.skylineis.com/en/security
- Situs organisasi: https://www.skylineis.com/

- Tipe: aktif
- Kategori: Perusahaan & platform
- Domain: skylineis.com
- Kanal: portal
- Bahasa: EN, FR
- Safe harbor: Eksplisit
- Bukti safe harbor: We will not initiate legal action against you solely for activity that fully complies with its terms.
- Pengakuan: Ucapan terima kasih
- Catatan: terima kasih publik dengan izin; eksplisit tanpa reward uang; ack ≤3 hari kerja; alat AI/otomatis tunduk aturan scope yang sama, tanpa pentest otonom tak terbatas
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>Webnox Gestion Cloud</strong> · self-hosted · aktif · safe harbor: Eksplisit</summary>

- Kebijakan: https://www.webnox-gestion.com/mentions-legales
- Situs organisasi: https://www.webnox-gestion.com/

- Tipe: aktif
- Kategori: Perusahaan & platform
- Domain: webnox-gestion.com
- Kanal: portal
- Bahasa: FR
- Safe harbor: Eksplisit
- Bukti safe harbor: Aucune action légale ne sera engagée contre un chercheur agissant de bonne foi dans le cadre d'une divulgation responsable.
- Catatan: tanpa pengakuan yang dijanjikan; ack 48 jam kerja; SaaS kecil (faktur/stok/CRM) dengan permukaan IDOR/logika bisnis luas; klausul disclosure ada di bagian 9 mentions légales
- Sumber: vdp-atlas

</details>

### Kontak pelaporan pasif (9)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

<details>
<summary><strong>datasouv.ma</strong> · self-hosted · pasif</summary>

- security.txt: https://datasouv.ma/.well-known/security.txt
- Situs organisasi: https://datasouv.ma/

- Tipe: pasif
- Kategori: Perusahaan & platform
- Domain: datasouv.ma
- Kanal: security_txt
- Bahasa: FR, EN, AR
- Catatan: security.txt mengarahkan kolom Policy ke bagian kebijakan privasi (`#securite-divulgation-responsable`). Tidak ada teks VDP mandiri, cakupan, atau SLA. Pasif saja.
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>EDU-CERT / MARWAN</strong> · self-hosted · pasif</summary>

- Situs organisasi: https://www.educert.ma/

- Tipe: pasif
- Kategori: Perusahaan & platform
- Domain: educert.ma
- Bahasa: FR, EN
- Catatan: tanpa pengakuan yang dijanjikan; CSIRT akademik untuk institusi MARWAN; email/PGP belum didapat; kanal temuan pasif
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>EnvoiSMS.ma</strong> · self-hosted · pasif</summary>

- Kebijakan: https://envoisms.ma/en/security/
- Situs organisasi: https://envoisms.ma/

- Tipe: pasif
- Kategori: Perusahaan & platform
- Domain: envoisms.ma
- Kanal: portal
- Bahasa: EN, FR
- Catatan: tanpa pengakuan yang dijanjikan; kanal temuan pasif; ack 24 jam kerja; permukaan API CPaaS SMS/OTP/WhatsApp; konfirmasi safe harbor di Policy security.txt live sebelum uji aktif
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>Harch Atelier</strong> · self-hosted · pasif</summary>

- Kebijakan: https://atelier.harchcorp.com/atelier/trust
- Situs organisasi: https://atelier.harchcorp.com/

- Tipe: pasif
- Kategori: Perusahaan & platform
- Domain: atelier.harchcorp.com
- Kanal: portal
- Bahasa: FR
- Catatan: tanpa pengakuan yang dijanjikan; ack 24 jam kerja, respons awal kritis 4 jam; konfirmasi email keamanan + otorisasi tertulis sebelum pengujian aktif
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>Hisab.ma</strong> · self-hosted · pasif</summary>

- Kebijakan: https://hisab.ma/en/security
- Email: contact@hisab.ma
- Situs organisasi: https://hisab.ma/

- Tipe: pasif
- Kategori: Perusahaan & platform
- Domain: hisab.ma
- Kanal: email
- Bahasa: EN
- Catatan: tanpa pengakuan yang dijanjikan; kanal temuan pasif; founder membaca dan membalas laporan sendiri (contact@hisab.ma); platform e-invoicing; mulai dari temuan pasif
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>KFC (kfc.ma)</strong> · self-hosted · pasif · Ucapan terima kasih</summary>

- Kebijakan: https://www.kfc.ma/security

- Tipe: pasif
- Kategori: Perusahaan & platform
- Domain: kfc.ma
- Kanal: email
- Bahasa: EN
- Pengakuan: Ucapan terima kasih
- Catatan: Halaman ini menjelaskan produk pengambilan keputusan/engineering asinkron, bukan jaringan restoran. Target konfirmasi 72 jam; tanpa cakupan, SLA, atau perlindungan hukum. Detail kontak RFC 9116 dirujuk. Pasif saja.
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>Sahha.ma</strong> · self-hosted · pasif</summary>

- Kebijakan: https://sahha.ma/en/securite
- Situs organisasi: https://sahha.ma/

- Tipe: pasif
- Kategori: Perusahaan & platform
- Domain: sahha.ma
- Kanal: portal
- Bahasa: FR, EN
- Catatan: tanpa pengakuan yang dijanjikan; kanal temuan pasif; ack 48 jam, minta 90 hari sebelum disclosure; scope *.sahha.ma; ⚠️ data kesehatan; akun sendiri saja, jangan sentuh data pasien lain
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>Tractis</strong> · self-hosted · pasif</summary>

- Kebijakan: https://tractis.ma/fr/securite
- security.txt: https://tractis.ma/.well-known/security.txt
- Email: support@tractis.ma
- Situs organisasi: https://tractis.ma/

- Tipe: pasif
- Kategori: Perusahaan & platform
- Domain: tractis.ma
- Kanal: security_txt, email
- Bahasa: FR, AR, EN
- Catatan: Platform SaaS pengadaan publik Maroko. security.txt sesuai RFC 9116 mencantumkan support@tractis.ma sebagai kontak pelaporan privat dan mengarah ke halaman keamanan serta perlindungan data; berkas itu menyatakan belum ada bug bounty saat ini dan meminta pelapor memberi waktu perbaikan sebelum pengungkapan publik.
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>VEXT-CERT (Vext Labs / Best Partner SARL)</strong> · self-hosted · pasif</summary>

- Kebijakan: https://vext.ma/.well-known/rfc2350.txt
- Kontak: https://vext.ma/security
- security.txt: https://vext.ma/.well-known/security.txt
- Email: cert@vext.ma
- Situs organisasi: https://vext.ma/
- Kunci PGP: https://vext.ma/pgp-key.txt

- Tipe: pasif
- Kategori: Perusahaan & platform
- Domain: vext.ma
- Kanal: security_txt, email, cert
- Bahasa: FR, EN, ES, AR, PT
- Catatan: Penyedia keamanan siber Maroko dan CSIRT swasta di Casablanca. security.txt sesuai RFC 9116 mencantumkan cert@vext.ma, security@vext.ma, dan abdel@vext.ma beserta kunci PGP, dan dokumen RFC 2350-nya menjelaskan kebijakan pengungkapan terkoordinasi dengan tenggat perbaikan 90 hari. Tidak ada pernyataan safe harbor atau imbalan yang dipublikasikan.
- Sumber: vdp-atlas

</details>

---
*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Metadata lengkap: [`data/self-hosted/ma.json`](../../../data/self-hosted/ma.json). Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*
