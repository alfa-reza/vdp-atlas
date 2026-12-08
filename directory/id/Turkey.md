# Turki

[Kembali ke Beranda](../../README-id.md) · [Panduan](../../GUIDE-id.md)

**8 VDP & bounty aktif** · **4 kontak pasif** · [Perusahaan & platform (8)](#perusahaan--platform-8) · [Kontak pelaporan pasif (4)](#kontak-pelaporan-pasif-4)

## Konteks Hukum

> [!NOTE]
> - **Turkey:** Undang-Undang No. 7545 (Siber Guvenlik Kanunu, Lembaran Negara 19 Mar 2025) Pasal 16(6) menetapkan pidana penjara 8-12 tahun khusus untuk serangan siber terhadap elemen kekuatan nasional Turki di ruang siber (dan 10-15 tahun untuk penyebaran/penjualan data hasil serangan), terpisah dari akses tidak sah umum dalam KUHP Turki (TCK) Pasal 243. ([Sumber resmi](https://www.resmigazete.gov.tr/eskiler/2025/03/20250319.pdf), dicek 2026-12-08)

## Perusahaan & platform (8)

- [**Akçansa**](https://www.akcansa.com.tr/security-policy/) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame, Ucapan terima kasih · TR/EN
  Produsen semen (JV Heidelberg Materials / Sabancı). security.txt dan kunci PGP dipublikasikan. Konfirmasi 3 hari kerja, triase 7 hari, remediasi 7-30 hari berdasar CVSS, embargo 90 hari. Tidak ada batas peserta. Catatan kerangka kerja siber lokal.

- [**Bildirim.io**](https://bildirim.io/en/guvenlik) · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · EN
  Kredit thanks list; permukaan SSRF/isolasi tenant/API keys.

- [**DenizBank**](https://www.denizbank.com/hakkimizda/guvenlik-bildirimi) · **Safe harbor:** Eksplisit · TR/EN
  Bank Türkiye (grup Emirates NBD). Cakupan: aplikasi web/mobile, API, web/mobile Wina dan Moskwa, DenizLeasing, DenizFactoring, DenizYatirim, DenizPortfolyo, DenizBank Bahrain, Intertech. Daftar di luar cakupan panjang. Tanpa SLA atau hadiah yang dipublikasikan. Tanpa batas peserta. Catatan kerangka siber lokal: otorisasi bersifat kontraktual; koordinasi lewat pusat koordinasi nasional.

- [**EMKO Elektronik**](https://www.emkoelektronik.com.tr/kurumsal/politikalarimiz/zafiyet-bildirim-proseduru) · **Safe harbor:** Parsial · **Pengakuan:** Ucapan terima kasih · TR/EN
  PSIRT elektronik industri. Cakupan: firmware/perangkat lunak produk yang didukung, aplikasi mobile, portal web, API, backend cloud, infrastruktur pembaruan/tanda tangan. Konfirmasi 3 hari kerja; triase/perbaikan berbasis risiko; pelaporan terharmonisasi untuk eksploitasi aktif. Tanpa batas peserta. Catatan kerangka siber lokal.

- [**ONGSEC**](https://www.ongsec.com/en/security.html) · **Safe harbor:** Eksplisit · **Pengakuan:** Kredit CVE, Surat apresiasi, Ucapan terima kasih · TR/EN
  Kebijakan pengungkapan keamanan perusahaan yang menawarkan pengakuan dan kredit CVE.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "We will not initiate civil or criminal proceedings against you under Turkish computer-crime provisions, Law No. 5651, or on a contractual basis."

  </details>

- [**PONA Teknoloji**](https://www.pona.com.tr/en/psirt/acknowledgments/) · **Safe harbor:** Tidak ada · **Pengakuan:** Hall of Fame, Surat apresiasi · TR/EN · *(Perlu cek langsung)*
  Daftar pengakuan (2026 kosong) + surat terima kasih tertulis atas permintaan; konfirmasi scope via email dulu.

- [**Tekno Borsa**](https://legal.teknoborsa.com/legal/guvenlik-acigi-politikasi) · **Safe harbor:** Eksplisit · **Pengakuan:** Sertifikat, Hall of Fame · TR/EN
  Marketplace elektronik B2B. Cakupan: teknoborsa.com dan subdomain, api/app mobile web, Android/iOS com.teknoborsa.app, admin (hanya akun sendiri). Respons pertama 24 jam, triase 7 hari, remediasi 7-90 hari berdasar CVSS, embargo 90+30 hari. Tidak ada batas peneliti asing. Belum ada aturan AI. Catatan kerangka siber lokal: kebijakan merujuk aturan akses sistem; koordinasi lewat pusat koordinasi nasional agar tetap pasif.

- [**Trendyol (paid bounty secondary)**](https://hackerone.com/trendyol) · **Safe harbor:** Parsial · **Pengakuan:** Hall of Fame, Ucapan terima kasih · **Imbalan:** Berbayar ($50-$150 low, $150-$750 medium, $750-$1,500 high, $1,500-$3,000 critical; 90-day averages $61/$251/$750/$2,000) · EN
  Dijalankan DSM Grup untuk Trendyol, Dolap, Trendyol Milla, Trendyol Go Yemek dan aplikasi mobile-nya. Respons pertama 2 hari, triase 2 hari, bounty 14 hari; pembayaran cepat dan efisiensi respons >90%. Aturan program privat: tanpa diskusi publik tanpa izin. Tanpa batas peserta. Catatan kerangka siber lokal berlaku.

## Kontak pelaporan pasif (4)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**İstanbul Büyükşehir Belediyesi (İBB)**](https://ibb.istanbul/tum-hizmetler/bilgi-hizmetleri/bilgi-guvenligi-politikasi/) (TR) - Pemeriksaan IBB dan sejumlah pemda besar tidak menemukan VDP maupun security.txt resmi, hanya kebijakan keamanan informasi umum. Pelaporan pasif lewat USOM saja (lihat catatan hukum negara terkait UU No. 7545 Pasal 16 dan TCK Pasal 243); jangan menguji.
- [**Milli Piyango / Sisal Şans**](https://www.millipiyangoonline.com/guvenlik-acigi-bildirimi) (TR) - Operator lotre nasional. Konfirmasi 3 hari kerja. Tanpa daftar cakupan, SLA perbaikan, atau pernyataan perlindungan hukum. Pasif sesuai aturan tanpa safe harbor. Catatan kerangka siber lokal berlaku.
- [**Turkey**](https://www.usom.gov.tr/) (`trcert@usom.gov.tr`, TR) - Formulir https://www.usom.gov.tr/ihbar-bildir.html; fungsi USOM berada di bawah Siber Guvenlik Baskanligi (UU No. 7545, 19 Mar 2025). Lihat catatan hukum negara terkait Pasal 16(6) vs TCK Pasal 243; hanya temuan pasif; TESKI/SASKI adalah instans vendor Nextcloud.
- [**Yerebatan Sarnıcı / Basilica Cistern**](https://yerebatansarnici.gov.tr/.well-known/security.txt) (TR/EN) - Kontak aset pemkot.

---
*Dibuat otomatis dari [`data/`](../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../CONTRIBUTING.md) untuk menyarankan pembaruan.*
