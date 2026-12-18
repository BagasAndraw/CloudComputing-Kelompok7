# Jurnal Proses — Tugas 12

## Kontribusi Brian Alfredo Adhita Putra — 103072400165

### Deployment ke PythonAnywhere
- Platform yang dipilih: PythonAnywhere Beginner (gratis, tidak memerlukan kartu kredit). Render ditinggalkan karena meminta metode pembayaran saat pendaftaran.
- Akun dibuat di pythonanywhere.com dengan username `Bri`. Web app Flask dibuat melalui tab Web → Add new web app → Flask → Python 3.10.
- File `flask_app.py` default diganti dengan isi `app.py` dari repository menggunakan perintah curl di Bash console PythonAnywhere:
  `curl -o /home/Bri/mysite/flask_app.py "https://raw.githubusercontent.com/BagasAndraw/CloudComputing-Kelompok7/main/tugas-12-implementasi-paas/app/app.py"`
- Setelah reload dari tab Web, aplikasi live dan dapat diakses publik.
- Hasil pengujian:
  - `https://bri.pythonanywhere.com/` → menampilkan `Aplikasi FoodGo - Kelompok 7` dan waktu server
  - `https://bri.pythonanywhere.com/health` → mengembalikan `{"status":"ok","timestamp":"2026-12-17 23:17:12"}`
- Screenshot disimpan di [`bukti/03-paas-root.png`](bukti/03-paas-root.png) dan [`bukti/04-paas-health.png`](bukti/04-paas-health.png).

## Kontribusi Aria Restu Pambudi — 103072400168

### Platform PaaS dipilih

- Pilihan awal: Render Web Service pada paket Free karena dokumentasi resminya menyediakan web service gratis dan tutorial deploy menyebut tidak memerlukan pembayaran. Pemilihan ini tetap bergantung pada dashboard akun; jika dashboard meminta metode pembayaran atau upgrade, deployment tidak dilanjutkan dan kelompok perlu mempertimbangkan PythonAnywhere sesuai batas free tier-nya.
- Konfigurasi yang disiapkan: root directory `tugas-12-implementasi-paas/app`, build command `pip install -r requirements.txt`, serta start command `gunicorn app:app --bind 0.0.0.0:$PORT`.
- Tahap konfigurasi dashboard: belum dilakukan. Login, koneksi Git provider, pembuatan service, pemilihan paket, dan deployment menunggu tindakan manual Aria.

### Pemeriksaan dan implementasi

- Membaca README dan JURNAL Tugas 12, rubrik, instruksi repository, serta memeriksa skeleton dan riwayat Git. Branch aktif `main`; working tree bersih sebelum perubahan. Commit yang sudah ada untuk folder tugas berasal dari starter repository, sehingga tidak digunakan untuk mengklaim kontribusi Aria.
- Skeleton sudah menggunakan Flask dan menyediakan `requirements.txt` berisi Flask dan Gunicorn. Mengisi nama kelompok, halaman `/` dengan waktu server, JSON `/health`, dan dukungan port melalui `PORT` (default 5000) serta host `0.0.0.0`.
- AI/Codex digunakan untuk membantu membaca instruksi, implementasi, pengujian, dan dokumentasi berdasarkan klarifikasi lisan dosen. Kebijakan tertulis repository tidak diubah.

### Pengujian lokal

