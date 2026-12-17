# Jurnal Proses — Tugas 13

## Proses audit
- Memeriksa status dan branch Git, lima commit terakhir, file yang dilacak di folder Tugas 13, README, AUDIT-TEMPLATE, JURNAL, serta isi `app/bad_app.py`.
- Ditemukan satu `bad_app.py` yang dilacak di repository. Tidak ditemukan salinan source terpisah untuk development, testing, atau production; `fixed_app.py` juga belum tersedia. Repository tugas ini tidak menyediakan bukti mengenai codebase produksi FoodGo atau proses deploy-nya.
- Tidak menetapkan pelanggaran Factor I pada `bad_app.py`: file tersebut tidak menunjukkan pengelolaan codebase maupun proses deploy. Kesimpulan dibatasi pada artefak yang tersedia; kepatuhan deployment FoodGo belum dapat dipastikan. URL/kredensial hardcoded, dependency yang belum dideklarasikan, dan path log lokal bukan temuan Factor I.
- Rekomendasi audit: pertahankan satu codebase FoodGo di version control dan jangan membuat salinan source per lingkungan. Saat mempromosikan rilis, gunakan artefak dari commit/tag yang diuji dan dapat ditelusuri; beberapa deploy dapat menjalankan versi berbeda dari codebase yang sama.
- Kendala Git: `git pull --ff-only origin main` pertama kali ditolak sandbox saat membuka `.git/FETCH_HEAD`; pengambilan remote berhasil setelah izin eskalasi, dan branch sudah up to date sebelum pengeditan.
- Aria menyampaikan klarifikasi dosen bahwa penggunaan AI untuk Tugas 13 diperbolehkan. Teks kebijakan AI yang ada di repository tidak diubah.

## Proses perbaikan
- Kendala saat membuat `fixed_app.py`: ...
- Factor II — Bagas Dwi Andra: mengaudit import dan menemukan dependency langsung `requests` pada `bad_app.py`, membuat `app/requirements.txt` dengan versi terkunci `requests==2.34.2`, serta mengisi temuan dan perbaikan Factor II di template audit. Pengguna menjalankan instalasi pada virtual environment dan mengonfirmasi pemasangan serta import berhasil dengan versi 2.34.2. Screenshot terminal tersedia di `bukti/factor-ii-requests-install-import.png`. Percobaan awal gagal karena requirements belum tersedia ketika perintah pertama dijalankan.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-18 | Codex | Audit dependency bad_app.py, pin requests, isi Factor II dan catat uji instalasi. | requests 2.34.2 terpasang dan berhasil diimpor berdasarkan screenshot terminal dari pengguna. | Codex menyiapkan requirements dan laporan. Pengguna menjalankan uji serta memberikan screenshot. |
| 2026-12-16 | Codex | Audit Factor I dengan memeriksa codebase yang dilacak, kemungkinan salinan untuk development/testing/production, serta apakah `bad_app.py` memberi bukti pelanggaran; isi bagian Factor I dan catat kontribusi secara faktual. | Setelah memeriksa repository dan definisi resmi Factor I, tidak ditemukan pelanggaran langsung di `bad_app.py`; repository juga tidak membuktikan proses deploy FoodGo. Disarankan satu codebase terlacak dengan beberapa deploy yang dapat menjalankan revisi berbeda dan rilis yang dapat ditelusuri. | Temuan ditulis berdasarkan file dan status repository yang diperiksa, serta dibandingkan dengan definisi Factor I resmi. AI digunakan untuk membantu analisis dan penyusunan; Aria perlu meninjau serta memahami isi audit sebelum submission. |
