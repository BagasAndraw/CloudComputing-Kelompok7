# Jurnal Proses — Tugas 6

## Implementasi find_successor
- Implementasi oleh Aria Restu Pambudi (2026-12-13): mengurutkan key node secara ascending, memilih node pertama dengan ID >= `key_hash`, dan mengembalikan ID node terkecil jika perlu wrap-around.
- Penanganan ring kosong: fungsi melempar `ValueError` karena tidak ada node successor yang dapat dikembalikan.
- Pengujian parsial: ID tepat, key di antara node, key di bawah ID terkecil, key di atas ID terbesar (wrap-around), ring satu node, dan ring kosong. Keenam kasus lulus; pemeriksaan parse sintaks juga lulus.
- Kendala: `git pull --ff-only` pada percobaan awal ditolak sandbox saat menulis `.git/FETCH_HEAD`; pull berhasil setelah dijalankan dengan akses Git yang diperlukan. Simulasi penuh tidak dijalankan karena `join()`, `register_kurir()`, dan `lookup()` masih berupa TODO di luar tanggung jawab ini.

## TODO 7 — register_kurir() — Bagas Dwi Andra (2026-12-13)
- Untuk menyimpan IP terkini, register_kurir() menghitung hash ID dengan hash_id() (SHA-1 modulo 256), lalu memanggil find_successor() milik Aria. Skeleton memakai satu kamus bersama. Node pemilik ditentukan oleh ring dan dicetak saat registrasi. Penulisan ulang self.data[key_hash] = (kurir_id, ip_kurir) mengganti IP untuk ID yang sama.
- Kendala ruang 8 bit adalah kemungkinan dua ID memiliki hash sama. Karena satu slot hanya memuat satu pasangan, registrasi ID berbeda pada slot terisi ditolak dengan ValueError agar data lama tetap utuh.
- Uji Python inline lulus pada ring manual 20, 80, 160. Kurir 001 dan 002 (hash 50 dan 28) menuju node 80, kurir 003 (132) menuju 160, dan wrap-0 (212) menuju 20. Uji memeriksa argumen find_successor(), pemilik pada log terhadap jarak melingkar, serta seluruh isi self.data setelah tiap penulisan. IP kurir-001 berubah dari 192.168.1.10 menjadi 192.168.1.55 tanpa menambah entri.
- Ring kosong, successor 99 yang disimulasikan tidak tersedia, dan tabrakan hash 50 menghasilkan ValueError tanpa mengubah data. Pengujian tidak memakai lookup(), join(), atau leave().

## Skenario join/leave
- Hasil sebelum & sesudah node baru bergabung: ...
- Hasil sebelum & sesudah node keluar: ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-13 | ChatGPT/Codex | Implementasikan TODO 6 `find_successor()` sesuai aturan successor Chord, uji enam kasus parsial, dan catat hasil sebenarnya di jurnal. | Mengurutkan node ID, memilih ID pertama yang >= hash key, melakukan wrap-around ke ID terkecil, serta melempar `ValueError` jika ring kosong. | Codex mengimplementasikan fungsi dan menjalankan uji terkontrol sesuai permintaan pengguna. Pengguna menyampaikan dosen mengizinkan penggunaan AI secara bebas; penggunaan AI dicatat transparan. Tidak mengklaim pengolahan ulang atau review manusia yang belum terjadi. |
| 2026-12-13 | Codex | Implementasikan TODO 7, uji registrasi dan pembaruan IP langsung pada struktur data, lalu catat hasil. | Pertahankan format kamus, gunakan successor Aria dan cegah penimpaan ID berbeda. | Codex menulis implementasi, menjalankan uji parsial dan mencatat hasil atas permintaan Bagas sesuai izin AI dari dosen yang disampaikan pengguna. |
