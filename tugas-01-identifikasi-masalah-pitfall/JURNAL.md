# Jurnal Proses — Tugas 1

> Isi jurnal ini selama proses diskusi berlangsung, bukan ditulis ulang rapi di akhir. Tulis dengan gaya bebas — poin diskusi, kebuntuan, perubahan pikiran.

## [Tanggal diskusi 1]
- Peserta: [nama-nama yang hadir]
- Poin diskusi: ...
- Perbedaan pendapat (jika ada): ...

## [Tanggal diskusi 2]
- ...

## Review Silang
- 2026-12-13 — Atas permintaan Bagas Dwi Andra (103072400144), Codex meninjau Pitfall 3 karya Brian. Bukti, alasan, mekanisme beban, dan dampak sudah sesuai skenario. Solusi belum membedakan pemisahan proses dari penambahan kapasitas server. Codex memperjelas kapan pekerja notifikasi perlu dipisah atau dipindahkan serta risiko kurir terlambat menerima informasi penjemputan.
- [Nama] mengomentari analisis [Nama lain]: ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-13 | ChatGPT | Mengerjakan Pitfall 1 FoodGo, memasukkannya ke README, mencatat penggunaan AI, dan memeriksa hasil sesuai instruksi tugas. | AI menyusun analisis berdasarkan bukti asumsi jaringan selalu reliabel dan tidak adanya penanganan kegagalan pada pemanggilan pembayaran; solusi yang disarankan mencakup retry terbatas, backoff, jitter, dan idempotensi. | Atas permintaan pengguna, AI menyusun dan memasukkan teks analisis. Pengguna menyatakan dosen telah mengizinkan AI secara bebas; tidak ada diskusi atau review manusia yang tercatat dalam sesi ini, sehingga isi perlu ditinjau Aria. |
| 2026-12-13 | ChatGPT | Membaca instruksi repository, menyusun dan memasukkan analisis Pitfall 3 Scalability Bottleneck ke README, serta memeriksa perubahan. | AI mengaitkan batas kapasitas satu proses monolitik dengan persaingan sumber daya saat trafik naik; usulan konsep berupa pemisahan proses bertahap dan penskalaan instans per layanan, beserta trade-off operasional dan kompleksitas komunikasi/data. | Atas permintaan pengguna yang menyatakan dosen mengizinkan penggunaan AI secara bebas, AI menulis dan memasukkan teks analisis langsung. Belum ada pengolahan ulang, diskusi, atau review manusia yang tercatat dalam sesi ini. Aturan tertulis Level 2 dan larangan AI di repository tetap tidak diubah. |
| 2026-12-13 | Codex | Bagas meminta review enam kriteria Pitfall 3, penyempurnaan solusi dan trade-off untuk tim kecil, pencatatan jurnal, dan pemeriksaan Git. | Ukur beban sebelum memisahkan proses dan pantau usia tugas tertua untuk mendeteksi keterlambatan notifikasi. | Codex meninjau dan menyunting langsung solusi, trade-off, dan jurnal berdasarkan catatan izin AI pada sesi sebelumnya. Belum ada review manusia yang tercatat dalam sesi ini. |
| 2026-12-17 | ChatGPT | Membantu menyusun analisis Pitfall 4 Single Point of Failure berdasarkan studi kasus FoodGo dan membedakannya dari Scalability Bottleneck. | AI membantu mengidentifikasi risiko kegagalan server tunggal, dampak terhadap layanan, solusi redundansi, health check, dan trade-off pengelolaan sistem. | ChatGPT memberikan contoh analisis dan struktur jurnal untuk ditinjau oleh M Andra Putra Hendriyanto. Kebijakan AI tertulis pada repository tidak diubah. |
| 2026-12-17 | Antigravity AI | Menyusun dan memfinalisasi analisis Pitfall 2 (Latency Is Zero) untuk M Gibran Khalilullah pada `README.md` berdasarkan studi kasus FoodGo serta mencatat atribusi terhadap draf `ANALISIS-TEMPLATE.md`. | AI menyusun kaitan gejala tidak adanya timeout pada panggilan pesanan ke pembayaran dengan kelelahan thread/koneksi, *cascading failure*, solusi timeout/bulkhead/asinkron, serta trade-off kalibrasi timeout dan *eventual consistency*. | AI menyusun dan memasukkan teks analisis Pitfall 2 serta log ini ke repository atas permintaan M Gibran Khalilullah untuk ditinjau ulang sebelum commit/push. Kebijakan tertulis Level 2 pada repository tidak diubah. |
