# Ceko

[Kembali ke Beranda](../../../README-id.md) · [Panduan](../../../GUIDE-id.md)

**8 VDP & bounty aktif** · **11 kontak pasif** · [Pemerintah pusat (2)](#pemerintah-pusat-2) · [Pemerintah daerah (1)](#pemerintah-daerah-1) · [Perusahaan & platform (12)](#perusahaan--platform-12) · [Universitas & institusi (4)](#universitas--institusi-4)

## Pemerintah pusat (2)

- [**NÚKIB / Národní úřad pro kybernetickou a informační bezpečnost**](https://nukib.gov.cz/) · `cvd@nukib.gov.cz` · **Safe harbor:** Eksplisit · CS/EN
  Otoritas keamanan siber nasional dan markas CERT pemerintah yang menjadi koordinator nasional pengungkapan kerentanan terkoordinasi. Kebijakan CVD untuk nukib.gov.cz menyediakan safe harbor; formulir portal publik dan cvd@nukib.gov.cz menerima laporan kerentanan untuk sistem apa pun, bahkan secara anonim. **Batasan:** Otorisasi pengujian dalam kebijakan CVD mencakup situs nukib.gov.cz; kerentanan pada sistem lain dapat dilaporkan ke koordinator CVD nasional..
  <details><summary>Tautan kebijakan</summary>

  - **Kutipan safe harbor:** "V případě, že objevitel zranitelnosti dodrží veškeré podmínky Politiky CVD, vzdávají se NÚKIB a společnost Active24, s.r.o., práva na náhradu škody vzniklé při objevování zranitelnosti, ledaže škoda byla způsobena hrubou nedbalostí nebo úmyslně."
  - **Formulir laporan:** https://portal.nukib.gov.cz/chci-vyridit/hlaseni-zranitelnosti

  </details>

### Kontak pelaporan pasif (1)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**NPI / mojeedu (National Pedagogical Institute of the Czech Republic)**](https://www.npi.cz/.well-known/security.txt) (`security@npi.cz`, EN/CS) - File RFC 9116: "Security contact for the NPI / mojeedu platform... Report suspected vulnerabilities to the address below." Kontak security@npi.cz; berlaku hingga 2027-06-11. Tidak ada kebijakan atau izin pengujian.

## Pemerintah daerah (1)

### Kontak pelaporan pasif (1)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Statutární město Brno**](https://www.brno.cz/.well-known/security.txt) (`kybez@brno.cz`, EN/CS) - Kontak kybez@brno.cz (unit keamanan siber kota); file sudah kedaluwarsa, jadi kontak bersifat best-effort. Tidak ada kebijakan atau izin pengujian.

## Perusahaan & platform (12)

- [**Active24**](https://faq.active24.com/cz/933388-Hl%C3%A1%C5%A1en%C3%AD-bezpe%C4%8Dnostn%C3%ADch-zranitelnost%C3%AD) · `csirt@active24.cz` · **Safe harbor:** Belum diketahui
  Penyedia hosting Ceko yang menerbitkan FAQ pelaporan kerentanan keamanan.

- [**CSFD**](https://www.csfd.cz/vyvojari/) · `security@csfd.cz` · **Safe harbor:** Belum diketahui
  Basis data film Ceko yang halaman pengembangnya memuat informasi kontak keamanan bagi peneliti.

- [**Kiwi.com**](https://www.kiwi.com/.well-known/security.txt) · **Safe harbor:** Tidak ada · **Imbalan:** Berbayar (bug bounty HackerOne; nominal belum terverifikasi) · EN
  Agen travel online Ceko. Target berbayar sekunder; pembayaran HackerOne butuh akun dan data pajak/pembayaran (payout ke luar negeri mungkin berlaku). Tanpa batas peserta.

- [**Raiffeisenbank a.s. (Czech Republic)**](https://www.rb.cz/) · `csirt@rb.cz` · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · CS/EN
  Kebijakan Coordinated Vulnerability Disclosure Raiffeisenbank Ceko. Laporan melalui email ke alamat CSIRT di security.txt. Dijanjikan konfirmasi dalam 8 hari kerja dan penilaian dalam 30 hari kerja; NUKIB disebut sebagai koordinator CVD. Tidak ada bug bounty. **Batasan:** Pengujian terbatas pada aplikasi seluler bank sendiri dan API-nya; sistem pihak ketiga dan cloud di luar cakupan..
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If conditions are met according to the version of CVD policy in effect on the date the vulnerability was reported, Researcher acts in good faith and complies with applicable law: no civil claims, no criminal complaint filed."

  </details>

- [**Seznam.cz**](https://www.seznam.cz/.well-known/security-policy.html) · `csirt@firma.seznam.cz` · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih, Hall of Fame, Opsional · **Imbalan:** Imbalan opsional (Pengakuan atas semua kontribusi dan kemungkinan imbalan untuk isu tinggi atau kritis, sesuai kebijakan Seznam.) · CS/EN/SK
  Temuan tingkat aplikasi dapat dikirim ke bug.bounty@firma.seznam.cz; laporan lain ke alamat di security.txt. Cakupan meliputi domain terdaftar Seznam.cz, a.s. Dan rentang IP 2a02:0598::/32 serta 77.75.72.0/20.
  <details><summary>Tautan kebijakan</summary>

  - **Kutipan safe harbor:** "Authorized in view of any applicable laws, and we will not initiate or support legal action against you for accidental, good faith violations of this policy, and we will not bring a claim against you for circumvention of technology controls"
  - **Tautan Hall of Fame:** https://www.seznam.cz/.well-known/security-hall-of-fame.html

  </details>

- [**T-Mobile Czech Republic**](https://www.t-mobile.cz/bug-bounty) · **Safe harbor:** Tidak ada · **Pengakuan:** Hall of Fame · **Imbalan:** Berbayar · CS
  Bug bounty T-Mobile Czech Republic berbahasa Ceko mencakup www.t-mobile.cz dan muj.t-mobile.cz, membayar hingga CZK 40.000 untuk SQL injection atau RCE yang dapat dieksploitasi dan hingga CZK 20.000 untuk CSRF terautentikasi, dengan laporan melalui email dan hall of fame.

- [**Václav Havel Airport Prague / Letiště Praha**](https://www.prg.aero/en/vulnerability-disclosure-policy) · **Safe harbor:** Parsial · **Pengakuan:** Hall of Fame · EN/CS
  Operator bandara (CSOC LKPR). Laporan hanya format PDF; respons satu hari kerja; ruang lingkup semua sistem milik/dikelola perusahaan. Tim 24/7, kunci PGP dipublikasikan. Tidak ada batas peserta.

### Kontak pelaporan pasif (5)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**CESNET**](https://csirt.cesnet.cz/en/vulnerability_report) - CSIRT CESNET adalah tim keamanan jaringan riset akademik Ceko yang menerbitkan prosedur pelaporan kerentanan.
- [**CSIRT.CZ / Národní CSIRT České republiky**](https://csirt.cz/) (CS/EN) - CSIRT nasional Republik Ceko yang dioperasikan oleh CZ.NIC. Menerima laporan insiden dari publik dan entitas non-regulasi melalui formulir publik dan menyediakan security.txt (kontak abuse@nic.cz)
- [**Komerční banka**](https://www.kb.cz/) (`itsoc@kb.cz`, EN/CS) - Hanya security.txt (Kontak itsoc@kb.cz, Expires 2030-12-31) tanpa tautan kebijakan; dicatat sebagai saluran pasif ke pusat operasi keamanan IT bank.
- [**O2 Czech Republic CERT**](https://www.o2.cz/soukromi/cert) (`cert@o2.cz`, CS/EN) - CERT milik operator telekomunikasi yang terakreditasi Trusted Introducer sejak 2013. Laporan insiden dikirim ke abuse@o2.cz, masalah routing ke router@o2.cz, dan komunikasi keamanan lainnya ke cert@o2.cz (didukung PGP); deskripsi tim RFC 2350 tersedia. Program bug bounty O2 terpisah berjalan di HackerOne dan tidak dicantumkan di sini.
- [**Česká spořitelna**](https://www.csas.cz/) (`cdc@csas.cz`, CS/EN) - Hanya security.txt (Kontak cdc@csas.cz, Expires 2099-12-31) tanpa tautan kebijakan; dicatat sebagai saluran pasif ke pusat pertahanan siber bank.

## Universitas & institusi (4)

### Kontak pelaporan pasif (4)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Charles University Prague**](https://cuni.cz/.well-known/security.txt) (`abuse@cuni.cz`, EN/CS) - Pengakuan peneliti terbukti (program security.txt); ⚠️ SENSITIF: insiden SIS Nov 2026 dalam investigasi; jangan pengujian aktif; halaman kebijakan resmi belum terverifikasi.
- [**Masaryk University**](https://it.muni.cz/en/services/security-incidents-reporting) (`csirt@muni.cz`, EN/CS) - Praktis terbatas komunitas; konfirmasi kelayakan asing.
- [**Technická univerzita v Liberci**](https://www.tul.cz/) (`web@tul.cz`, CS/EN)
- [**Západočeská univerzita v Plzni**](https://zcu.cz/) (`abuse@zcu.cz`, CS)

---
*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*
