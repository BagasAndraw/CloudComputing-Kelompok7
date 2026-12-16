# Jurnal Proses — Tugas 14

## Hasil scan Gitleaks
- Versi: Gitleaks v8.30.1 (dipasang dari modul resmi `github.com/zricethezav/gitleaks/v8` pada tag v8.30.1).
- Perintah: `gitleaks detect --source . --verbose --log-opts='--all --root --diff-merges=first-parent' --report-path <file-mentah-sementara> --redact=100`. `--all`, `--root`, dan diff merge first-parent dipakai agar seluruh refs lokal, commit awal, serta perubahan merge ikut dicakup. Gitleaks melaporkan 33 commit dipindai; `git rev-list --all --count` menghitung 34 commit yang dapat dijangkau. Kode Gitleaks menjelaskan bahwa penghitung commit dapat lebih rendah karena commit tanpa tambahan tidak dihitung. Report mentah ditulis ke file unik di direktori TEMP lokal, lalu dihapus setelah report aman dibuat.
- Hasil: 1 temuan, rule `stripe-access-token`, pada `tugas-13-saas-twelve-factor/app/bad_app.py` baris 16, commit `5bdf092f9d6d7fc84410907a34d7786e34d24132`.
- Klasifikasi: pola terdeteksi oleh rule, tetapi README Tugas 14 menyatakan kredensial pada `bad_app.py` sengaja dibuat untuk latihan dan bukan kredensial asli. Temuan dicatat sebagai contoh kredensial dummy, bukan bukti kredensial aktif; tidak ada tindakan rotasi yang dibenarkan oleh hasil scan ini saja.
- Tindak lanjut: pertahankan penjelasan bahwa nilai tersebut adalah fixture latihan, jangan masukkan nilai secret ke dokumentasi, dan rotasi/revoke kredensial jika kelak ada bukti nilai nyata pernah ter-commit. Report submission mempertahankan rule, file, commit, baris, dan fingerprint, sementara `Match` serta `Secret` diganti `[REDACTED]`.
- Kendala: Gitleaks belum tersedia di PATH. Percobaan awal `go install` memakai module path repositori saat ini dan gagal karena `go.mod` mendeklarasikan module path lama; instalasi berhasil setelah memakai path resmi yang dideklarasikan. Tidak ada kredensial yang ditampilkan di output scan karena `--redact=100` digunakan.
- Lokasi report aman: [`bukti/gitleaks-report.json`](bukti/gitleaks-report.json).

## Kendala setup GitHub Secrets/Actions
- ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Codex | Membaca instruksi Tugas 14, memeriksa cara menjalankan Gitleaks seluruh riwayat, menganalisis temuan dengan report yang tidak membocorkan secret, dan mendokumentasikan hasil scan. | Gunakan `detect` yang tersedia pada versi 8.30.1 dengan `--redact=100`; simpan report mentah sementara dan buat salinan JSON yang hanya mempertahankan metadata temuan serta meredaksi `Match`/`Secret`. Klasifikasikan alert di Tugas 13 sebagai fixture dummy sesuai README, bukan kredensial aktif. | Hasil disusun berdasarkan output scan aktual dan README Tugas 14. Report mentah dibuang setelah salinan yang direduksi divalidasi sebagai JSON; nilai sensitif tidak disalin ke dokumentasi. |