- Lingkungan: Windows 11, Python 3.13.15; Docker 29.10.2 dan Docker Compose v5.8.1 tersedia. Virtual environment `app/venv` dibuat (diabaikan Git) dan `pip install -r requirements.txt` memasang Flask 3.0.3 serta Gunicorn 22.0.0.
- Perintah `python -m py_compile app.py` selesai tanpa error.
- Menjalankan `python app.py` dengan default `PORT` membuka `0.0.0.0:5000`; GET `/` dan `/health` mengembalikan HTTP 200. Halaman memuat `Kelompok 7` dan timestamp; health memberikan `status: ok` dan timestamp.
- Mengatur `$env:PORT='5055'` lalu menjalankan app membuka `0.0.0.0:5055`; kedua endpoint kembali memberikan HTTP 200 dan JSON health berstatus `ok`.
- Uji native `gunicorn.exe` pada Windows gagal dengan `ModuleNotFoundError: No module named 'fcntl'`, karena Gunicorn memerlukan lingkungan Unix. Untuk menguji kondisi deployment, dijalankan kontainer Linux sementara `python:3.13-slim`, dependency yang sama dipasang, lalu Gunicorn dimulai pada `0.0.0.0:8000`. Log menunjukkan Gunicorn 22.0.0 dan worker berjalan; `/` menghasilkan HTTP 200 dengan `Server: gunicorn` dan `/health` mengembalikan `status: ok`.
- Percobaan instalasi pertama dari sandbox gagal mengakses PyPI; instalasi diulang dengan izin jaringan dan berhasil. Docker Desktop hanya digunakan untuk uji sementara Gunicorn Linux; service PaaS belum dibuat.

### Kendala saat deploy

- Deployment belum dicoba, sehingga belum ada error build/start maupun penyelesaian dashboard yang dapat dicatat.
- Tidak ada masalah pada aplikasi Flask lokal. Kendala native Gunicorn di Windows diatasi dengan menjalankan uji Gunicorn di kontainer Linux.

### Link aplikasi aktif

- Belum tersedia. URL publik hanya akan dicatat setelah deployment manual berhasil dan endpoint diuji.

## Kontribusi Bagas Dwi Andra — 103072400144

### Pengujian lokal aplikasi Flask

- Lingkungan: Windows, Python 3.10.6 (`python --version`). Perintah `python3` tidak tersedia pada terminal Windows ini, jadi virtual environment dibuat dengan `python -m venv venv` dan dependency dipasang dari `requirements.txt` menggunakan pip di dalam `app/venv`.
- Aplikasi dijalankan dengan `python app.py`; Flask mendengarkan pada `0.0.0.0:5000`.
- `GET /` melalui `http://localhost:5000/` menghasilkan HTTP 200 dan body `Aplikasi FoodGo - Kelompok 7<br>Waktu server: 2026-12-18 11:10:28`.
- `GET /health` melalui `http://localhost:5000/health` menghasilkan HTTP 200 dan JSON `{"status":"ok","timestamp":"2026-12-18 11:10:54"}`.
- Bukti terminal disimpan sebagai [`bukti/01-local-run.png`](bukti/01-local-run.png) dan [`bukti/02-endpoint-health.png`](bukti/02-endpoint-health.png).
- Kendala: alias `python3` tidak tersedia di Windows, jadi digunakan `python` versi 3.10.6 sesuai cara Windows di README. Perintah membuka URL melalui shell ditolak oleh kebijakan eksekusi lokal; kedua URL tetap diuji dengan `Invoke-WebRequest` dan memberi HTTP 200. Tidak ada kendala pada aplikasi atau instalasi dependency.

## Kontribusi M Andra Putra Hendriyanto (103072400138) — 2026-12-18

### Validasi Deployment PaaS

- Melakukan pengujian aplikasi FoodGo melalui URL publik PythonAnywhere.
- Menguji halaman utama dan endpoint /health menggunakan PowerShell.
- Halaman utama berhasil merespons dengan HTTP 200.
- Endpoint /health berhasil merespons dengan HTTP 200 dan status ok.
- Meninjau keterbatasan PythonAnywhere Beginner serta kelayakannya untuk demonstrasi aplikasi FoodGo.
- Tidak melakukan deployment ulang maupun perubahan source code.

### Bukti Pengujian

- [Validasi endpoint publik](bukti/05-validasi-publik.png)

### Kesimpulan

Aplikasi dapat diakses melalui jaringan publik pada saat pengujian. Pengujian ini berfokus pada ketersediaan dan validasi fungsi aplikasi, bukan pengukuran performa atau skalabilitas.

