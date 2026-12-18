# Tugas 14 (Pekan 14) — Keamanan Cloud

**Materi terkait:** Shared Responsibility Model, Identity & Access Management (IAM).

## Studi Kasus

Terjadi kebocoran data karena *access key* cloud (kredensial API) **ter-commit ke repositori GitHub publik**. Ini salah satu insiden keamanan cloud paling umum — bot pemindai otomatis di internet menemukan kredensial semacam ini **dalam hitungan menit** setelah ter-push ke repo publik.

## Tugas Kelompok

### Bagian 1 — Scan Repositori Sendiri (Wajib, Gratis, Cukup Laptop)

Gunakan **[Gitleaks](https://github.com/gitleaks/gitleaks)** (tool open-source gratis, jalan sepenuhnya lokal, tidak mengirim data kalian ke server manapun) untuk memindai **seluruh riwayat commit** repo fork kalian, mencari kredensial yang mungkin pernah ter-commit (termasuk dari tugas-tugas sebelumnya).

Instalasi (pilih sesuai OS, semua gratis):
```bash
# Mac (Homebrew)
brew install gitleaks

# Linux/Windows: download binary dari https://github.com/gitleaks/gitleaks/releases
```

Jalankan dari root repo kalian:
```bash
gitleaks detect --source . --verbose --report-path tugas-14-keamanan-cloud/bukti/gitleaks-report.json
```

- Jika ditemukan kredensial (termasuk yang sengaja dibuat contoh di Tugas 13 `bad_app.py` — itu memang ditaruh di sana **sebagai bahan latihan**, bukan kredensial asli), dokumentasikan temuannya.
- Simpan laporan (`gitleaks-report.json`) di folder `bukti/`.

### Bagian 2 — Praktik GitHub Secrets

1. Buat **GitHub Secret** di repo fork kalian (Settings → Secrets and variables → Actions), misalnya secret bernama `DUMMY_API_KEY` berisi nilai contoh (bukan kredensial asli).
2. Lengkapi `# TODO` di [`../.github/workflows/tugas-14-ci-example.yml`](../.github/workflows/tugas-14-ci-example.yml) — workflow GitHub Actions sederhana yang **memakai** secret tersebut sebagai environment variable saat berjalan, TANPA pernah menampilkan nilainya di log. **Catatan penting:** GitHub Actions hanya mengenali workflow yang berada di `.github/workflows/` pada **root repositori**, bukan di dalam folder tugas — karena itu file workflow-nya ditaruh di root, cukup dibatasi (`paths:`) agar hanya terpicu saat folder `tugas-14-keamanan-cloud/` berubah.
3. Jalankan workflow (push ke repo, atau trigger manual di tab Actions), tunjukkan di log bahwa secret tidak pernah tercetak dalam bentuk plain text (GitHub otomatis mask nilai secret di log — buktikan ini).
4. Screenshot halaman Settings → Secrets (tanpa membuka nilai secret-nya, cukup nama secretnya) dan log run workflow, simpan di `bukti/`.

#### Kontribusi Brian — penggunaan GitHub Secrets di Actions

Workflow di [`.github/workflows/tugas-14-ci-example.yml`](../.github/workflows/tugas-14-ci-example.yml) mengambil repository secret `DUMMY_API_KEY` sebagai environment variable pada langkah yang menggunakannya. Langkah tersebut memeriksa bahwa nilainya tersedia dan memakai nilainya untuk validasi serta menghitung panjang karakter; nilai secret tidak dicetak dan tidak ada request ke layanan eksternal. Jika secret belum dibuat atau kosong, langkah berhenti dengan pesan yang menyebut nama secret tanpa membocorkan nilainya.

Pemilik repository harus membuat secret secara manual:

1. Buka **GitHub Repository → Settings → Secrets and variables → Actions → New repository secret**.
2. Isi nama `DUMMY_API_KEY` dan berikan nilai dummy yang tidak memiliki akses ke layanan nyata. Jangan kirim nilainya lewat chat atau commit.
3. Untuk menjalankan workflow, buka tab **Actions**, pilih **CI Example - Penggunaan GitHub Secrets**, lalu klik **Run workflow**. Workflow juga berjalan pada push ke branch `main` jika perubahan berada di `tugas-14-keamanan-cloud/**`.

GitHub Actions berusaha menyamarkan nilai secret yang dikenali ketika muncul dalam log. Masking bukan perlindungan menyeluruh: nilai yang dipotong, diubah, atau di-encode dapat tidak dikenali. Karena itu workflow ini tidak mencetak secret sama sekali dan tidak mengandalkan masking untuk menjaga kerahasiaannya.

Pemeriksaan lokal: YAML berhasil diparse, trigger manual dan filter path diperiksa, langkah menolak environment variable kosong, serta langkah dengan nilai dummy lulus tanpa menampilkan nilainya. Push memicu run GitHub Actions `50121613339`; checkout berhasil tetapi langkah penggunaan secret gagal. Metadata run tidak memastikan apakah secret belum dibuat atau nilainya kosong, sehingga pemilik harus memeriksa konfigurasi secret. Screenshot run asli belum tersedia; setelah secret dummy dipastikan ada, jalankan ulang melalui **Actions → CI Example - Penggunaan GitHub Secrets → Run workflow**, lalu simpan screenshot hasil sebenarnya ke `bukti/`. Jangan menyatakan workflow lulus sebelum run ulang berhasil.

### Bagian 3 — Analisis Shared Responsibility Model

Tulis di `README.md`:
1. Dalam kebocoran *access key* di skenario ini, bagian mana yang jadi **tanggung jawab penyedia cloud** dan bagian mana yang jadi **tanggung jawab pengguna** (developer)? Gunakan kerangka *Shared Responsibility Model*.
2. Kaitkan dengan `.gitignore` — jelaskan kenapa file `.env` (berisi config asli, ingat Tugas 13) **tidak boleh** ikut ter-commit, dan bagaimana `.gitignore` mencegah ini (lihat contoh di `.gitignore` folder ini).
3. Jelaskan konsep **least privilege** dalam IAM — kenapa access key sebaiknya dibatasi izinnya (mis. hanya bisa baca, tidak bisa hapus) dibanding memberi akses penuh (admin/root) ke semua service.

## Struktur Submission

```
tugas-14-keamanan-cloud/
├── README.md                          # Analisis Shared Responsibility Model + Least Privilege
├── JURNAL.md
├── .gitignore                          # Sudah disediakan sebagai contoh
├── .env.example                        # Template config (nilai asli TIDAK PERNAH di-commit)
└── bukti/
    ├── gitleaks-report.json
    └── (screenshot GitHub Secrets settings, log workflow run)

# Catatan: file workflow-nya ada di root repo, BUKAN di folder ini:
# .github/workflows/tugas-14-ci-example.yml   # Lengkapi TODO di sini
```

## Rubrik Penilaian (Tugas 14)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Hasil scan Gitleaks & dokumentasinya | 25% | Laporan lengkap, temuan (jika ada) dijelaskan |
| Implementasi GitHub Secrets & workflow | 30% | Secret dipakai benar, tidak pernah tercetak plain text di log |
| Analisis Shared Responsibility Model | 30% | Pemetaan tanggung jawab spesifik ke skenario kebocoran, bukan definisi umum |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI gambaran umum Shared Responsibility Model/IAM untuk brainstorming; **tidak boleh** meminta AI menuliskan isi `# TODO` di workflow atau analisis akhir. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `README.md` wajib menjelaskan mengapa GitHub bisa otomatis mem-mask nilai secret di log Actions (apa mekanismenya, dan apa keterbatasannya — mis. tetap bisa bocor jika secret di-decode/encode ulang dalam log).

## Pembagian Tugas

| Nama | NIM | Kontribusi |
|---|---|---|
| Aria Restu Pambudi | 103072400168 | Memindai riwayat repository dengan Gitleaks, mengklasifikasikan temuan, dan menyiapkan report yang sudah direduksi. |
| Bagas Dwi Andra | 103072400144 | Menganalisis Shared Responsibility Model untuk kasus access key yang terpublikasi. |
| Brian Alfredo Adhita Putra | 103072400165 | Melengkapi workflow GitHub Actions agar memakai repository secret `DUMMY_API_KEY` tanpa mencetak nilainya, serta mendokumentasikan setup dan batas masking. |
| M Andra Putra Hendriyanto | 103072400138 | Menganalisis IAM Least Privilege, pembatasan dampak kebocoran access key, fungsi dan keterbatasan .gitignore, serta perlindungan konfigurasi melalui .env.example. |
| M Gibran Khalilullah | 103072430014 | Integrasi akhir, verifikasi artefak bukti (`gitleaks-report.json`, `workflow-run-success.png`, workflow YAML, `.gitignore`, `.env.example`), serta audit rubrik submission Tugas 14. |

## Analisis Shared Responsibility Model — Bagas Dwi Andra

### Ringkasan insiden

Access key yang ter-commit ke repository publik dapat ditemukan bot dan dicoba terhadap API cloud sesuai izin key. Report Gitleaks pada tugas ini menunjukkan pola di app/bad_app.py. README menyatakan nilai tersebut adalah contoh dummy untuk latihan, sehingga temuan itu bukan bukti key aktif bocor. Jika key nyata ditemukan, status dan pemakaiannya perlu segera diverifikasi.

### Pembagian tanggung jawab

Penyedia cloud mengamankan pusat data, perangkat fisik, jaringan dan platform dasar layanan serta menyediakan fitur IAM, secret, dan audit. Pengguna mengendalikan credential, hak akses, data, repository, pipeline, dan konfigurasi layanannya. Fitur penyedia membantu mengurangi risiko, tetapi tidak mencegah pelanggan menaruh secret pada repository publik.

| Komponen | Tanggung jawab penyedia cloud | Tanggung jawab pengguna/developer | Hubungan dengan kasus |
|---|---|---|---|
| Fasilitas dan infrastruktur | Mengamankan pusat data, perangkat fisik, jaringan, host, dan lapisan layanan yang dioperasikan. | Memahami batas layanan serta mengonfigurasi resource yang digunakan. | Tidak ada bukti insiden berasal dari fasilitas cloud. Paparan terjadi di GitHub. |
| IAM dan fitur keamanan | Menyediakan IAM, mekanisme penerbitan/pencabutan credential, secret manager, serta audit log sesuai layanan. | Mengaktifkan dan mengonfigurasi kontrol, membatasi akses, melindungi akun, dan memantau log. | Fitur itu dapat membatasi atau mendeteksi penyalahgunaan, tetapi tidak otomatis menghapus key dari GitHub. |
| Access key | Menyediakan mekanisme rotasi/revoke dan kebijakan izin. | Menjaga kerahasiaan, tidak menaruh key di source/repository publik, memberi hak minimum, serta revoke atau rotate key nyata yang terpapar. | Developer memublikasikan key. Dampaknya bergantung pada apakah key aktif dan izin yang dimilikinya. |
| Repository dan CI/CD | Tidak mengendalikan repository GitHub atau workflow pelanggan kecuali dalam layanan integrasi tertentu. | Membatasi visibilitas dan akses repo, mengecualikan file secret, memakai secret store CI/CD, meninjau perubahan, dan mencegah secret masuk log. | Bot dapat membaca repository publik. Secret manager membantu saat runtime, tetapi tidak menggantikan pengamanan source dan pipeline. |
| Pemantauan dan respons | Menyediakan log dan kontrol keamanan yang menjadi bagian layanan. | Memeriksa penggunaan key, mencabutnya, menilai dampak, dan memulihkan resource. | Menghapus teks dari commit terbaru saja tidak membatalkan key atau menghapus salinan dari riwayat, fork, cache, atau bot. |

### Titik kegagalan

Titik kegagalan utama ialah credential ditulis pada berkas yang dilacak Git dan didorong ke repository publik. Setelah itu bot dapat menyalinnya. Mengubah visibilitas repository atau menghapus teks hanya mengurangi paparan berikutnya. Status alert Gitleaks pada repo ini adalah fixture dummy berdasarkan keterangan README, bukan bukti credential cloud aktif.

### Pencegahan dan respons

- Simpan konfigurasi rahasia di secret manager atau environment variable saat runtime, bukan di source. Abaikan file .env melalui .gitignore dan commit hanya .env.example tanpa nilai rahasia.
- Batasi key pada tindakan dan resource yang dibutuhkan. Hindari akses admin/root untuk pemakaian aplikasi.
- Lindungi repository dan CI/CD dengan kontrol akses, secret scanning, serta job yang hanya menerima secret bila diperlukan.
- Jika key nyata bocor, revoke atau rotate segera melalui IAM, terbitkan pengganti secara aman, periksa audit log untuk aktivitas tidak dikenal, dan pulihkan resource yang terdampak. Bersihkan key dari source dan riwayat untuk mengurangi penyebaran lanjutan, dengan asumsi salinan mungkin sudah diambil.
- GitHub Actions dapat mem-mask nilai secret yang dikenal ketika nilainya muncul persis dalam log. Masking memiliki batas, misalnya nilai yang di-encode atau diubah dapat tidak dikenali. Karena itu workflow harus menghindari pencetakan secret sama sekali.

### Kesimpulan

Penyedia bertanggung jawab atas infrastruktur dan fitur keamanan cloud yang dioperasikannya. Pengguna bertanggung jawab atas kerahasiaan key, izin IAM, repository, CI/CD, serta respons kebocoran. Kesalahan memublikasikan key berada pada pengelolaan credential oleh pengguna; fitur cloud tidak memindahkan tanggung jawab itu kepada penyedia.

## Analisis Least Privilege dan Perlindungan Konfigurasi — M Andra Putra Hendriyanto (103072400138)

### 1. Least Privilege pada IAM

Least privilege merupakan prinsip keamanan dalam Identity and Access Management (IAM) yang memberikan hak akses kepada pengguna, aplikasi, atau service sebatas kebutuhan pekerjaannya. Setiap identitas hanya memperoleh izin terhadap tindakan dan resource yang diperlukan.

Pada kasus kebocoran access key melalui repository GitHub publik, tingkat kerugian yang dapat terjadi dipengaruhi oleh hak akses yang dimiliki kredensial tersebut. Apabila access key memiliki hak administrator, pihak yang memperoleh kredensial tersebut berpotensi mengakses, mengubah, atau menghapus berbagai resource cloud sesuai cakupan izinnya.

Sebaliknya, apabila access key hanya memiliki izin membaca resource tertentu, dampak kebocoran dapat dibatasi pada resource dan tindakan yang diizinkan. Meskipun demikian, akses baca yang bocor tetap berbahaya karena dapat menyebabkan pengungkapan data rahasia.

### 2. Perbandingan Hak Akses Minimal dan Administrator

| Aspek | Least Privilege | Akses Administrator |
|---|---|---|
| Membaca data | Hanya resource yang diperlukan | Dapat mencakup banyak resource |
| Menulis data | Hanya jika dibutuhkan aplikasi | Memiliki cakupan perubahan yang luas |
| Menghapus data | Tidak diberikan jika tidak diperlukan | Dapat diizinkan pada banyak resource |
| Pengelolaan IAM | Tidak diberikan kepada aplikasi biasa | Dapat mengelola kebijakan akses |
| Dampak kebocoran | Terbatas oleh izin yang diberikan | Berpotensi berdampak luas |
| Pengelolaan | Memerlukan perancangan izin yang lebih terperinci | Lebih mudah pada awal konfigurasi, tetapi berisiko tinggi |

### 3. Contoh Penerapan Least Privilege

Berikut merupakan ilustrasi kebijakan akses berdasarkan kebutuhan masing-masing komponen FoodGo. Contoh ini bersifat konseptual dan bukan konfigurasi IAM yang telah diterapkan pada penyedia cloud tertentu.

| Komponen | Izin yang Dibutuhkan | Izin yang Tidak Diperlukan |
|---|---|---|
| Dashboard laporan | Membaca data laporan tertentu | Mengubah atau menghapus transaksi |
| Service pemesanan | Membaca dan menulis data pesanan yang diperlukan | Mengelola IAM dan seluruh resource cloud |
| Service backup | Membaca data sumber dan menulis ke lokasi backup yang ditentukan | Menghapus data sumber atau mengakses resource lain |
| Developer lingkungan testing | Mengakses resource development dan testing | Mengakses resource production tanpa otorisasi |

Pemisahan hak akses juga perlu diterapkan antar lingkungan. Kredensial development tidak seharusnya secara otomatis memiliki akses ke production karena kebocoran pada lingkungan pengembangan dapat berdampak terhadap sistem yang digunakan pelanggan.

### 4. Manfaat dan Trade-off Least Privilege

Penerapan least privilege dapat memperkecil blast radius, yaitu cakupan kerusakan yang mungkin terjadi ketika suatu kredensial disalahgunakan.

Namun, penerapan prinsip ini membutuhkan identifikasi kebutuhan akses setiap service, pengujian kebijakan, serta evaluasi izin secara berkala. Hak akses yang terlalu terbatas dapat menyebabkan aplikasi gagal menjalankan fungsi yang sah.

Oleh karena itu, izin sebaiknya diberikan berdasarkan kebutuhan aktual, diuji, dan diperbarui apabila kebutuhan aplikasi berubah, bukan dengan memberikan akses administrator sebagai solusi permanen.

### 5. Perlindungan Konfigurasi dengan .gitignore

File .env biasanya digunakan untuk menyimpan konfigurasi lingkungan seperti API key, database URL, password, dan konfigurasi lain yang dapat bersifat rahasia.

File tersebut tidak boleh dimasukkan ke repository publik apabila mengandung kredensial asli.

Pada folder Tugas 14, file .gitignore menyediakan aturan berikut:

| Aturan | Fungsi |
|---|---|
| `.env` | Mengabaikan file konfigurasi lingkungan |
| `*.pem` | Mengabaikan file berformat PEM yang dapat berisi private key |
| `*.key` | Mengabaikan file key yang berpotensi sensitif |
| `venv/` | Mengabaikan direktori virtual environment Python |
| `__pycache__/` | Mengabaikan cache bytecode Python |

Aturan tersebut sudah memadai untuk kebutuhan dasar simulasi Tugas 14. Namun, aturan ini tidak menjamin seluruh jenis file sensitif dapat terdeteksi karena kredensial juga dapat disimpan menggunakan nama atau ekstensi lain.

### 6. Perbedaan .env dan .env.example

| Aspek | .env | .env.example |
|---|---|---|
| Isi | Konfigurasi lingkungan yang digunakan aplikasi | Template nama variabel dan placeholder |
| Kredensial asli | Dapat berisi kredensial asli | Tidak boleh berisi kredensial asli |
| Git | Harus diabaikan jika memuat konfigurasi rahasia | Boleh dilacak dan dibagikan |
| Tujuan | Menyediakan konfigurasi lokal | Membantu anggota tim mengetahui konfigurasi yang diperlukan |

File .env.example yang tersedia pada repository ini hanya menyediakan placeholder untuk DUMMY_API_KEY dan DATABASE_URL.

Dengan menggunakan template tersebut, anggota kelompok dapat mengetahui variabel yang diperlukan tanpa harus membagikan nilai kredensial asli melalui GitHub.

Konsep ini berkaitan dengan Tugas 13, yaitu memisahkan konfigurasi dari source code menggunakan environment variable. File .env sendiri tidak otomatis menjadi environment variable; aplikasi atau lingkungan eksekusi harus memuat konfigurasi tersebut melalui mekanisme yang sesuai.

### 7. Keterbatasan .gitignore dan Hubungannya dengan Gitleaks

Git menggunakan .gitignore untuk mengecualikan file yang belum dilacak agar tidak ikut ditambahkan secara normal ke repository.

Namun, terdapat beberapa keterbatasan:

- File yang sudah dilacak Git tidak otomatis berhenti dilacak setelah dimasukkan ke .gitignore.
- Secret yang sudah ter-commit tidak otomatis hilang dari Git history.
- Kredensial yang ditulis langsung dalam source code tetap dapat ikut ter-commit.
- File yang diabaikan masih dapat ditambahkan secara paksa menggunakan git add -f.

Hasil pemindaian Gitleaks oleh Aria menemukan satu pola kredensial pada bad_app.py di Tugas 13. Berdasarkan instruksi repository, nilai tersebut merupakan kredensial dummy yang sengaja disediakan sebagai bahan latihan.

Temuan tersebut menunjukkan bahwa .gitignore tidak cukup untuk mendeteksi kredensial yang ditulis langsung dalam source code. Oleh karena itu, secret scanning diperlukan sebagai lapisan pemeriksaan tambahan.

Apabila kredensial asli sudah bocor, langkah utama adalah mencabut atau menonaktifkan kredensial tersebut, membuat pengganti secara aman, dan memeriksa audit log untuk mengetahui kemungkinan penyalahgunaan. Menghapus kredensial dari file atau menambahkannya ke .gitignore saja tidak membuat kredensial lama menjadi tidak berlaku.

### 8. Rekomendasi Keamanan

- Terapkan least privilege berdasarkan kebutuhan setiap service.
- Hindari penggunaan access key dengan hak administrator atau root pada aplikasi biasa.
- Pisahkan kredensial development, testing, dan production.
- Simpan konfigurasi sensitif melalui secret manager atau environment variable yang dikelola secara aman.
- Gunakan .gitignore untuk mencegah file konfigurasi lokal yang sensitif ikut ter-commit.
- Gunakan .env.example sebagai template tanpa kredensial asli.
- Lakukan secret scanning secara berkala.
- Gunakan kredensial berumur pendek apabila tersedia, lakukan rotasi sesuai kebutuhan, dan cabut kredensial yang terpapar.
- Pantau aktivitas penggunaan kredensial melalui audit log.

### Kesimpulan

Least privilege dan .gitignore memiliki fungsi keamanan yang saling melengkapi. .gitignore membantu mengurangi risiko file konfigurasi sensitif masuk ke repository, sedangkan least privilege membatasi dampak apabila suatu kredensial berhasil disalahgunakan.

Kedua mekanisme tersebut perlu didukung oleh secret management, pemindaian kredensial, pemantauan aktivitas, serta prosedur pencabutan dan rotasi kredensial untuk meningkatkan keamanan sistem FoodGo.

---

## Audit Integrasi, Verifikasi Bukti & Kesesuaian Rubrik — M Gibran Khalilullah (103072430014)

Pemeriksaan akhir terhadap seluruh artefak Tugas 14 dilakukan tanpa mengubah konten anggota sebelumnya:

| Komponen Rubrik | Bobot | Hasil Verifikasi Artefak |
|---|---|---|
| **Hasil scan Gitleaks & dokumentasinya** | 25% | **Terverifikasi.** [`bukti/gitleaks-report.json`](bukti/gitleaks-report.json) valid secara sintaks JSON (diuji dengan `json.loads`), memuat 1 temuan `stripe-access-token` pada `tugas-13-saas-twelve-factor/app/bad_app.py` baris 16 (fixture dummy latihan) dengan `Match` dan `Secret` berstatus `[REDACTED]`. |
| **Implementasi GitHub Secrets & workflow** | 30% | **Terverifikasi.** [`.github/workflows/tugas-14-ci-example.yml`](../.github/workflows/tugas-14-ci-example.yml) menggunakan `${{ secrets.DUMMY_API_KEY }}` sebagai env var tanpa mencetak nilainya dan dibatasi `paths: tugas-14-keamanan-cloud/**` + `workflow_dispatch`. Bukti run aktual [`bukti/workflow-run-success.png`](bukti/workflow-run-success.png) memperlihatkan **Run #8 berhasil (Success)** dengan output `DUMMY_API_KEY tersedia untuk langkah workflow (25 karakter); nilainya tidak ditampilkan.` *(Catatan jujur: screenshot halaman `Settings → Secrets` secara terpisah belum tersedia di `bukti/` dan hanya dapat diambil oleh pemilik repository `BagasAndraw`.)* |
| **Analisis Shared Responsibility Model, `.gitignore`, & Least Privilege** | 30% | **Terverifikasi.** Pemetaan tanggung jawab penyedia vs pengguna (Bagas), mekanisme serta keterbatasan auto-masking GitHub Actions (Brian & Bagas), serta IAM Least Privilege, `.gitignore`, dan `.env.example` (M Andra) saling konsisten dan bebas dari kredensial asli. |
| **Proses & kontribusi kelompok** | 15% | **Terverifikasi.** Seluruh proses, pengujian lokal, kendala, dan log penggunaan AI tercatat jujur di [`JURNAL.md`](JURNAL.md); tidak ada file `.env` yang ikut terlacak Git. |
