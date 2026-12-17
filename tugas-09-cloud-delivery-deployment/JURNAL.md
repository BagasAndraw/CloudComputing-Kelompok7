# Jurnal Proses — Tugas 9

## Diskusi deployment model
- Membandingkan Public, Private, Hybrid, dan Community Cloud dari sisi definisi, tata kelola infrastruktur, kapasitas lonjakan, serta dampak terhadap penyimpanan dan pemrosesan NIK/biometrik.
- Mengaitkan tiap model dengan on-demand self-service, broad network access, resource pooling, rapid elasticity, dan measured service menurut NIST SP 800-145; menilai pula trade-off kendali negara, ketersediaan, dan kapasitas puncak.
- Memperjelas resource pooling private cloud: komputasi, penyimpanan, dan jaringan dialokasikan dinamis per instansi berdasarkan kebutuhan, kuota, dan prioritas.
- Menyempurnakan pembahasan ketersediaan dan pemulihan dengan load balancing, replikasi database, backup berkala, disaster recovery, serta pengujian pemulihan untuk menghadapi lonjakan dan kegagalan infrastruktur.
- Draf analisis memilih private cloud yang dimiliki, dikelola, dan dioperasikan pemerintah untuk sistem inti; community cloud dan hybrid tetap dicatat sebagai alternatif bersyarat. Keputusan akhir dan keakuratan draf perlu ditinjau serta disepakati kelompok.
- Klarifikasi lisan dosen yang disampaikan Aria: penggunaan AI diperbolehkan secara bebas untuk Tugas 9. Teks kebijakan yang ada di dokumen repository tidak diubah.

## Analisis karakteristik esensial NIST — Bagas Dwi Andra
- Mengembangkan pembahasan lima karakteristik NIST SP 800-145 untuk Sistem Data Kependudukan: portal layanan dan provisioning berbasis persetujuan; akses instansi melalui jaringan terproteksi; pooling dengan isolasi tenant; penambahan kapasitas layanan saat lonjakan; serta pengukuran metrik dan kuota.
- Mengaitkan contoh teknis tiap karakteristik dengan perlindungan NIK dan biometrik. Menelaah trade-off akses dan autentikasi, pooling dan isolasi, elastisitas dan batas kapasitas/biaya, serta pengukuran dan privasi log.
- Menjelaskan hubungan karakteristik sebagai kemampuan cloud yang dapat dipakai bersama, bukan sebagai deployment model atau service model, dan merujuk pada rekomendasi private cloud Aria tanpa mengubah bagian Aria.
- Penggunaan AI: Codex membantu menulis bagian analisis dan jurnal atas permintaan Bagas. NIST SP 800-145 diperiksa sebagai sumber utama. Hasil dan redaksi belum ditinjau atau disepakati anggota lain dalam sesi ini.

## Diskusi service model per komponen
### Kontribusi Brian Alfredo Adhita Putra (103072400165) — 2026-12-18
- Menambahkan analisis service model IaaS, PaaS, dan SaaS serta pemetaan komputasi/jaringan, database utama, penyimpanan biometrik, backend/API verifikasi, identitas instansi, portal, monitoring/logging, dan backup/disaster recovery.
- Pemetaan mengasumsikan private cloud pemerintah yang direkomendasikan Aria: IaaS untuk infrastruktur dan data inti; PaaS untuk aplikasi dan platform pendukung; SaaS dibahas sebagai opsi bagi fungsi non-sensitif dan tidak dipaksakan pada komponen inti.
- Tabel membedakan tanggung jawab penyedia dengan pemerintah, termasuk OS/runtime, patch, administrator, kunci, lokasi pemrosesan, backup, dan pemulihan. Trade-off kendali operasional, beban pemeliharaan, ketersediaan platform, dan vendor lock-in dijelaskan pada tiap pilihan.
- Belum ada review atau kesepakatan kelompok atas draf Brian dalam sesi ini.

