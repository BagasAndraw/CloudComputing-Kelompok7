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

**Temuan 1:** [kredensial/endpoint apa yang hardcoded?]
**Perbaikan 1:** [bagaimana caranya lewat environment variable]

**Temuan 2:** [path lokal apa yang hardcoded?]
**Perbaikan 2:** [...]

## Ringkasan Perubahan di `fixed_app.py`

[Daftar singkat semua perubahan dibanding `bad_app.py`]
