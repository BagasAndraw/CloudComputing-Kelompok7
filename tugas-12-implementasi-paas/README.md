# Tugas 12 (Pekan 12) — Implementasi PaaS

**Materi terkait:** Platform as a Service (PaaS).

## Studi Kasus

Pengembang FoodGo ingin fokus menulis **kode aplikasi Python** tanpa mau mengurus sistem operasi server, *patching* keamanan, atau konfigurasi web server — inilah nilai jual utama PaaS dibanding IaaS (Tugas 11).

## Catatan Biaya (Baca Sebelum Mulai)

Berbeda dari tugas lain di repo ini, tugas ini **memang perlu mendaftar akun** di penyedia PaaS — tapi tetap **gratis, tanpa tagihan**, selama kalian pakai tingkatan *free tier* dan tidak memasukkan data kartu pembayaran ke fitur berbayar. Rekomendasi platform yang **tidak meminta kartu kredit sama sekali** untuk tier gratis:

- **[Render](https://render.com/)** — free tier "Web Service", cukup daftar pakai akun GitHub, tidak perlu kartu kredit.
- **[PythonAnywhere](https://www.pythonanywhere.com/)** — free tier "Beginner", tidak perlu kartu kredit.

Jika kelompok kalian ingin coba platform lain (Railway, Fly.io, dll.) yang mungkin meminta verifikasi kartu, itu **pilihan opsional dan risiko kalian sendiri** — pastikan paham batas *free tier*-nya dan set budget alert, jangan sampai tertagih. Dosen **tidak mewajibkan** platform yang meminta kartu kredit.

## Tugas Kelompok

1. Gunakan skeleton aplikasi web sederhana di `app/app.py` (Flask) — lengkapi TODO agar aplikasi menampilkan info dasar (mis. nama kelompok, waktu server, dan endpoint `/health`).
2. **Uji lokal dulu** sebelum deploy:
   ```bash
   cd app
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python3 app.py
   # buka http://localhost:5000
   ```
3. Deploy ke platform PaaS pilihan kalian (ikuti tutorial resmi platform tsb — umumnya: hubungkan repo GitHub kalian, platform otomatis build & jalankan tanpa kalian mengatur OS/web server).
4. Catat **link aplikasi yang aktif** (URL publik) di `README.md`.
5. Tulis analisis: apa saja yang **tidak perlu kalian urus sendiri** dibanding jika ini dideploy manual sebagai IaaS di Tugas 11 (mis. OS patching, instalasi web server, konfigurasi port, TLS/HTTPS otomatis).

## Analisis yang Wajib Ditulis di `README.md`

1. Link aplikasi yang aktif + screenshot aplikasi diakses dari browser.
2. Tabel perbandingan **tanggung jawab kalian vs tanggung jawab platform** (kaitkan ke *Shared Responsibility* yang akan dibahas lebih dalam di Tugas 14).
3. Apa yang terjadi jika aplikasi kalian butuh **library sistem operasi khusus** yang tidak didukung platform PaaS (mis. driver khusus) — jelaskan kapan justru IaaS/kontainer custom (Tugas 11) lebih tepat dibanding PaaS.

## Struktur Submission

```
tugas-12-implementasi-paas/
├── README.md      # Link aplikasi aktif + analisis
├── JURNAL.md       # Kendala saat deploy (error build, dsb)
├── app/
│   ├── app.py
│   └── requirements.txt
└── bukti/          # Screenshot aplikasi live + dashboard platform PaaS
```

## Rubrik Penilaian (Tugas 12)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Aplikasi berhasil di-deploy & aktif | 40% | Link diakses dosen/asisten dan benar-benar berfungsi saat penilaian |
| Analisis tanggung jawab PaaS vs IaaS | 30% | Perbandingan konkret, bukan definisi umum |
| Bukti proses deploy | 15% | Screenshot dashboard platform, log build |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI langkah umum deploy ke platform PaaS untuk orientasi awal; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py` atau menuliskan analisis akhir tanggung jawab PaaS vs IaaS. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena hasil akhirnya adalah link publik yang bisa dicek langsung, dosen/asisten akan mengakses aplikasi kalian **secara langsung saat penilaian** — pastikan tetap aktif (tidak di-sleep karena tidak dipakai lama, atau kalian tahu cara membangunkannya) sampai jadwal penilaian selesai.
- `JURNAL.md` wajib mencatat langkah konfigurasi apa saja yang dilakukan di dashboard platform (bukan cuma "klik deploy") beserta screenshot tiap langkah penting di `bukti/`.

## Implementasi Aria — FoodGo PaaS

### Aplikasi dan pengujian lokal

Aplikasi Flask menampilkan identitas kelompok dan waktu server pada `/`. Endpoint `/health` mengembalikan JSON berisi status dan timestamp. Port dapat diatur melalui environment variable `PORT` (default `5000`), dan server pengembangan mendengarkan pada `0.0.0.0`.

Jalankan dari PowerShell:

```powershell
cd tugas-12-implementasi-paas/app
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Buka `http://localhost:5000/` dan `http://localhost:5000/health`. Untuk menguji port yang berbeda, set `$env:PORT='5050'` sebelum menjalankan `python app.py`, lalu akses `http://localhost:5050/`.

Pada pengujian lokal Aria (17 Desember 2026, Python 3.13.15), kedua endpoint merespons HTTP 200 pada port default 5000 dan port uji 5055; `/` menampilkan `Kelompok 7`, dan `/health` memberikan `status: ok`. `py_compile` juga selesai tanpa error. Gunicorn tidak dapat dijalankan native pada Windows karena dependensi Unix `fcntl`; Gunicorn 22.0.0 berhasil diuji di kontainer Linux sementara, dan kedua endpoint merespons melalui Gunicorn. Deployment PaaS belum dilakukan.

### Persiapan deployment Render

Pilihan awal adalah Render Web Service pada paket Free, selama dashboard mengizinkan pembuatan layanan tanpa metode pembayaran. Dokumentasi Render saat ini menjelaskan deploy gratis melalui Web Service. Layanan Free dapat tidur setelah 15 menit tanpa trafik, membutuhkan waktu untuk bangun, memakai filesystem sementara, dan memiliki batas penggunaan bulanan; karena itu cocok untuk demo kelas, bukan layanan produksi. [Panduan deploy Render](https://render.com/docs/your-first-deploy), [batas free instance](https://render.com/docs/free).

Konfigurasi untuk repository ini:

| Pengaturan Render | Nilai |
|---|---|
| Service type | Web Service |
| Branch | `main` |
| Root Directory | `tugas-12-implementasi-paas/app` |
| Runtime | Python 3 |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app --bind 0.0.0.0:$PORT` |
| Instance type | Free |

Dashboard belum dikonfigurasi dan deployment belum dijalankan. **Aplikasi sudah live** (deploy oleh Brian, 18 Desember 2026) menggunakan PythonAnywhere Beginner (gratis, tanpa kartu kredit). File `flask_app.py` diisi dengan `app.py` dari repository melalui Bash console, lalu direload dari tab Web.

- URL: **https://bri.pythonanywhere.com/**
- Health: **https://bri.pythonanywhere.com/health**

### Pembagian tanggung jawab PaaS dan IaaS

| Area | PaaS pada aplikasi FoodGo | IaaS seperti implementasi Tugas 11 |
|---|---|---|
| Kode dan dependency Python | Developer menulis Flask dan mencantumkan Flask/Gunicorn di `requirements.txt`; platform memasang dependency saat build. | Developer menulis aplikasi dan memasang Python serta dependency di VM/container. |
| Sistem operasi | Provider mengelola OS host, patching, dan runtime platform. Developer tetap menjaga kode dan dependency aplikasi. | Developer mengelola konfigurasi OS guest, update keamanan, paket sistem, dan proses backup sesuai rancangan. Pada Tugas 11, Dockerfile memilih Ubuntu dan `provision.sh` memasang cron/rsync serta menyiapkan backup. |
| Web server dan jaringan aplikasi | Developer memberi start command dan aplikasi mendengarkan port yang disediakan; platform menangani routing publik dan TLS yang ditawarkan servicenya. | Developer memasang/mengonfigurasi web server atau reverse proxy, port, firewall, dan sertifikat TLS. |
| Operasi dan data | Developer memantau log aplikasi, mengamankan kode/config, serta memilih penyimpanan yang sesuai; perilaku restart, sleep, dan persistence bergantung pada paket platform. | Developer merancang proses start, monitoring, penyimpanan, backup, dan pemulihan di VM/container. |

PaaS mengurangi pekerjaan operasional server tetapi tidak menghilangkan tanggung jawab developer atas bug, validasi input, dependency, rahasia konfigurasi, dan data. Untuk demo FoodGo ini, Flask stateless yang hanya menampilkan teks dan health status sesuai dengan model tersebut.

### Batasan library sistem dan pilihan IaaS

PaaS Python standar membatasi kontrol atas paket OS, kernel, driver perangkat, serta konfigurasi host. Jika FoodGo membutuhkan driver perangkat tertentu atau library native yang tidak tersedia di image/runtime platform, instalasi bisa gagal atau tidak dapat dipertahankan setelah build. Pilih IaaS atau PaaS yang mendukung custom container ketika kebutuhan itu mengharuskan paket OS khusus, kontrol versi sistem, konfigurasi jaringan yang lebih rinci, atau akses perangkat. IaaS memberi kontrol lebih besar tetapi tim kembali bertanggung jawab atas patching, proses server, pemantauan, dan backup—seperti yang terlihat pada otomasi container Tugas 11.

## Analisis Kelayakan PaaS — M Andra Putra Hendriyanto

### Keterbatasan PythonAnywhere Beginner

- Jumlah web worker terbatas.
- Kapasitas penyimpanan terbatas.
- Akses keluar menuju layanan eksternal dibatasi.
- Masa aktif aplikasi gratis perlu diperhatikan.

### Kelayakan untuk FoodGo

Paket PythonAnywhere Beginner sesuai untuk demonstrasi aplikasi FoodGo karena menyediakan lingkungan untuk menjalankan aplikasi Flask tanpa perlu mengelola server, sistem operasi, dan konfigurasi infrastruktur secara langsung.

Namun, paket gratis kurang sesuai untuk FoodGo berskala produksi karena beberapa keterbatasan:

- **Kapasitas pemrosesan:** Jumlah web worker yang terbatas dapat menjadi kendala ketika jumlah pengguna meningkat.
- **Penyimpanan:** Kapasitas penyimpanan terbatas dapat menghambat pertumbuhan data aplikasi.
- **Integrasi eksternal:** Pembatasan koneksi keluar dapat memengaruhi integrasi dengan layanan pembayaran, peta, dan notifikasi.
- **Ketersediaan layanan:** Masa aktif aplikasi gratis perlu diperhatikan untuk menjaga keberlangsungan layanan.

**Kesimpulan:** PythonAnywhere Beginner cocok untuk prototipe dan demonstrasi FoodGo. Untuk penggunaan produksi, diperlukan platform dengan kapasitas, skalabilitas, dan ketersediaan yang sesuai dengan kebutuhan operasional.

### Validasi Endpoint Publik

Validasi dilakukan pada 18 Desember 2026 menggunakan PowerShell untuk memastikan aplikasi FoodGo dapat diakses melalui jaringan publik.

| Endpoint | HTTP Status | Hasil |
|---|---|---|
| [Halaman utama](https://bri.pythonanywhere.com/) | 200 OK | Aplikasi FoodGo berhasil diakses. |
| [Health Check](https://bri.pythonanywhere.com/health) | 200 OK | Endpoint mengembalikan status `ok`. |

**Bukti pengujian:** [Validasi endpoint publik](bukti/05-validasi-publik.png).

Hasil pengujian menunjukkan bahwa deployment berhasil dan aplikasi dapat diakses secara publik pada saat pengujian. Pengujian ini tidak mengukur performa, kapasitas pengguna simultan, atau skalabilitas aplikasi.

### Referensi

- https://help.pythonanywhere.com/pages/FreeAccountsFeatures/
- https://www.pythonanywhere.com/pricing/

### Kontribusi

| Nama | NIM | Kontribusi |
|---|---|---|
| Aria Restu Pambudi | 103072400168 | Implementasi aplikasi Flask, pengujian lokal, persiapan konfigurasi PaaS, dan dokumentasi perbandingan PaaS dengan IaaS. |
| Brian Alfredo Adhita Putra | 103072400165 | Deploy aplikasi ke PythonAnywhere, verifikasi endpoint `/` dan `/health` live di `https://bri.pythonanywhere.com`, dan dokumentasi hasil deployment. |
| Bagas Dwi Andra | 103072400144 | Pengujian lokal aplikasi Flask, verifikasi endpoint `/` dan `/health`, dan dokumentasi hasil. |
| M Andra Putra Hendriyanto | 103072400138 | Validasi endpoint publik dan analisis kelayakan serta keterbatasan PaaS. |
| M Gibran Khalilullah | 103072430014 | Integrasi akhir, validasi `py_compile app/app.py`, verifikasi live HTTP 200 pada endpoint publik PythonAnywhere (`/` & `/health`), serta audit rubrik Tugas 12. |

### Status bukti

Folder `bukti/` berisi screenshot lokal (Bagas), deployment live (Brian), dan validasi publik (M Andra):
- [`bukti/01-local-run.png`](bukti/01-local-run.png) & [`bukti/02-endpoint-health.png`](bukti/02-endpoint-health.png) — pengujian lokal Flask
- [`bukti/03-paas-root.png`](bukti/03-paas-root.png) — halaman `/` live di `https://bri.pythonanywhere.com`
- [`bukti/04-paas-health.png`](bukti/04-paas-health.png) — endpoint `/health` mengembalikan `{"status":"ok","timestamp":"2026-12-17 23:17:12"}`
- [`bukti/05-validasi-publik.png`](bukti/05-validasi-publik.png) — validasi endpoint publik oleh M Andra

## Audit Integrasi & Verifikasi Live Akhir — M Gibran Khalilullah (103072430014)

- **Validasi kode:** `python -m py_compile app/app.py` (Python 3.12.10) lulus tanpa error (exit code 0).
- **Verifikasi live aktual (2026-12-18 08:10:06 WIB):**
  - `GET https://bri.pythonanywhere.com/` → **HTTP 200** (`Aplikasi FoodGo - Kelompok 7<br>Waktu server: 2026-12-18 08:10:06`).
  - `GET https://bri.pythonanywhere.com/health` → **HTTP 200** (`{"status":"ok","timestamp":"2026-12-18 08:10:06"}`).
- **Kesesuaian rubrik:** Aplikasi aktif di URL publik gratis tanpa kartu kredit (40%), perbandingan tanggung jawab PaaS vs IaaS serta batasan library OS (30%), bukti lokal & deployment live di `bukti/` (15%), serta catatan proses di `JURNAL.md` (15%) seluruhnya terpenuhi. *(Catatan: dua baris placeholder di subbagian M Andra dibiarkan apa adanya agar tidak menimpa tulisan anggota lain.)*
