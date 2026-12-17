# Jurnal Proses — Tugas 13

## Proses audit
- Memeriksa status dan branch Git, lima commit terakhir, file yang dilacak di folder Tugas 13, README, AUDIT-TEMPLATE, JURNAL, serta isi `app/bad_app.py`.
- Ditemukan satu `bad_app.py` yang dilacak di repository. Tidak ditemukan salinan source terpisah untuk development, testing, atau production; `fixed_app.py` juga belum tersedia. Repository tugas ini tidak menyediakan bukti mengenai codebase produksi FoodGo atau proses deploy-nya.
- Tidak menetapkan pelanggaran Factor I pada `bad_app.py`: file tersebut tidak menunjukkan pengelolaan codebase maupun proses deploy. Kesimpulan dibatasi pada artefak yang tersedia; kepatuhan deployment FoodGo belum dapat dipastikan. URL/kredensial hardcoded, dependency yang belum dideklarasikan, dan path log lokal bukan temuan Factor I.
- Rekomendasi audit: pertahankan satu codebase FoodGo di version control dan jangan membuat salinan source per lingkungan. Saat mempromosikan rilis, gunakan artefak dari commit/tag yang diuji dan dapat ditelusuri; beberapa deploy dapat menjalankan versi berbeda dari codebase yang sama.
- Kendala Git: `git pull --ff-only origin main` pertama kali ditolak sandbox saat membuka `.git/FETCH_HEAD`; pengambilan remote berhasil setelah izin eskalasi, dan branch sudah up to date sebelum pengeditan.
- Aria menyampaikan klarifikasi dosen bahwa penggunaan AI untuk Tugas 13 diperbolehkan. Teks kebijakan AI yang ada di repository tidak diubah.

## Proses perbaikan
- Uji startup memakai mock file agar pemeriksaan tidak menulis ke path log hardcoded yang menjadi ruang lingkup Andra; implementasi path dan logging tetap dipertahankan.
- Factor II — Bagas Dwi Andra: mengaudit import dan menemukan dependency langsung `requests` pada `bad_app.py`, membuat `app/requirements.txt` dengan versi terkunci `requests==2.34.2`, serta mengisi temuan dan perbaikan Factor II di template audit. Pengguna menjalankan instalasi pada virtual environment dan mengonfirmasi pemasangan serta import berhasil dengan versi 2.34.2. Screenshot terminal tersedia di `bukti/factor-ii-requests-install-import.png`. Percobaan awal gagal karena requirements belum tersedia ketika perintah pertama dijalankan.

### Factor III — Brian Alfredo Adhita Putra (103072400165), 2026-12-18
- `bad_app.py` memiliki nilai konfigurasi hardcoded untuk `DATABASE_URL`, `PAYMENT_API_KEY`, dan URL payment gateway. Nilai kredensial contoh tidak disalin ke `fixed_app.py`, dokumentasi, jurnal, pesan commit, atau output pengujian.
- `fixed_app.py` dibuat berdasarkan struktur contoh awal. Ketiga konfigurasi dibaca melalui environment variable wajib; jika variabel hilang atau kosong, aplikasi berhenti dengan pesan yang menyebut nama variabel tanpa mencetak nilainya. Fungsi pembayaran menggunakan URL endpoint yang dapat diatur lewat `PAYMENT_API_URL`; startup tidak mencetak URL database atau secret.
- Path log lokal dipertahankan agar tetap menjadi ruang lingkup Andra. Tidak ada koneksi database atau request pembayaran nyata yang dibuat.
- Pengujian: masing-masing dari tiga environment variable diuji dalam kondisi hilang; setiap kasus berhenti dengan pesan yang menyebut nama variabel dan tidak membocorkan nilai dummy. Dengan nilai dummy, konfigurasi terbaca dan endpoint serta header key diperiksa melalui mock `requests.post()` yang mengembalikan status simulasi 204. Output startup diperiksa dan tidak memuat URL database, key, atau endpoint. Pemeriksaan `py_compile` lulus. Tidak ada request jaringan maupun koneksi database nyata.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-18 | Codex | Audit dependency bad_app.py, pin requests, isi Factor II dan catat uji instalasi. | requests 2.34.2 terpasang dan berhasil diimpor berdasarkan screenshot terminal dari pengguna. | Codex menyiapkan requirements dan laporan. Pengguna menjalankan uji serta memberikan screenshot. |
| 2026-12-16 | Codex | Audit Factor I dengan memeriksa codebase yang dilacak, kemungkinan salinan untuk development/testing/production, serta apakah `bad_app.py` memberi bukti pelanggaran; isi bagian Factor I dan catat kontribusi secara faktual. | Setelah memeriksa repository dan definisi resmi Factor I, tidak ditemukan pelanggaran langsung di `bad_app.py`; repository juga tidak membuktikan proses deploy FoodGo. Disarankan satu codebase terlacak dengan beberapa deploy yang dapat menjalankan revisi berbeda dan rilis yang dapat ditelusuri. | Temuan ditulis berdasarkan file dan status repository yang diperiksa, serta dibandingkan dengan definisi Factor I resmi. AI digunakan untuk membantu analisis dan penyusunan; Aria perlu meninjau serta memahami isi audit sebelum submission. |
| 2026-12-18 | ChatGPT/Codex | Audit konfigurasi Factor III tanpa menampilkan atau menyalin nilai kredensial dari `bad_app.py`; pindahkan database URL, payment key, dan endpoint ke environment variable pada `fixed_app.py`, jelaskan cara lokal dan kegagalan konfigurasi, lalu uji hanya dengan dummy/mock. | Gunakan tiga variabel wajib tanpa default; keluarkan error informatif yang hanya menyebut nama variabel; jangan cetak secret; mock request pembayaran agar tidak menghubungi layanan eksternal. | Codex menulis bagian konfigurasi, audit Factor III, dan catatan jurnal berdasarkan instruksi Brian. Pengujian memakai dummy lokal serta mock. Nilai kredensial contoh dari `bad_app.py` tidak disalin atau ditampilkan. |
