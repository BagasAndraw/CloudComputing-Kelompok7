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

### Factor III — Portable Logging — M Andra Putra Hendriyanto (103072400138), 2026-12-18

#### Implementasi

- Mengidentifikasi penggunaan path absolut LOG_PATH yang bergantung pada direktori komputer developer tertentu.
- Menggunakan environment variable LOG_PATH dan pathlib.Path agar lokasi file log dapat dikonfigurasi.
- Menentukan lokasi default logs/app.log yang relatif terhadap working directory.
- Menambahkan pembuatan direktori secara otomatis.
- Mempertahankan mode append dengan encoding UTF-8.
- Menambahkan penanganan OSError melalui RuntimeError dengan pesan yang informatif.

#### Lingkungan Pengujian

- Sistem operasi: Windows.
- Python: 3.15 melalui Python Launcher (py).
- Dependency: requests==2.34.2 berhasil dipasang pada virtual environment.
- Pengujian menggunakan direktori sementara di TEMP dan environment variable dengan nilai dummy.
- Tidak melakukan koneksi database atau request pembayaran sungguhan.

#### Hasil Pengujian

| Pengujian | Hasil Aktual | Status |
|---|---|---|
| Custom log path | Test-Path menghasilkan False sebelum eksekusi dan True setelah eksekusi | PASS |
| Pembuatan direktori | Direktori custom/nested berhasil dibuat secara otomatis | PASS |
| Append log | File log berisi dua baris Aplikasi dimulai setelah dua kali eksekusi | PASS |
| Default log path | File logs/app.log berhasil dibuat ketika LOG_PATH tidak ditentukan | PASS |
| Penanganan error | FileExistsError dengan WinError 183 ditangani menjadi RuntimeError, exit code 1 | PASS |

#### Kendala dan Penyelesaian

Pada pengujian penanganan error, sebuah file biasa sengaja dibuat pada lokasi yang seharusnya menjadi direktori log. Aplikasi menghasilkan FileExistsError yang kemudian ditangani melalui RuntimeError dengan pesan Gagal menulis file log.

Error tersebut merupakan hasil pengujian yang diharapkan, bukan kegagalan implementasi.

#### Kesimpulan

Seluruh pengujian fungsional portable logging berhasil. Aplikasi tidak lagi bergantung pada direktori personal developer tertentu dan dapat menyesuaikan lokasi penyimpanan log melalui konfigurasi lingkungan.

Tidak ada perubahan pada bad_app.py, requirements.txt, maupun konfigurasi kredensial dan fungsi pembayaran milik Brian.

Laporan audit Factor III dan tabel kontribusi README diperbarui. Pengujian integrasi penuh tetap menjadi tanggung jawab Gibran.

### Integrasi, Validasi Akhir & Audit Rubrik — M Gibran Khalilullah (103072430014), 2026-12-18
- Memverifikasi `app/bad_app.py` tetap utuh tanpa perubahan sebagai bukti *before*.
- Menjalankan pengujian integrasi penuh menggunakan Python 3.12.10 pada virtual environment sementara di `%TEMP%` (tidak di-commit ke repository):
  1. `python -m py_compile app/fixed_app.py`: **PASS** (exit code 0).
  2. Instalasi `app/requirements.txt` di venv baru & `import requests`: **PASS** (`requests==2.34.2`).
  3. Uji variabel lingkungan kosong (`DATABASE_URL` tidak diatur): **PASS** (`RuntimeError: Environment variable DATABASE_URL wajib diatur.`, exit code 1, tanpa kebocoran nilai).
  4. Uji nilai dummy + `LOG_PATH` kustom di direktori nested: **PASS** (stdout hanya mencetak `Aplikasi dimulai; konfigurasi wajib berhasil dibaca.`, tidak ada kebocoran secret, file log dibuat otomatis dan bertambah menjadi 2 baris setelah 2 kali eksekusi).