## Analisis risiko dan mitigasi — M Andra Putra Hendriyanto (103072400138), 2026-12-18
- Menyusun analisis risiko dan mitigasi berdasarkan rekomendasi private cloud pemerintah dari Aria, pemetaan service model IaaS dan PaaS dari Brian, serta lima karakteristik esensial NIST SP 800-145 yang dibahas Bagas.
- Mengidentifikasi tujuh risiko utama, yaitu kebocoran data kependudukan, keterbatasan kapasitas, penyalahgunaan hak akses antarinstansi, kegagalan infrastruktur, kesalahan operasional, vendor lock-in, serta kebocoran informasi melalui monitoring dan logging.
- Mengaitkan setiap risiko dengan komponen sistem yang menggunakan IaaS atau PaaS dan pembagian tanggung jawab pemerintah serta operator layanan.
- Mempertimbangkan mitigasi berupa enkripsi, segmentasi jaringan, IAM, RBAC, least privilege, capacity planning, autoscaling, isolasi tenant, redundansi, backup, disaster recovery, portabilitas aplikasi, dan redaksi informasi sensitif pada log.
- Mengaitkan mitigasi dengan lima karakteristik NIST, terutama pembatasan provisioning pada on-demand self-service, autentikasi pada broad network access, isolasi tenant pada resource pooling, batas kapasitas pada rapid elasticity, serta perlindungan privasi pada measured service.
- Mempertimbangkan trade-off berupa biaya infrastruktur, kebutuhan tenaga ahli, kompleksitas pengelolaan identitas dan keamanan, ketergantungan platform, serta keterbatasan informasi untuk debugging.
- Draf awal analisis risiko disiapkan sebelum kontribusi service model selesai, kemudian disesuaikan setelah analisis Brian dan Bagas tersedia pada repository.
- Kontribusi dilakukan pada tingkat analisis dan desain konseptual. Tidak ada implementasi cloud atau pengujian sistem yang dilakukan. Bagian analisis anggota sebelumnya tidak diubah.


## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Codex | Meminta penyusunan dan finalisasi analisis empat Deployment Model untuk Sistem Data Kependudukan, perbandingan menurut lima karakteristik NIST, rekomendasi, serta penyempurnaan resource pooling, ketersediaan, dan pemulihan di README/JURNAL. Aria menyampaikan telah mengonfirmasi izin penggunaan AI kepada dosen. | Menyusun perbandingan model, trade-off, dan rekomendasi private cloud pemerintah; memperjelas alokasi komputasi, penyimpanan, serta jaringan menurut kuota instansi, serta load balancing, replikasi, backup, disaster recovery, dan pengujian pemulihan. | Draf dan penyempurnaan dibuat dengan bantuan AI sesuai klarifikasi izin yang disampaikan Aria. Aria/kelompok perlu memeriksa ketepatan, memahami, dan menyepakati rekomendasi sebelum submission; belum dicatat sebagai penulisan ulang manual oleh Aria. |
| 2026-12-18 | ChatGPT/Codex | Analisis tiga service model untuk sistem data kependudukan; petakan komponen, alasan, batas tanggung jawab penyedia/pemerintah, keamanan, kedaulatan data, trade-off, dan konsistensi dengan private cloud Aria; edit hanya bagian Brian serta catat kontribusi AI. | IaaS cocok untuk komponen infrastruktur dan data inti yang membutuhkan kendali OS/database/kunci; PaaS untuk runtime aplikasi yang memerlukan operasi terkelola di private cloud; SaaS dibahas untuk fungsi non-sensitif karena kontrol terhadap aplikasi dan pemrosesan lebih terbatas. | Codex menyusun dan memasukkan draf bagian Brian atas permintaan pengguna. Draf belum ditinjau atau disepakati oleh kelompok; jurnal tidak mengklaim pengolahan ulang atau review manusia yang belum terjadi. Kebijakan tertulis repository tidak diubah. |
| 2026-12-18 | ChatGPT | Memperbarui analisis risiko dan mitigasi Sistem Data Kependudukan berdasarkan rekomendasi private cloud Aria, service model Brian, serta lima karakteristik NIST yang dibahas Bagas. | AI membantu mengembangkan tujuh risiko spesifik beserta dampak, mitigasi, trade-off, keterkaitan dengan IaaS/PaaS, dan karakteristik NIST. | ChatGPT memberikan draf analisis dan catatan kontribusi untuk ditinjau oleh M Andra Putra Hendriyanto. Draf awal disesuaikan dengan kontribusi anggota yang telah tersedia pada repository. Penggunaan AI mengikuti klarifikasi lisan dosen yang tercatat pada jurnal. Tidak ada implementasi atau pengujian sistem yang dilakukan. |
