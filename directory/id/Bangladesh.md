# Bangladesh

[Kembali ke Beranda](../../README-id.md) · [Panduan](../../GUIDE-id.md)

**7 VDP & bounty aktif** · **4 kontak pasif** · [Pemerintah pusat (5)](#pemerintah-pusat-5) · [Perusahaan & platform (6)](#perusahaan--platform-6)

## Pemerintah pusat (5)

- [**NVDP - National Vulnerability Disclosure Program (BCSI)**](https://bcsi.gov.bd/nvdp/) · **Safe harbor:** Belum diketahui · **Imbalan:** Berbayar (likely paid) · EN
  Portal National Vulnerability Disclosure Program hanya dengan undangan, detail halaman langsung belum terverifikasi. **Batasan:** khusus undangan.

### Kontak pelaporan pasif (4)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**BGD e-GOV CIRT incident reporting**](https://cirt.gov.bd/report-incident) (EN/BN) - Formulir insiden daring CIRT Bangladesh Computer Council dengan data pelapor, domain/IP terdampak, unggahan bukti, dan jenis insiden. Tidak ada ketentuan pengungkapan kerentanan, safe harbor, Hall of Fame, atau hadiah.
- [**gems.gov.bd**](https://gems.gov.bd/.well-known/security.txt) - security.txt pemerintah, baru tercatat; situs pemerintah lain lewat BGD e-GOV CIRT.
- [**land.gov.bd**](https://land.gov.bd/.well-known/security.txt) (BN/EN) - security.txt kedaluwarsa; tanya dulu.
- [**ldtax**](https://ldtax.gov.bd/.well-known/security.txt) (BN/EN) - Layanan pajak tanah; kontak Gmail pengembang; temuan pasif saja; data warga; ekstra hati-hati.

## Perusahaan & platform (6)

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

- [**Pathao**](https://pathao.com/np/bug-bounty/) · `security@pathao.com` · **Safe harbor:** Belum diketahui · **Imbalan:** Berbayar
  Pathao adalah platform ride-sharing dan pengiriman asal Bangladesh dengan halaman bug bounty.

- [**ShopUp**](https://shopup.com.bd/web/vulnerability-disclosure-policy) · `security@shopup.org` · **Safe harbor:** Tidak ada · **Pengakuan:** Hall of Fame · **Imbalan:** Suvenir / poin · EN
  Hall of Fame + swag sesekali, eksplisit tanpa uang; konfirmasi safe harbor tertulis dulu (risiko DSA/CSA Bangladesh); akui ≤5 hari kerja; pemindai otomatis dilarang; disclosure publik dilarang.

- [**ZeroDay Test**](https://www.zerodaytest.com/contact) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · EN
  Hall of Fame global; "we will not take any legal action" untuk laporan sesuai kebijakan; cakupan terbatas *.zerodaytest.com; platform baru/niche, kompetisi rendah.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "If you report a bug in accordance with our policy, we will not take any legal action against you."

  </details>

---
*Dibuat otomatis dari [`data/`](../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../CONTRIBUTING.md) untuk menyarankan pembaruan.*
