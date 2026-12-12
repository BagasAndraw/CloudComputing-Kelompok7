# Jurnal Proses — Tugas 6

## Implementasi find_successor
- Implementasi oleh Aria Restu Pambudi (2026-12-13): mengurutkan key node secara ascending, memilih node pertama dengan ID >= `key_hash`, dan mengembalikan ID node terkecil jika perlu wrap-around.
- Penanganan ring kosong: fungsi melempar `ValueError` karena tidak ada node successor yang dapat dikembalikan.
- Pengujian parsial: ID tepat, key di antara node, key di bawah ID terkecil, key di atas ID terbesar (wrap-around), ring satu node, dan ring kosong. Keenam kasus lulus; pemeriksaan parse sintaks juga lulus.
- Kendala: `git pull --ff-only` pada percobaan awal ditolak sandbox saat menulis `.git/FETCH_HEAD`; pull berhasil setelah dijalankan dengan akses Git yang diperlukan. Simulasi penuh tidak dijalankan karena `join()`, `register_kurir()`, dan `lookup()` masih berupa TODO di luar tanggung jawab ini.

## Skenario join/leave
- Hasil sebelum & sesudah node baru bergabung: ...
- Hasil sebelum & sesudah node keluar: ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-13 | ChatGPT/Codex | Implementasikan TODO 6 `find_successor()` sesuai aturan successor Chord, uji enam kasus parsial, dan catat hasil sebenarnya di jurnal. | Mengurutkan node ID, memilih ID pertama yang >= hash key, melakukan wrap-around ke ID terkecil, serta melempar `ValueError` jika ring kosong. | Codex mengimplementasikan fungsi dan menjalankan uji terkontrol sesuai permintaan pengguna. Pengguna menyampaikan dosen mengizinkan penggunaan AI secara bebas; penggunaan AI dicatat transparan. Tidak mengklaim pengolahan ulang atau review manusia yang belum terjadi. |
