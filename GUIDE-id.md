# Panduan Peneliti & Etika Pengujian Aman

[Kembali ke Beranda (ID)](README-id.md) · [English Version](GUIDE.md) · [Direktori Indonesia](directory/id/Indonesia.md) · [Daftar Do-Not-Test](directory/do-not-test-id.md)

> [!NOTE]
> Selalu baca **kebijakan resmi terbaru** langsung di situs organisasi sebelum menguji sistem apa pun.

## Cek Cepat 30 Detik: Bolehkah Target Ini Diuji?

```mermaid
flowchart TD
    A[Pilih target] --> B{Ada di daftar Do-Not-Test?}
    B -- Ya --> STOP1[BERHENTI: Jangan diuji]
    B -- Tidak --> C{Hanya kontak pelaporan pasif?}
    C -- Ya --> PASSIVE[Temuan pasif saja: JANGAN memindai aktif]
    C -- Tidak --> D{Safe Harbor = Eksplisit?}
    D -- Ya --> GO[Buka halaman resmi, baca sendiri aturan & scope terbaru, lalu uji sesuai scope]
    D -- "Parsial / Tidak ada / Belum diketahui" --> PERM[Baca langsung halaman resmi; minta izin tertulis dulu atau laporkan temuan pasif saja]
```

> [!WARNING]
> **Kontak pelaporan pasif (`security.txt` atau email CSIRT tanpa halaman VDP) BUKAN izin pengujian.** Jangan memindai atau mengeksploitasi target tersebut; laporkan hanya kerentanan yang ditemukan secara tidak sengaja.

---

## Kamus Label Direktori

### 1. Status *Safe Harbor*
| Label | Apa yang Dinyatakan Organisasi Secara Publik | Apa yang Sebaiknya Dilakukan? |
|---|---|---|
| **Eksplisit** | Halaman resmi menyatakan *safe harbor* atau izin pengujian beriktikad baik secara tertulis | Buka halaman resmi, baca sendiri ruang lingkup (*scope*) serta aturannya sebelum mulai |
| **Parsial** | Halaman resmi menyatakan ketentuan bersyarat atau cakupan terbatas (mis. khusus instans lokal) | Baca syarat langsung di situs program; uji hanya dalam batas yang dinyatakan |
| **Tidak ada** | Tidak ada pernyataan *safe harbor* di halaman resmi | **Jangan memindai aktif.** Kirim temuan pasif saja atau minta izin tertulis terlebih dulu |
| **Belum diketahui** | Belum terkonfirmasi dari halaman kebijakan publik yang dapat dibaca | Buka halaman resminya sendiri dan baca seluruh aturannya sebelum bertindak |

### 2. Apresiasi & Metadata
- **Imbalan (`Berbayar` / `Suvenir / poin` / `Imbalan opsional`):** Hadiah yang ditawarkan program bila dinyatakan secara publik; tanpa label imbalan berarti VDP non-hadiah atau kontak pasif.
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
