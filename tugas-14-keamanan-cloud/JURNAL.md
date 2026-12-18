# Jurnal Proses — Tugas 14

## Hasil scan Gitleaks
- Versi: Gitleaks v8.30.1 (dipasang dari modul resmi `github.com/zricethezav/gitleaks/v8` pada tag v8.30.1).
- Perintah: `gitleaks detect --source . --verbose --log-opts='--all --root --diff-merges=first-parent' --report-path <file-mentah-sementara> --redact=100`. `--all`, `--root`, dan diff merge first-parent dipakai agar seluruh refs lokal, commit awal, serta perubahan merge ikut dicakup. Gitleaks melaporkan 33 commit dipindai; `git rev-list --all --count` menghitung 34 commit yang dapat dijangkau. Kode Gitleaks menjelaskan bahwa penghitung commit dapat lebih rendah karena commit tanpa tambahan tidak dihitung. Report mentah ditulis ke file unik di direktori TEMP lokal, lalu dihapus setelah report aman dibuat.
- Hasil: 1 temuan, rule `stripe-access-token`, pada `tugas-13-saas-twelve-factor/app/bad_app.py` baris 16, commit `5bdf092f9d6d7fc84410907a34d7786e34d24132`.
- Klasifikasi: pola terdeteksi oleh rule, tetapi README Tugas 14 menyatakan kredensial pada `bad_app.py` sengaja dibuat untuk latihan dan bukan kredensial asli. Temuan dicatat sebagai contoh kredensial dummy, bukan bukti kredensial aktif; tidak ada tindakan rotasi yang dibenarkan oleh hasil scan ini saja.
- Tindak lanjut: pertahankan penjelasan bahwa nilai tersebut adalah fixture latihan, jangan masukkan nilai secret ke dokumentasi, dan rotasi/revoke kredensial jika kelak ada bukti nilai nyata pernah ter-commit. Report submission mempertahankan rule, file, commit, baris, dan fingerprint, sementara `Match` serta `Secret` diganti `[REDACTED]`.
- Kendala: Gitleaks belum tersedia di PATH. Percobaan awal `go install` memakai module path repositori saat ini dan gagal karena `go.mod` mendeklarasikan module path lama; instalasi berhasil setelah memakai path resmi yang dideklarasikan. Tidak ada kredensial yang ditampilkan di output scan karena `--redact=100` digunakan.
- Lokasi report aman: [`bukti/gitleaks-report.json`](bukti/gitleaks-report.json).

## Implementasi GitHub Secrets/Actions — Brian Alfredo Adhita Putra (103072400165)
- Melengkapi workflow `.github/workflows/tugas-14-ci-example.yml` agar mengambil `DUMMY_API_KEY` dari repository secret sebagai environment variable. Langkah workflow memeriksa apakah nilai tersedia dan menampilkan panjang karakternya tanpa mencetak nilai aslinya.
- Jika secret belum ditambahkan di Settings repository, workflow akan berhenti dengan pesan error yang menyebut nama secret. Secret perlu dibuat manual melalui Settings → Secrets and variables → Actions menggunakan nilai dummy.
- Trigger `workflow_dispatch` tetap dipertahankan agar bisa dijalankan manual. Trigger `push` dibatasi ke folder `tugas-14-keamanan-cloud/**` supaya workflow tidak jalan untuk perubahan di luar tugas ini.
- Setelah secret `DUMMY_API_KEY` dibuat di Settings repository, workflow dijalankan manual dari tab Actions. Run #8 berhasil (Success) — step "Pakai secret sebagai environment variable" menampilkan `DUMMY_API_KEY tersedia untuk langkah workflow (25 karakter); nilainya tidak ditampilkan.`
- Screenshot log run disimpan di [`bukti/workflow-run-success.png`](bukti/workflow-run-success.png).

