# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- Skenario yang dipilih: automatic backup memakai cron. Jadwal satu menit digunakan hanya untuk demonstrasi agar beberapa hasil backup dapat diamati dalam sesi pengujian.
- Sumber data berada di `/data/penting`, hasil di `/data/backup`. Setiap jadwal membuat direktori berisi timestamp, menyalin dengan rsync, dan mencatat hasil ke `/opt/provision/provision.log`.

## Kendala saat build/run
- Build pertama gagal saat mirror Ubuntu mengembalikan HTTP 404 untuk paket rsync. Build ulang dengan indeks apt yang baru berhasil memasang cron dan rsync.
- Pemeriksaan Bash awal menemukan `provision.sh` ber-line-ending CRLF, sehingga Bash di container memberi syntax error pada deklarasi fungsi. File kerja dinormalisasi ke LF dan Dockerfile juga menormalisasi salinan script saat build agar tetap dapat dijalankan jika checkout Windows mengubah line ending.

## Bukti otomasi berjalan
- Container bernama `tugas11-iaas` berjalan dengan proses cron sebagai PID 1. Pengujian manual saat sumber kosong mencatat “Backup dilewati” dan tidak membuat salinan.
- File dummy `data-uji.txt` dibuat di sumber pada 2026-12-16 15:57:55 UTC. Backup terjadwal pertama tercatat pada 15:58:01 UTC; job berikutnya berjalan per menit. Pemeriksaan akhir pada 16:15:58 UTC menemukan 18 direktori backup, dengan backup terakhir tercatat pada 16:15:01 UTC.
- Checksum SHA-256 sumber dan semua 18 file backup cocok (`b76f1ea6a47daa01bb67670252d17c638e16ed95643ea9c3897e774b4c1c5f5d`).
- Eksperimen aman dilakukan pada container sementara dengan entri cron yang sama, tetapi proses daemon cron tidak dijalankan. Setelah menunggu 65 detik, pencarian tidak menemukan file backup. Ini menunjukkan entri jadwal saja tidak mengeksekusi pekerjaan jika daemon cron tidak aktif; container uji dihapus otomatis dengan opsi `--rm`.
- Sumber dan hasil backup pada demonstrasi berada di filesystem container yang sama. Karena tidak ada volume persisten, penghapusan container akan menghapus keduanya; ini bukan salinan off-host.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Codex | Dengan klarifikasi lisan dosen yang disampaikan Aria, bantu implementasi backup otomatis dengan cron, uji Docker secara nyata, dan dokumentasikan hasil serta kendala. | Cron dijalankan di foreground agar container tetap hidup; tiap job memanggil mode backup pada script yang sama, memakai direktori timestamp dan rsync. | Codex digunakan dalam implementasi, debugging, dan pengujian sesuai klarifikasi lisan. Build, log, jumlah folder, waktu, dan checksum dicatat dari hasil Docker aktual. Kebijakan tertulis repository tidak diubah. |
