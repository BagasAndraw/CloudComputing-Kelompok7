# Jurnal Proses — Tugas 7

## Diskusi pemilihan model konsistensi
- Argumen yang dipertimbangkan: ...
- Kesimpulan akhir & alasan: ...

## Catatan analisis Aria Restu Pambudi — 2026-12-13
- Membandingkan Sequential Consistency dengan Eventual Consistency untuk otorisasi saldo saat pelanggan top-up melalui Jakarta lalu checkout melalui Bandung.
- Kesimpulan: Sequential Consistency lebih sesuai untuk urutan operasi saldo; Eventual Consistency saja tidak menjamin replika Bandung sudah menerima top-up saat keputusan checkout dibuat. Read-Your-Writes tetap diperlukan untuk menjaga visibilitas top-up pelanggan lintas wilayah. Sequential consistency juga bukan jaminan waktu nyata atau transaksi debit atomik.
- Dampak bisnis yang dianalisis: saldo stale yang rendah dapat menolak pesanan sah; saldo stale yang tinggi setelah debit dapat mengizinkan pengeluaran berlebih dan menimbulkan selisih pencatatan. Koordinasi replika dapat menambah latensi atau menunda keputusan saat wilayah lain tidak terjangkau.
- Pengujian: tidak ada tes program dijalankan karena kontribusi ini analisis dokumentasi. Referensi yang digunakan hanya skenario dan instruksi Tugas 7 di repository; tidak menggunakan sumber eksternal.
- Tidak ada diskusi kelompok atau review anggota lain yang dilakukan/dicatat dalam sesi ini. Kebijakan tertulis repository tetap Level 2; arahan lisan bahwa AI boleh digunakan bebas mengikuti keterangan pengguna dan belum tertulis sebagai perubahan kebijakan repository.

## Catatan kerja Bagas Dwi Andra — 2026-12-13
### Bahan diskusi Read-Your-Writes
- Target sesi pelanggan setelah top-up berhasil — pembacaan berikutnya harus mencakup tulisan itu atau perubahan sesudahnya. Saldo nominal bisa turun lagi akibat debit. Bagaimana membawa urutan operasi pelanggan yang dibahas Aria saat berganti wilayah?
- Asumsi untuk dibahas — satu urutan versi per dompet, diterapkan tanpa celah. Contoh ilustratif v7 → v8. Jakarta mengembalikan versi setelah top-up tersimpan. Simpan versi tertinggi yang dikonfirmasi per dompet dalam token sesi tervalidasi atau catatan sesi di server.
- Syarat baca di Bandung — bandingkan versi yang sudah diterapkan pada saldo dengan versi minimum sesi. Pesan replikasi yang baru diterima belum tentu sudah diterapkan. Apakah sesi tetap tersedia saat pelanggan berpindah perangkat?
- Batas jaminan — visibilitas tulisan sendiri tidak menjamin semua pelanggan melihat keadaan global terbaru. Bagaimana menjaga pemeriksaan saldo dan debit tetap atomik jika ada dua checkout bersamaan?

### Opsi jika Bandung tertinggal
- Tunggu replikasi dengan batas waktu. Sederhana saat jeda pendek, tetapi latensi naik dan pembacaan bisa tertunda saat koneksi putus.
- Arahkan pembacaan ke Jakarta. Menghindari antrean replikasi lokal jika Jakarta memenuhi versi, dengan biaya perjalanan lintas wilayah dan ketergantungan pada Jakarta.
- Pilih replika yang memenuhi versi. Perlu informasi kemajuan replikasi dan pemeriksaan ulang di tujuan. Dalam kasus dua server ini, saat Bandung tertinggal hanya Jakarta yang mungkin memenuhi syarat.
- Kandidat untuk dibahas — tunggu sebentar lalu baca dari Jakarta. Berapa anggaran waktu checkout? Jika keduanya belum dapat memberi versi yang diperlukan, tunda keputusan dan beri status coba lagi, bukan saldo kurang.

