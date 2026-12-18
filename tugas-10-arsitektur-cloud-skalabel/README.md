# Tugas 10 (Pekan 10) — Arsitektur Cloud yang Skalabel

**Materi terkait:** Workload Distribution, Resource Pooling, Dynamic/Horizontal/Vertical Scalability, Load Balancing.

## Studi Kasus

Situs web tiket konser "TicketGo" **mogok total** karena tidak mampu menangani lonjakan **1 juta pengguna dalam 1 menit** saat penjualan tiket dibuka (fenomena *thundering herd*). Server tunggal mereka kehabisan koneksi dan CPU 100% dalam hitungan detik.

## Tugas Kelompok

Simulasikan (di laptop, memakai Docker Compose) sebuah arsitektur dengan **Load Balancer** di depan **beberapa instance aplikasi identik**, lalu buktikan dengan load test sederhana bahwa distribusi beban benar-benar terjadi.

### Yang Sudah Disediakan

- `app/app.py` — skeleton server HTTP super sederhana yang mengembalikan ID instance-nya sendiri (supaya kalian bisa melihat request mana ditangani instance mana).
- `nginx/nginx.conf` — skeleton konfigurasi Nginx sebagai Load Balancer, dengan 3 backend (`app1`, `app2`, `app3`).
- `docker-compose.yml` — skeleton yang menjalankan 3 instance `app` + 1 `nginx` sebagai LB.
- `load_test.py` — skeleton script pengirim request konkuren untuk menguji distribusi beban.

### Langkah Kerja

1. Lengkapi `# TODO` di `app/app.py` (kembalikan `INSTANCE_ID` dari environment variable di response).
2. Lengkapi `# TODO` di `nginx/nginx.conf` (buat `upstream` block berisi 3 backend, gunakan di `proxy_pass`).
3. Jalankan:
   ```bash
   docker compose up --build
   ```
4. Lengkapi `load_test.py` untuk mengirim **N request konkuren** (mis. 300 request, 30 thread) ke `http://localhost:8080/`, lalu hitung berapa kali masing-masing instance (`app1`/`app2`/`app3`) menangani request — buktikan beban **terdistribusi**, bukan selalu ke satu instance saja.
5. **Simulasikan scale-up manual**: tambah 1 instance lagi (`app4`) di `docker-compose.yml` + `nginx.conf`, restart, ulangi load test, bandingkan distribusi beban.
6. **Simulasikan Vertical Scaling** untuk perbandingan: jalankan **1 instance saja** tapi beri batas resource lebih besar (`docker run --cpus=2 --memory=1g ...` atau field `deploy.resources` di compose), lakukan load test yang sama, catat latensi/kegagalan dibanding skenario horizontal 3 instance.

## Analisis yang Wajib Ditulis di `README.md`

1. Bukti distribusi beban (angka request per instance) dari load test horizontal.
2. Perbandingan hasil **Horizontal Scaling (3-4 instance kecil)** vs **Vertical Scaling (1 instance besar)** — mana yang lebih tangguh untuk skenario *thundering herd* seperti TicketGo, dan kenapa.
3. Jelaskan **keterbatasan simulasi ini** dibanding *auto-scaling* cloud sungguhan (mis. AWS Auto Scaling Group): di sini kalian menambah instance **manual**, sedangkan cloud asli menambah/mengurangi instance **otomatis berdasarkan metrik** (CPU, jumlah request) tanpa campur tangan manusia. Jelaskan komponen apa yang dibutuhkan agar proses manual kalian bisa jadi otomatis (mis. metric collector + auto-scaler + health check).

## Struktur Submission

```
tugas-10-arsitektur-cloud-skalabel/
├── README.md
├── JURNAL.md
├── docker-compose.yml
├── app/
│   └── app.py
├── nginx/
│   └── nginx.conf
├── load_test.py
└── bukti/          # Output load test (horizontal vs vertical), screenshot docker compose ps
```

