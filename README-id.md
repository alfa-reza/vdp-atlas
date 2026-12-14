<div align="center">

# VDP Atlas

**Direktori kurasi Vulnerability Disclosure Program (VDP), bug bounty publik, dan kontak keamanan resmi di 173 negara serta platform global.**

[English](README.md) · **Bahasa Indonesia**

![Records](https://img.shields.io/badge/records-10671-2563eb) ![Countries](https://img.shields.io/badge/countries-173-2563eb) ![Platforms](https://img.shields.io/badge/platforms-15-7c3aed) [![CircleCI](https://dl.circleci.com/status-badge/img/circleci/Vudu9MpoarwXHDeg4LDXw7/FFbjtPzXd3m2tACKMordgH/tree/main.svg?style=svg)](https://dl.circleci.com/status-badge/redirect/circleci/Vudu9MpoarwXHDeg4LDXw7/FFbjtPzXd3m2tACKMordgH/tree/main)

</div>

> [!WARNING]
> **Selalu baca kebijakan resmi di situs target sebelum menguji sistem apa pun.**

[Panduan Peneliti](GUIDE-id.md) · [Do-Not-Test](directory/do-not-test-id.md) · [Kontribusi](CONTRIBUTING.md) · [Dataset](#dataset)

<a id="browse-directory"></a>

## Jelajahi Direktori

### Program Self-hosted (3.077)

- [Program Global & Lintas Negara](directory/self-hosted/id/global.md) · 641 aktif · 26 pasif
- [Indeks Negara](directory/self-hosted/id/README.md) · 111 negara dengan program aktif · 62 negara hanya kontak pasif (hanya pelaporan)

Kontak pelaporan pasif (1.169 dari total self-hosted) hanya untuk pelaporan: **tanpa izin pengujian**.

### Program Platform-hosted (2.011)

> Daftar hasil scraping otomatis dari platform pihak ketiga, belum diverifikasi VDP Atlas, dan **tidak** dihitung sebagai program self-hosted terverifikasi. Angka adalah jumlah record, bukan organisasi unik.

**Status pengajuan**: open 1.669 · paused 189 · closed 144 · invite-only 9

- [Indeks Platform](directory/platforms/README.md) · 15 platform

### Direktori Eksternal (5.583)

> [!WARNING]
> Referensi eksternal **bukan** program yang dihosting platform, **belum** diverifikasi VDP Atlas, dan **tidak** dihitung sebagai VDP aktif. Dapat menumpuk dengan record self-hosted.

- [Indeks Referensi Eksternal](directory/platforms/README.md#external-directories-unverified-references) · 5.583 referensi

<a id="dataset"></a>

## Dataset & Statistik

| Dataset | Record |
|---|---:|
| Self-hosted VDP & bounty aktif | 1.908 |
| Self-hosted kontak pelaporan pasif | 1.169 |
| Listing platform-hosted (belum diverifikasi) | 2.011 |
| Referensi direktori eksternal (belum terverifikasi, dihitung terpisah) | 5.583 |
| **Total entri direktori utama (self-hosted + platform-hosted)** | 5.088 |
| Total record mentah (utama + eksternal) | 10.671 |
| Self-hosted dengan safe harbor eksplisit | 500 |
| Entri Do-Not-Test | 79 |

Angka adalah jumlah record, bukan organisasi unik yang telah dideduplikasi. Record platform-hosted dan eksternal dapat tumpang tindih dengan self-hosted.

*Data platform terakhir disinkronkan `2026-12-12`.*

JSON terstruktur di [`data/`](data/) adalah sumber kebenaran tunggal; seluruh halaman `directory/` dan README dibuat otomatis (`python3 scripts/build.py .`).

```bash
python3 scripts/export.py                                 # self-hosted (default, unchanged)
python3 scripts/export.py --source hosted               # platform-hosted listings only
python3 scripts/export.py --source external             # external references only
python3 scripts/export.py --source all                  # self-hosted + hosted + external (dataset field distinguishes them)
```

`domains.txt` hanya dihasilkan dari program aktif self-hosted; domain platform dan referensi eksternal tidak pernah diekspor sebagai target aktif.

## Sumber Daya Peneliti

- [Panduan Peneliti & Etika Pengujian](GUIDE-id.md)
- [Do-Not-Test (79)](directory/do-not-test-id.md)
- [Kontribusi: tambah atau verifikasi program](CONTRIBUTING.md)

## Peringatan Keamanan

> [!CAUTION]
> Tercantum di sini bukan berarti diizinkan untuk menguji. Baca kebijakan resmi terkini, patuhi scope, dan berhenti jika ragu. Kanal pasif dan referensi eksternal hanya alat pelaporan/penemuan.

## Lisensi

[Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](LICENSE) [![CC BY-SA 4.0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/by-sa.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
