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
