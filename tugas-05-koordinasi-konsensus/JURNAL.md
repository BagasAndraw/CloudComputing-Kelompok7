# Jurnal Proses — Tugas 5

## Implementasi Bully
- TODO 1 (Aria Restu Pambudi): mengimplementasikan penanganan ELECTION, OK, dan COORDINATOR pada `on_message()`.
- Keputusan implementasi: menggunakan `threading.Event` (`ok_received`) sebagai sinyal thread-safe untuk balasan OK; TODO 2 perlu memanggil `clear()` sebelum election baru; menjalankan `start_election()` pada thread daemon terpisah agar handler tidak menunggu proses election; memperbarui `leader_id` di dalam `self.lock`.
- Kendala: `git pull --ff-only` awalnya tidak dapat menulis `.git/FETCH_HEAD` di sandbox; pengulangan dengan izin akses Git berhasil dan branch sudah up to date. Perintah uji inline pertama tidak berhasil diluncurkan dengan working directory eksplisit; tes berjalan pada pengulangan dari direktori repository.
- Pengujian parsial: parse sintaks Python, uji ELECTION dengan stub untuk memastikan balasan OK dan pemanggilan election tidak memblokir handler, uji Event untuk sender lebih tinggi/rendah, serta uji update coordinator dari beberapa thread. Semua pemeriksaan parsial tersebut lulus. Tidak menjalankan simulasi 5 proses; TODO 2-4 belum dikerjakan.

### TODO 2 — Bagas Dwi Andra (103072400144), 2026-12-13
- start_election() mengabaikan pemicu lokal yang tumpang tindih, membersihkan leader lama dan ok_received, lalu mengirim ELECTION ke setiap ID lebih tinggi. Koneksi gagal tidak menghentikan pengiriman berikutnya. Tanpa kandidat lebih tinggi, node langsung memanggil declare_leader().
- Setelah pengiriman, node menunggu maksimal ELECTION_TIMEOUT. Tanpa OK atau koordinator lebih tinggi, node memanggil declare_leader(). Setelah OK, node memberi waktu satu ELECTION_TIMEOUT lagi untuk COORDINATOR. Jika pesan itu tidak datang, leader tetap belum diketahui dan putaran berikutnya dapat dimulai.
- Integrasi TODO 1 memakai Event Aria yang sama. Condition pada self.lock memungkinkan handler OK dan COORDINATOR membangunkan penunggu tanpa polling. Uji awal menemukan salah nama atribut Condition pada handler COORDINATOR. Setelah koreksi, uji ulang lulus.
- Uji Python inline dengan mock send_message dan declare_leader memeriksa node 5, tujuan node 3 hanya ke 4 dan 5, kegagalan koneksi, sinyal lama, dan timeout sekitar 2 detik. Uji thread dengan timeout 0,25 detik memeriksa pemicu bersamaan, OK lalu COORDINATOR, COORDINATOR lebih dahulu, OK tanpa COORDINATOR, dan pemilihan ulang. Belum menguji lima proses, broadcast TODO 3, atau monitor TODO 4.

### TODO 3 — Brian Alfredo Adhita Putra (103072400165), 2026-12-13
- `declare_leader()` menetapkan `leader_id` di dalam `self.lock`, lalu menyebarkan pesan `COORDINATOR` melalui `send_message()` ke semua peer selain dirinya sendiri. Daftar peer diurutkan agar urutan pengiriman deterministik.
- Jika `leader_id` sudah menunjuk node ini, pemanggilan berulang tidak mengirim ulang broadcast. Jika state sudah berisi leader dengan ID lebih tinggi, node tidak menimpanya. Kegagalan kirim yang ditandai `False` dicatat untuk peer terkait dan pengiriman ke peer selanjutnya tetap dilakukan.
- Pengujian parsial inline dengan mock memeriksa parse sintaks, update leader lokal, broadcast ke semua peer selain diri sendiri, kelanjutan setelah peer tidak terjangkau, penekanan deklarasi berulang, guard leader ber-ID lebih tinggi, penerimaan `COORDINATOR` oleh `on_message()`, dan beberapa pemanggilan deklarasi bersamaan. Semua pemeriksaan tersebut lulus. Kegagalan peer dan broadcast diuji dengan mock, bukan melalui lima proses/socket nyata. TODO 4 belum dikerjakan; pemilihan ulang setelah leader mati belum diuji.
- Belum ada kendala integrasi yang ditemukan pada interface `send_message()` atau format `COORDINATOR`. Tidak ada diskusi atau review anggota lain yang tercatat dalam sesi ini.
### TODO 4 — M Andra Putra Hendriyanto (103072400138), 2026-12-17