## Analisis Shared Responsibility — Bagas Dwi Andra (2026-12-18)
- Menelaah pembagian tanggung jawab penyedia cloud dan pengguna untuk access key yang terpublikasi, termasuk infrastruktur, IAM, repository/CI/CD, pemantauan, dan respons.
- Mengaitkan rekomendasi dengan hasil scan Aria. Alert pada bad_app.py disebut README sebagai nilai dummy latihan, sehingga jurnal tidak mengklaim ada credential cloud aktif yang bocor.
- Mencatat pencegahan melalui secret manager/environment, hak minimum, dan perlindungan repository; respons untuk key nyata mencakup revoke/rotate serta pemeriksaan audit log.
- AI digunakan untuk membantu menyusun analisis dan dokumentasi. Tidak mengubah report Gitleaks Aria, workflow Brian, atau bagian Least Privilege milik Andra.

## Analisis IAM Least Privilege dan .gitignore — M Andra Putra Hendriyanto (103072400138), 2026-12-18

### Proses Analisis

- Meninjau README.md, JURNAL.md, .gitignore, .env.example, laporan Gitleaks, dan workflow GitHub Actions yang telah dikerjakan anggota sebelumnya.
- Menganalisis konsep least privilege dalam IAM berdasarkan skenario kebocoran access key pada repository publik.
- Membandingkan risiko penggunaan akses minimal dengan akses administrator.
- Menyusun ilustrasi pembatasan hak akses untuk dashboard laporan, service pemesanan, service backup, dan developer lingkungan testing.
- Menjelaskan manfaat pembatasan blast radius serta trade-off dalam pengelolaan kebijakan IAM.
- Menjelaskan pentingnya pemisahan kredensial antar lingkungan, pemantauan akses, rotasi, dan pencabutan kredensial yang bocor.

### Pemeriksaan .gitignore

- Memeriksa aturan .env, *.pem, *.key, venv/, dan __pycache__/.
- Memeriksa isi .env.example dan memastikan template hanya memuat placeholder.
- Menjalankan git check-ignore untuk memeriksa aturan pengecualian berdasarkan nama file dummy tanpa membuat kredensial asli.
- Memastikan .env.example tidak diabaikan dan tetap dilacak Git.
- Menilai bahwa aturan .gitignore yang tersedia sudah memadai untuk kebutuhan dasar tugas sehingga tidak diperlukan perubahan konfigurasi.

### Hasil Pengujian

| Pemeriksaan | Hasil | Status |
|---|---|---|
| .env | Diabaikan Git | PASS |
| contoh.pem | Diabaikan Git | PASS |
| contoh.key | Diabaikan Git | PASS |
| venv/contoh.py | Diabaikan Git | PASS |
| __pycache__/contoh.pyc | Diabaikan Git | PASS |
| .env.example | Tidak diabaikan dan dilacak Git | PASS |

### Hubungan dengan Gitleaks

Menggunakan laporan pemindaian Aria sebagai referensi. Laporan mencatat satu temuan pola kredensial pada bad_app.py di Tugas 13 yang merupakan fixture dummy untuk latihan. Nilai sensitif dalam laporan telah disamarkan.

Analisis menjelaskan bahwa .gitignore tidak menghapus kredensial yang sudah masuk ke Git history dan tidak mencegah kredensial yang ditulis langsung dalam source code.

### Batasan dan Integrasi

- Tidak menjalankan ulang Gitleaks.
- Tidak menjalankan pengujian GitHub Actions tambahan secara manual.
- Tidak membuat access key cloud atau kredensial asli.
- Tidak menerapkan kebijakan IAM pada akun cloud sungguhan. Contoh kebijakan bersifat konseptual.
- Tidak mengubah .gitignore, .env.example, workflow Brian, laporan Gitleaks Aria, maupun analisis Shared Responsibility milik Bagas.
- Perubahan hanya dilakukan pada README.md dan JURNAL.md.
- Integrasi dan finalisasi submission menjadi tanggung jawab Gibran.

