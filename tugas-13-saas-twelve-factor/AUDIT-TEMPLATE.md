# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** [nama kelompok]

## Factor I — Codebase

**Temuan:** Menurut [Factor I Twelve-Factor App](https://12factor.net/codebase), satu aplikasi menggunakan satu codebase yang dilacak di version control dan dapat memiliki banyak deploy; deploy adalah instance aplikasi yang berjalan, dan instance dapat menjalankan revisi berbeda dari codebase yang sama. Di repository tugas ini, `app/bad_app.py` dilacak di Git, hanya ada satu file contoh tersebut, dan tidak ditemukan salinan source terpisah untuk development, testing, atau production. `fixed_app.py` belum ada. Namun, repository ini adalah repository tugas kuliah, bukan bukti bahwa aplikasi FoodGo produksi memakai satu codebase khusus; tidak ada konfigurasi atau riwayat deployment yang memperlihatkan bagaimana versi aplikasi dikirim ke berbagai lingkungan. Jadi, tidak ada pelanggaran Factor I yang dapat dibuktikan langsung dari `bad_app.py`, sementara kepatuhan deployment FoodGo belum dapat dipastikan dari artefak yang tersedia. URL/kredensial hardcoded, dependency `requests` yang tidak dideklarasikan, dan path log lokal bukan temuan Factor I.

**Perbaikan:** Untuk aplikasi FoodGo, pertahankan satu codebase aplikasi yang dilacak di version control dan hubungkan setiap rilis dengan commit atau tag yang jelas. Deploy development, testing/staging, dan production adalah instance aplikasi dari codebase tersebut; pada proses rilis, artefak dari commit/tag yang diuji dapat dipromosikan ke production tanpa membuat atau mengubah salinan source khusus lingkungan. Versi yang sedang berjalan di tiap deploy boleh berbeda selama semuanya berasal dari codebase FoodGo yang sama. Contohnya, rilis layanan pemesanan FoodGo diuji di staging lalu dipromosikan ke production dengan identitas revisi yang dapat ditelusuri. Tidak diperlukan perubahan pada `bad_app.py` untuk Factor I berdasarkan bukti yang tersedia.

## Factor II — Dependencies

**Temuan:** `bad_app.py` mengimpor dan menggunakan paket pihak ketiga `requests` untuk mengirim HTTP POST. Sebelumnya tidak ada berkas dependency yang mendeklarasikan paket atau versinya. Pada mesin baru, instalasi aplikasi karena itu dapat gagal saat import; jika tiap lingkungan memasang versi berbeda, perilaku dan hasil pemeliharaan juga dapat berbeda.

**Perbaikan:** `app/requirements.txt` mencantumkan dependency langsung yang ditemukan dengan versi terkunci:

```text
requests==2.34.2
```

Versi tersebut tersedia di PyPI dan metadata paket menyatakan dukungan Python 3.10. Dari root repository, buat lingkungan terisolasi dengan `python -m venv .venv-test`, lalu pasang dependency menggunakan `..venv-testScriptspython.exe -m pip install --index-url https://pypi.org/simple -r tugas-13-saas-twelve-factor/app/requirements.txt` pada PowerShell. Gunakan interpreter environment yang sama untuk menjalankan aplikasi atau mengimpor modul. Deklarasi dan isolasi ini membuat versi dependency langsung konsisten di development dan production serta mencegah paket global proyek lain memengaruhi aplikasi. Pin ini tidak mengunci dependency transitif dan tidak membuktikan seluruh lingkungan kompatibel.

## Factor III — Config

**Temuan 1:** `bad_app.py` menyimpan `DATABASE_URL` dan `PAYMENT_API_KEY` sebagai nilai literal, serta menetapkan URL payment gateway langsung di fungsi pengiriman. Jika file tersebut masuk ke repository publik, pihak lain dapat mengambil kredensial dari source atau riwayat Git, mencoba mengakses database, atau menyalahgunakan payment key untuk membuat permintaan tidak sah. URL endpoint yang tetap tidak sensitif seperti key, tetapi hardcoding membuat alamat layanan sulit diganti antar-lingkungan.

**Perbaikan 1:** `fixed_app.py` membaca `DATABASE_URL`, `PAYMENT_API_KEY`, dan `PAYMENT_API_URL` dari environment variable. Ketiganya wajib tersedia dan tidak memiliki kredensial default. Jika ada yang belum diatur atau kosong, aplikasi berhenti dengan pesan yang menyebut nama variabel yang perlu diatur tanpa menampilkan nilainya. Fungsi payment menggunakan endpoint dari `PAYMENT_API_URL` dan key dari `PAYMENT_API_KEY`; pesan startup tidak mencetak konfigurasi. Di lokal, variabel dapat diatur untuk sesi shell dengan nilai dummy berikut, lalu gunakan hanya untuk pengujian lokal:

```sh
export DATABASE_URL='postgresql://dev:dummy-password@localhost:5432/foodgo_dev'
export PAYMENT_API_KEY='dummy-payment-key'
export PAYMENT_API_URL='https://payment-gateway.invalid/v1/notify'
```

Jangan memasukkan nilai produksi ke source, jurnal, atau repository. Untuk penerapan bersama, gunakan penyimpanan secret yang disetujui dan atur hak akses environment sesuai kebutuhan. Pada versi kerja ini, path log masih mengikuti contoh awal dan akan diperbaiki terpisah; uji konfigurasi dapat dilakukan dengan mengimpor modul menggunakan nilai dummy tanpa menjalankan logging ke path tersebut.

**Temuan 2:** Pada `bad_app.py`, konfigurasi `LOG_PATH` menggunakan path absolut `/Users/developer-a/foodgo/logs/app.log` yang bergantung pada struktur direktori komputer developer tertentu. Path tersebut belum tentu tersedia pada Windows maupun server produksi sehingga dapat menyebabkan kegagalan penulisan log.

**Perbaikan 2:** Lokasi file log pada `fixed_app.py` diatur melalui environment variable `LOG_PATH` dengan menggunakan `pathlib.Path`. Jika environment variable tidak tersedia atau kosong, aplikasi menggunakan lokasi default `logs/app.log` yang relatif terhadap working directory.

Fungsi `catat_log()` membuat direktori tujuan secara otomatis, menggunakan mode append dengan encoding UTF-8, dan menangani kegagalan penulisan melalui RuntimeError.

Pengujian pada Windows membuktikan bahwa aplikasi berhasil menggunakan custom path, membuat direktori baru, mempertahankan isi log sebelumnya, dan menggunakan lokasi default. Pengujian dengan lokasi yang tidak valid menghasilkan RuntimeError dan exit code 1 sesuai perilaku yang diharapkan.

Perbaikan ini berfokus pada Factor III (Config), yaitu memisahkan konfigurasi lokasi log dari source code. Untuk penerapan Factor XI secara penuh, log dapat dialirkan melalui standard output dan dikelola oleh lingkungan eksekusi.**Temuan 2:** Pada `bad_app.py`, konfigurasi `LOG_PATH` menggunakan path absolut `/Users/developer-a/foodgo/logs/app.log` yang bergantung pada struktur direktori komputer developer tertentu. Path tersebut belum tentu tersedia pada Windows maupun server produksi sehingga dapat menyebabkan kegagalan penulisan log.

**Perbaikan 2:** Lokasi file log pada `fixed_app.py` diatur melalui environment variable `LOG_PATH` dengan menggunakan `pathlib.Path`. Jika environment variable tidak tersedia atau kosong, aplikasi menggunakan lokasi default `logs/app.log` yang relatif terhadap working directory.

Fungsi `catat_log()` membuat direktori tujuan secara otomatis, menggunakan mode append dengan encoding UTF-8, dan menangani kegagalan penulisan melalui RuntimeError.

Pengujian pada Windows membuktikan bahwa aplikasi berhasil menggunakan custom path, membuat direktori baru, mempertahankan isi log sebelumnya, dan menggunakan lokasi default. Pengujian dengan lokasi yang tidak valid menghasilkan RuntimeError dan exit code 1 sesuai perilaku yang diharapkan.

Perbaikan ini berfokus pada Factor III (Config), yaitu memisahkan konfigurasi lokasi log dari source code. Untuk penerapan Factor XI secara penuh, log dapat dialirkan melalui standard output dan dikelola oleh lingkungan eksekusi.

## Ringkasan Perubahan di `fixed_app.py`

- Bagian Brian: database URL, payment API key, dan payment endpoint dibaca dari environment variable wajib; tidak ada nilai konfigurasi rahasia default atau output log yang menampilkan nilainya.
- Bagian Andra Putra: lokasi log dapat dikonfigurasi melalui environment variable LOG_PATH, menggunakan pathlib, menyediakan lokasi default relatif, membuat direktori secara otomatis, mempertahankan isi log, dan menangani kegagalan penulisan file.