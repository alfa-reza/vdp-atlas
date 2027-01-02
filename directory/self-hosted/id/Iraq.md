# Irak

[Kembali ke Beranda](../../../locales/id/README.md#browse-directory) · [Panduan](../../../locales/id/GUIDE.md) · [English](../en/Iraq.md)

**3 VDP & bounty aktif** · **4 kontak pelaporan pasif**

[Pemerintah pusat (3)](#pemerintah-pusat-3) · [Perusahaan & platform (4)](#perusahaan--platform-4)

## Pemerintah pusat (3)

### Kontak pelaporan pasif (3)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

<details>
<summary><strong>DarCulture book portal</strong> · self-hosted · pasif</summary>

- security.txt: https://book.darculture.gov.iq/.well-known/security.txt
- Email: tech@darculture.gov.iq
- Situs organisasi: https://book.darculture.gov.iq/

- Tipe: pasif
- Kategori: Pemerintah pusat
- Domain: book.darculture.gov.iq
- Kanal: email, security_txt
- Bahasa: AR
- Catatan: tanpa pengakuan yang dijanjikan; kanal temuan pasif; security.txt book.darculture.gov.iq, kontak tech@darculture.gov.iq; permukaan portal budaya kecil; isi file belum terverifikasi; pasif dulu
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>Ministry of Communications - MOC</strong> · self-hosted · pasif · safe harbor: Parsial</summary>

- Kebijakan: https://moc.gov.iq/security-policy.txt
- Email: cybersecurity@moc.gov.iq
- Situs organisasi: https://moc.gov.iq/

- Tipe: pasif
- Kategori: Pemerintah pusat
- Domain: moc.gov.iq
- Kanal: email
- Bahasa: EN, AR
- Safe harbor: Parsial
- Catatan: Kanal komunikasi kementerian; kontak keamanan portal resmi; mekanisme pelaporan operasional.
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>National CyberSecurity Center (Iraq)</strong> · self-hosted · pasif</summary>

- Email: info@ncc.gov.iq
- Situs organisasi: https://www.ncc.gov.iq/

- Tipe: pasif
- Kategori: Pemerintah pusat
- Domain: ncc.gov.iq
- Kanal: email, cert
- Bahasa: AR
- Catatan: Pusat Keamanan Siber Nasional Irak dibentuk berdasarkan undang-undang yang diterbitkan dalam Lembaran Negara Irak (No. 4847 tanggal 10 November 2025) dan menangani tanggap insiden siber nasional, manajemen risiko, serta peringatan dini. Pusat ini mencantumkan info@ncc.gov.iq dan +964 0788 393 9400 sebagai kontak dan menjalankan pusat pelaporan insiden. Tidak ditemukan program hadiah, program pengakuan, atau pernyataan safe harbor yang publik.
- Sumber: vdp-atlas

</details>

## Perusahaan & platform (4)

<details>
<summary><strong>DigiFort</strong> · self-hosted · aktif · safe harbor: Eksplisit</summary>

- Kebijakan: https://digifort.iq/en/legal/responsible-disclosure/
- security.txt: https://digifort.iq/.well-known/security.txt
- Email: sales@digifort.iq
- Situs organisasi: https://digifort.iq/

- Tipe: aktif
- Kategori: Perusahaan & platform
- Domain: digifort.iq
- Kanal: email, security_txt
- Bahasa: EN, AR
- Safe harbor: Eksplisit
- Bukti safe harbor: If you act in good faith and follow this policy, we will treat your research as authorised, we will not take legal action against you for it, and we will not report it to the authorities.
- Catatan: DigiFort, perusahaan perangkat lunak, AI, dan keamanan siber di Baghdad, menerbitkan kebijakan pengungkapan yang bertanggung jawab untuk digifort.iq dan subdomainnya beserta security.txt RFC 9116. Laporan dikirim ke sales@digifort.iq dengan subjek 'Security report'. Tidak ada bounty yang dibayarkan, dan peneliti yang bertindak dengan itikad baik dijanjikan status sah serta tidak ada tindakan hukum atau pelaporan ke otoritas.
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>Earthlink Iraq</strong> · self-hosted · aktif · Bounty berbayar</summary>

- Kebijakan: https://earthlink.iq/en/bug-bounty-program/
- Situs organisasi: https://earthlink.iq/

- Tipe: aktif
- Kategori: Perusahaan & platform
- Domain: earthlink.iq
- Kanal: portal
- Bahasa: EN, IS
- Imbalan: Bounty berbayar
- Detail imbalan: $250-$2,000 by CVSS; discretionary
- Catatan: ISP Irak. Cakupan: RCE, SQLi, akses sistem berkas tanpa batas, bypass autentikasi/otorisasi, XSS, CSRF aksi kritis, "kerentanan apa pun yang memengaruhi pengguna/server"; DDoS dikecualikan. Tanpa SLA dan tanpa safe harbor tertulis.
- Sumber: vdp-atlas

</details>

<details>
<summary><strong>Miswag</strong> · self-hosted · aktif · Imbalan opsional · safe harbor: Eksplisit · terbatas</summary>

- Kontak: https://misw.ag/srt
- security.txt: https://miswag.com/.well-known/security.txt
- Email: security@miswag.com
- Situs organisasi: https://miswag.com/

- Tipe: aktif
- Kategori: Perusahaan & platform
- Domain: miswag.com
- Kanal: email, security_txt
- Bahasa: EN
- Safe harbor: Eksplisit
- Bukti safe harbor: It is clarified that, any vulnerability security testing done in compliance with this Policy will be deemed to be authorized by Miswag
- Imbalan: Imbalan opsional
- Detail imbalan: Tidak ada program bug bounty; laporan tingkat kritis yang luar biasa dengan tulisan yang jelas dan rinci dapat diberi imbalan atas kebijaksanaan Miswag.
- Pengakuan: Hall of Fame
- Pembatasan: other: Pelapor harus berusia 18+, berpartisipasi sebagai individu, menambahkan header X-VDP, menghindari pemindaian otomatis, dan tidak mengungkapkan ke publik sebelum perbaikan.
- Catatan: Miswag, toko online terbesar di Irak, menerbitkan security.txt RFC 9116 yang memuat kebijakan pengungkapan kerentanannya secara lengkap. Laporan dikirim ke security@miswag.com atau formulir pengiriman HackerOne di misw.ag/srt; cakupannya meliputi *.miswag.com serta aplikasi Android dan iOS. Tidak ada program bounty, meskipun laporan kritis yang luar biasa dapat diberi imbalan, dan peneliti dapat diakui di halaman Hall of Fame.
- Sumber: vdp-atlas

</details>

### Kontak pelaporan pasif (1)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

<details>
<summary><strong>Industrial Bank of Iraq</strong> · self-hosted · pasif</summary>

- security.txt: https://indbk.gov.iq/.well-known/security.txt
- Email: is@indbk.gov.iq
- Situs organisasi: https://indbk.gov.iq/

- Tipe: pasif
- Kategori: Perusahaan & platform
- Domain: indbk.gov.iq
- Kanal: email, security_txt
- Bahasa: AR, EN
- Catatan: Kontak keamanan lembaga keuangan; kanal pelaporan kerentanan portal; penanganan keamanan operasional.
- Sumber: vdp-atlas

</details>

---
*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Metadata lengkap: [`data/self-hosted/iq.json`](../../../data/self-hosted/iq.json). Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*
