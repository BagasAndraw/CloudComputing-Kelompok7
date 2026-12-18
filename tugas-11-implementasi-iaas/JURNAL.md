# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi

- **Skenario yang dipilih:** Automatic backup menggunakan Cron pada Ubuntu 22.04.
- Otomasi ini digunakan untuk menyimulasikan proses pencadangan data otomatis pada server perusahaan. Jadwal satu menit diterapkan khusus untuk demonstrasi agar proses backup dapat diamati selama pengujian.
- Direktori sumber data berada di `/data/penting`, sedangkan hasil pencadangan disimpan di `/data/backup`.
- Setiap proses backup membuat direktori baru dengan nama berdasarkan timestamp. Proses penyalinan menggunakan `rsync`, sedangkan aktivitas dan hasil backup dicatat dalam `/opt/provision/provision.log`.
- Script `provision.sh` memiliki dua mode, yaitu mode provisioning untuk membuat konfigurasi Cron dan menjalankan daemon Cron, serta mode `--backup` untuk menjalankan proses pencadangan secara langsung oleh Cron.

## Kendala saat build/run

- Build pertama mengalami kegagalan karena mirror Ubuntu mengembalikan HTTP 404 ketika mengunduh paket `rsync`. Build ulang dengan indeks paket yang diperbarui berhasil memasang dependensi yang dibutuhkan, yaitu `cron` dan `rsync`.
- Pemeriksaan awal menemukan file `provision.sh` menggunakan line ending CRLF. Kondisi tersebut menyebabkan Bash di dalam container mengalami syntax error ketika membaca deklarasi fungsi. File kerja kemudian dinormalisasi menggunakan LF dan penanganan line ending disesuaikan pada proses build Docker agar script dapat dijalankan dengan benar.
- Saat menjalankan container, sempat ditemukan bahwa nama container `tugas11-iaas` sudah digunakan. Container yang sudah ada diperiksa dan digunakan kembali sehingga tidak perlu membuat container dengan nama yang sama.

## Bukti otomasi berjalan

- Image Docker berhasil dibangun dengan nama `foodgo-custom-vm` menggunakan base image Ubuntu 22.04.
- Container utama bernama `tugas11-iaas` berhasil berjalan. Proses Cron dijalankan dalam foreground menggunakan `exec cron -f` agar daemon Cron tetap aktif selama container berjalan.
- Pengujian dilakukan dengan membuat file contoh pada direktori `/data/penting`. Ketika direktori sumber belum memiliki file, script mencatat pesan `Backup dilewati` dan tidak membuat salinan.
- Setelah file tersedia, proses backup berhasil dijalankan secara terjadwal setiap satu menit. Log menunjukkan backup berhasil dilakukan mulai pukul 15:58 pada 16 Desember 2026 dan terus berulang pada jadwal berikutnya.
- Pada pukul 18:05, file `data-penting.txt` dibuat di direktori sumber. Backup berikutnya berhasil dibuat pada pukul 18:06:01 di direktori `/data/backup/backup-20261216-180601`. Direktori backup tersebut berisi file `data-penting.txt` dan `data-uji.txt`.
- Pemeriksaan direktori backup menunjukkan proses pencadangan berjalan berulang dan menghasilkan direktori backup dengan timestamp yang berbeda.
- Pemeriksaan SHA-256 dilakukan untuk membandingkan file sumber dengan hasil salinannya. Hasil dan nilai checksum dicantumkan pada bukti pengujian.
- Eksperimen dilakukan menggunakan container sementara bernama `tugas11-iaas-experiment`. Pada salinan script eksperimen, perintah `exec cron -f` dihilangkan tanpa mengubah script utama. Script tetap dapat dijalankan dan konfigurasi Cron berhasil dibuat, tetapi hasil pemeriksaan menunjukkan `cron is not running`. Setelah file uji dibuat dan direktori backup diperiksa, tidak ditemukan file hasil backup maupun catatan proses backup. Hal ini menunjukkan bahwa konfigurasi jadwal Cron saja tidak cukup; daemon Cron harus aktif agar pekerjaan terjadwal dapat dieksekusi.
- Pada eksperimen tersebut, container tetap berjalan karena proses utamanya adalah `sleep 300`, bukan karena Cron. Dengan demikian, eksperimen membuktikan bahwa pekerjaan backup tidak berjalan ketika daemon Cron tidak aktif, meskipun container masih hidup.
- Sumber data dan hasil backup pada demonstrasi disimpan di filesystem container yang sama. Karena belum menggunakan volume persisten atau penyimpanan eksternal, penghapusan container dapat menghilangkan data sumber dan hasil backup. Implementasi ini merupakan simulasi otomasi backup, bukan mekanisme pencadangan off-host.

