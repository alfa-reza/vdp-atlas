# Panduan Peneliti & Etika Pengujian Aman

[Kembali ke Beranda (ID)](README-id.md) · [English Version](GUIDE.md) · [Direktori Indonesia](directory/id/Indonesia.md) · [Daftar Do-Not-Test](directory/do-not-test-id.md)

> [!CAUTION]
> **Bukan nasihat hukum dan bukan izin menguji.** Informasi di **Worldwide VDP** hanyalah ringkasan dari halaman publik. Selalu baca **kebijakan resmi terbaru** sebelum menguji sistem apa pun.

## Cek Cepat 30 Detik: Bolehkah Target Ini Diuji?

```mermaid
flowchart TD
    A[Pilih target] --> B{Ada di daftar Do-Not-Test?}
    B -- Ya --> STOP1[BERHENTI: Jangan diuji]
    B -- Tidak --> C{Hanya kontak pelaporan pasif?}
    C -- Ya --> PASSIVE[Temuan pasif saja: JANGAN memindai aktif]
    C -- Tidak --> D{Safe Harbor = Eksplisit?}
    D -- Ya --> E{Perlu cek langsung?}
    E -- Tidak --> GO[Baca scope resmi + hukum lokal, uji sesuai aturan]
    E -- Ya --> CHECK[Buka halaman resmi di browser dulu sebelum menguji]
    D -- "Parsial / Tidak ada / Belum diketahui" --> PERM[Minta izin tertulis dulu atau laporkan temuan pasif saja]
```

> [!WARNING]
> **Kontak pelaporan pasif (`security.txt` atau email CSIRT tanpa halaman VDP) BUKAN izin pengujian.** Jangan memindai atau mengeksploitasi target tersebut; laporkan hanya kerentanan yang ditemukan secara tidak sengaja, dan selalu cek bagian **Konteks Hukum** di masing-masing file negara pada [`directory/id/`](directory/id/).

---

## Kamus Label Direktori

### 1. Status *Safe Harbor*
| Label | Arti | Apa yang Sebaiknya Dilakukan? |
|---|---|---|
| **Eksplisit** | Kebijakan resmi menyatakan tidak menuntut hukum atau mengizinkan riset beriktikad baik sesuai aturan | Tetap baca ruang lingkup (*scope*) dan larangan di halaman resmi sebelum mulai |
| **Parsial** | Izin terbatas/bersyarat (misalnya khusus lingkungan *dev* lokal, atau syarat platform bersyarat) | Uji hanya di batas syarat yang tertulis; jangan berasumsi izin penuh |
| **Tidak ada** | Tidak ditemukan jaminan tertulis bebas penuntutan hukum | **Jangan pindai aktif.** Kirim temuan pasif saja atau minta izin tertulis terlebih dulu |
| **Belum diketahui** | Belum bisa dipastikan otomatis dari halaman kebijakan | Perlakukan sebagai **Tidak ada** sampai Anda membaca halaman resminya sendiri |

### 2. Status Verifikasi & Apresiasi
- **Entri reguler:** Sudah diperiksa terhadap tautan resmi melalui audit AI + QA; tetap baca halaman asli karena kebijakan bisa berubah sewaktu-waktu.
- **`Perlu cek langsung`:** Pengecekan otomatis terhalang JS, proteksi bot, *rate limit*, atau halaman bermasalah. Wajib buka dan verifikasi langsung di browser.
- **Imbalan (`Berbayar` / `Suvenir / poin` / `Imbalan opsional`):** Hadiah yang ditawarkan program bila tersedia; tanpa label imbalan berarti VDP non-hadiah atau kontak pasif.
- **Pengakuan:** Kredit publik seperti `Hall of Fame`, `Ucapan terima kasih`, `Surat apresiasi`, `Sertifikat`, `Kredit CVE`, `Papan peringkat`, `Suvenir`, atau `Opsional`.
- **Bahasa Laporan (`ID`, `EN`, dll.):** Kode bahasa yang diterima dalam laporan, bukan syarat kewarganegaraan pelapor. Pembatasan peserta (mis. wajib KTP/NIK atau khusus mahasiswa) dicantumkan terpisah pada **Batasan**.

---

## Aturan Main Pengujian Aman

| Lakukan | Hindari |
|---|---|
| Prioritaskan target dengan *safe harbor* **Eksplisit** | Memindai **kontak pasif** atau target **Do-Not-Test** |
| Pakai akun uji sendiri dan cukup ambil bukti minimal (PoC) | Mengakses, mengubah, atau mengunduh data pengguna lain |
| Patuhi aturan program soal scanner dan penggunaan AI | Mengirim hasil mentah scanner otomatis atau laporan AI tanpa validasi |
| Patuhi masa kerahasiaan (embargo publikasi) | Mempublikasikan temuan tanpa persetujuan tertulis |
| Ekstra hati-hati pada sistem pendidikan, kesehatan, pemilu, dan pembayaran | Mengandalkan daftar agregator pihak ketiga tanpa mengecek halaman resmi |
