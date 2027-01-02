# Panduan Peneliti & Etika Pengujian Aman

[Kembali ke Beranda (ID)](README-id.md) · [English Version](GUIDE.md) · [Direktori Indonesia](directory/independent/en/Indonesia.md) · [Program Platform](directory/platforms/README.md) · [Daftar Do-Not-Test](directory/do-not-test.md)

> [!NOTE]
> Selalu baca **kebijakan resmi terbaru** langsung di situs organisasi sebelum menguji sistem apa pun.

## Cek Cepat 30 Detik: Bolehkah Target Ini Diuji?

Setiap entri di direktori digambarkan dengan dua sumbu: **kategori** (jenis organisasi) dan **program_type** (apakah program mengizinkan pengujian aktif). Gunakan alur di bawah untuk menentukan apa yang boleh dilakukan.

```mermaid
flowchart TD
    A[Pilih target] --> B{Ada di daftar Do-Not-Test?}
    B -- Ya --> STOP1[BERHENTI: Jangan diuji]
    B -- Tidak --> C{program_type = passive?}
    C -- Ya --> PASSIVE[Temuan pasif saja: JANGAN memindai aktif]
    C -- Tidak --> D{Safe Harbor = Eksplisit?}
    D -- Ya --> GO[Buka halaman resmi, baca sendiri aturan & scope terbaru, lalu uji sesuai scope]
    D -- "Parsial / Tidak ada / Belum diketahui" --> PERM[Baca langsung halaman resmi; minta izin tertulis dulu atau laporkan temuan pasif saja]
```

> [!WARNING]
> **Program pasif (`program_type: "passive"`) BUKAN izin pengujian.** Ini adalah saluran kontak saja seperti CSIRT atau entri `security.txt` tanpa VDP atau bug bounty. Jangan memindai atau mengeksploitasi target tersebut; laporkan hanya kerentanan yang ditemukan secara tidak sengaja.

### Program Independen vs Program Platform
**Program Independen** (`directory/independent/`) adalah program dan kanal pelaporan terverifikasi manual yang diterbitkan dan dijalankan sendiri oleh organisasi, apa pun formulir yang dipakai untuk menerima laporan. **Program Platform** terdaftar secara resmi dan dioperasikan melalui platform bug bounty atau disclosure pihak ketiga, yang memegang daftar program resmi, cakupan, dan alur pengiriman laporan tanpa harus mengelola triase (seperti **HackerOne (Platform)**, Bugcrowd, Intigriti, YesWeHack, dan platform lain yang terdaftar di `scripts/platforms.py`) dan dipisahkan ke [`directory/platforms/`](directory/platforms/README.md) melalui sinkronisasi otomatis dari [`vdp-atlas-scraper`](https://github.com/alfa-reza/vdp-atlas-scraper). Halaman indeks tersebut juga memisahkan **Referensi Eksternal** (seperti **HackerOne (External Directory)**, referensi otomatis ke program dan kontak eksternal yang bukan daftar program resmi HackerOne, belum diverifikasi VDP Atlas, tidak dihitung sebagai VDP aktif, dan berpotensi duplikat dengan entri independen maupun platform; referensi eksternal tidak pernah dinaikkan menjadi program platform hanya karena diambil dari direktori platform). Pada daftar platform, `country_code` dan `org_type` merupakan inferensi otomatis dari domain untuk informasi awal; selalu periksa halaman resmi program sebelum menguji. Jika kebijakan milik organisasi memakai platform hanya untuk menerima laporan, programnya tetap independen dan platform dicatat sebagai saluran bertipe `portal` di `data/independent/`.

---

## Kamus Label Direktori

Direktori kini tersedia dalam bahasa Inggris. Penjelasan berikut membantu memahami label yang digunakan.

### 1. Status *Safe Harbor*
| Label | Apa yang Dinyatakan Organisasi Secara Publik | Apa yang Sebaiknya Dilakukan? |
|---|---|---|
| **Explicit (Eksplisit)** | Halaman resmi menyatakan *safe harbor* atau izin pengujian beriktikad baik secara tertulis | Buka halaman resmi, baca sendiri ruang lingkup (*scope*) serta aturannya sebelum mulai |
| **Partial (Parsial)** | Halaman resmi menyatakan ketentuan bersyarat atau cakupan terbatas (mis. khusus instans lokal) | Baca syarat langsung di situs program; uji hanya dalam batas yang dinyatakan |
| **None (Tidak ada)** | Tidak ada pernyataan *safe harbor* di halaman resmi | **Jangan memindai aktif.** Kirim temuan pasif saja atau minta izin tertulis terlebih dulu |
| **Unknown (Belum diketahui)** | Belum terkonfirmasi dari halaman kebijakan publik yang dapat dibaca | Buka halaman resminya sendiri dan baca seluruh aturannya sebelum bertindak |

### 2. Apresiasi & Metadata
- **Imbalan (`Paid bounty` / `Swag / points` / `Discretionary reward`):** Hadiah yang ditawarkan program bila dinyatakan secara publik; tanpa label imbalan berarti VDP non-hadiah atau program pasif (`program_type: "passive"`).
- **Pengakuan:** Kredit publik seperti `Hall of Fame`, `Ucapan terima kasih`, `Surat apresiasi`, `Sertifikat`, `Kredit CVE`, `Papan peringkat`, `Suvenir`, atau `Opsional`.
- **Bahasa Laporan (`ID`, `EN`, dll.):** Kode bahasa yang diterima dalam laporan, bukan syarat kewarganegaraan pelapor. Pembatasan peserta (mis. wajib KTP/NIK atau khusus mahasiswa) dicantumkan terpisah pada **Batasan**.

---

## Aturan Main Pengujian Aman

| Lakukan | Hindari |
|---|---|
| Prioritaskan target dengan *safe harbor* **Eksplisit** dan `program_type: "active"` | Memindai **program pasif** atau target **Do-Not-Test** |
| Pakai akun uji sendiri dan cukup ambil bukti minimal (PoC) | Mengakses, mengubah, atau mengunduh data pengguna lain |
| Patuhi aturan program soal scanner dan penggunaan AI | Mengirim hasil mentah scanner otomatis atau laporan AI tanpa validasi |
| Patuhi masa kerahasiaan (embargo publikasi) | Mempublikasikan temuan tanpa persetujuan tertulis |
| Ekstra hati-hati pada sistem pendidikan, kesehatan, pemilu, dan pembayaran | Mengandalkan daftar agregator pihak ketiga tanpa mengecek halaman resmi |
