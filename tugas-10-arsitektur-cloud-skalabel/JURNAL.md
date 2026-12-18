# Jurnal Proses — Tugas 10

## Kontribusi Brian Alfredo Adhita Putra (103072400165)
- Merangkum seluruh hasil load test horizontal dari Aria dan Bagas ke dalam tabel perbandingan distribusi beban per instance di README.
- Tabel mencakup empat skenario: baseline 3 instance, app2 dihentikan, pemulihan, dan scale-up 4 instance. Angka diambil dari `bukti/hasil-baseline-aria.txt` dan `bukti/hasil-horizontal-4-instance.txt`.
- Menambahkan penjelasan singkat kondisi kegagalan (40 request gagal saat app2 mati) dan dampak penambahan instance keempat terhadap distribusi beban.


- Menyelesaikan scale-up manual menjadi empat instance, menguji vertical scaling satu container (2 CPU, 1 GiB), menyimpan hasil dan screenshot, serta menambahkan analisis hasil dan keterbatasan simulasi pada README.

## Setup Nginx & multi-instance
- Mengisi upstream `app_backend` dengan `app1:8000`, `app2:8000`, dan `app3:8000`, lalu meneruskan path `/` ke upstream tersebut. Response aplikasi memakai nilai `INSTANCE_ID` dari environment.
- `docker compose config` lolos dan `nginx -t` di container melaporkan konfigurasi valid. Compose menjalankan tiga app dan Nginx. Docker Compose memberi peringatan bahwa field `version` obsolete, tetapi konfigurasi tetap berhasil dan file compose tidak diubah.

## Hasil Load Test Horizontal (3 instance)
- Dengan 300 request dan concurrency 30, baseline selesai dalam 1,09 detik: 300 berhasil, 0 gagal; app1 100, app2 100, app3 100.
- Setelah `app2` dihentikan, pengujian selesai dalam 24,80 detik: 260 berhasil dan 40 gagal; app1 menangani 130 request dan app3 130 request. Log Nginx mencatat `connect() failed (113: Host is unreachable)` saat menghubungi upstream app2. Nginx tetap melayani request melalui app1/app3, tetapi sebagian request gagal.
- `app2` dinyalakan kembali dan semua service berstatus Up. Load test pemulihan selesai dalam 0,94 detik: 300 berhasil, 0 gagal; app1 102, app2 96, app3 102.

## Hasil Setelah Scale-up (4 instance)
- Kontribusi Bagas: menambahkan service `app4`, upstream Nginx `app4:8000`, dependency Nginx pada app4, dan memasukkan `app4` sebagai ID valid pada load test.
- `docker compose config` berhasil. Perintah `docker compose up --build --force-recreate -d` menjalankan app1–app4 dan Nginx; `docker compose ps` menunjukkan semua service berstatus Up.
- `python .\\load_test.py`: 300 request, concurrency 30; 300 berhasil, 0 gagal; durasi 0,92 detik. Distribusi: app1 75, app2 75, app3 75, app4 75.
- Log hasil disimpan di [`bukti/hasil-horizontal-4-instance.txt`](bukti/hasil-horizontal-4-instance.txt).

## Hasil Vertical Scaling (1 instance besar)
- Stack Compose dihentikan agar port 8080 tersedia. Image dibangun dengan `docker build -t ticketgo-app-vertical .\\app`, lalu satu container dijalankan dengan `--cpus=2`, `--memory=1g`, dan pemetaan port `8080:8000`.
- `python .\\load_test.py`: 300 request, concurrency 30; app1 menangani 300 request, 300 berhasil, 0 gagal; durasi 0,86 detik.
- Pengujian ulang yang ditampilkan pada screenshot [`bukti/06-vertical-one-instance.png`](bukti/06-vertical-one-instance.png) kembali menghasilkan 300 berhasil, 0 gagal, semuanya ditangani app1; durasi 1,97 detik. `docker inspect` mengonfirmasi NanoCPUs `2000000000` (2 CPU) dan memori `1073741824` byte (1 GiB).
- Container vertical dihentikan dan Compose dipulihkan. Semua service app1–app4 serta Nginx kembali berstatus Up.
- Log hasil disimpan di [`bukti/hasil-vertical-one-instance.txt`](bukti/hasil-vertical-one-instance.txt).
- Perbandingan dengan baseline tiga instance Aria (1,09 detik) dan horizontal empat instance (0,92 detik) dilakukan pada laptop yang sama; vertical tercatat 0,86 dan 1,97 detik dalam dua run. Aplikasi memiliki jeda tetap 50 ms dan tidak memberi beban CPU berat, sehingga variasi durasi ini bukan bukti kapasitas cloud atau keunggulan umum vertical scaling.

## Catatan Otomatisasi dan Keterbatasan
- Penambahan app4 dilakukan manual. Autoscaling cloud memerlukan metrik (misalnya CPU, throughput, dan latensi), kebijakan ambang/cooldown, health check, serta pengelola kapasitas seperti Auto Scaling Group.
- Simulasi lokal tidak mewakili satu juta pengguna, beban CPU produksi, atau pemulihan kegagalan secara penuh. Pada pengujian Aria saat app2 mati, 40 dari 300 request gagal; hasil ini menunjukkan konfigurasi Nginx saat ini belum menghindari seluruh kegagalan upstream.
- Penggunaan AI pada sesi Bagas: Codex membantu menyusun dan menerapkan perubahan konfigurasi app4 serta dokumentasi, kemudian menjalankan load test Docker dan mencatat angka aktual. Screenshot terminal horizontal dan vertical tersedia di folder `bukti/`.

