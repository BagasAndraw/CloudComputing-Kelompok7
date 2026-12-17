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

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Codex | Meminta penyusunan dan finalisasi analisis empat Deployment Model untuk Sistem Data Kependudukan, perbandingan menurut lima karakteristik NIST, rekomendasi, serta penyempurnaan resource pooling, ketersediaan, dan pemulihan di README/JURNAL. Aria menyampaikan telah mengonfirmasi izin penggunaan AI kepada dosen. | Menyusun perbandingan model, trade-off, dan rekomendasi private cloud pemerintah; memperjelas alokasi komputasi, penyimpanan, serta jaringan menurut kuota instansi, serta load balancing, replikasi, backup, disaster recovery, dan pengujian pemulihan. | Draf dan penyempurnaan dibuat dengan bantuan AI sesuai klarifikasi izin yang disampaikan Aria. Aria/kelompok perlu memeriksa ketepatan, memahami, dan menyepakati rekomendasi sebelum submission; belum dicatat sebagai penulisan ulang manual oleh Aria. |
| 2026-12-18 | ChatGPT/Codex | Analisis tiga service model untuk sistem data kependudukan; petakan komponen, alasan, batas tanggung jawab penyedia/pemerintah, keamanan, kedaulatan data, trade-off, dan konsistensi dengan private cloud Aria; edit hanya bagian Brian serta catat kontribusi AI. | IaaS cocok untuk komponen infrastruktur dan data inti yang membutuhkan kendali OS/database/kunci; PaaS untuk runtime aplikasi yang memerlukan operasi terkelola di private cloud; SaaS dibahas untuk fungsi non-sensitif karena kontrol terhadap aplikasi dan pemrosesan lebih terbatas. | Codex menyusun dan memasukkan draf bagian Brian atas permintaan pengguna. Draf belum ditinjau atau disepakati oleh kelompok; jurnal tidak mengklaim pengolahan ulang atau review manusia yang belum terjadi. Kebijakan tertulis repository tidak diubah. |
