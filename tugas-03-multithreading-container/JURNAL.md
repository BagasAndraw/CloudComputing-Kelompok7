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

## Docker — Brian Alfredo Adhita Putra - Bagas Dwi Andra
- Melengkapi tiga TODO pada Dockerfile: base image `python:3.11-slim`, perintah `pip install --no-cache-dir -r requirements.txt`, dan CMD `["python3", "src/order_simulator.py"]`.
- Build berhasil: `docker build -t foodgo-order-sim .` selesai tanpa error.
- Run container: `docker run --rm foodgo-order-sim` menghasilkan output yang sama dengan run langsung — tanpa lock counter tidak mencapai 100 (race condition terdeteksi), dengan lock selalu 100.
- Tidak ada kendala build. Flag `--no-cache-dir` ditambahkan pada pip install untuk menjaga ukuran image tetap kecil.
- Screenshot output container disimpan di [`bukti/04-docker-container-run.png`](bukti/04-docker-container-run.png).

## Kontribusi M Andra Putra Hendriyanto (103072400138) — 2026-12-18

### Lingkungan Pengujian

- **Sistem operasi:** Windows
- **Python lokal:** [versi Python]
- **Python container:** [versi Python Docker]
- **Docker image:** foodgo-order-sim-andra
- **Ukuran image:** [ukuran image]

### Hasil Pengujian

| Pengujian | Hasil Aktual |
|---|---|
| Python tanpa Lock | [jumlah] dari 100 |
| Python dengan Lock | [jumlah] dari 100 |
| Docker build | [hasil] |
| Docker tanpa Lock | [jumlah] dari 100 |
| Docker dengan Lock | [jumlah] dari 100 |

### Bukti Pengujian

- [Validasi Python lokal](bukti/05-validasi-lokal.png)
- [Validasi Docker](bukti/06-validasi-docker.png)
- [Informasi Docker image](bukti/07-gambar-docker.png)

### Catatan Integrasi

- Tidak mengubah order_simulator.py.
- Tidak mengubah Dockerfile milik anggota lain.
- Pengujian menggunakan Docker image terpisah.
- Tidak melakukan pengukuran penggunaan CPU maupun memori.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-18 | ChatGPT | Tanya flag apa yang sebaiknya ditambahkan pada pip install di Dockerfile supaya image lebih ringan. | Gunakan `--no-cache-dir` agar pip tidak menyimpan cache yang tidak diperlukan di dalam image. | Hanya flag itu yang diambil. Pemilihan base image, penulisan CMD, proses build, dan pengujian dikerjakan sendiri. |
| 2026-12-18 | ChatGPT | Meminta saran Codex untuk memberikan penyusunan analisis tentang threading, perbandingan hasil counter, dan mekanisme Lock. | Menyusun penjelasan perbedaan overhead proses dan thread, variasi hasil no-lock, serta bagian kritis yang dilindungi Lock. | Draf analisis disusun dengan merujuk angka yang tercatat di jurnal; anggota perlu meninjau dan memastikan narasi sesuai pemahamannya sebelum diserahkan. |
| 2026-12-18 | ChatGPT | Meminta panduan analisis containerization, validasi Docker, dan troubleshooting WSL serta Windows Hypervisor. | Memberikan panduan pengujian lokal, Docker build, Docker run, diagnosis kendala virtualisasi, dan kerangka dokumentasi. | Pengujian dan pengambilan screenshot dilakukan langsung oleh Andra. Dokumentasi dilengkapi berdasarkan hasil terminal aktual. |
