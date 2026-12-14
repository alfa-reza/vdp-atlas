# Prancis

[Kembali ke Beranda](../../../README-id.md#browse-directory) · [Panduan](../../../GUIDE-id.md) · [English](../en/France.md)

**9 VDP & bounty aktif** · **30 kontak pelaporan pasif** · [Pemerintah pusat (3)](#pemerintah-pusat-3) · [Pemerintah daerah (19)](#pemerintah-daerah-19) · [Perusahaan & platform (8)](#perusahaan--platform-8) · [Universitas & institusi (9)](#universitas--institusi-9)

<details>
<summary><strong>Legenda ikon</strong></summary>

- <img src="../../../assets/icons/shield.svg" width="16" height="16" alt="Safe harbor: tertulis/parsial (menurut sumber, belum terverifikasi)" title="Safe harbor: tertulis/parsial (menurut sumber, belum terverifikasi)"> Safe harbor: tertulis/parsial (menurut sumber, belum terverifikasi)
- <img src="../../../assets/icons/shield-check.svg" width="16" height="16" alt="Safe harbor: eksplisit (terverifikasi)" title="Safe harbor: eksplisit (terverifikasi)"> Safe harbor: eksplisit (terverifikasi)
- <img src="../../../assets/icons/trophy.svg" width="16" height="16" alt="Hall of Fame" title="Hall of Fame"> Hall of Fame
- <img src="../../../assets/icons/award.svg" width="16" height="16" alt="Kredit publik" title="Kredit publik"> Kredit publik
- <img src="../../../assets/icons/mail.svg" width="16" height="16" alt="Surat apresiasi" title="Surat apresiasi"> Surat apresiasi
- <img src="../../../assets/icons/lock.svg" width="16" height="16" alt="Terbatas atau khusus undangan (lihat teks)" title="Terbatas atau khusus undangan (lihat teks)"> Terbatas atau khusus undangan (lihat teks)
- <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian"> Pelaporan pasif saja, tanpa izin pengujian

*Tidak adanya ikon bukan bukti bahwa fitur tersebut tidak tersedia; selalu periksa kebijakan resmi di situs sumber.*

</details>

## Pemerintah pusat (3)

### Kontak pelaporan pasif (3)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [ANSSI/CERT-FR](https://cert.ssi.gouv.fr/contact/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Bahasa: FR
  - Domain: `cert.ssi.gouv.fr`
  - Kanal koordinasi nasional untuk laporan kerentanan ke ANSSI; bukan otorisasi pengujian umum.

  </details>
- [CERT Santé](https://esante.gouv.fr/produits-services/cybersecurite/cert-sante) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Bahasa: FR
  - Domain: `esante.gouv.fr`
  - CERT sektoral kesehatan; jalur eskalasi untuk paparan serius CHU/hôpital; jangan pernah mengakses data pasien, bukti pasif seminimal mungkin.

  </details>
- [Musée du Louvre](https://www.louvre.fr/.well-known/security.txt) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Bahasa: FR/EN
  - Domain: `louvre.fr`
  - Kanal: security_txt
  - security.txt resmi sudah kedaluwarsa (Expires: 2024-01-01) tetapi masih dipublikasikan. Pedoman meminta waktu remediasi wajar dan melarang DoS/DDoS, pengujian fisik, dan social engineering. Kanal pasif; keandalan kontak rendah.

  </details>

## Pemerintah daerah (19)

- [AP-HP Paris](https://www.aphp.fr/politique-en-matiere-de-divulgation-des-vulnerabilites) <img src="../../../assets/icons/trophy.svg" width="16" height="16" alt="Hall of Fame" title="Hall of Fame">
  <details>
  <summary>Informasi tambahan</summary>

  - Pengakuan: Hall of Fame
  - Bahasa: FR/EN
  - Domain: `aphp.fr`
  - Kanal: portal
  - Terbuka untuk peneliti internasional. HoF resmi 1 entri; SLA evaluasi 3 hari kerja; ⚠️ data pasien.

  </details>

- [CHU Lyon](https://www.chu-lyon.fr/security-policy.html)
  <details>
  <summary>Informasi tambahan</summary>

  - Bahasa: EN
  - Domain: `chu-lyon.fr`
  - Kanal: security_txt
  - Terbuka untuk peneliti internasional. Eksplisit bukan bug bounty; ack dalam 2 minggu; ⚠️ data kesehatan; email kontak di security.txt (verifikasi live)

  </details>

- [Département de la Gironde](https://www.gironde.fr/linstitution/politique-de-divulgation-de-vulnerabilites) <img src="../../../assets/icons/shield.svg" width="16" height="16" alt="Safe harbor: tertulis/parsial (menurut sumber, belum terverifikasi)" title="Safe harbor: tertulis/parsial (menurut sumber, belum terverifikasi)"> <img src="../../../assets/icons/mail.svg" width="16" height="16" alt="Surat apresiasi" title="Surat apresiasi"> (parsial)
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [vulnerabilites@gironde.fr](mailto:vulnerabilites@gironde.fr)
  - Safe harbor: Parsial
  - Pengakuan: Surat apresiasi
  - Bahasa: EN
  - Domain: `gironde.fr`
  - Kanal: email
  - Kebijakan diperbarui 2026-07-02. Semua pihak didorong melapor, termasuk peneliti, mitra, CSIRT/CERT, warga dan pegawai, OpenPGP didukung. "Le Département s'efforcera de n'engager aucune action à l'encontre d'une personne soumettant des rapports en conformité avec la présente politique"; komitmen upaya, bukan pembebasan mutlak. Laporan dan implementasi hasilnya diterima tanpa kompensasi.

  </details>

- [Département des Bouches-du-Rhône - Politique de Divulgation de Vulnérabilités](https://www.bouchesseines.fr) <img src="../../../assets/icons/shield-check.svg" width="16" height="16" alt="Safe harbor: eksplisit (terverifikasi)" title="Safe harbor: eksplisit (terverifikasi)"> <img src="../../../assets/icons/award.svg" width="16" height="16" alt="Kredit publik" title="Kredit publik">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [security@bouchesseines.fr](mailto:security@bouchesseines.fr)
  - [Kebijakan](https://www.bouchesseines.fr/linstitution/politique-de-divulgation-de-vulnerabilites)
  - [Pengajuan](https://www.bouchesseines.fr/linstitution/politique-de-divulgation-de-vulnerabilites)
  - Safe harbor: Eksplisit
  - Kutipan safe harbor: "Le Département des Bouches-du-Rhône invite les chercheurs en sécurité à signaler les vulnérabilités de manière responsable. En signe de bonne foi, le Département s'engage à ne pas prendre de mesures légales contre les chercheurs qui respectent cette politique."
  - Pengakuan: Ucapan terima kasih
  - Bahasa: FR
  - Domain: `bouchesseines.fr`
  - Kanal: email, form
  - Département des Bouches-du-Rhône (dewan departmental, pemerintah subnasional) mempublikasikan halaman Kebijakan Divulgasi Kerentanan yang mengundang pengungkapan bertanggung jawab. Menyediakan komitmen safe harbor eksplisit untuk peneliti yang berniat baik. Bukti ditangkap secara kata demi kata dari halaman VDP. Kontak via security@bouchesseines.fr.

  </details>

### Kontak pelaporan pasif (15)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [Breizh Cyber](https://breizhcyber.bzh) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [contact@breizhcyber.bzh](mailto:contact@breizhcyber.bzh)
  - Bahasa: FR
  - Domain: `breizhcyber.bzh`
  - Kanal: email
  - CSIRT territorial Bretagne yang RFC 2350-nya mencantumkan pemindaian kerentanan permukaan serangan eksternal; budaya alerting paling eksplisit di Prancis métropole.

  </details>
- [CSIRT Bourgogne-Franche-Comté](https://www.csirt-bfc.fr/transparence/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Bahasa: FR
  - Domain: `csirt-bfc.fr`
  - Kanal: portal
  - Halaman transparansi CSIRT BFC untuk pelaporan pasif yang memerlukan otorisasi tertulis sebelumnya.

  </details>
- [CSIRT CyberCorsica](https://www.cyber.corsica) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [contact@cyber.corsica](mailto:contact@cyber.corsica)
  - Bahasa: FR
  - Domain: `cyber.corsica`
  - Kanal: email
  - CSIRT territorial Korsika, operasional sejak Apr 2024, strategi diadopsi Apr 2026; ekosistem pulau kecil masih matang; kompetisi sangat rendah.

  </details>
- [CSIRT La Réunion / Cyber Réunion](https://www.cyber-reunion.fr/rfc-2350) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [csirt@cyber-reunion.fr](mailto:csirt@cyber-reunion.fr)
  - Bahasa: FR
  - Domain: `cyber-reunion.fr`
  - Kanal: email
  - CSIRT territorial Prancis paling proaktif: pemantauan permukaan serangan domain .re berkelanjutan + RFC 2350/PGP; laporkan temuan Université de La Réunion / CHU Réunion melalui CSIRT.

  </details>
- [CSIRT Pays de la Loire Cyber Assistance](https://cyberassistance.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian"> <img src="../../../assets/icons/lock.svg" width="16" height="16" alt="Terbatas atau khusus undangan (lihat teks)" title="Terbatas atau khusus undangan (lihat teks)"> Dukungan terbatas pada organisasi yang berlokasi di wilayah Pays de la Loire.
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [cyberassistance@paysdelaloire.fr](mailto:cyberassistance@paysdelaloire.fr)
  - [Kebijakan](https://paysdelaloire.fr/sites/default/files/2023-10/CSIRT%20Pays%20de%20la%20Loire%20Cyber%20Assistance%20%E2%80%93%20RFC2350%20%281%29.pdf)
  - [Pengajuan](https://cyberassistance.fr/contact/)
  - Bahasa: FR
  - Domain: `paysdelaloire.fr`, `cyberassistance.fr`
  - Kanal: email, form, cert
  - CSIRT respons insiden regional Pays de la Loire (Gigalis). RFC 2350 menyebutkan penerima manfaat adalah organisasi yang berlokasi di Pays de la Loire (UKM, perusahaan menengah, pemerintah daerah, asosiasi). Hotline insiden 0 800 100 200, tersedia 24/7 kecuali hari libur; kunci PGP 0x2C3D542D. Tidak ada aturan pengujian atau safe harbor.

  </details>
- [Cyber Assistance Auvergne-Rhône-Alpes](https://www.cyber-assistance-aura.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian"> <img src="../../../assets/icons/lock.svg" width="16" height="16" alt="Terbatas atau khusus undangan (lihat teks)" title="Terbatas atau khusus undangan (lihat teks)"> Layanan ditujukan bagi organisasi di wilayah Auvergne-Rhône-Alpes.
  <details>
  <summary>Informasi tambahan</summary>

  - [Pengajuan](https://www.cyber-assistance-aura.fr/contact)
  - Bahasa: FR
  - Domain: `cyber-assistance-aura.fr`
  - Kanal: form, other
  - Pusat respons insiden siber regional (CSIRT territorial) untuk Auvergne-Rhône-Alpes, terdaftar di CERT-FR. Insiden dilaporkan melalui 04 72 40 56 56 atau halaman kontak; situs menawarkan diagnosis dan pendampingan bersama pakar bersertifikat. Tidak ada aturan pengujian atau safe harbor.

  </details>
- [CybeRéponse - Centre-Val de Loire](https://www.cybereponse.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Bahasa: FR
  - Domain: `cybereponse.fr`
  - Kanal: portal
  - CSIRT regional (GIP RECIA) untuk PME/collectivités; jalur eskalasi regional untuk kawasan Bourges.

  </details>
- [Grand Lyon (Métropole de Lyon)](https://www.grandlyon.com) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [ssi@grandlyon.com](mailto:ssi@grandlyon.com)
  - [Kebijakan](https://www.grandlyon.com/security.txt)
  - [security.txt](https://www.grandlyon.com/security.txt)
  - Bahasa: FR
  - Domain: `grandlyon.com`
  - Kanal: email, security_txt
  - security.txt dibaca langsung di domain resmi; hanya kontak ssi@grandlyon.com, tanpa halaman kebijakan, undangan pengujian atau janji safe harbor di file.

  </details>
- [Normandie Cyber](https://adnormandie.fr/normandie-cyber/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian"> <img src="../../../assets/icons/lock.svg" width="16" height="16" alt="Terbatas atau khusus undangan (lihat teks)" title="Terbatas atau khusus undangan (lihat teks)"> Layanan ditujukan bagi UKM, perusahaan menengah, dan pemerintah daerah berukuran menengah di Normandie.
  <details>
  <summary>Informasi tambahan</summary>

  - [Pengajuan](https://adnormandie.fr/contactez-nous/)
  - Bahasa: FR
  - Domain: `adnormandie.fr`, `normandie.fr`
  - Kanal: form, cert
  - Pusat darurat siber regional (CSIRT) untuk Normandie, dijalankan oleh AD Normandie bersama Région Normandie dan ANSSI. Menyediakan hotline insiden dan bantuan tingkat pertama bagi UKM, perusahaan menengah, dan pemerintah daerah setempat. Halaman tidak memuat aturan pengujian atau safe harbor.

  </details>
- [SIPF / DSI Polynésie française](https://www.service-public.pf/dsi/category/securite/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Bahasa: FR
  - Domain: `service-public.pf`
  - Kanal: portal
  - Layanan TI teritorial dengan tim keamanan khusus; CRC/CSIRT (Clusir Tahiti) sedang dibentuk menjelang Jeux du Pacifique 2027; jendela early-mover; laporkan temuan pasif .pf dengan sopan dalam bahasa Prancis.

  </details>
- [Urgence Cyber Région Sud](https://www.urgencecyber-regionsud.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [contact@urgencecyber-regionsud.fr](mailto:contact@urgencecyber-regionsud.fr)
  - Bahasa: FR
  - Domain: `urgencecyber-regionsud.fr`
  - Kanal: email
  - CSIRT territorial PACA (Région Sud + ANSSI)

  </details>
- [Urgence Cyber Île-de-France](http://urgencecyber.iledefrance.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Bahasa: FR
  - Domain: `urgencecyber.iledefrance.fr`
  - Kanal: portal
  - CSIRT territorial Île-de-France dengan PGP + layanan proaktif; ekosistem collectivité terpadat di Prancis, perhatian peneliti relatif lebih tinggi.

  </details>
- [Ville d'Albi](https://albi.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian"> <img src="../../../assets/icons/trophy.svg" width="16" height="16" alt="Hall of Fame" title="Hall of Fame"> <img src="../../../assets/icons/award.svg" width="16" height="16" alt="Kredit publik" title="Kredit publik">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [dsi-securite@mairie-albi.fr](mailto:dsi-securite@mairie-albi.fr)
  - [security.txt](https://albi.fr/.well-known/security.txt)
  - [Hall of Fame](https://dsi-securite.mairie-albi.fr/hall-of-fame.txt)
  - Pengakuan: Hall of Fame, Ucapan terima kasih
  - Bahasa: FR/EN
  - Domain: `albi.fr`, `mairie-albi.fr`
  - Kanal: security_txt, email
  - security.txt yang diterbitkan Kota Albi: Contact mailto:dsi-securite@mairie-albi.fr, Preferred-Languages fr, en, Acknowledgments https://dsi-securite.mairie-albi.fr/hall-of-fame.txt. Hall of fame berterima kasih kepada peneliti yang disebutkan atas laporan sebelumnya. Tidak ada halaman kebijakan atau teks safe harbor.

  </details>
- [Ville d'Orléans / Orléans Métropole](https://www.orleans.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [security@orleans-metropole.fr](mailto:security@orleans-metropole.fr)
  - [security.txt](https://orleans.fr/.well-known/security.txt)
  - Bahasa: FR/EN
  - Domain: `orleans.fr`, `orleans-metropole.fr`
  - Kanal: security_txt, email
  - security.txt yang diterbitkan Kota Orléans mengarahkan laporan ke security@orleans-metropole.fr, dengan bahasa Prancis dan Inggris sebagai bahasa pilihan. Tidak ada halaman kebijakan atau teks safe harbor.

  </details>
- [Ville de Bourges](https://www.ville-bourges.fr/site/securite-informatique?accessibilite=0) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Bahasa: FR
  - Domain: `ville-bourges.fr`
  - Kanal: portal
  - Saluran pelaporan keamanan IT Ville de Bourges yang ditujukan untuk temuan pasif tanpa safe harbor.

  </details>

## Perusahaan & platform (8)

- [Aegirex](https://www.aegirex.eu/en-gb/securite) <img src="../../../assets/icons/shield-check.svg" width="16" height="16" alt="Safe harbor: eksplisit (terverifikasi)" title="Safe harbor: eksplisit (terverifikasi)"> <img src="../../../assets/icons/trophy.svg" width="16" height="16" alt="Hall of Fame" title="Hall of Fame">
  <details>
  <summary>Informasi tambahan</summary>

  - Safe harbor: Eksplisit
  - Kutipan safe harbor: "No legal action is taken against a researcher acting in good faith: respect of the announced scope, no exfiltration of third-party data, no voluntary denial of service, disclosure before going public."
  - Pengakuan: Hall of Fame
  - Bahasa: EN
  - Domain: `aegirex.eu`
  - Kanal: portal
  - HoF publik (belum ada nama); AGPL; audit lokal.

  </details>

- [ETSI](https://www.etsi.org/standards/coordinated-vulnerability-disclosure)
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [ETSI_CVD@etsi.org](mailto:ETSI_CVD@etsi.org)
  - Domain: `etsi.org`
  - Kanal: email
  - Lembaga standar Eropa yang berbasis di Prancis dengan kebijakan pengungkapan kerentanan terkoordinasi. Tercatat di diodb sebagai safe harbor sebagian (belum diverifikasi)

  </details>

- [La Fabrique de la Cite](https://www.vinci.com/publi/vinci/cert/index-en.html)
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [cert@vinci.com](mailto:cert@vinci.com)
  - Domain: `vinci.com`
  - Kanal: email
  - Halaman CERT Vinci mencakup La Fabrique de la Cité, anak perusahaan grup konstruksi Prancis.

  </details>

### Kontak pelaporan pasif (5)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [Centre Cyber du Pacifique](https://centrecyberpacifique.nc/qui-sommes-nous/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Bahasa: FR
  - Domain: `centrecyberpacifique.nc`
  - CSIRT teritorial Prancis (bersama ANSSI), hotline 505300; insiden signifikan lewat CERT-FR; halaman resmi perlu diverifikasi langsung di browser.

  </details>
- [CSIRT Hauts-de-France](https://csirt-hdf.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [urgence-cyber@csirt-hdf.fr](mailto:urgence-cyber@csirt-hdf.fr)
  - Bahasa: FR
  - Domain: `csirt-hdf.fr`
  - Kanal: email
  - CSIRT territorial dengan deposit aman BlueFiles; pasangan eskalasi alami untuk temuan Université de Lille.

  </details>
- [CSIRT-ATLANTIC / ACCYB](https://www.accyb.org/fr/FindOutAtlantic) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Bahasa: FR
  - Domain: `accyb.org`
  - Satu pintu untuk Guadeloupe, Guyane, Martinique, Saint-Barthélemy, Saint-Martin, Saint-Pierre-et-Miquelon; ⚠️ RFC 2350 usang (kunci PGP kedaluwarsa 30 Jun 2025); verifikasi kontak terkini sebelum melapor.

  </details>
- [Cyber'Occ](https://cyberocc.com/nos-services/urgence-cyber-occitanie/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [urgence@cyberocc.fr](mailto:urgence@cyberocc.fr)
  - Bahasa: FR
  - Domain: `cyberocc.com`
  - Kanal: email
  - CSIRT territorial Occitanie yang diakui ANSSI.

  </details>
- [Grand Est Cybersécurité](https://www.cybersecurite.grandest.fr) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Bahasa: FR
  - Domain: `cybersecurite.grandest.fr`
  - Kanal: form
  - CSIRT territorial Grand Est (Région Grand Est), RFC 2350 terpublikasi, hotline web 24/7.

  </details>

## Universitas & institusi (9)

- [Aix-Marseille Université (DIRCOM portals)](https://dircom-prod.univ-amu.fr/securite.html) <img src="../../../assets/icons/shield-check.svg" width="16" height="16" alt="Safe harbor: eksplisit (terverifikasi)" title="Safe harbor: eksplisit (terverifikasi)"> <img src="../../../assets/icons/mail.svg" width="16" height="16" alt="Surat apresiasi" title="Surat apresiasi">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [dircom-digital@univ-amu.fr](mailto:dircom-digital@univ-amu.fr)
  - Safe harbor: Eksplisit
  - Kutipan safe harbor: "Un signalement effectué dans le respect de la présente politique est traité comme une démarche de bonne foi. Nous ne prenons aucune mesure à l'encontre des personnes qui la respectent, et nous vous informons que l'article 47 de la loi n° 2016-1321 pour une République numérique protège les personnes qui signalent de bonne foi une faille de sécurité à l'Agence nationale de la sécurité des systèmes d'information (ANSSI)."
  - Pengakuan: Surat apresiasi
  - Bahasa: EN
  - Domain: `dircom-prod.univ-amu.fr`
  - Kanal: email
  - Cakupan terbatas pada alat digital DIRCOM: dircom-prod.univ-amu.fr, news.univ-amu.fr (amUNews), boutique.univ-amu.fr (amUBoutique) dan modulnya; layanan AMU lain di luar cakupan ("adressez-vous au RSSI"). Lapor ke dircom-digital@univ-amu.fr. Kebijakan menyatakan "Nous ne prenons aucune mesure à l'encontre des personnes qui la respectent". Tidak ada hadiah finansial; nama di ucapan terima kasih saat perbaikan dipublikasikan dengan persetujuan. Kebijakan tertanggal 2026-09-04.

  </details>

- [CaenHackYou: Université de Caen Normandie](https://caenhackyou.fr/security/) <img src="../../../assets/icons/shield-check.svg" width="16" height="16" alt="Safe harbor: eksplisit (terverifikasi)" title="Safe harbor: eksplisit (terverifikasi)"> <img src="../../../assets/icons/trophy.svg" width="16" height="16" alt="Hall of Fame" title="Hall of Fame"> <img src="../../../assets/icons/lock.svg" width="16" height="16" alt="Terbatas atau khusus undangan (lihat teks)" title="Terbatas atau khusus undangan (lihat teks)"> Hanya terbuka bagi mahasiswa Université de Caen Normandie yang melapor dari alamat @etu.unicaen.fr
  <details>
  <summary>Informasi tambahan</summary>

  - Safe harbor: Eksplisit
  - Kutipan safe harbor: "Elle s'engage à ne pas engager de poursuites civiles ou pénales et à ne pas signaler aux autorités toute personne agissant de bonne foi conformément à ces règles."
  - Pengakuan: Hall of Fame
  - Bahasa: EN
  - Domain: `caenhackyou.fr`
  - Kanal: portal
  - "nous autorisons expressément les tests"; arena latihan untuk mahasiswa, dengan aturan jelas (tanpa akses data pihak ketiga, tanpa DoS, tanpa social engineering, tanpa persistensi). Kredit Hall of Fame publik dengan persetujuan; tanpa hadiah uang.

  </details>

### Kontak pelaporan pasif (7)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [Université Bordeaux Montaigne](https://etu.u-bordeaux-montaigne.fr/fr/aide/declarer-un-incident-de-securite-informatique.html) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [rssi@u-bordeaux-montaigne.fr](mailto:rssi@u-bordeaux-montaigne.fr)
  - Bahasa: FR
  - Domain: `etu.u-bordeaux-montaigne.fr`
  - Kanal: email
  - rssi@u-bordeaux-montaigne.fr untuk insiden keamanan (incident-phishing@ untuk phishing); universitas humaniora ukuran menengah; target jarang diketahui yang khas.

  </details>
- [Université de La Rochelle](https://services-numeriques.univ-larochelle.fr/conseil-en-securite-informatique) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [rssi@univ-lr.fr](mailto:rssi@univ-lr.fr)
  - Bahasa: FR
  - Domain: `services-numeriques.univ-larochelle.fr`
  - Kanal: email
  - Universitas kecil-menengah pesisir Atlantik; rssi@univ-lr.fr + abuse@univ-lr.fr; permukaan web lebih kecil, kompetisi sangat rendah.

  </details>
- [Université de Lille](https://ssi.univ-lille.fr/plan-et-contact) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [rssi@univ-lille.fr](mailto:rssi@univ-lille.fr)
  - Bahasa: FR
  - Domain: `ssi.univ-lille.fr`
  - Kanal: email
  - Minta acknowledgment tertulis; satu-satunya universitas Prancis yang secara eksplisit mengarahkan laporan insiden "tout visiteur externe" (setiap pengunjung eksternal) ke layanan bernama (tembusan rssi@univ-lille.fr); universitas besar, kompetisi peneliti eksternal sangat rendah.

  </details>
- [Université de Lorraine](https://numerique.univ-lorraine.fr/organisation/securite-des-systemes-dinformation) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [rssi@univ-lorraine.fr](mailto:rssi@univ-lorraine.fr)
  - Bahasa: FR
  - Domain: `numerique.univ-lorraine.fr`
  - Kanal: email
  - Tata kelola SSI matang (tiga RSSI bernama + CSSI per komponen, eskalasi ke CERT-RENATER)

  </details>
- [Université de Montpellier](https://numerique.umontpellier.fr/assistance-aux-usagers/foire-aux-questions/que-faire-si-je-suis-victime-dun-incident-de-securite-avere-comme-la-compromission-dun-serveur-de-services-externes-ou-un-vol-de-donnees/) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [contact-rssi@umontpellier.fr](mailto:contact-rssi@umontpellier.fr)
  - Bahasa: FR
  - Domain: `numerique.umontpellier.fr`
  - Kanal: email
  - FAQ resmi mengarahkan kompromi server/pencurian data ke contact-rssi@umontpellier.fr; universitas riset besar.

  </details>
- [Université de Strasbourg](https://www.unistra.fr/.well-known/policy.txt) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian"> <img src="../../../assets/icons/trophy.svg" width="16" height="16" alt="Hall of Fame" title="Hall of Fame">
  <details>
  <summary>Informasi tambahan</summary>

  - Pengakuan: Hall of Fame
  - Bahasa: EN
  - Domain: `unistra.fr`
  - Kanal: security_txt
  - Security.txt Universitas Strasbourg secara eksplisit memperingatkan penuntutan tanpa safe harbor pengujian.

  </details>
- [Université Gustave Eiffel](https://nouveaux-arrivants.univ-eiffel.fr/informatique-1) <img src="../../../assets/icons/inbox.svg" width="16" height="16" alt="Pelaporan pasif saja, tanpa izin pengujian" title="Pelaporan pasif saja, tanpa izin pengujian">
  <details>
  <summary>Informasi tambahan</summary>

  - Kontak: [protectiondesdonneesdpo@univeiffel.fr](mailto:protectiondesdonneesdpo@univeiffel.fr)
  - Bahasa: FR
  - Domain: `nouveaux-arrivants.univ-eiffel.fr`
  - Kanal: email
  - Insiden yang mengompromikan data wajib dilaporkan ke RSSI dan DPO (kontak bernama di halaman resmi LCS); gunakan alamat RSSI institusional dan tembuskan DPO untuk temuan data pribadi;. Alamat DPO muncul dalam dua varian di snippet (protectiondesdonneesdpo@univeiffel.fr / protectiondesdonnees-dpo@univ-eiffel.fr); konfirmasi live sebelum mengirim.

  </details>

---
*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*