## Kontribusi M Andra Putra Hendriyanto (103072400138) — 2026-12-18

- Menganalisis perbandingan Horizontal Scaling dan Vertical Scaling berdasarkan hasil eksperimen yang telah dilakukan oleh Aria dan Bagas serta tabel distribusi beban yang disusun Brian.

- Membandingkan hasil pengujian horizontal tiga instance dengan durasi 1,09 detik dan empat instance dengan durasi 0,92 detik. Penambahan instance mengurangi jumlah request per instance dari 100 menjadi 75.

- Membandingkan hasil horizontal scaling dengan dua percobaan vertical scaling menggunakan satu instance dengan batas 2 CPU dan memori 1 GiB. Kedua percobaan menghasilkan 300 request berhasil dengan durasi 0,86 detik dan 1,97 detik.

- Menganalisis skenario kegagalan app2 yang menghasilkan 260 request berhasil dan 40 request gagal atau sekitar 13,33%.

- Membandingkan fleksibilitas kapasitas, distribusi beban, redundansi, batas sumber daya, dan kompleksitas pengelolaan kedua metode.

- Merekomendasikan horizontal scaling sebagai pendekatan utama untuk TicketGo berdasarkan fleksibilitas kapasitas dan potensi redundansi, bukan hanya berdasarkan durasi pengujian.

- Menambahkan analisis perbandingan dan kontribusi anggota pada README.md.

- Tidak menjalankan ulang pengujian Docker karena analisis menggunakan hasil eksperimen yang telah terdokumentasi oleh anggota sebelumnya. Tidak ada perubahan terhadap source code atau konfigurasi Docker.

## Audit Integrasi & Validasi Akhir — M Gibran Khalilullah (103072430014), 2026-12-18
- Memverifikasi sintaks `load_test.py` menggunakan `python -m py_compile load_test.py` (Python 3.12.10): **PASS** (exit code 0).
- Memeriksa keselarasan seluruh artefak (`docker-compose.yml`, `nginx/nginx.conf`, bukti teks & screenshot di `bukti/`, tabel distribusi Brian, serta analisis horizontal vs vertical scaling M Andra) tanpa mengubah bagian anggota sebelumnya.
- Menambahkan ringkasan audit integrasi dan kesesuaian rubrik pada `README.md`. Tidak menjalankan ulang pengujian Docker karena Docker Desktop tidak terpasang pada lingkungan eksekusi ini.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-18 | Codex | step 5 dan 6 sarankan hal-hal yang perlu dicari dan dibandingkan saat menguji empat instance horizontal serta satu instance vertical dengan resource lebih besar. Berikan kata kunci pencarian dan pertanyaan analisis. | Codex membantu implementasi konfigurasi app4, memperluas load test, menjalankan Docker, dan menyusun analisis berdasarkan hasil aktual. | Pemeriksaan dilakukan pada konfigurasi, output load test, batas resource, dan screenshot. Dua hasil vertical (0,86 dan 1,97 detik) dicatat. AI digunakan untuk implementasi dan dokumentasi, bukan hanya brainstorming. |
| 2026-12-18 | ChatGPT | Tanya cara menyajikan hasil load test dari beberapa skenario dalam satu tabel yang mudah dibaca. | Gunakan tabel markdown dengan kolom per instance dan baris per skenario. | Referensi format saja. Angka diambil dari file bukti yang sudah ada, penjelasan ditulis sendiri. |
| 2026-12-16 | Codex | Berdasarkan klarifikasi lisan dosen yang disampaikan Aria, bantu implementasi tahap baseline tiga instance, pengujian load, dan skenario saat satu instance dihentikan; catat hasil aktual. | Nginx memakai upstream tiga backend; aplikasi mengembalikan ID instance; load test membatasi konkurensi dan menghitung hasil per instance. | Codex digunakan untuk menyusun perubahan kode dan dokumentasi serta membantu debugging. Semua angka berasal dari perintah yang dijalankan di Docker/Python lokal. Klarifikasi lisan dicatat; teks kebijakan tertulis di README dan RUBRIK-UMUM tidak diubah. |
| 2026-12-18 | ChatGPT | Membantu membandingkan Horizontal Scaling dan Vertical Scaling berdasarkan hasil load test Tugas 10 serta menjelaskan kesesuaiannya untuk TicketGo. | Membandingkan distribusi request, durasi pengujian, redundansi, tingkat kegagalan, keterbatasan kapasitas, dan trade-off kedua metode. | ChatGPT membantu menyusun draf analisis berdasarkan hasil eksperimen yang telah tercatat dalam README dan JURNAL. Tidak ada pengujian Docker tambahan yang dilakukan dan tidak ada angka hasil eksperimen baru yang dibuat. |
| 2026-12-18 | Antigravity AI | Memverifikasi `load_test.py`, memeriksa kelengkapan bukti & keselarasan analisis Tugas 10, serta menambahkan bagian audit integrasi pada `README.md` dan `JURNAL.md` untuk M Gibran Khalilullah. | AI memvalidasi sintaks `load_test.py`, memeriksa konsistensi angka bukti horizontal 3/4 instance, skenario failover `app2`, dan vertical scaling, serta menyusun ringkasan audit rubrik. | AI menjalankan `py_compile` dan menambahkan catatan audit integrasi pada `README.md` dan `JURNAL.md` atas permintaan M Gibran Khalilullah tanpa mengubah pekerjaan anggota lain. Kebijakan tertulis Level 2 pada repository tidak diubah. |
