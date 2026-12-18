# Tugas 3 (Pekan 3) — Efisiensi Proses & Kontainer

**Materi terkait:** Threading, Virtualization, Containers.

## Studi Kasus

Server FoodGo boros sumber daya karena setiap permintaan pesanan masuk diproses sebagai **proses baru yang berat** (mis. `fork()` proses OS penuh per request). Saat 100 pesanan masuk bersamaan, server kehabisan memori karena tiap proses membawa overhead-nya sendiri.

## Tugas Kelompok

1. Implementasikan **simulasi pesanan masuk** di Python (`src/order_simulator.py`) yang memproses banyak pesanan **secara konkuren memakai multithreading** (bukan multiprocessing, bukan sekuensial biasa).
2. Program harus mensimulasikan **race condition yang sengaja dibuat lalu diperbaiki** — buktikan pemahaman kalian tentang `Lock`/sinkronisasi dengan cara:
   - Jalankan dulu versi TANPA lock, tunjukkan hasil counter yang salah (screenshot/log).
   - Perbaiki dengan `threading.Lock()`, tunjukkan hasil counter yang benar.
   - Tulis perbandingan ini di `JURNAL.md`.
3. Paketkan program ke dalam **Docker container** (`Dockerfile disediakan skeleton-nya`, lengkapi agar image bisa di-build dan dijalankan).
4. Jalankan container di laptop, buktikan program tetap berjalan benar di dalam container (screenshot/video di `bukti/`).

## Skeleton yang Disediakan

- `src/order_simulator.py` — kerangka program dengan `# TODO` di bagian logika inti (worker function, penggunaan lock, agregasi hasil). **Kalian wajib mengisi bagian TODO sendiri** — ini bagian penilaian utama.
- `requirements.txt` — kosong/minimal (program ini sengaja hanya pakai standard library Python, tidak perlu dependency eksternal).
- `Dockerfile` — kerangka dengan beberapa baris `# TODO`, lengkapi agar image bisa di-build dan dijalankan.

## Cara Menjalankan (Setelah Skeleton Dilengkapi)

Tanpa Docker (langsung di laptop, untuk debugging cepat):
```bash
cd tugas-03-multithreading-container
python3 src/order_simulator.py
```

Dengan Docker (wajib untuk submission akhir):
```bash
cd tugas-03-multithreading-container
docker build -t foodgo-order-sim .
docker run --rm foodgo-order-sim
```

## Struktur Submission

```
tugas-03-multithreading-container/
├── README.md          # Analisis: race condition, perbaikan, kenapa threading (bukan multiprocessing/proses OS)
├── JURNAL.md           # Log sebelum/sesudah lock, error yang ditemui saat build Docker
├── Dockerfile
├── requirements.txt
├── src/
│   └── order_simulator.py
└── bukti/              # Screenshot/video: hasil counter salah (tanpa lock), hasil benar (dengan lock), container jalan
```

## Rubrik Penilaian (Tugas 3)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Implementasi multithreading benar | 30% | Worker benar-benar konkuren (bukan `time.sleep` yang menyamarkan sekuensial), pakai `threading` |
| Bukti race condition & perbaikan lock | 25% | Ada bukti nyata log/screenshot sebelum & sesudah, bukan cuma klaim di teks |
| Dockerfile & eksekusi container | 20% | Image ter-build, container jalan dan hasilkan output yang sama seperti tanpa Docker |
| Analisis (kenapa threading, bukan proses berat) | 15% | Mengaitkan balik ke masalah "server boros resource" di studi kasus |
| Proses & kontribusi kelompok | 10% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI soal opsi umum menangani race condition (mis. "apa saja cara sinkronisasi thread di Python"); **tidak boleh** meminta AI menuliskan isi bagian `# TODO` di `order_simulator.py`/`Dockerfile`. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Bagian `# TODO` di `order_simulator.py` dan `Dockerfile` sengaja dikosongkan — solusi yang identik persis antar kelompok (termasuk nama variabel, komentar) akan diperiksa lebih lanjut.
- `JURNAL.md` wajib menunjukkan bukti nyata percobaan **sebelum** (race condition muncul) dan **sesudah** (`Lock()` dipasang) — bukan cuma klaim tanpa data pembanding.

<br>
<br>

# JAWAB :

## 1. Implementasi Simulasi Pesanan Multithreading - Aria Restu Pambudi

Di program `src/order_simulator.py`, 100 pesanan dibagi ke 10 thread. Setiap
thread memproses bagiannya, lalu program menunggu sampai semua thread selesai.
Dengan cara ini, pesanan diproses bersama-sama tanpa membuat proses OS baru
untuk setiap pesanan.

Program juga membandingkan counter tanpa lock dan dengan lock. Tanpa lock,
beberapa thread bisa membaca nilai counter yang sama sebelum sempat
memperbaruinya. Akibatnya, ada penambahan yang hilang dan jumlah akhirnya bisa
kurang dari 100. Dengan `threading.Lock()`, hanya satu thread yang mengubah
counter pada satu waktu. Jalankan `python3 src/order_simulator.py` untuk melihat
perbandingannya.

## 2. Analisis Threading dan Lock - Brian Alfredo & Bagas Dwi Andra

### Thread dibandingkan proses OS

