# Denmark

[Kembali ke Beranda](../../../README-id.md) · [Panduan](../../../GUIDE-id.md)

**6 VDP & bounty aktif** · **8 kontak pasif** · [Pemerintah pusat (1)](#pemerintah-pusat-1) · [Pemerintah daerah (6)](#pemerintah-daerah-6) · [Perusahaan & platform (5)](#perusahaan--platform-5) · [Universitas & institusi (2)](#universitas--institusi-2)

## Pemerintah pusat (1)

### Kontak pelaporan pasif (1)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Styrelsen for Samfundssikkerhed (SAMSIK)**](https://www.sikkerdigital.dk/virksomhed/naar-skaden-er-sket/indberet-en-sikkerhedshaendelse) (DA/EN) - SAMSIK adalah otoritas keamanan siber dan masyarakat nasional Denmark (sebelumnya CFCS); halaman tertaut mengarahkan organisasi ke solusi pelaporan insiden keamanan bersama di virk.dk.

## Pemerintah daerah (6)

### Kontak pelaporan pasif (6)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Aalborg Kommune**](https://www.aalborg.dk/.well-known/security.txt) (`sikkerhed@aalborg.dk`, EN/DA) - Alamat kontak sikkerhed@aalborg.dk dan security@aalborg.dk. Tidak ada kebijakan atau aturan pengujian yang dipublikasikan di file tersebut.
- [**Gladsaxe Kommune**](https://gladsaxe.dk/) (`security@gladsaxe.dk`, DA/EN) - URL Kebijakan di security.txt (https://gladsaxe.dk/sikkerhedsproblem, berjudul Indberetning af sikkerhedsproblem) mengembalikan HTTP 403 ke pengambil konten kami, sehingga teksnya tidak dapat dibaca; hanya kontak di security.txt yang terverifikasi.
- [**Københavns Kommune**](https://www.kk.dk/.well-known/security.txt) (`security@kk.dk`, EN) - Kota Kopenhagen mempublikasikan security@kk.dk dan formulir pelaporan borger.dk. Pemindaian independen (2026-11-26) tidak menemukan kebijakan coordinated vulnerability disclosure di domain tersebut; anggap hanya saluran kontak.
- [**Lolland Kommune**](https://www.lolland.dk/.well-known/security.txt) (EN/DA) - security.txt menyatakan hanya untuk "security findings" dan memperingatkan vendor bahwa email penjualan akan ditandai spam. "Lolland Kommune does not have a bug bounty/reward program and will therefore not offer paid bug/security rewards. We might however offer a token of our appreciation..." Tidak ada izin pengujian atau pernyataan safe harbor; berlaku hingga 2026-12-31.
- [**Varde Kommune**](https://varde.dk/) (`infrastruktur@varde.dk`, DA/EN) - security.txt ditandatangani dengan PGP dan sudah melewati tanggal Expires (2025-11-19)
- [**Viborg Kommune**](https://viborg.dk/) (`security_txt1@viborg.dk`, DA/EN)

## Perusahaan & platform (5)

- [**Danske Bank**](https://danskebank.com/responsible-disclosure) · `soc_itops@danskebank.com` · **Safe harbor:** Belum diketahui
  Bank asal Denmark dengan kebijakan pengungkapan yang bertanggung jawab.

- [**DFDS**](https://www.dfds.com/en/legal/responsible-disclosure-policy) · `security@dfds.com` · **Safe harbor:** Tidak ada · EN
  Tanpa HoF terjanji; minta kredit tertulis; disclosure terkoordinasi disambut; respons ≤5 hari kerja, triase ≤15; minta izin sebelum uji aktif; scanning intensitas tinggi dilarang.

- [**Enkelt Overblik**](https://enkeltoverblik.dk/security) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN/DA
  Kredit nama/alias setelah perbaikan atas permintaan; riset itikad baik sesuai kebijakan diperlakukan sebagai terotorisasi (tanpa gugatan perdata, tanpa rujukan polisi oleh Enkelt Overblik); tanda terima ≤3 hari kerja, asesmen ≤10, embargo 90 hari; platform asosiasi perumahan (bukan kommune); minta akun uji pada pesan pertama; output scanner tanpa dampak CIA ditolak.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If you follow this policy in good faith, we will treat your research as authorised by Enkelt Overblik. We will not bring a civil claim against you for that research, and we will not ask the police or a prosecutor to pursue you for it."

  </details>

- [**Punktum dk - .dk registry**](https://punktum.dk/samfundsansvar/et-sikkert-dk/hos-os/haandtering-af-sikkerhedsfejl) · `disclosure@punktum.dk` · **Safe harbor:** Parsial · **Pengakuan:** Ucapan terima kasih · DA
  Kredit nama atas permintaan pada publikasi yang disepakati; SLA tercepat saat pengecekan: balasan ≤1 hari kerja, hasil investigasi ≤5 hari kerja, perbaikan selalu ≤3 bulan; halaman hanya bahasa Denmark; penerimaan bahasa Inggris tidak dinyatakan tertulis.

- [**Saxo Bank / Saxo Group**](https://www.home.saxo/en-sg/legal/vulnerability-disclosure-policy/vulnerability-disclosure-policy) · `security@saxobank.com` · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · EN
  Hall of Fame untuk pelapor pertama pemicu perbaikan; konfirmasi ≤72 jam, target patch ≤90 hari; Simulation SaxoInvestor/Trader/OpenAPI in-scope; uji alur trading/API tanpa dana riil; hasil scanner tidak diterima.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Not pursue or support any legal action related to your research"

  </details>

## Universitas & institusi (2)

- [**IT University of Copenhagen (ITU)**](https://www.itu.dk/) · `it@itu.dk` · **Safe harbor:** Tidak ada · DA/EN
  ITU menerbitkan Vulnerability Disclosure Policy sebagai berkas teks well-known. Kebijakan meminta pelapor bertindak dengan itikad baik, mengecualikan social engineering, phishing, dan serangan fisik, serta menyatakan jelas tidak ada bug bounty dan tidak ada kompensasi uang.

### Kontak pelaporan pasif (1)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Aarhus University**](https://au.dk/.well-known/security.txt) (`security@au.dk`, EN/DA) - Kontak security@au.dk dan akun X @aarhusunicyber; berlaku hingga 2027-11-24. Hanya saluran kontak; halaman "Report security breach" universitas adalah panduan insiden, bukan program pengujian.

---
*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*
