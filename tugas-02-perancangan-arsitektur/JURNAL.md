# Jurnal Proses — Tugas 2

## [Tanggal]
- Opsi arsitektur yang dipertimbangkan: ...
- Kenapa akhirnya pilih [SOA/Pub-Sub]: ...
- Revisi diagram (versi 1 → versi 2, apa yang berubah dan kenapa): ...

## Catatan kontribusi Aria — 2026-12-13
- Atas permintaan Aria Restu Pambudi, Codex mengevaluasi dan memperbaiki justifikasi pemilihan SOA + Publish-Subscribe di README. Diagram tidak diubah. Belum ada diskusi atau review anggota lain yang dilakukan dalam sesi ini.

## Catatan kontribusi Bagas Dwi Andra (103072400144) — 2026-12-13
- Atas permintaan Bagas, Codex meninjau diagram setelah revisi Aria. Versi awal memakai label subscribe pada panah keluar broker dan mengelompokkan seluruh layanan inti sebagai sinkron. Revisi membedakan pengiriman event, panggilan sinkron, dan push ke aplikasi serta menjelaskan peran kedua penerima OrderPaid.

## Catatan kontribusi Brian Alfredo Adhita Putra (103072400165) — 2026-12-13
- Menyusun skenario satu pesanan dari permintaan katalog sampai status penugasan kurir berdasarkan diagram komponen terbaru. Bagian baru merinci respons sinkron untuk katalog, validasi, dan pembayaran; distribusi asinkron `OrderPaid` dan `CourierAssigned`; serta batas kegagalan yang sudah dinyatakan oleh rancangan. Diagram tidak diubah. Tidak ada diskusi kelompok atau review anggota lain yang tercatat dalam sesi ini.

## Catatan kontribusi M Gibran Khalilullah (103072430014) — 2026-12-17
- Melakukan integrasi akhir dan pemeriksaan kesesuaian rubrik terhadap Bagian 1–5 pada `README.md` (justifikasi SOA + Pub-Sub, validitas sintaks diagram Mermaid, kesesuaian skenario end-to-end dengan diagram, serta analisis coupling dan trade-off).
- Tidak ditemukan placeholder, duplikasi bagian, atau kontradiksi antarbagian; konten anggota sebelumnya tidak diubah. Menambahkan ringkasan pemeriksaan integrasi & rubrik pada Bagian 6 `README.md`.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-13 | ChatGPT/Codex | Evaluasi apakah kombinasi SOA + Publish-Subscribe sesuai dengan kebutuhan FoodGo; periksa kecocokan justifikasi dengan diagram dan Tugas 1; perbaiki bagian pemilihan arsitektur dan catat kontribusi/penggunaan AI secara jujur. | Memisahkan keputusan batas layanan SOA dari pola request-response yang dipilih untuk panggilan inti; menjelaskan bahwa event pascapembayaran mengurangi ketergantungan runtime pada konsumen notifikasi/kurir; memperjelas konsekuensi jika seluruh checkout dibuat asinkron dan mengingatkan bahwa panggilan inti tetap membutuhkan timeout/penanganan kegagalan. | Codex menyunting langsung bagian justifikasi atas permintaan pengguna. Pengguna menyampaikan dosen telah mengizinkan AI secara bebas. Belum ada pengolahan ulang, diskusi, atau review manusia yang tercatat dalam sesi ini; aturan tertulis repository tidak diubah. |
| 2026-12-13 | Codex | Evaluasi dan perbaiki diagram Mermaid FoodGo, hubungan komponen, dan penjelasannya sesuai pilihan Aria. Periksa hasil dan catat penggunaan AI. | Bedakan arah permintaan dan pengiriman event. Perjelas hasil checkout, distribusi OrderPaid, dan pembaruan status melalui CourierAssigned. | Codex langsung menyunting diagram, penjelasan, dan jurnal berdasarkan izin penggunaan AI yang disampaikan Bagas. Tidak ada diskusi atau review manusia yang tercatat dalam sesi ini. |
| 2026-12-13 | ChatGPT/Codex | Periksa skenario end-to-end pada README Tugas 2 terhadap diagram terbaru; susun urutan komunikasi sinkron/asinkron, respons, dan dampak kegagalan tanpa menambah mekanisme yang belum dirancang; perbarui jurnal. | Menguraikan langkah katalog, validasi, pembayaran, penerbitan `OrderPaid`, tindak lanjut subscriber, serta `CourierAssigned`; membedakan request-response checkout dari pemrosesan event oleh broker dan menandai kegagalan broker/retry subscriber sebagai belum ditentukan. | Codex menulis dan memasukkan skenario serta tabel komunikasi langsung ke README atas permintaan pengguna yang menyatakan dosen mengizinkan AI secara bebas. Belum ada pengolahan ulang atau review manusia yang tercatat; aturan tertulis repository tidak diubah. |
| 2026-12-17 | ChatGPT | Membantu menyusun analisis coupling dan trade-off berdasarkan arsitektur SOA + Publish-Subscribe, diagram komponen, dan skenario end-to-end FoodGo. | AI membantu menjelaskan pengurangan ketergantungan antarlayanan, coupling yang masih tersisa, serta trade-off deployment, konsistensi data, Message Broker, monitoring, dan debugging. | ChatGPT memberikan contoh analisis dan catatan kontribusi untuk ditinjau oleh M Andra Putra Hendriyanto. Analisis disesuaikan dengan rancangan yang sudah tersedia tanpa mengubah diagram atau pekerjaan anggota sebelumnya. Kebijakan AI tertulis pada repository tidak diubah. |
| 2026-12-17 | Antigravity AI | Melakukan audit integrasi akhir, verifikasi sintaks diagram Mermaid, dan pengecekan rubrik Tugas 2 untuk M Gibran Khalilullah tanpa mengubah bagian anggota sebelumnya. | AI memeriksa konsistensi antara Bagian 1–5 `README.md` (komponen, alur sinkron/asinkron, event `OrderPaid`/`CourierAssigned`, dan keterkaitan dengan Tugas 1) serta menyusun ringkasan pemeriksaan rubrik. | AI menambahkan ringkasan review integrasi pada Bagian 6 `README.md` serta catatan kontribusi dan log ini di `JURNAL.md` atas permintaan M Gibran Khalilullah untuk ditinjau sebelum commit/push. Kebijakan tertulis Level 2 pada repository tidak diubah. |