Threading sesuai untuk simulasi pesanan FoodGo karena beberapa pekerjaan dapat
berjalan konkuren di dalam satu proses. Thread berbagi ruang memori dan sumber
daya proses, sehingga membuat thread umumnya membutuhkan lebih sedikit memori
dan biaya pembuatan daripada menjalankan proses OS baru untuk setiap pesanan.
Jika server melakukan `fork()` untuk setiap request, setiap proses perlu
dikelola sistem operasi dan membawa ruang alamat serta sumber dayanya sendiri;
ketika banyak pesanan datang bersamaan, overhead proses-proses tersebut dapat
membuat penggunaan memori membengkak. Thread mengurangi overhead itu, tetapi
karena berbagi memori, akses ke data bersama seperti counter harus disinkronkan.
Threading juga tidak otomatis mempercepat pekerjaan yang murni CPU-bound di
Python; pada contoh ini manfaat utamanya adalah pemrosesan konkuren dengan
biaya sumber daya lebih rendah daripada satu proses per pesanan.

### Perbandingan counter

Dalam pengujian tanpa Lock, counter akhir tercatat **92, 87, 86, 98, dan 87
dari 100 pesanan** pada lima percobaan. Pengujian dengan Lock menghasilkan
**100 dari 100 pesanan**. Nilai tanpa Lock berubah-ubah karena urutan
penjadwalan thread tidak sama pada setiap eksekusi. Beberapa thread dapat
membaca nilai counter yang sama, lalu masing-masing menulis hasil kenaikan;
penulisan yang datang belakangan menimpa kenaikan thread lain (*lost update*).

### Cara kerja Lock

`threading.Lock()` melindungi bagian kritis yang membaca dan menaikkan counter.
Saat sebuah thread berada di dalam `with lock:`, thread lain yang hendak
memasuki bagian yang sama harus menunggu sampai Lock dilepas. Dengan begitu,
setiap kenaikan berjalan bergantian dan tidak menimpa kenaikan thread lain.
Akibatnya counter mencapai jumlah target 100. Konsekuensinya, akses ke bagian
terlindungi menjadi berurutan; bagian kritis perlu dijaga tetap singkat agar
waktu tunggu thread tidak bertambah tanpa perlu.

## 3. Analisis Containerization dan Portabilitas — M Andra Putra Hendriyanto

### Containerization

- **Isolasi lingkungan:** Docker menyediakan lingkungan eksekusi aplikasi yang terpisah dari konfigurasi Python pada komputer pengguna.
- **Base image:** Penggunaan python:3.11-slim menyediakan runtime Python dengan paket sistem yang relatif minimal.
- **Portabilitas:** Aplikasi dapat didistribusikan bersama lingkungan eksekusinya tanpa mengharuskan seluruh pengguna memasang versi Python yang sama.
- **Efisiensi:** Container umumnya memiliki overhead lebih rendah dibandingkan virtual machine penuh karena berbagi kernel Linux. Pada Windows, Docker Desktop menggunakan lingkungan Linux melalui WSL 2.

### Hasil Validasi

| Lingkungan | Tanpa Lock | Dengan Lock |
|---|---|---|
| Python lokal | [jumlah] | [jumlah] |
| Docker container | [jumlah] | [jumlah] |

### Kesimpulan

[Bandingkan hasil pengujian lokal dengan Docker. Jelaskan apakah mekanisme Lock memberikan hasil yang konsisten.]

Pengujian ini berfokus pada validasi fungsional, bukan pengukuran performa CPU dan penggunaan memori.

## Pembagian Tugas

| Nama | NIM | Kontribusi |
|---|---|---|
| Aria Restu Pambudi | 103072400168 | Mengaudit dan menguji implementasi multithreading pada simulasi pemrosesan pesanan FoodGo, serta menganalisis race condition dan penerapan Lock sebagai mekanisme sinkronisasi. |
| Brian Alfredo Adhita Putra | 103072400165 | Melengkapi Dockerfile, build image, menjalankan container, dan mendokumentasikan hasilnya. |
| Bagas Dwi Andra | 103072400144 | Menganalisis alasan penggunaan threading dibandingkan proses OS, membandingkan hasil counter tanpa dan dengan Lock, serta menjelaskan mekanisme Lock pada README. |
| M Andra Putra Hendriyanto | 103072400138 | Analisis containerization, portabilitas aplikasi, dan pengujian mandiri menggunakan Python lokal serta Docker. |
| M Gibran Khalilullah | 103072430014 | Integrasi akhir, verifikasi eksekusi lokal `order_simulator.py` (Python 3.12.10), pemeriksaan kelengkapan bukti, dan audit rubrik Tugas 3. |

## 4. Integrasi Akhir & Audit Rubrik — M Gibran Khalilullah

- **Verifikasi lokal aktual (`bukti/hasil-uji-integrasi-gibran.txt`):** `python -m py_compile src/order_simulator.py` lulus tanpa error, dan eksekusi `python src/order_simulator.py --mode both` pada Python 3.12.10 menghasilkan `[tanpa Lock] Total pesanan diproses: 100` serta `[dengan Lock] Total pesanan diproses: 100`. Hasil `no-lock` yang sesekali mencapai 100 mempertegas sifat *non-deterministik* dari *race condition* (berbeda dengan 5 percobaan Aria sebelumnya yang menghasilkan 92, 87, 86, 98, 87), sedangkan mode `with-lock` selalu konsisten mencapai 100.
- **Audit kelengkapan rubrik:** Implementasi multithreading & `threading.Lock()` (`src/order_simulator.py`), `Dockerfile` (`python:3.11-slim`), bukti eksekusi lokal & Docker (`bukti/04-docker-container-run.png` s.d. `07-gambar-docker.png`), serta analisis threading, Lock, dan containerization seluruhnya telah tersedia dan selaras. *(Catatan: pada Bagian 3 masih terdapat beberapa placeholder `[jumlah]`/`[Bandingkan...]` dari M Andra yang dibiarkan tidak diubah agar tidak menimpa tulisan anggota lain.)*
