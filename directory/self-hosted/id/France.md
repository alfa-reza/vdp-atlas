# Prancis

[Kembali ke Beranda](../../../README-id.md) · [Panduan](../../../GUIDE-id.md)

**9 VDP & bounty aktif** · **30 kontak pasif** · [Pemerintah pusat (3)](#pemerintah-pusat-3) · [Pemerintah daerah (19)](#pemerintah-daerah-19) · [Perusahaan & platform (8)](#perusahaan--platform-8) · [Universitas & institusi (9)](#universitas--institusi-9)

## Pemerintah pusat (3)

### Kontak pelaporan pasif (3)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**ANSSI/CERT-FR**](https://cert.ssi.gouv.fr/contact/) (FR) - Kanal koordinasi nasional untuk laporan kerentanan ke ANSSI; bukan otorisasi pengujian umum.
- [**CERT Santé**](https://esante.gouv.fr/produits-services/cybersecurite/cert-sante) (FR) - CERT sektoral kesehatan; jalur eskalasi untuk paparan serius CHU/hôpital; jangan pernah mengakses data pasien, bukti pasif seminimal mungkin.
- [**Musée du Louvre**](https://www.louvre.fr/.well-known/security.txt) (FR/EN) - security.txt resmi sudah kedaluwarsa (Expires: 2024-01-01) tetapi masih dipublikasikan. Pedoman meminta waktu remediasi wajar dan melarang DoS/DDoS, pengujian fisik, dan social engineering. Kanal pasif; keandalan kontak rendah.

## Pemerintah daerah (19)

- [**AP-HP Paris**](https://www.aphp.fr/politique-en-matiere-de-divulgation-des-vulnerabilites) · **Safe harbor:** Tidak ada · **Pengakuan:** Hall of Fame · FR/EN
  Terbuka untuk peneliti internasional. HoF resmi 1 entri; SLA evaluasi 3 hari kerja; ⚠️ data pasien.

- [**CHU Lyon**](https://www.chu-lyon.fr/security-policy.html) · **Safe harbor:** Tidak ada · EN
  Terbuka untuk peneliti internasional. Eksplisit bukan bug bounty; ack dalam 2 minggu; ⚠️ data kesehatan; email kontak di security.txt (verifikasi live)

- [**Département de la Gironde**](https://www.gironde.fr/linstitution/politique-de-divulgation-de-vulnerabilites) · `vulnerabilites@gironde.fr` · **Safe harbor:** Parsial · **Pengakuan:** Surat apresiasi · EN
  Kebijakan diperbarui 2026-07-02. Semua pihak didorong melapor, termasuk peneliti, mitra, CSIRT/CERT, warga dan pegawai, OpenPGP didukung. "Le Département s'efforcera de n'engager aucune action à l'encontre d'une personne soumettant des rapports en conformité avec la présente politique"; komitmen upaya, bukan pembebasan mutlak. Laporan dan implementasi hasilnya diterima tanpa kompensasi.

- [**Département des Bouches-du-Rhône - Politique de Divulgation de Vulnérabilités**](https://www.bouchesseines.fr) · `security@bouchesseines.fr` · **Safe harbor:** Eksplisit · **Pengakuan:** Ucapan terima kasih · FR
  Département des Bouches-du-Rhône (dewan departmental, pemerintah subnasional) mempublikasikan halaman Kebijakan Divulgasi Kerentanan yang mengundang pengungkapan bertanggung jawab. Menyediakan komitmen safe harbor eksplisit untuk peneliti yang berniat baik. Bukti ditangkap secara kata demi kata dari halaman VDP. Kontak via security@bouchesseines.fr.
  <details><summary>Tautan kebijakan</summary>

  - **Kutipan safe harbor:** "Le Département des Bouches-du-Rhône invite les chercheurs en sécurité à signaler les vulnérabilités de manière responsable. En signe de bonne foi, le Département s'engage à ne pas prendre de mesures légales contre les chercheurs qui respectent cette politique."
  - **Formulir laporan:** https://www.bouchesseines.fr/linstitution/politique-de-divulgation-de-vulnerabilites

  </details>

### Kontak pelaporan pasif (15)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Breizh Cyber**](https://breizhcyber.bzh) (`contact@breizhcyber.bzh`, FR) - CSIRT territorial Bretagne yang RFC 2350-nya mencantumkan pemindaian kerentanan permukaan serangan eksternal; budaya alerting paling eksplisit di Prancis métropole.
- [**CSIRT Bourgogne-Franche-Comté**](https://www.csirt-bfc.fr/transparence/) (FR) - Halaman transparansi CSIRT BFC untuk pelaporan pasif yang memerlukan otorisasi tertulis sebelumnya.
- [**CSIRT CyberCorsica**](https://www.cyber.corsica) (`contact@cyber.corsica`, FR) - CSIRT territorial Korsika, operasional sejak Apr 2024, strategi diadopsi Apr 2026; ekosistem pulau kecil masih matang; kompetisi sangat rendah.
- [**CSIRT La Réunion / Cyber Réunion**](https://www.cyber-reunion.fr/rfc-2350) (`csirt@cyber-reunion.fr`, FR) - CSIRT territorial Prancis paling proaktif: pemantauan permukaan serangan domain .re berkelanjutan + RFC 2350/PGP; laporkan temuan Université de La Réunion / CHU Réunion melalui CSIRT.
- [**CSIRT Pays de la Loire Cyber Assistance**](https://cyberassistance.fr) (`cyberassistance@paysdelaloire.fr`, FR) - CSIRT respons insiden regional Pays de la Loire (Gigalis). RFC 2350 menyebutkan penerima manfaat adalah organisasi yang berlokasi di Pays de la Loire (UKM, perusahaan menengah, pemerintah daerah, asosiasi). Hotline insiden 0 800 100 200, tersedia 24/7 kecuali hari libur; kunci PGP 0x2C3D542D. Tidak ada aturan pengujian atau safe harbor. **Batasan:** Dukungan terbatas pada organisasi yang berlokasi di wilayah Pays de la Loire..
- [**Cyber Assistance Auvergne-Rhône-Alpes**](https://www.cyber-assistance-aura.fr) (FR) - Pusat respons insiden siber regional (CSIRT territorial) untuk Auvergne-Rhône-Alpes, terdaftar di CERT-FR. Insiden dilaporkan melalui 04 72 40 56 56 atau halaman kontak; situs menawarkan diagnosis dan pendampingan bersama pakar bersertifikat. Tidak ada aturan pengujian atau safe harbor. **Batasan:** Layanan ditujukan bagi organisasi di wilayah Auvergne-Rhône-Alpes..
- [**CybeRéponse - Centre-Val de Loire**](https://www.cybereponse.fr) (FR) - CSIRT regional (GIP RECIA) untuk PME/collectivités; jalur eskalasi regional untuk kawasan Bourges.
- [**Grand Lyon (Métropole de Lyon)**](https://www.grandlyon.com) (`ssi@grandlyon.com`, FR) - security.txt dibaca langsung di domain resmi; hanya kontak ssi@grandlyon.com, tanpa halaman kebijakan, undangan pengujian atau janji safe harbor di file.
- [**Normandie Cyber**](https://adnormandie.fr/normandie-cyber/) (FR) - Pusat darurat siber regional (CSIRT) untuk Normandie, dijalankan oleh AD Normandie bersama Région Normandie dan ANSSI. Menyediakan hotline insiden dan bantuan tingkat pertama bagi UKM, perusahaan menengah, dan pemerintah daerah setempat. Halaman tidak memuat aturan pengujian atau safe harbor. **Batasan:** Layanan ditujukan bagi UKM, perusahaan menengah, dan pemerintah daerah berukuran menengah di Normandie..
- [**SIPF / DSI Polynésie française**](https://www.service-public.pf/dsi/category/securite/) (FR) - Layanan TI teritorial dengan tim keamanan khusus; CRC/CSIRT (Clusir Tahiti) sedang dibentuk menjelang Jeux du Pacifique 2027; jendela early-mover; laporkan temuan pasif .pf dengan sopan dalam bahasa Prancis.
- [**Urgence Cyber Région Sud**](https://www.urgencecyber-regionsud.fr) (`contact@urgencecyber-regionsud.fr`, FR) - CSIRT territorial PACA (Région Sud + ANSSI)
- [**Urgence Cyber Île-de-France**](http://urgencecyber.iledefrance.fr) (FR) - CSIRT territorial Île-de-France dengan PGP + layanan proaktif; ekosistem collectivité terpadat di Prancis, perhatian peneliti relatif lebih tinggi.
- [**Ville d'Albi**](https://albi.fr) (`dsi-securite@mairie-albi.fr`, FR/EN) - security.txt yang diterbitkan Kota Albi: Contact mailto:dsi-securite@mairie-albi.fr, Preferred-Languages fr, en, Acknowledgments https://dsi-securite.mairie-albi.fr/hall-of-fame.txt. Hall of fame berterima kasih kepada peneliti yang disebutkan atas laporan sebelumnya. Tidak ada halaman kebijakan atau teks safe harbor.
- [**Ville d'Orléans / Orléans Métropole**](https://www.orleans.fr) (`security@orleans-metropole.fr`, FR/EN) - security.txt yang diterbitkan Kota Orléans mengarahkan laporan ke security@orleans-metropole.fr, dengan bahasa Prancis dan Inggris sebagai bahasa pilihan. Tidak ada halaman kebijakan atau teks safe harbor.
- [**Ville de Bourges**](https://www.ville-bourges.fr/site/securite-informatique?accessibilite=0) (FR) - Saluran pelaporan keamanan IT Ville de Bourges yang ditujukan untuk temuan pasif tanpa safe harbor.

## Perusahaan & platform (8)

- [**Aegirex**](https://www.aegirex.eu/en-gb/securite) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · EN
  HoF publik (belum ada nama); AGPL; audit lokal.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "No legal action is taken against a researcher acting in good faith: respect of the announced scope, no exfiltration of third-party data, no voluntary denial of service, disclosure before going public."

  </details>

- [**ETSI**](https://www.etsi.org/standards/coordinated-vulnerability-disclosure) · `ETSI_CVD@etsi.org` · **Safe harbor:** Belum diketahui
  Lembaga standar Eropa yang berbasis di Prancis dengan kebijakan pengungkapan kerentanan terkoordinasi. Tercatat di diodb sebagai safe harbor sebagian (belum diverifikasi)

- [**La Fabrique de la Cite**](https://www.vinci.com/publi/vinci/cert/index-en.html) · `cert@vinci.com` · **Safe harbor:** Belum diketahui
  Halaman CERT Vinci mencakup La Fabrique de la Cité, anak perusahaan grup konstruksi Prancis.

### Kontak pelaporan pasif (5)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Centre Cyber du Pacifique**](https://centrecyberpacifique.nc/qui-sommes-nous/) (FR) - CSIRT teritorial Prancis (bersama ANSSI), hotline 505300; insiden signifikan lewat CERT-FR; halaman resmi perlu diverifikasi langsung di browser.
- [**CSIRT Hauts-de-France**](https://csirt-hdf.fr) (`urgence-cyber@csirt-hdf.fr`, FR) - CSIRT territorial dengan deposit aman BlueFiles; pasangan eskalasi alami untuk temuan Université de Lille.
- [**CSIRT-ATLANTIC / ACCYB**](https://www.accyb.org/fr/FindOutAtlantic) (FR) - Satu pintu untuk Guadeloupe, Guyane, Martinique, Saint-Barthélemy, Saint-Martin, Saint-Pierre-et-Miquelon; ⚠️ RFC 2350 usang (kunci PGP kedaluwarsa 30 Jun 2025); verifikasi kontak terkini sebelum melapor.
- [**Cyber'Occ**](https://cyberocc.com/nos-services/urgence-cyber-occitanie/) (`urgence@cyberocc.fr`, FR) - CSIRT territorial Occitanie yang diakui ANSSI.
- [**Grand Est Cybersécurité**](https://www.cybersecurite.grandest.fr) (FR) - CSIRT territorial Grand Est (Région Grand Est), RFC 2350 terpublikasi, hotline web 24/7.

## Universitas & institusi (9)

- [**Aix-Marseille Université (DIRCOM portals)**](https://dircom-prod.univ-amu.fr/securite.html) · `dircom-digital@univ-amu.fr` · **Safe harbor:** Eksplisit · **Pengakuan:** Surat apresiasi · EN
  Cakupan terbatas pada alat digital DIRCOM: dircom-prod.univ-amu.fr, news.univ-amu.fr (amUNews), boutique.univ-amu.fr (amUBoutique) dan modulnya; layanan AMU lain di luar cakupan ("adressez-vous au RSSI"). Lapor ke dircom-digital@univ-amu.fr. Kebijakan menyatakan "Nous ne prenons aucune mesure à l'encontre des personnes qui la respectent". Tidak ada hadiah finansial; nama di ucapan terima kasih saat perbaikan dipublikasikan dengan persetujuan. Kebijakan tertanggal 2026-09-04.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Un signalement effectué dans le respect de la présente politique est traité comme une démarche de bonne foi. Nous ne prenons aucune mesure à l'encontre des personnes qui la respectent, et nous vous informons que l'article 47 de la loi n° 2016-1321 pour une République numérique protège les personnes qui signalent de bonne foi une faille de sécurité à l'Agence nationale de la sécurité des systèmes d'information (ANSSI)."

  </details>

- [**CaenHackYou: Université de Caen Normandie**](https://caenhackyou.fr/security/) · **Safe harbor:** Eksplisit · **Pengakuan:** Hall of Fame · EN
  "nous autorisons expressément les tests"; arena latihan untuk mahasiswa, dengan aturan jelas (tanpa akses data pihak ketiga, tanpa DoS, tanpa social engineering, tanpa persistensi). Kredit Hall of Fame publik dengan persetujuan; tanpa hadiah uang. **Batasan:** Hanya terbuka bagi mahasiswa Université de Caen Normandie yang melapor dari alamat @etu.unicaen.fr.
  <details><summary>Kutipan safe harbor</summary>

  - **Kutipan safe harbor:** "Elle s'engage à ne pas engager de poursuites civiles ou pénales et à ne pas signaler aux autorités toute personne agissant de bonne foi conformément à ces règles."

  </details>

### Kontak pelaporan pasif (7)

> [!WARNING]
> **Bukan izin pengujian dan tanpa *safe harbor*.** Laporkan hanya temuan yang terlihat secara pasif tanpa pemindaian aktif.

- [**Université Bordeaux Montaigne**](https://etu.u-bordeaux-montaigne.fr/fr/aide/declarer-un-incident-de-securite-informatique.html) (`rssi@u-bordeaux-montaigne.fr`, FR) - rssi@u-bordeaux-montaigne.fr untuk insiden keamanan (incident-phishing@ untuk phishing); universitas humaniora ukuran menengah; target jarang diketahui yang khas.
- [**Université de La Rochelle**](https://services-numeriques.univ-larochelle.fr/conseil-en-securite-informatique) (`rssi@univ-lr.fr`, FR) - Universitas kecil-menengah pesisir Atlantik; rssi@univ-lr.fr + abuse@univ-lr.fr; permukaan web lebih kecil, kompetisi sangat rendah.
- [**Université de Lille**](https://ssi.univ-lille.fr/plan-et-contact) (`rssi@univ-lille.fr`, FR) - Minta acknowledgment tertulis; satu-satunya universitas Prancis yang secara eksplisit mengarahkan laporan insiden "tout visiteur externe" (setiap pengunjung eksternal) ke layanan bernama (tembusan rssi@univ-lille.fr); universitas besar, kompetisi peneliti eksternal sangat rendah.
- [**Université de Lorraine**](https://numerique.univ-lorraine.fr/organisation/securite-des-systemes-dinformation) (`rssi@univ-lorraine.fr`, FR) - Tata kelola SSI matang (tiga RSSI bernama + CSSI per komponen, eskalasi ke CERT-RENATER)
- [**Université de Montpellier**](https://numerique.umontpellier.fr/assistance-aux-usagers/foire-aux-questions/que-faire-si-je-suis-victime-dun-incident-de-securite-avere-comme-la-compromission-dun-serveur-de-services-externes-ou-un-vol-de-donnees/) (`contact-rssi@umontpellier.fr`, FR) - FAQ resmi mengarahkan kompromi server/pencurian data ke contact-rssi@umontpellier.fr; universitas riset besar.
- [**Université de Strasbourg**](https://www.unistra.fr/.well-known/policy.txt) (EN) - Security.txt Universitas Strasbourg secara eksplisit memperingatkan penuntutan tanpa safe harbor pengujian.
- [**Université Gustave Eiffel**](https://nouveaux-arrivants.univ-eiffel.fr/informatique-1) (`protectiondesdonneesdpo@univeiffel.fr`, FR) - Insiden yang mengompromikan data wajib dilaporkan ke RSSI dan DPO (kontak bernama di halaman resmi LCS); gunakan alamat RSSI institusional dan tembuskan DPO untuk temuan data pribadi;. Alamat DPO muncul dalam dua varian di snippet (protectiondesdonneesdpo@univeiffel.fr / protectiondesdonnees-dpo@univ-eiffel.fr); konfirmasi live sebelum mengirim.

---
*Dibuat otomatis dari [`data/`](../../../data/) dan divalidasi dengan sumber utama. Lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md) untuk menyarankan pembaruan.*