## Analisis IaaS — Brian Alfredo Adhita Putra (103072400165)
- Membaca Dockerfile, provision.sh, JURNAL, dan bukti Aria sebelum menulis analisis.
- Menulis analisis klasifikasi IaaS di README: menjelaskan kenapa skenario ini masuk IaaS bukan PaaS/SaaS berdasarkan siapa yang mengelola OS, runtime, aplikasi, konfigurasi, dan data. Dikaitkan langsung ke pilihan `ubuntu:22.04`, pemasangan `cron` dan `rsync`, serta penulisan `provision.sh` oleh tim.
- Menyertakan tabel pembagian tanggung jawab empat model (on-premise, IaaS, PaaS, SaaS) untuk memperjelas perbedaan antar lapisan.
- Tidak mengubah Dockerfile, provision.sh, atau bagian pekerjaan Aria.

## Analisis Docker dan VM — Bagas Dwi Andra (103072400144)
- Menganalisis perbedaan kernel/isolasi dan overhead container dengan VM, use case untuk otomasi backup, serta batas simulasi Docker pada tugas ini.
- Mengaitkan analisis dengan `ubuntu:22.04`, instalasi Cron/rsync, Docker Desktop, dan fakta bahwa sumber serta backup berada dalam filesystem container yang sama.
- Draf analisis README disusun dengan bantuan AI berdasarkan file dan bukti repository; penggunaan AI dicatat secara terbuka. Tidak ada perubahan pada Dockerfile, provision.sh, atau bukti.

## Estimasi VM dan Biaya — M Andra Putra Hendriyanto (103072400138), 2026-12-18

- Meninjau README.md, Dockerfile, provision.sh, dan dokumentasi otomasi backup yang telah dikerjakan anggota sebelumnya.
- Mengidentifikasi kebutuhan sistem berdasarkan penggunaan Ubuntu 22.04, Cron, dan rsync.
- Memilih Amazon EC2 t3.micro dengan 2 vCPU dan RAM 1 GiB sebagai estimasi konfigurasi awal untuk beban otomasi ringan.
- Menggunakan asumsi penyimpanan Amazon EBS gp3 sebesar 20 GiB dan durasi penggunaan 730 jam per bulan pada region US East (Northern Virginia).
- Menggunakan referensi tarif resmi AWS untuk memperkirakan biaya EC2, EBS, dan public IPv4.
- Menghitung estimasi biaya EC2 sebesar USD 7,59, EBS sebesar USD 1,60, dan public IPv4 sebesar USD 3,65 per bulan.
- Total estimasi sebesar USD 12,84 per bulan dengan public IPv4 atau USD 9,19 tanpa public IPv4, sebelum biaya tambahan lainnya.
- Mempertimbangkan perubahan kebijakan AWS Free Tier sejak 15 Juli 2025.
- Menganalisis strategi penghematan biaya melalui right-sizing, pengelolaan penyimpanan, penyesuaian jadwal backup, dan pemantauan biaya.
- Mengidentifikasi keterbatasan penyimpanan backup saat ini karena belum menggunakan penyimpanan terpisah dan belum memiliki kebijakan retensi.
- Analisis bersifat estimasi berdasarkan dokumentasi dan tarif publik AWS. Tidak melakukan provisioning VM cloud, transaksi pembayaran, maupun pengujian Docker tambahan.
- Tidak mengubah Dockerfile, provision.sh, provision-experiment.sh, atau bukti pengujian anggota lain.

