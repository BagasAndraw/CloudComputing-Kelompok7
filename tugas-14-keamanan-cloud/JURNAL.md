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
- Workflow di `.github/workflows/tugas-14-ci-example.yml` menggunakan `DUMMY_API_KEY` dari repository secret sebagai environment variable. Langkah memeriksa variabel tersedia dan menggunakannya untuk validasi/penghitungan panjang tanpa mencetak nilainya atau mengirim request keluar.
- Workflow gagal dengan pesan yang menyebut nama secret jika nilainya belum tersedia atau kosong. Secret belum dibuat oleh Codex; pemilik repository perlu membuat nilai dummy melalui Settings → Secrets and variables → Actions.
- Trigger `workflow_dispatch` dipertahankan. Trigger `push` untuk branch `main` tetap dibatasi ke `tugas-14-keamanan-cloud/**`.
- Pemeriksaan lokal: YAML berhasil diparse dengan Ruby Psych; `workflow_dispatch`, trigger `push`, filter path, dan ekspresi `secrets.DUMMY_API_KEY` diverifikasi. Uji shell dengan variabel kosong ditolak dan uji nilai dummy berhasil tanpa menampilkan nilai. `git diff --check` juga lulus.
- Push memicu run GitHub Actions `50121613339`: checkout berhasil, tetapi step penggunaan secret gagal. Metadata publik run tidak menjelaskan apakah secret belum dibuat atau kosong; pemilik perlu memeriksa pengaturan secret lalu menjalankan workflow kembali.
- Screenshot run GitHub belum tersedia. Jangan buat bukti pengganti; simpan screenshot asli ke `bukti/` setelah pemilik mengatur secret dummy dan run ulang berhasil.
- Tidak ada nilai secret yang ditulis ke repository, jurnal, atau output. Tidak ada akses key cloud nyata yang digunakan.

## Analisis Shared Responsibility — Bagas Dwi Andra (2026-12-18)
- Menelaah pembagian tanggung jawab penyedia cloud dan pengguna untuk access key yang terpublikasi, termasuk infrastruktur, IAM, repository/CI/CD, pemantauan, dan respons.
- Mengaitkan rekomendasi dengan hasil scan Aria. Alert pada bad_app.py disebut README sebagai nilai dummy latihan, sehingga jurnal tidak mengklaim ada credential cloud aktif yang bocor.
- Mencatat pencegahan melalui secret manager/environment, hak minimum, dan perlindungan repository; respons untuk key nyata mencakup revoke/rotate serta pemeriksaan audit log.
- AI digunakan untuk membantu menyusun analisis dan dokumentasi. Tidak mengubah report Gitleaks Aria, workflow Brian, atau bagian Least Privilege milik Andra.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Codex | Membaca instruksi Tugas 14, memeriksa cara menjalankan Gitleaks seluruh riwayat, menganalisis temuan dengan report yang tidak membocorkan secret, dan mendokumentasikan hasil scan. | Gunakan `detect` yang tersedia pada versi 8.30.1 dengan `--redact=100`; simpan report mentah sementara dan buat salinan JSON yang hanya mempertahankan metadata temuan serta meredaksi `Match`/`Secret`. Klasifikasikan alert di Tugas 13 sebagai fixture dummy sesuai README, bukan kredensial aktif. | Hasil disusun berdasarkan output scan aktual dan README Tugas 14. Report mentah dibuang setelah salinan yang direduksi divalidasi sebagai JSON; nilai sensitif tidak disalin ke dokumentasi. |
| 2026-12-18 | Codex | Analisis tanggung jawab penyedia dan pengguna pada kasus access key yang masuk repository publik, serta catat kontribusi Bagas. | Penyedia mengamankan infrastruktur dan menyediakan kontrol; pengguna menjaga credential, IAM, repository, dan menangani rotasi serta audit ketika terjadi kebocoran. | Codex menyusun bagian analisis dan jurnal. Hasil Gitleaks Aria dipertahankan dan alert dummy tidak disebut sebagai credential aktif. |
| 2026-12-18 | ChatGPT/Codex | Membantu implementasi workflow secret Tugas 14 dan dokumentasi pemanggilan secret, masking, prasyarat manual, serta status pengujian. | Ambil `DUMMY_API_KEY` dari GitHub Secrets melalui environment variable, periksa ketersediaan tanpa mencetak nilai, pertahankan trigger manual dan filter path, serta jangan mengklaim pengujian GitHub sebelum run nyata. | Mereview saran AI, memverifikasi bahwa ekspresi `${{ secrets.DUMMY_API_KEY }}` sudah benar, memeriksa logika shell untuk kasus kosong dan nilai dummy, serta memastikan tidak ada nilai secret yang tercetak. Langkah pembuatan secret dan pengambilan screenshot ditangani sendiri setelah run nyata tersedia. |
