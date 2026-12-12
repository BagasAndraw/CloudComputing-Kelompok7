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

## Simulasi (jika dikerjakan)
- Hasil skenario naif vs Read-Your-Writes: ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-13 | ChatGPT/Codex | Bandingkan Sequential Consistency dan Eventual Consistency untuk saldo e-wallet FoodGo; bahas kecukupan eventual, risiko bisnis dari saldo stale, alasan model pilihan, dan kebutuhan jaminan client-centric; ubah hanya bagian analisis Aria serta catat penggunaan AI. | Memilih Sequential Consistency sebagai model yang lebih sesuai untuk urutan operasi saldo; eventual saja tidak menjamin replika tujuan sudah menerima top-up saat checkout. Catatan keterbatasan sequential consistency dan kebutuhan Read-Your-Writes lintas wilayah. | Codex menyusun dan memasukkan analisis atas permintaan pengguna. Pengguna menyampaikan dosen mengizinkan AI secara bebas; kebijakan tertulis Level 2 pada README/RUBRIK tidak diubah. Cakupan klarifikasi lisan tidak terdokumentasi di repository. Belum ada pengolahan ulang atau review manusia yang dicatat. |