## Audit Integrasi & Finalisasi — M Gibran Khalilullah (103072430014), 2026-12-18
- Memverifikasi kelengkapan seluruh artefak Tugas 11 (`Dockerfile`, `provision.sh`, `bukti/hasil-backup-aria.txt`, serta 7 screenshot bukti pengujian) dan keselarasan analisis Aria, Brian, Bagas, dan M Andra.
- Memperbarui tabel pembagian tugas dan menambahkan ringkasan audit integrasi & rubrik pada `README.md` tanpa mengubah bagian anggota sebelumnya maupun menjalankan ulang container Docker.

## Log Penggunaan AI (Level 2)

Penggunaan AI dilakukan dengan memperhatikan klarifikasi lisan dosen mengenai izin penggunaan AI pada pengerjaan Tugas Cloud Computing. Kebijakan tertulis pada repository tetap dipertahankan dan tidak diubah.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-18 | ChatGPT | Meminta bantuan menentukan spesifikasi VM dan menghitung estimasi biaya cloud berdasarkan implementasi otomasi backup Tugas 11. | Menyarankan EC2 t3.micro, penyimpanan EBS gp3, estimasi tarif On-Demand, analisis Free Tier, dan strategi efisiensi biaya berdasarkan dokumentasi AWS. | ChatGPT membantu memeriksa konfigurasi repository, mencari referensi tarif resmi AWS, menghitung estimasi biaya, dan menyusun draf dokumentasi. Tidak ada VM cloud yang disewa dan tidak ada hasil pengujian atau transaksi pembayaran yang diklaim. |
| 2026-12-18 | ChatGPT | Meminta melengkapi analisis Bagas tentang perbedaan Docker container dan VM sungguhan, dikaitkan dengan simulasi Ubuntu dan backup Tugas 11. | Menyusun poin kernel/isolasi, overhead, use case, dan keterbatasan simulasi container. | AI menyusun draf analisis README berdasarkan Dockerfile, script, dan jurnal yang ada. Isi dikaitkan dengan konfigurasi aktual; penggunaan AI untuk penulisan analisis dicatat apa adanya. |
| 2026-12-18 | ChatGPT | Tanya perbedaan tanggung jawab pengguna di IaaS vs PaaS vs SaaS dalam konteks pengelolaan OS dan runtime. | Di IaaS pengguna kelola OS ke atas; di PaaS runtime disediakan platform; di SaaS semua dikelola penyedia. | Referensi untuk memahami pembagian lapisan. Analisis dan tabel ditulis sendiri mengacu ke implementasi nyata di Dockerfile dan provision.sh. |
| 2026-12-16 | ChatGPT dan Codex | Membantu memahami kebutuhan Tugas 11, mengimplementasikan otomasi backup menggunakan Cron pada Docker, menguji proses build dan run, serta mendokumentasikan hasil pengujian dan kendala. | Menggunakan Ubuntu 22.04 sebagai base image, memasang Cron dan rsync, membuat script backup dengan direktori timestamp, menjalankan Cron dalam foreground, serta menguji kondisi ketika daemon Cron tidak aktif. | AI digunakan untuk membantu analisis, implementasi, debugging, dan penyusunan dokumentasi sesuai klarifikasi lisan dosen. Perintah Docker dijalankan dan hasil pengujian diperiksa secara langsung. Isi jurnal dan bukti pengujian disesuaikan dengan hasil aktual, bukan hasil yang diasumsikan. Kebijakan tertulis repository tidak diubah. |
| 2026-12-18 | Antigravity AI | Memeriksa kelengkapan artefak & keselarasan seluruh kontribusi Tugas 11 serta menambahkan bagian audit integrasi pada `README.md` dan `JURNAL.md` untuk M Gibran Khalilullah. | AI memverifikasi kelengkapan `Dockerfile`, `provision.sh`, bukti backup & checksum, analisis IaaS/Docker/VM, dan estimasi biaya AWS, lalu menyusun ringkasan audit rubrik. | AI menambahkan bagian audit integrasi dan memperbarui tabel kontribusi atas permintaan M Gibran Khalilullah tanpa mengubah pekerjaan anggota lain. Kebijakan tertulis Level 2 pada repository tidak diubah. |
