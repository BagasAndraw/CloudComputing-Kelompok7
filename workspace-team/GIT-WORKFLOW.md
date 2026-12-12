# GIT WORKFLOW — Cloud Computing Kelompok 7

## 1. Tujuan

Dokumen ini mengatur penggunaan Git dan GitHub agar perubahan dari setiap anggota dapat digabungkan dengan aman ke branch `main`.

Ketentuan kelompok:
- Hanya menggunakan satu branch utama: `main`.
- Setiap anggota bekerja menggunakan clone repository masing-masing di laptop.
- Pengerjaan dapat berlangsung bersamaan.
- Proses push ke `main` dilakukan secara bergantian.
- Setiap anggota menggunakan identitas Git miliknya sendiri.

## 2. Prinsip Utama

1. Jangan mengerjakan langsung menggunakan satu working directory yang dipakai bersama oleh semua anggota.
2. Jangan melakukan push secara bersamaan.
3. Jangan menimpa perubahan anggota lain.
4. Jangan menggunakan `git push --force`.
5. Jangan mengubah author atau committer untuk menyamarkan identitas.
6. Jangan melakukan commit terhadap file yang bukan bagian pekerjaan sendiri.
7. Selalu periksa perubahan sebelum commit dan push.

## 3. Persiapan Awal

Pastikan Git sudah terpasang dan identitas Git sesuai dengan anggota yang sedang bekerja.

Periksa:

```bash
git --version
git config user.name
git config user.email
```

Jika belum diatur, gunakan identitas asli anggota:

```bash
git config user.name "Nama Anggota"
git config user.email "email-github-anggota"
```

Jangan menggunakan identitas anggota lain.

## 4. Alur Memulai Pekerjaan

Sebelum mulai mengubah file:

```bash
git status
git fetch origin
git pull --ff-only origin main
```

Tujuan:
- Memastikan working directory diketahui kondisinya.
- Mengambil informasi terbaru dari remote.
- Memperbarui branch lokal tanpa membuat merge commit otomatis.

Jika `git pull --ff-only` gagal karena branch lokal sudah menyimpang dari remote, jangan langsung melakukan reset. Periksa status dan riwayat commit terlebih dahulu.

## 5. Alur Pengerjaan

Setelah repository diperbarui:

1. Kerjakan bagian yang telah disepakati.
2. Ubah hanya file yang termasuk ruang lingkup pekerjaan sendiri.
3. Simpan progres secara berkala.
4. Jalankan pengujian yang relevan.
5. Periksa perubahan sebelum commit.

Gunakan:

```bash
git status
git diff
```

Pastikan tidak ada perubahan yang tidak berkaitan.

## 6. Prosedur Commit

Sebelum commit, pastikan:
- Perubahan sudah diperiksa.
- File yang diubah memang bagian pekerjaan sendiri.
- Tidak ada credential atau file sensitif.
- Pengujian yang relevan sudah dilakukan.

Stage hanya file yang diperlukan:

```bash
git add path/file-yang-dikerjakan
```

Periksa staging:

```bash
git diff --cached
```

Kemudian commit:

```bash
git commit -m "Tugas X: deskripsi perubahan"
```

Contoh:

```bash
git commit -m "Tugas 3: menambahkan simulasi worker thread"
```

Jangan menggunakan `git add .` secara otomatis tanpa memeriksa apakah terdapat perubahan milik anggota lain.

## 7. Prosedur Push Bergantian

Push dilakukan menggunakan sistem antrean yang disepakati di grup.

Sebelum push:

```bash
git fetch origin
git pull --rebase origin main
```

Jika proses rebase berhasil dan tidak ada konflik:

```bash
git push origin main
```

Setelah push berhasil:

```bash
git status
git log -1 --oneline
```

Laporkan kepada grup bahwa push telah selesai sehingga anggota berikutnya dapat melanjutkan.

### Aturan Antrean

- Hanya satu anggota yang melakukan push pada satu waktu.
- Anggota berikutnya menunggu konfirmasi push anggota sebelumnya.
- Anggota yang sedang mendapat giliran harus memastikan remote sudah terbaru.
- Jika push ditolak karena remote berubah, hentikan proses dan lakukan pemeriksaan ulang.
- Jangan melakukan push berulang kali tanpa memahami penyebab penolakan.

Catatan: prompt Codex saja tidak dapat membuat antrean yang benar-benar tersinkronisasi di lima laptop. Antrean harus dikoordinasikan melalui grup atau mekanisme koordinasi lain.

## 8. Penanganan Konflik

Jika terjadi konflik saat pull atau rebase:

1. Hentikan proses otomatis.
2. Jangan menghapus perubahan anggota lain.
3. Periksa file yang mengalami konflik.
4. Identifikasi pemilik perubahan.
5. Minta koordinasi anggota terkait.
6. Selesaikan konflik berdasarkan kesepakatan.
7. Jalankan pengujian kembali.
8. Lanjutkan proses Git setelah konflik benar-benar selesai.

Jika tidak yakin, jangan melakukan commit atau push.

## 9. Larangan Operasi Berisiko

Jangan menjalankan perintah berikut tanpa persetujuan eksplisit dan pemeriksaan manusia:

```bash
git push --force
git reset --hard
git clean -fd
git checkout -- .
git restore .
```

Jangan menghapus branch atau tag remote secara otomatis.

Jangan menggunakan `git rebase` untuk menulis ulang commit yang sudah dipublikasikan ke branch bersama `main`.

## 10. Otomatisasi oleh Codex CLI

Codex boleh membantu menjalankan operasi Git berikut:
- Memeriksa status repository.
- Memeriksa diff.
- Melakukan fetch dan pull.
- Melakukan staging file yang sudah diperiksa.
- Membuat commit.
- Melakukan push ke `main`.

Namun, commit dan push otomatis hanya boleh dilakukan apabila anggota yang sedang bekerja telah memberikan persetujuan eksplisit untuk tindakan tersebut.

Sebelum commit dan push otomatis:
1. Pastikan anggota sedang mendapat giliran push.
2. Pastikan working directory tidak berisi perubahan asing.
3. Pastikan identitas Git benar.
4. Pastikan file yang akan di-commit sesuai ruang lingkup.
5. Pastikan pengujian yang diwajibkan telah dijalankan.
6. Pastikan tidak ada konflik.
7. Jangan menggunakan force push.

Jika salah satu pemeriksaan gagal, hentikan otomatisasi dan laporkan masalahnya.

## 11. Format Laporan Setelah Push

Setelah push berhasil, berikan laporan:

```text
GIT REPORT

Anggota:
Tugas:
Branch: main

File yang diubah:
- ...

Commit:
- ...

Pengujian:
- ...

Push:
Berhasil / Gagal

Catatan:
- ...
```

Jangan menyatakan push berhasil sebelum Git mengonfirmasi keberhasilannya.

## 12. Submission Tugas

Untuk submission akhir, ikuti ketentuan pada `HANDBOOK.md` dan README tugas terkait.

Handbook menjelaskan penggunaan Git tag dengan format:

```bash
git tag tugas-XX-submit
git push origin tugas-XX-submit
```

Pastikan semua perubahan tugas sudah masuk ke `main` sebelum membuat tag.

Jangan membuat atau memindahkan tag submission secara otomatis tanpa persetujuan anggota yang bertanggung jawab atas pengumpulan tugas.