- Output pengujian disimpan di [`bukti/hasil-uji-integrasi-gibran.txt`](bukti/hasil-uji-integrasi-gibran.txt).
- Merapikan `AUDIT-TEMPLATE.md` (mengisi identitas kelompok, menghapus duplikasi salin-tempel bagian Temuan 2/Perbaikan 2 tanpa menghapus isi M Andra, menambahkan penjelasan alasan config di environment variable, serta melengkapi ringkasan perubahan) dan memperbarui `README.md`.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-18 | Codex | Audit dependency bad_app.py, pin requests, isi Factor II dan catat uji instalasi. | requests 2.34.2 terpasang dan berhasil diimpor berdasarkan screenshot terminal dari pengguna. | Codex menyiapkan requirements dan laporan. Pengguna menjalankan uji serta memberikan screenshot. |
| 2026-12-16 | Codex | Audit Factor I dengan memeriksa codebase yang dilacak, kemungkinan salinan untuk development/testing/production, serta apakah `bad_app.py` memberi bukti pelanggaran; isi bagian Factor I dan catat kontribusi secara faktual. | Setelah memeriksa repository dan definisi resmi Factor I, tidak ditemukan pelanggaran langsung di `bad_app.py`; repository juga tidak membuktikan proses deploy FoodGo. Disarankan satu codebase terlacak dengan beberapa deploy yang dapat menjalankan revisi berbeda dan rilis yang dapat ditelusuri. | Temuan ditulis berdasarkan file dan status repository yang diperiksa, serta dibandingkan dengan definisi Factor I resmi. AI digunakan untuk membantu analisis dan penyusunan; Aria perlu meninjau serta memahami isi audit sebelum submission. |
| 2026-12-18 | ChatGPT/Codex | Audit konfigurasi Factor III tanpa menampilkan atau menyalin nilai kredensial dari `bad_app.py`; pindahkan database URL, payment key, dan endpoint ke environment variable pada `fixed_app.py`, jelaskan cara lokal dan kegagalan konfigurasi, lalu uji hanya dengan dummy/mock. | Gunakan tiga variabel wajib tanpa default; keluarkan error informatif yang hanya menyebut nama variabel; jangan cetak secret; mock request pembayaran agar tidak menghubungi layanan eksternal. | Codex menulis bagian konfigurasi, audit Factor III, dan catatan jurnal berdasarkan instruksi Brian. Pengujian memakai dummy lokal serta mock. Nilai kredensial contoh dari `bad_app.py` tidak disalin atau ditampilkan. |
| 2026-12-18 | ChatGPT | Meminta bantuan memperbaiki path log hardcoded menggunakan environment variable dan pathlib serta melakukan pengujian portable logging. | Memberikan contoh implementasi, panduan pengujian custom path, pembuatan direktori, append log, default path, dan penanganan error. | ChatGPT membantu penyusunan kode, troubleshooting, dan draf dokumentasi. Kode diterapkan dan seluruh pengujian fungsional dijalankan oleh M Andra Putra Hendriyanto. Hasil dicatat berdasarkan output PowerShell aktual. |
| 2026-12-18 | Antigravity AI | Menjalankan validasi integrasi penuh `app/fixed_app.py` & `app/requirements.txt` pada virtual environment terisolasi, merapikan `AUDIT-TEMPLATE.md`, serta melengkapi `README.md` dan `JURNAL.md` Tugas 13 untuk M Gibran Khalilullah. | AI menguji `py_compile`, pemasangan `requests==2.34.2`, pengujian fail-fast env var kosong, pengujian dummy env + custom `LOG_PATH`, serta membersihkan duplikasi teks pada `AUDIT-TEMPLATE.md`. | AI menjalankan pengujian nyata di lingkungan lokal, menyimpan hasil aktual ke `bukti/hasil-uji-integrasi-gibran.txt`, dan memfinalisasi dokumentasi atas permintaan M Gibran Khalilullah tanpa menyalin kredensial contoh dari `bad_app.py`. Kebijakan tertulis Level 2 pada repository tidak diubah. |
