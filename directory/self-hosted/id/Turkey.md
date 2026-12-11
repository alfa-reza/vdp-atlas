# Turki

[Kembali ke Beranda](../../../README-id.md) · [Panduan](../../../GUIDE-id.md)

**8 VDP & bounty aktif** · **5 kontak pasif** · [Pemerintah pusat (2)](#pemerintah-pusat-2) · [Pemerintah daerah (1)](#pemerintah-daerah-1) · [Perusahaan & platform (10)](#perusahaan--platform-10)

## Pemerintah pusat (2)

### Kontak pelaporan pasif (2)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Turkey**](https://www.usom.gov.tr/) (`trcert@usom.gov.tr`, TR) - Formulir https://www.usom.gov.tr/ihbar-bildir.html; fungsi USOM berada di bawah Siber Guvenlik Baskanligi; hanya temuan pasif; TESKI/SASKI adalah instans vendor Nextcloud.
- [**Yerebatan Sarnıcı / Basilica Cistern**](https://yerebatansarnici.gov.tr/.well-known/security.txt) (TR/EN) - Kontak aset pemkot.

## Pemerintah daerah (1)

### Kontak pelaporan pasif (1)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**İstanbul Büyükşehir Belediyesi (İBB)**](https://ibb.istanbul/tum-hizmetler/bilgi-hizmetleri/bilgi-guvenligi-politikasi/) (TR) - Pemeriksaan IBB dan sejumlah pemda besar tidak menemukan VDP maupun security.txt resmi, hanya kebijakan keamanan informasi umum. Pelaporan pasif lewat USOM saja; jangan menguji.

## Perusahaan & platform (10)

- [**Akçansa**](https://www.akcansa.com.tr/security-policy/) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame, Ucapan terima kasih · TR/EN
  Produsen semen (JV Heidelberg Materials / Sabancı). security.txt dan kunci PGP dipublikasikan. Konfirmasi 3 hari kerja, triase 7 hari, remediasi 7-30 hari berdasar CVSS, embargo 90 hari. Tanpa batas peserta.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Aşağıdaki kurallara uymanız durumunda iyi niyetli araştırmanızı engellemeyiz ve hukuki sürece başvurmayız"

  </details>

- [**Bildirim.io**](https://bildirim.io/en/guvenlik) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  Kredit thanks list; permukaan SSRF/isolasi tenant/API keys.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We will not take legal action against researchers acting in good faith."

  </details>

- [**BtcTurk**](https://www.btcturk.com/odul-avciligi) · **Safe harbor:** Belum diketahui · **Imbalan:** Berbayar · TR/EN
  BtcTurk menerbitkan halaman program imbalan; laporan disampaikan ke security@btcturk.com melalui security.txt-nya.

- [**DenizBank**](https://www.denizbank.com/hakkimizda/guvenlik-bildirimi) · **Safe harbor:** Eksplisit · TR/EN
  Bank Türkiye (grup Emirates NBD). Cakupan: aplikasi web/mobile, API, web/mobile Wina dan Moskwa, DenizLeasing, DenizFactoring, DenizYatirim, DenizPortfolyo, DenizBank Bahrain, Intertech. Daftar di luar cakupan panjang. Tanpa SLA atau hadiah yang dipublikasikan. Tanpa batas peserta.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "DenizBank Finansal Hizmetler Grubu, bu politika kapsamında bildirilen güvenlik açıklarını araştıran kişilere karşı hukuki işlem başlatmayacaktır."

  </details>

- [**EMKO Elektronik**](https://www.emkoelektronik.com.tr/kurumsal/politikalarimiz/zafiyet-bildirim-proseduru) · **Safe harbor:** Parsial · **Pengakuan:** Ucapan terima kasih · TR/EN
  PSIRT elektronik industri. Cakupan: firmware/perangkat lunak produk yang didukung, aplikasi mobile, portal web, API, backend cloud, infrastruktur pembaruan/tanda tangan. Konfirmasi 3 hari kerja; triase/perbaikan berbasis risiko; pelaporan terharmonisasi untuk eksploitasi aktif. Tanpa batas peserta.

- [**ONGSEC**](https://www.ongsec.com/en/security.html) · **Safe harbor:** Eksplisit · **Pengakuan:** Kredit CVE, Surat apresiasi, Ucapan terima kasih · TR/EN
  Kebijakan pengungkapan keamanan perusahaan yang menawarkan pengakuan dan kredit CVE.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We will not initiate civil or criminal proceedings against you under Turkish computer-crime provisions, Law No. 5651, or on a contractual basis."

  </details>

- [**PONA Teknoloji**](https://www.pona.com.tr/en/psirt/acknowledgments/) · **Safe harbor:** Tidak ada · **Pengakuan:** Hall of Fame, Surat apresiasi · TR/EN
  Daftar pengakuan (2026 kosong) + surat terima kasih tertulis atas permintaan; konfirmasi scope via email dulu.

- [**Tekno Borsa**](https://legal.teknoborsa.com/legal/guvenlik-acigi-politikasi) · **Safe harbor:** Eksplisit · **Pengakuan:** Sertifikat, Hall of Fame · TR/EN
  Marketplace elektronik B2B. Cakupan: teknoborsa.com dan subdomain, api/app mobile web, Android/iOS com.teknoborsa.app, admin (hanya akun sendiri). Respons pertama 24 jam, triase 7 hari, remediasi 7-90 hari berdasar CVSS, embargo 90+30 hari. Tidak ada batas peneliti asing. Belum ada aturan AI.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Tekno Borsa, işbu Politikanın koşullarına uygun biçimde gerçekleştirilen iyi niyetli güvenlik araştırmasını, 6098 sayılı Türk Borçlar Kanunu m.26 ve m.27 kapsamında "sözleşme özgürlüğü" ile 5237 sayılı TCK m.26 (hakkın kullanılması) anlamında geçerli bir izin olarak tanır."

  </details>

### Kontak pelaporan pasif (2)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Dream Games**](https://www.dreamgames.com) (`cybersecurity@dreamgames.com`, EN/TR) - security.txt hanya memuat email kontak keamanan siber; tidak ada kebijakan, cakupan, atau pernyataan safe harbour.
- [**Milli Piyango / Sisal Şans**](https://www.millipiyangoonline.com/guvenlik-acigi-bildirimi) (TR) - Operator lotre nasional. Konfirmasi 3 hari kerja. Tanpa daftar cakupan, SLA perbaikan, atau safe harbor tertulis. Hanya kanal pelaporan pasif.

---
*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*