### Kerangka interaksi untuk Brian
1. Awal kedua jalur — pelanggan menulis top-up ke Jakarta, Jakarta mengonfirmasi v8, proses replikasi ke Bandung masih tertunda.
2. Tanpa pemeriksaan — pelanggan memesan lewat Bandung. Bandung membaca v7 dan menolak pesanan. Proses replikasi baru menerapkan v8 sesudah penolakan.
3. Dengan pemeriksaan — pelanggan membawa minimum v8 ke Bandung. Tandai percabangan sebelum keputusan saldo. Jika versi lokal cukup, baca lokal. Jika v7, tunggu proses replikasi menerapkan v8 atau gunakan jalur alternatif di atas. Evaluasi saldo hanya setelah syarat versi terpenuhi.
4. Pertanyaan untuk diagram — di mana respons ke pelanggan berbeda jika batas waktu habis dan Jakarta tidak terjangkau?

Contoh versi di atas merupakan ilustrasi. Belum ada simulasi, diskusi kelompok, atau keputusan akhir yang dicatat dalam sesi ini.

## Simulasi (jika dikerjakan)
- Hasil skenario naif vs Read-Your-Writes: ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-13 | ChatGPT/Codex | Bandingkan Sequential Consistency dan Eventual Consistency untuk saldo e-wallet FoodGo; bahas kecukupan eventual, risiko bisnis dari saldo stale, alasan model pilihan, dan kebutuhan jaminan client-centric; ubah hanya bagian analisis Aria serta catat penggunaan AI. | Memilih Sequential Consistency sebagai model yang lebih sesuai untuk urutan operasi saldo; eventual saja tidak menjamin replika tujuan sudah menerima top-up saat checkout. Catatan keterbatasan sequential consistency dan kebutuhan Read-Your-Writes lintas wilayah. | Codex menyusun dan memasukkan analisis atas permintaan pengguna. Pengguna menyampaikan dosen mengizinkan AI secara bebas; kebijakan tertulis Level 2 pada README/RUBRIK tidak diubah. Cakupan klarifikasi lisan tidak terdokumentasi di repository. Belum ada pengolahan ulang atau review manusia yang dicatat. |
| 2026-12-13 | Codex | Bagas meminta brainstorming Read-Your-Writes, perbandingan opsi saat Bandung tertinggal, pertanyaan dan kerangka interaksi untuk Brian. | Gunakan versi minimum per dompet, bandingkan menunggu, mengarahkan baca ke Jakarta dan memilih replika yang memenuhi versi. | Codex mencatat ide dan kerangka sesuai Level 2. Pengolahan mandiri anggota belum tercatat. Pengguna menyampaikan izin lisan penggunaan AI secara bebas, tanpa konfirmasi tertulis khusus Tugas 7 di dokumen yang diperiksa. |
| 2026-12-13 | ChatGPT/Codex | Brainstorm komponen dan urutan untuk dua sequence diagram Tugas 7, mekanisme Read-Your-Writes, versi/timestamp, pilihan saat Bandung tertinggal, trade-off, dan checklist; jangan hasilkan diagram Mermaid final atau ubah README. | Diagram tanpa jaminan perlu memperlihatkan write di Jakarta, replikasi tertunda, read saldo lama di Bandung dan titik penolakan. Diagram solusi perlu membawa versi minimum per dompet, membandingkan versi yang sudah diterapkan di Bandung, lalu menunggu terbatas atau mengarahkan read ke replika yang memenuhi versi sebelum saldo dievaluasi. Gunakan versi monotonik, bedakan pesan diterima dari perubahan yang sudah diterapkan, dan ingat bahwa Read-Your-Writes tidak membuat debit atomik. | Belum diolah menjadi diagram oleh anggota dalam sesi ini. Anggota perlu menentukan pilihan akhir kelompok, menyusun diagram sendiri, dan mencocokkannya dengan README. Pengguna menyampaikan dosen pernah mengizinkan AI secara bebas; sesi ini mengikuti batas brainstorming yang tertulis. Tidak ada diskusi atau review manusia yang diklaim. |
