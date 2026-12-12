# Jurnal Proses — Tugas 5

## Implementasi Bully
- TODO 1 (Aria Restu Pambudi): mengimplementasikan penanganan ELECTION, OK, dan COORDINATOR pada `on_message()`.
- Keputusan implementasi: menggunakan `threading.Event` (`ok_received`) sebagai sinyal thread-safe untuk balasan OK; TODO 2 perlu memanggil `clear()` sebelum election baru; menjalankan `start_election()` pada thread daemon terpisah agar handler tidak menunggu proses election; memperbarui `leader_id` di dalam `self.lock`.
- Kendala: `git pull --ff-only` awalnya tidak dapat menulis `.git/FETCH_HEAD` di sandbox; pengulangan dengan izin akses Git berhasil dan branch sudah up to date. Perintah uji inline pertama tidak berhasil diluncurkan dengan working directory eksplisit; tes berjalan pada pengulangan dari direktori repository.
- Pengujian parsial: parse sintaks Python, uji ELECTION dengan stub untuk memastikan balasan OK dan pemanggilan election tidak memblokir handler, uji Event untuk sender lebih tinggi/rendah, serta uji update coordinator dari beberapa thread. Semua pemeriksaan parsial tersebut lulus. Tidak menjalankan simulasi 5 proses; TODO 2-4 belum dikerjakan.

## Skenario 1: Start normal
- Leader yang terpilih: ...
- Log/observasi: ...

## Skenario 2: Leader dimatikan
- Leader baru yang terpilih: ...
- Berapa lama waktu sampai leader baru terdeteksi: ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-13 | ChatGPT/Codex | Implementasikan TODO 1 `on_message()` untuk ELECTION, OK, dan COORDINATOR; gunakan state thread-safe, uji bagian sendiri, dan catat hasil aktual di jurnal. | Menambahkan Event sebagai sinyal balasan OK; menjalankan pemanggilan election pada thread daemon agar penantian pada TODO 2 tidak menahan handler; menjaga penulisan `leader_id` dengan lock. | Codex mengimplementasikan dan menguji perubahan langsung atas permintaan pengguna. Pengguna menyampaikan bahwa dosen mengizinkan penggunaan AI secara bebas; catatan ini merekam bantuan AI secara transparan. Tidak ada pengolahan ulang atau review manusia yang diklaim. |
