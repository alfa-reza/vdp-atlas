# Portugal

[Kembali ke Beranda](../../../README-id.md) · [Panduan](../../../GUIDE-id.md)

**5 VDP & bounty aktif** · **9 kontak pasif** · [Pemerintah pusat (1)](#pemerintah-pusat-1) · [Pemerintah daerah (4)](#pemerintah-daerah-4) · [Perusahaan & platform (4)](#perusahaan--platform-4) · [Universitas & institusi (5)](#universitas--institusi-5)

## Pemerintah pusat (1)

- [**CERT.PT / CNCS**](http://www.cncs.gov.pt/docs/1782487642.pdf) · `cert@cert.pt` · **Safe harbor:** Tidak ada · PT
  Terbuka untuk peneliti internasional. CERT.PT adalah koordinator CVD nasional Portugal: menerima notifikasi kerentanan dari siapa pun, perantara tepercaya dengan vendor/entitas, anonimitas atas permintaan, konfirmasi ≤72 jam, pengungkapan publik setelah 90 hari (software) / 180 hari (hardware); kebijakan publik menyatakan ketentuan safe harbor.

## Pemerintah daerah (4)

- [**Universidade Politécnica da Guarda**](https://csirt.ipg.pt/vdp/) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame, Surat apresiasi · PT
  Kebijakan pengungkapan kerentanan CSIRT dengan safe harbor eksplisit dan surat rekomendasi resmi.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "A UPG compromete-se a não encetar ações legais, civis ou criminais contra qualquer investigador que reporte vulnerabilidades em estrita conformidade com os termos desta política."

  </details>

### Kontak pelaporan pasif (3)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Açores SOC - Governo Regional dos Açores**](https://autarquias.azores.gov.pt/.well-known/security.txt) (`soc@azores.gov.pt`, PT/EN) - Terbuka untuk peneliti internasional. security.txt regional yang mencakup autarquias + portal regional; ⚠️ security.txt kedaluwarsa 2025-11-27; konfirmasi kotak surat masih dipantau sebelum mengirim detail.
- [**Madeira GCPD / Direção Regional de Informática**](https://www.madeira.gov.pt/gcpd/) (`gcpd@madeira.gov.pt`, PT) - Kantor kepatuhan digital/keamanan siber regional; kanal lemah; CERT.PT tetap jalur utama.
- [**Município de Braga - CISIC**](https://form.jotform.com/231852291963361) (`tic.incidentes@cm-braga.pt`, PT) - Formulir komunikasi insiden município; tic.incidentes@cm-braga.pt (dari PDF formulir CISIC resmi; halaman penghubung di cm-braga.pt tidak ditemukan; verifikasi live)

## Perusahaan & platform (4)

- [**Altice Labs**](https://www.alticelabs.com/vdp/) · **Safe harbor:** Tidak ada · EN
  Lengan teknologi grup Altice di Portugal (Aveiro). Kebijakan Coordinated Vulnerability Disclosure yang mencakup produk, perangkat lunak, dan layanan yang dikembangkan Altice Labs; laporan melalui formulir di alticelabs.com/vdp-submit. Kebijakan mencantumkan aktivitas yang dilarang tetapi tidak memberikan komitmen safe harbor yang eksplisit.
  <details><summary>Tautan kebijakan</summary>

  - **Formulir laporan:** https://www.alticelabs.com/vdp-submit

  </details>

- [**MC (MCretail, SGPS, S.A. / Sonae MC)**](https://mc.sonae.pt/divulgacao-responsavel-de-vulnerabilidades/) · `rvd@mc.pt` · **Safe harbor:** Eksplisit · PT/EN
  Grup ritel Portugal (supermarket Continente dan merek lainnya). Laporan melalui email ke rvd@mc.pt dalam bahasa Portugis atau Inggris, tersedia kunci PGP (fingerprint CFAD33CFBE9F567E6ABF60D6AF94843AA68B876E6). Kebijakan ini secara eksplisit menyatakan bukan program bug bounty. Cakupannya meliputi layanan web merek MC yang tercantum di halaman.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Caso as atividades de descoberta de vulnerabilidades sejam realizadas de boa-fé e de acordo com as disposições e espírito do presente documento, a MC considerará as atividades como autorizadas e não recomendará ou perseguirá qualquer ação judicial contra os responsáveis, promovendo sim a colaboração por forma a perceber e remediar as vulnerabilidades reportadas."

  </details>

- [**NOS Comunicações S.A.**](https://www.nos.pt/en/institutional/sustainability/responsible-conduct/security-and-privacy/cybersecurity-responsible-disclosure-of-vulnerabilities) · `sec.rvd@nos.pt` · **Safe harbor:** Belum diketahui · **Pengakuan:** Hall of Fame · EN/PT
  NOS Comunicações, perusahaan media dan telekomunikasi Portugal, menjalankan program pengungkapan kerentanan publik. Tercatat di diodb sebagai safe harbor sebagian (belum diverifikasi)
  <details><summary>Tautan kebijakan</summary>

  - **Tautan Hall of Fame:** https://www.nos.pt/en/institutional/sustainability/responsible-conduct/security-and-privacy/cybersecurity-responsible-disclosure-of-vulnerabilities/cybersecurity-and-recognition
  - **Formulir laporan:** https://www.nos.pt/.well-known/security.txt

  </details>

### Kontak pelaporan pasif (1)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**TAP Air Portugal**](https://www.flytap.com/) (`vdr@tap.pt`, EN/PT) - Maskapai nasional Portugal. VDP diterbitkan sendiri di flytap.com untuk domain flytap.com, tapairportugal.com, tap.pt dan domain terkait. Laporan melalui email vdr@tap.pt (disarankan PGP) atau formulir tertaut. Tidak ada imbalan finansial; TAP dapat mencantumkan pelapor sebagai referensi dengan persetujuan. Tidak ada komitmen safe harbor.

## Universitas & institusi (5)

### Kontak pelaporan pasif (5)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Instituto Politécnico de Bragança (IPB)**](https://ipb.pt) (`report.csirt@ipb.pt`, PT/EN) - Instituto Politeknik Bragança menerbitkan security.txt RFC 9116 bertanda tangan PGP: report.csirt@ipb.pt untuk respons insiden dan csirt@ipb.pt sebagai kontak umum, dengan kunci enkripsi yang dipublikasikan. Tidak ada halaman kebijakan atau teks safe harbor.
- [**IPV Viseu**](https://www.ipv.pt/csirtipv) (`csirt@sc.ipv.pt`, PT) - Izin dulu.
- [**Universidade da Beira Interior**](https://ubi.pt) (`csirt@ubi.pt`, PT) - Universitas Beira Interior menerbitkan security.txt minimal yang mengarahkan laporan ke CSIRT-nya di csirt@ubi.pt. Tidak ada teks kebijakan atau safe harbor.
- [**Universidade de Aveiro**](https://www.ua.pt) (`csirt@ua.pt`, PT/EN) - security.txt yang diterbitkan Universitas Aveiro mengarahkan laporan ke CSIRT-nya di csirt@ua.pt, dengan kunci enkripsi PGP dan bahasa Portugis/Inggris sebagai bahasa pilihan. Tidak ada halaman kebijakan atau teks safe harbor.
- [**Universidade de Évora**](https://uevora.pt/.well-known/security.txt) (`csirt@uevora.pt`, EN/PT) - Kontak csirt@uevora.pt; berlaku hingga 2030-06-30. Hanya saluran kontak, tanpa kebijakan atau izin pengujian.

---
*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*
