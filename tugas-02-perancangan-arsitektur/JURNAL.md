# Jurnal Proses — Tugas 2

## [Tanggal]
- Opsi arsitektur yang dipertimbangkan: ...
- Kenapa akhirnya pilih [SOA/Pub-Sub]: ...
- Revisi diagram (versi 1 → versi 2, apa yang berubah dan kenapa): ...

## Catatan kontribusi Aria — 2026-12-13
- Atas permintaan Aria Restu Pambudi, Codex mengevaluasi dan memperbaiki justifikasi pemilihan SOA + Publish-Subscribe di README. Diagram tidak diubah. Belum ada diskusi atau review anggota lain yang dilakukan dalam sesi ini.

## Catatan kontribusi Bagas Dwi Andra (103072400144) — 2026-12-13
- Atas permintaan Bagas, Codex meninjau diagram setelah revisi Aria. Versi awal memakai label subscribe pada panah keluar broker dan mengelompokkan seluruh layanan inti sebagai sinkron. Revisi membedakan pengiriman event, panggilan sinkron, dan push ke aplikasi serta menjelaskan peran kedua penerima OrderPaid.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-13 | ChatGPT/Codex | Evaluasi apakah kombinasi SOA + Publish-Subscribe sesuai dengan kebutuhan FoodGo; periksa kecocokan justifikasi dengan diagram dan Tugas 1; perbaiki bagian pemilihan arsitektur dan catat kontribusi/penggunaan AI secara jujur. | Memisahkan keputusan batas layanan SOA dari pola request-response yang dipilih untuk panggilan inti; menjelaskan bahwa event pascapembayaran mengurangi ketergantungan runtime pada konsumen notifikasi/kurir; memperjelas konsekuensi jika seluruh checkout dibuat asinkron dan mengingatkan bahwa panggilan inti tetap membutuhkan timeout/penanganan kegagalan. | Codex menyunting langsung bagian justifikasi atas permintaan pengguna. Pengguna menyampaikan dosen telah mengizinkan AI secara bebas. Belum ada pengolahan ulang, diskusi, atau review manusia yang tercatat dalam sesi ini; aturan tertulis repository tidak diubah. |
| 2026-12-13 | Codex | Evaluasi dan perbaiki diagram Mermaid FoodGo, hubungan komponen, dan penjelasannya sesuai pilihan Aria. Periksa hasil dan catat penggunaan AI. | Bedakan arah permintaan dan pengiriman event. Perjelas hasil checkout, distribusi OrderPaid, dan pembaruan status melalui CourierAssigned. | Codex langsung menyunting diagram, penjelasan, dan jurnal berdasarkan izin penggunaan AI yang disampaikan Bagas. Tidak ada diskusi atau review manusia yang tercatat dalam sesi ini. |
