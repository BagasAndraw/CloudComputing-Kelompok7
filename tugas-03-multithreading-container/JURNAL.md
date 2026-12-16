# Jurnal Proses — Tugas 3

## Percobaan tanpa Lock
- Pemeriksaan riwayat menunjukkan implementasi `order_simulator.py` sudah dibuat Brian pada commit `1396ac9`. Kode awal telah memiliki thread, shared counter, kondisi race yang dapat diamati, Lock, dan tiga mode CLI; kode dipertahankan tanpa perubahan. Kontribusi Aria pada sesi ini adalah audit, pengujian, analisis hasil, dan dokumentasi.
- Lima percobaan `--mode no-lock` menghasilkan counter akhir berturut-turut: 92, 87, 86, 98, dan 87 dari 100 pesanan. Pada pemanggilan `--mode both`, kondisi tanpa Lock menghasilkan 86. Semua percobaan tersebut menunjukkan lost update.
- `process_order()` membaca `processed_count`, memberi kesempatan thread lain berjalan dengan `time.sleep(0)`, lalu menulis nilai lama ditambah satu. Beberapa thread dapat membaca angka yang sama; pembaruan yang datang belakangan menimpa pembaruan thread lain.
- Kendala: pemanggilan pertama dari root repo memakai path `src/order_simulator.py`, sehingga Python tidak menemukan file. Perintah dijalankan ulang dari folder Tugas 3, sesuai instruksi, dan pengujian berhasil.

## Percobaan dengan Lock
- `--mode with-lock` menghasilkan 100 dari 100 pesanan. Mode `both` juga menghasilkan 100 pada kondisi dengan Lock. Blok `with lock:` melindungi kenaikan counter, lalu `join()` memastikan semua thread selesai sebelum hasil dibaca.
- Pemeriksaan sintaks `python -m py_compile src/order_simulator.py` selesai tanpa error.
- Pengujian ulang setelah dokumentasi: `no-lock` menghasilkan 90; `with-lock` menghasilkan 100; `both` menghasilkan 92 tanpa Lock dan 100 dengan Lock.

## Kendala Docker
- Error yang ditemui saat `docker build`/`docker run` dan cara memperbaikinya: ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Codex | Atas klarifikasi izin dosen yang disampaikan Aria, audit implementasi threading dan race condition pada `order_simulator.py`, jalankan mode `no-lock`, `with-lock`, dan `both`, lalu dokumentasikan hasil aktual tanpa mengubah bagian Docker. | Kode awal sudah memakai 10 thread untuk 100 pesanan, shared counter, `threading.Lock()`, serta ketiga mode. Lima percobaan tanpa Lock menghasilkan 92, 87, 86, 98, dan 87; dengan Lock menghasilkan 100. | Kode Brian dipertahankan setelah riwayat, implementasi, dan hasil terminal diperiksa. README, jurnal, dan file bukti diisi dengan hasil pengujian yang benar-benar dijalankan; bagian Docker tetap untuk anggota berikutnya. |