## Audit Integrasi & Verifikasi Bukti — M Gibran Khalilullah (103072430014), 2026-12-18
- Memverifikasi validitas JSON [`bukti/gitleaks-report.json`](bukti/gitleaks-report.json) dengan Python (`json.loads`): valid, 1 temuan (`stripe-access-token` di `tugas-13-saas-twelve-factor/app/bad_app.py` baris 16), field `Match` dan `Secret` keduanya `[REDACTED]`.
- Memverifikasi bukti eksekusi GitHub Actions [`bukti/workflow-run-success.png`](bukti/workflow-run-success.png): menampilkan Run #8 berhasil pada `BagasAndraw/CloudComputing-Kelompok7` dengan pesan `DUMMY_API_KEY tersedia untuk langkah workflow (25 karakter); nilainya tidak ditampilkan.` tanpa membocorkan nilai secret.
- Memverifikasi `.github/workflows/tugas-14-ci-example.yml`, `.gitignore`, dan `.env.example`: tidak ada kredensial asli yang tersimpan di repository.
- Catatan kelengkapan: screenshot terpisah halaman `Settings → Secrets and variables → Actions` belum ada di folder `bukti/` (memerlukan akses pemilik repo `BagasAndraw`); dicatat secara jujur tanpa membuat screenshot palsu.
- Memperbarui tabel pembagian tugas dan menambahkan ringkasan audit integrasi & rubrik pada `README.md` tanpa mengubah bagian Aria, Bagas, Brian, atau M Andra.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Codex | Membaca instruksi Tugas 14, memeriksa cara menjalankan Gitleaks seluruh riwayat, menganalisis temuan dengan report yang tidak membocorkan secret, dan mendokumentasikan hasil scan. | Gunakan `detect` yang tersedia pada versi 8.30.1 dengan `--redact=100`; simpan report mentah sementara dan buat salinan JSON yang hanya mempertahankan metadata temuan serta meredaksi `Match`/`Secret`. Klasifikasikan alert di Tugas 13 sebagai fixture dummy sesuai README, bukan kredensial aktif. | Hasil disusun berdasarkan output scan aktual dan README Tugas 14. Report mentah dibuang setelah salinan yang direduksi divalidasi sebagai JSON; nilai sensitif tidak disalin ke dokumentasi. |
| 2026-12-18 | Codex | Analisis tanggung jawab penyedia dan pengguna pada kasus access key yang masuk repository publik, serta catat kontribusi Bagas. | Penyedia mengamankan infrastruktur dan menyediakan kontrol; pengguna menjaga credential, IAM, repository, dan menangani rotasi serta audit ketika terjadi kebocoran. | Codex menyusun bagian analisis dan jurnal. Hasil Gitleaks Aria dipertahankan dan alert dummy tidak disebut sebagai credential aktif. |
| 2026-12-18 | ChatGPT | Tanya cara menggunakan GitHub Secrets di workflow Actions tanpa menampilkan nilainya di log. | Gunakan `env` pada langkah workflow dengan ekspresi `${{ secrets.NAMA_SECRET }}`, lalu hindari perintah yang mencetak variabel tersebut secara langsung. | Saran dijadikan referensi untuk memahami cara kerja secret di Actions. Penulisan langkah workflow, logika pengecekan, dan dokumentasinya dikerjakan sendiri. |
| 2026-12-18 | ChatGPT | Meminta bantuan menganalisis IAM Least Privilege dan perlindungan konfigurasi melalui .gitignore serta .env.example berdasarkan repository Tugas 14. | Menjelaskan pembatasan hak akses, blast radius, risiko akses administrator, keterbatasan .gitignore, dan hubungan dengan Gitleaks. | ChatGPT membantu pemeriksaan repository, memberikan panduan pengujian git check-ignore, dan menyusun draf analisis serta dokumentasi. Contoh IAM bersifat konseptual dan tidak ada kredensial asli yang dibuat. Hasil pemeriksaan lokal dicatat berdasarkan output terminal aktual. |
| 2026-12-18 | Antigravity AI | Melakukan audit integrasi akhir, memverifikasi `bukti/gitleaks-report.json` dan `bukti/workflow-run-success.png`, serta melengkapi ringkasan rubrik pada `README.md` dan `JURNAL.md` Tugas 14 untuk M Gibran Khalilullah. | AI memvalidasi struktur JSON report Gitleaks (memastikan `[REDACTED]`), memeriksa isi screenshot Run #8 GitHub Actions, mengecek workflow/gitignore, serta menyusun tabel audit rubrik tanpa menyalin secret atau mengarang bukti yang belum ada. | AI menjalankan verifikasi berkas secara langsung dan menambahkan bagian audit integrasi pada `README.md` serta `JURNAL.md` atas permintaan M Gibran Khalilullah. Kebijakan tertulis Level 2 pada repository tidak diubah. |