- `monitor_leader()` melakukan pemeriksaan ketersediaan leader secara periodik dengan interval tiga detik. Pemeriksaan menggunakan `socket.create_connection()` dengan timeout satu detik berdasarkan port leader yang tersimpan pada `self.peers`.
- Menggunakan `self.lock` untuk membaca dan memeriksa kembali `leader_id` secara thread-safe serta memanfaatkan `self.election_lock` untuk menghindari pemicu election yang tumpang tindih. Node yang sedang menjadi leader tidak melakukan pemeriksaan terhadap dirinya sendiri.
- Jika leader tidak diketahui atau tidak dapat dijangkau, node memanggil `start_election()` untuk memulai pemilihan leader baru. Pemeriksaan ulang terhadap `leader_id` dilakukan untuk mengurangi kemungkinan election yang tidak diperlukan ketika coordinator telah berubah.
- Kendala: pemeriksaan sintaks pertama gagal karena perintah dijalankan dari direktori `src` dengan path `src/node.py`. Setelah kembali ke direktori Tugas 5, pemeriksaan menggunakan `python -m py_compile src/node.py` berhasil tanpa error.
- Pengujian parsial: pemeriksaan sintaks Python berhasil. Pengujian lima proses, deteksi kegagalan leader, dan pemilihan ulang masih perlu dilakukan untuk memverifikasi integrasi TODO 1–4.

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
| 2026-12-13 | Codex | Implementasikan dan uji TODO 2 dengan mekanisme OK Aria serta catat integrasinya. | Gunakan kembali ok_received, batasi waktu tunggu dan cegah putaran lokal bersamaan. | Codex menulis kode, menguji, memperbaiki kesalahan, dan memperbarui jurnal atas permintaan Bagas sesuai klarifikasi izin AI dari dosen yang disampaikan pengguna. |
| 2026-12-13 | ChatGPT/Codex | Implementasikan TODO 3 `declare_leader()` sesuai protokol aktual; broadcast `COORDINATOR` ke peer selain diri sendiri; tangani peer yang tidak terjangkau, state thread-safe, dan deklarasi berulang; lakukan pengujian parsial serta catat hasilnya. | Menggunakan lock untuk menetapkan state dan menolak klaim jika leader lebih tinggi sudah diketahui; broadcast melalui `send_message()` serta mencatat peer yang gagal tanpa menghentikan peer berikutnya. | Codex menulis implementasi dan menjalankan uji inline bermock atas permintaan pengguna yang menyatakan dosen mengizinkan penggunaan AI secara bebas. Hasil yang dicatat hanya uji parsial yang benar-benar dijalankan; tidak ada klaim uji lima proses. Aturan AI tertulis di repository tidak diubah. |
| 2026-12-17 | ChatGPT | Membantu implementasi TODO 4 `monitor_leader()`, pemeriksaan sintaks, dan penyusunan langkah pengujian leader failure. | Menggunakan koneksi TCP dengan timeout, pemeriksaan leader secara periodik, serta mekanisme lock dan election yang sudah tersedia. | ChatGPT memberikan contoh implementasi dan membantu debugging. Kode diterapkan pada repository lokal dan pemeriksaan sintaks dilakukan langsung oleh Andra Putra (Bimba). Hasil pengujian integrasi akan dicatat berdasarkan percobaan aktual. |