## Audit Integrasi & Verifikasi Live — M Gibran Khalilullah (103072430014), 2026-12-18
- Menjalankan `python -m py_compile app/app.py` (Python 3.12.10): **PASS** (exit code 0).
- Menjalankan verifikasi HTTP langsung terhadap URL publik PythonAnywhere (`Invoke-WebRequest`) pada 2026-12-18 08:10:06 WIB:
  - `https://bri.pythonanywhere.com/` → **HTTP 200** (`Aplikasi FoodGo - Kelompok 7<br>Waktu server: 2026-12-18 08:10:06`).
  - `https://bri.pythonanywhere.com/health` → **HTTP 200** (`{"status":"ok","timestamp":"2026-12-18 08:10:06"}`).
- Memverifikasi kelengkapan 5 screenshot bukti di `bukti/` (`01-local-run.png` s.d. `05-validasi-publik.png`), memperbarui tabel kontribusi, serta menambahkan bagian audit integrasi & rubrik pada `README.md` tanpa mengubah bagian anggota sebelumnya.

### Log Penggunaan AI

| 2026-12-18 | ChatGPT | Tanya cara deploy Flask ke PythonAnywhere tanpa kartu kredit. | Buat akun Beginner, ganti isi flask_app.py dengan kode sendiri, reload dari tab Web. | Langkah diikuti manual. Perintah curl dijalankan sendiri di Bash console PythonAnywhere. |

Klarifikasi dosen yang diterima Aria mengizinkan penggunaan AI secara bebas untuk tugas ini. Kebijakan tertulis pada README dan RUBRIK tidak diubah.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan bantuan | Penerapan |
|---|---|---|---|---|
| 2026-12-17 | Codex | Membaca instruksi Tugas 12, mengimplementasikan aplikasi Flask, menyiapkan dokumentasi PaaS vs IaaS, dan menguji aplikasi. | Membantu memeriksa struktur repository, mengisi endpoint Flask, merancang konfigurasi Render, serta menyusun daftar pengujian dan dokumentasi. | Kode dan dokumentasi diterapkan pada file lingkup Tugas 12; klaim hasil deployment dan hasil pengujian hanya akan ditambahkan setelah benar-benar dilakukan. |
| 2026-12-18 | Codex | Menjalankan pengujian lokal Flask Bagas, mencatat hasil endpoint `/` dan `/health`, serta mendokumentasikannya. | Membantu menjalankan environment lokal, memeriksa status HTTP dan response aktual, serta menyimpan bukti terminal. | Virtual environment dan dependency dipasang di Windows dengan Python 3.10.6; hasil jurnal dan screenshot mengikuti output aktual. |
| 2026-12-18 | Antigravity AI | Memverifikasi `app/app.py`, menguji langsung endpoint live PythonAnywhere (`/` & `/health`), serta menambahkan audit integrasi & rubrik pada `README.md` dan `JURNAL.md` Tugas 12 untuk M Gibran Khalilullah. | AI menjalankan `py_compile`, memeriksa HTTP 200 dari `https://bri.pythonanywhere.com/` dan `/health`, serta merangkum kelengkapan 5 bukti di folder `bukti/`. | AI menjalankan verifikasi nyata di lingkungan lokal dan menambahkan catatan audit integrasi pada `README.md` serta `JURNAL.md` atas permintaan M Gibran Khalilullah tanpa mengubah bagian anggota lain. Kebijakan tertulis Level 2 pada repository tidak diubah. |
| 2026-12-18 | ChatGPT | Meminta bantuan validasi endpoint publik, analisis keterbatasan PythonAnywhere Beginner, dan penyelesaian dokumentasi Tugas 12. | Memberikan panduan pengujian HTTP melalui PowerShell, penjelasan keterbatasan PaaS, dan draf dokumentasi hasil pengujian. | Pengujian dan pengambilan screenshot dilakukan oleh M Andra Putra Hendriyanto. Dokumentasi dilengkapi berdasarkan hasil pengujian yang tercatat pada JURNAL.md. |
