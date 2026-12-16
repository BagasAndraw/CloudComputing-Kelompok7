# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance
- Mengisi upstream `app_backend` dengan `app1:8000`, `app2:8000`, dan `app3:8000`, lalu meneruskan path `/` ke upstream tersebut. Response aplikasi memakai nilai `INSTANCE_ID` dari environment.
- `docker compose config` lolos dan `nginx -t` di container melaporkan konfigurasi valid. Compose menjalankan tiga app dan Nginx. Docker Compose memberi peringatan bahwa field `version` obsolete, tetapi konfigurasi tetap berhasil dan file compose tidak diubah.

## Hasil Load Test Horizontal (3 instance)
- Dengan 300 request dan concurrency 30, baseline selesai dalam 1,09 detik: 300 berhasil, 0 gagal; app1 100, app2 100, app3 100.
- Setelah `app2` dihentikan, pengujian selesai dalam 24,80 detik: 260 berhasil dan 40 gagal; app1 menangani 130 request dan app3 130 request. Log Nginx mencatat `connect() failed (113: Host is unreachable)` saat menghubungi upstream app2. Nginx tetap melayani request melalui app1/app3, tetapi sebagian request gagal.
- `app2` dinyalakan kembali dan semua service berstatus Up. Load test pemulihan selesai dalam 0,94 detik: 300 berhasil, 0 gagal; app1 102, app2 96, app3 102.

## Hasil Setelah Scale-up (4 instance)
- Belum dikerjakan dalam kontribusi Aria.

## Hasil Vertical Scaling (1 instance besar)
- Belum dikerjakan dalam kontribusi Aria.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Codex | Berdasarkan klarifikasi lisan dosen yang disampaikan Aria, bantu implementasi tahap baseline tiga instance, pengujian load, dan skenario saat satu instance dihentikan; catat hasil aktual. | Nginx memakai upstream tiga backend; aplikasi mengembalikan ID instance; load test membatasi konkurensi dan menghitung hasil per instance. | Codex digunakan untuk menyusun perubahan kode dan dokumentasi serta membantu debugging. Semua angka berasal dari perintah yang dijalankan di Docker/Python lokal. Klarifikasi lisan dicatat; teks kebijakan tertulis di README dan RUBRIK-UMUM tidak diubah. |