## Rubrik Penilaian (Tugas 10)

| Komponen | Bobot | Kriteria |
|---|---|---|
| LB & multi-instance berjalan | 30% | Nginx berhasil mendistribusikan request ke ≥3 instance berbeda |
| Load test & bukti distribusi | 25% | Angka konkret request per instance, bukan klaim tanpa data |
| Analisis Horizontal vs Vertical | 25% | Perbandingan berbasis hasil eksperimen sendiri, bukan teori generik |
| Analisis keterbatasan vs auto-scaling nyata | 10% | Paham perbedaan simulasi manual vs mekanisme otomatis di cloud asli |
| Proses & kontribusi kelompok | 10% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya konsep umum load balancing ke AI; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py`, `nginx/nginx.conf`, atau `load_test.py`. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib mencatat apa yang terjadi jika satu instance `app` dimatikan saat load test berjalan (jalankan skenario ini dan catat hasilnya, jangan cuma diklaim tanpa data).

## Kontribusi Aria

| Nama | NIM | Kontribusi |
|---|---|---|
| Aria Restu Pambudi | 103072400168 | Implementasi response ID instance, upstream Nginx tiga backend, load test konkuren, dan pengujian baseline serta saat app2 dihentikan. |
| Bagas Dwi Andra | 103072400144 | Menambahkan app4 ke konfigurasi Compose dan Nginx, menguji scale-up empat instance dan vertical scaling satu instance, serta menganalisis hasil dan keterbatasan simulasi. |
| Brian Alfredo Adhita Putra | 103072400165 | Merangkum bukti distribusi beban dari seluruh skenario load test horizontal ke dalam tabel perbandingan. |
| M Andra Putra Hendriyanto | 103072400138 | Menganalisis perbandingan Horizontal Scaling dan Vertical Scaling berdasarkan hasil load test, distribusi beban, ketahanan terhadap kegagalan, dan kesesuaian untuk TicketGo. |

## Bukti Distribusi Beban Horizontal (Brian)

Tabel berikut merangkum distribusi request per instance dari seluruh skenario load test horizontal yang dijalankan pada pengujian tugas ini. Semua skenario menggunakan 300 request dengan concurrency 30.

| Skenario | app1 | app2 | app3 | app4 | Berhasil | Gagal | Durasi |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline 3 instance (Aria) | 100 | 100 | 100 | — | 300 | 0 | 1,09 s |
| app2 dihentikan (Aria) | 130 | 0 | 130 | — | 260 | 40 | 24,80 s |
| Pemulihan setelah app2 kembali (Aria) | 102 | 96 | 102 | — | 300 | 0 | 0,94 s |
| Scale-up 4 instance (Bagas) | 75 | 75 | 75 | 75 | 300 | 0 | 0,92 s |

Dari tabel ini terlihat bahwa pada kondisi normal beban terbagi merata antar instance. Ketika app2 dihentikan, Nginx masih melayani request melalui instance yang tersisa, tetapi 40 request gagal karena konfigurasi upstream belum memakai opsi toleransi kegagalan seperti `max_fails` atau `fail_timeout`. Setelah app2 kembali aktif, distribusi merata kembali. Penambahan instance keempat mengurangi beban per instance dari 100 menjadi 75 request tanpa kegagalan.

## Hasil dan Analisis Scale-up (Bagas)

Load test menggunakan 300 request dan concurrency 30. Pada baseline horizontal
tiga instance, hasil Aria adalah 300 request berhasil dalam 1,09 detik,
terdistribusi 100 request per instance. Setelah menambahkan app4, pengujian
mencatat 300 request berhasil tanpa kegagalan dalam 0,92 detik: app1, app2,
app3, dan app4 masing-masing menerima 75 request.

Untuk vertical scaling, stack Compose dihentikan lalu satu container aplikasi
dijalankan dengan batas 2 CPU dan memori 1 GB. Dengan load test yang sama,
Pada satu eksekusi lokal awal, app1 menangani 300 request, semuanya berhasil,
dalam 0,86 detik. Pengujian ulang Bagas yang dibuktikan screenshot
`bukti/06-vertical-one-instance.png` selesai dalam 1,97 detik dengan hasil yang
sama: 300 berhasil, 0 gagal, seluruhnya oleh app1. Variasi durasi antara dua
run vertical (0,86 dan 1,97 detik) menunjukkan pengukuran lokal ini bervariasi;
hasilnya tidak membuktikan bahwa satu instance lebih tangguh atau lebih cepat
secara umum. Baseline tiga instance Aria tercatat 1,09 detik dan horizontal
empat instance Bagas 0,92 detik, tetapi perbandingan tersebut hanya beberapa
run pada laptop yang sama. Aplikasi hanya memberi jeda tetap 50 ms per request.
Simulasi ini tidak memodelkan beban CPU berat, jutaan pengguna, atau kapasitas
cloud produksi.

Horizontal scaling membagi request ke beberapa instance dan memberi ruang
untuk redundansi, tetapi hasil saat app2 dihentikan sebelumnya menunjukkan
konfigurasi Nginx ini masih menghasilkan 40 request gagal dari 300. Vertical
scaling memberi resource lebih besar pada satu instance, tetapi instance itu
tetap menjadi satu titik kegagalan dan memiliki batas kapasitas mesin.
Kesimpulan dari percobaan ini terbatas pada distribusi request dan durasi
simulasi lokal; ketahanan sebaiknya dinilai bersama perilaku saat instance
gagal, bukan hanya waktu satu load test.

Penambahan instance pada percobaan ini dilakukan manual. Agar proses serupa
berjalan otomatis di cloud diperlukan pengumpul metrik (misalnya CPU,
throughput, dan latensi), kebijakan ambang serta cooldown, health check untuk
memasukkan atau mengeluarkan instance yang sehat, dan pengelola kapasitas seperti
Auto Scaling Group yang dapat menambah atau mengurangi instance berdasarkan
kebijakan tersebut.

## Perbandingan Horizontal dan Vertical Scaling — M Andra Putra Hendriyanto

Berdasarkan hasil pengujian yang telah dilakukan oleh anggota kelompok, horizontal scaling dan vertical scaling memiliki karakteristik yang berbeda dalam menangani peningkatan jumlah request pada sistem TicketGo.

### Horizontal Scaling

- **Distribusi beban:** Pada pengujian tiga instance, sebanyak 300 request berhasil diproses dengan pembagian 100 request per instance dalam waktu 1,09 detik. Setelah penambahan app4, jumlah request yang ditangani setiap instance berkurang menjadi 75 request dengan durasi pengujian 0,92 detik.

- **Ketahanan terhadap kegagalan:** Ketika app2 dihentikan, app1 dan app3 masih mampu menangani 260 dari 300 request. Meskipun terdapat 40 request gagal atau sekitar 13,33%, sistem tidak mengalami kegagalan total. Hal ini menunjukkan manfaat penggunaan beberapa instance sebagai bentuk redundansi.

- **Fleksibilitas kapasitas:** Kapasitas sistem dapat ditingkatkan dengan menambah jumlah instance tanpa harus meningkatkan spesifikasi satu server secara terus-menerus.

### Vertical Scaling

- **Peningkatan sumber daya:** Pengujian dilakukan menggunakan satu instance dengan batas sumber daya 2 CPU dan memori 1 GiB. Seluruh 300 request berhasil diproses tanpa kegagalan pada kedua percobaan.

- **Variasi performa:** Percobaan pertama membutuhkan waktu 0,86 detik, sedangkan percobaan kedua membutuhkan waktu 1,97 detik. Perbedaan tersebut menunjukkan bahwa hasil pengujian lokal dapat bervariasi sehingga belum cukup untuk menyimpulkan bahwa vertical scaling selalu lebih cepat.

- **Ketergantungan terhadap satu instance:** Seluruh request ditangani oleh app1. Apabila instance tersebut mengalami kegagalan, tidak terdapat instance aplikasi lain yang dapat mengambil alih request pada konfigurasi yang diuji.

### Tabel Perbandingan

| Aspek | Horizontal Scaling | Vertical Scaling |
|---|---|---|
| Metode | Menambah jumlah instance | Menambah sumber daya satu instance |
| Distribusi beban | Terbagi ke beberapa instance | Terpusat pada satu instance |
| Durasi pengujian | 1,09 detik (3 instance) dan 0,92 detik (4 instance) | 0,86 detik dan 1,97 detik |
| Ketahanan terhadap kegagalan | Instance lain masih dapat melayani sebagian request | Bergantung pada satu instance |
| Batas kapasitas | Dapat ditingkatkan dengan menambah instance selama infrastruktur mendukung | Terbatas pada kapasitas maksimum mesin |
| Kompleksitas | Membutuhkan load balancer dan pengelolaan beberapa instance | Relatif lebih sederhana |
| Kesesuaian untuk TicketGo | Lebih sesuai untuk lonjakan trafik dan kebutuhan redundansi | Cocok untuk peningkatan kapasitas awal |

### Rekomendasi untuk TicketGo

Horizontal scaling lebih sesuai untuk dijadikan pendekatan utama dalam menghadapi fenomena thundering herd pada TicketGo. Alasannya adalah kemampuan mendistribusikan request ke beberapa instance sekaligus mengurangi ketergantungan terhadap satu instance aplikasi.

Meskipun vertical scaling menghasilkan durasi lebih rendah pada percobaan pertama, hasil tersebut tidak membuktikan bahwa metode tersebut lebih tangguh terhadap kegagalan.

Pengujian ketika app2 dihentikan menunjukkan bahwa dua instance lainnya masih mampu menangani sebagian besar request. Namun, adanya 40 request gagal menunjukkan bahwa mekanisme penanganan kegagalan masih perlu ditingkatkan agar distribusi beban tetap berjalan secara efektif.

Rekomendasi ini didasarkan pada fleksibilitas kapasitas, distribusi beban, dan potensi redundansi horizontal scaling. Pengujian masih terbatas pada 300 request dengan concurrency 30 dalam lingkungan lokal sehingga belum membuktikan kemampuan sistem menangani satu juta pengguna dalam satu menit.

---

## Audit Integrasi & Kesesuaian Rubrik — M Gibran Khalilullah (103072430014)

Pemeriksaan integrasi akhir terhadap seluruh artefak Tugas 10 dilakukan tanpa mengubah konfigurasi maupun analisis anggota sebelumnya:

- **Validasi kode & konfigurasi:** `python -m py_compile load_test.py` (Python 3.12.10) lulus tanpa error. Konfigurasi `docker-compose.yml` dan `nginx/nginx.conf` selaras dengan 4 instance backend (`app1`–`app4`).
- **Kelengkapan bukti eksperimen:** Seluruh bukti pengujian tersedia di folder `bukti/`, mencakup baseline 3 instance & kegagalan `app2` (Aria), horizontal 4 instance (`05-horizontal-4-instance.png`, `hasil-horizontal-4-instance.txt`) dan vertical 1 instance 2 CPU/1 GiB (`06-vertical-one-instance.png`, `hasil-vertical-one-instance.txt`) oleh Bagas.
- **Keselarasan analisis:** Tabel distribusi beban (Brian) dan perbandingan horizontal vs vertical scaling serta rekomendasi untuk skenario *thundering herd* TicketGo (M Andra) konsisten dengan angka pengujian aktual dan mencatat secara jujur batas simulasi lokal (300 request, concurrency 30, scale-up manual).
