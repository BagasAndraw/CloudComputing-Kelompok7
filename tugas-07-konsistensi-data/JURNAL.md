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

## Catatan kerja M Andra Putra Hendriyanto (103072400138) — 2026-12-17

### Brainstorming skenario tambahan konsistensi data

#### Skenario 1 — Rating dan ulasan restoran

- **Permasalahan:** Pelanggan memberikan rating terhadap restoran melalui server Jakarta, tetapi perubahan rating belum terlihat pada server Bandung karena keterlambatan replikasi.
- **Model konsistensi yang dipertimbangkan:** Eventual Consistency.
- **Alasan:** Perbedaan sementara pada rating restoran masih dapat ditoleransi karena tidak langsung memengaruhi validitas transaksi pembayaran. Data rating dapat diperbarui secara bertahap hingga seluruh replika mencapai kondisi yang konsisten.
- **Dampak bisnis:** Pelanggan mungkin melihat rating yang sedikit berbeda ketika mengakses server lain, tetapi layanan pencarian restoran tetap dapat digunakan.
- **Trade-off:** Sistem dapat mempertahankan respons yang cepat, tetapi informasi rating tidak selalu mencerminkan pembaruan terbaru.
- **Pertanyaan untuk diskusi:** Berapa lama keterlambatan pembaruan rating masih dapat diterima oleh pelanggan?

#### Skenario 2 — Perubahan alamat pengiriman pelanggan

- **Permasalahan:** Pelanggan memperbarui alamat pengiriman melalui server Jakarta, kemudian melakukan pemesanan melalui server Bandung yang masih menyimpan alamat lama.
- **Model konsistensi yang dipertimbangkan:** Read-Your-Writes.
- **Alasan:** Pelanggan yang berhasil memperbarui alamat harus dapat membaca perubahan tersebut pada permintaan berikutnya, meskipun berpindah server.
- **Mekanisme yang dipertimbangkan:** Menyimpan versi minimum alamat yang terakhir diperbarui pada sesi pelanggan. Jika replika Bandung belum memenuhi versi tersebut, sistem dapat menunggu replikasi atau mengarahkan pembacaan ke replika yang memenuhi versi.
- **Dampak bisnis:** Penggunaan alamat lama berisiko menyebabkan kesalahan pengiriman, keterlambatan pesanan, dan tambahan biaya operasional.
- **Trade-off:** Pemeriksaan versi dan pembacaan lintas wilayah dapat menambah waktu respons ketika replikasi belum selesai.
- **Pertanyaan untuk diskusi:** Bagaimana mempertahankan jaminan tersebut ketika pelanggan berpindah perangkat atau memulai sesi baru?

#### Skenario 3 — Pembaruan status pengiriman

- **Permasalahan:** Status pesanan mengalami beberapa perubahan, misalnya dari diproses, diantar, hingga diterima. Keterlambatan replikasi dapat menyebabkan server melihat pembaruan dalam urutan yang berbeda.
- **Model konsistensi yang dipertimbangkan:** Sequential Consistency.
- **Alasan:** Operasi pembaruan status perlu terlihat dalam urutan yang konsisten agar informasi perjalanan pesanan tidak saling bertentangan antarreplika.
- **Mekanisme yang dipertimbangkan:** Menetapkan urutan operasi pembaruan status yang sama pada seluruh replika, disertai validasi transisi status pada aplikasi.
- **Dampak bisnis:** Ketidaksesuaian urutan status dapat membingungkan pelanggan, kurir, dan pihak restoran serta meningkatkan jumlah keluhan.
- **Trade-off:** Koordinasi urutan operasi dapat menambah latensi ketika terjadi gangguan komunikasi antarreplika.
- **Pertanyaan untuk diskusi:** Apakah seluruh pembacaan status memerlukan jaminan urutan yang sama, atau cukup menjamin status yang dibaca pelanggan tidak kembali ke versi sebelumnya?

### Finalisasi Skenario Tambahan — 2026-12-18

- Memilih skenario rating dan ulasan restoran sebagai skenario tambahan Tugas 7.
- Mempertimbangkan Eventual Consistency karena keterlambatan pembaruan rating masih dapat ditoleransi.
- Mengembangkan analisis berdasarkan hasil brainstorming sebelumnya dan mendokumentasikannya pada README.md.
- Tidak melakukan perubahan source code atau pengujian simulasi tambahan.

## Catatan Audit Integrasi & Checklist Finalisasi — M Gibran Khalilullah (103072430014), 2026-12-17

### 1. Audit Kelengkapan Submission terhadap Rubrik Tugas 7
Pemeriksaan dilakukan tanpa mengubah atau menimpa tulisan anggota lain, mengikuti kebijakan tertulis Level 2 pada `README.md` dan `RUBRIK-UMUM.md`:

- **Pemilihan model konsistensi (30%):** Bagian *Analisis Pemilihan Model Konsistensi* oleh Aria Restu Pambudi sudah tersedia di `README.md` (memilih Sequential Consistency + kebutuhan Read-Your-Writes dengan argumen dampak bisnis e-wallet).
- **Usulan solusi Client-Centric Consistency (25%):** Bahan diskusi *Read-Your-Writes* (versi minimum per dompet, opsi tunggu replikasi vs redirect ke Jakarta vs pilih replika yang memenuhi versi) oleh Bagas Dwi Andra saat ini baru tercatat di `JURNAL.md` dan **belum dituangkan ke `README.md`**.
- **Dua diagram Mermaid `sequenceDiagram` (30%):** Kerangka interaksi (Bagas) dan poin brainstorming diagram (Brian) baru tercatat di `JURNAL.md`; **dua diagram Mermaid final (kondisi bug tanpa jaminan & kondisi dengan solusi Read-Your-Writes) belum dimasukkan ke `README.md`**.
- **Satu skenario tambahan wajib (verifikasi pemahaman):** Tiga kandidat skenario (rating restoran, perubahan alamat pengiriman, pembaruan status pengiriman) oleh M Andra sudah tercatat di `JURNAL.md`; **kelompok perlu memilih satu skenario final dan menuliskannya ke `README.md`**.
- **Bukti simulasi opsional (`src/replica_simulation.py` & `bukti/`):** Belum dikerjakan; `TODO 1`, `TODO 2`, dan `TODO 3` masih dalam bentuk skeleton dan folder `bukti/` belum berisi output eksekusi program.

### 2. Checklist Implementasi Manual Simulasi Opsional (`src/replica_simulation.py`)
Sesuai batas Level 2 (AI tidak mengisikan `# TODO` kode secara langsung), berikut panduan langkah manual untuk melengkapi dan menguji simulasi jika kelompok memutuskan mengambil nilai tambah:

1. **TODO 1 (`top_up`):** Jadwalkan replikasi tertunda ke Bandung dengan `threading.Timer(REPLICATION_DELAY, self.bandung.write, args=(user_id, saldo_baru, version)).start()` agar pembacaan sebelum `REPLICATION_DELAY` detik pada Bandung menghasilkan saldo lama (*stale*).
2. **TODO 2 (`baca_saldo_read_your_writes`):** Periksa `replica.last_write_version.get(user_id, 0) < versi_minimal`. Jika tertinggal, tunggu dengan polling berkala (`time.sleep`) hingga versi replika memenuhi `versi_minimal` (dengan batas timeout) atau arahkan pembacaan ke `self.jakarta` yang sudah memiliki versi tersebut.
3. **TODO 3 (`main`):** Panggil `system.baca_saldo_read_your_writes(user_id, "Bandung", versi_terakhir)` segera setelah `top_up(user_id, 20000)` (kurang dari `REPLICATION_DELAY`), lalu verifikasi saldo terbaca `70000.0` (bukan `50000.0`).
4. **Verifikasi nyata:** Jalankan `python3 src/replica_simulation.py`, pastikan kedua skenario (naif memperlihatkan bug saldo lama, Read-Your-Writes memperlihatkan saldo terbaru) berjalan tanpa error, lalu simpan output terminal aktual ke folder `bukti/`.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-13 | ChatGPT/Codex | Bandingkan Sequential Consistency dan Eventual Consistency untuk saldo e-wallet FoodGo; bahas kecukupan eventual, risiko bisnis dari saldo stale, alasan model pilihan, dan kebutuhan jaminan client-centric; ubah hanya bagian analisis Aria serta catat penggunaan AI. | Memilih Sequential Consistency sebagai model yang lebih sesuai untuk urutan operasi saldo; eventual saja tidak menjamin replika tujuan sudah menerima top-up saat checkout. Catatan keterbatasan sequential consistency dan kebutuhan Read-Your-Writes lintas wilayah. | Codex menyusun dan memasukkan analisis atas permintaan pengguna. Pengguna menyampaikan dosen mengizinkan AI secara bebas; kebijakan tertulis Level 2 pada README/RUBRIK tidak diubah. Cakupan klarifikasi lisan tidak terdokumentasi di repository. Belum ada pengolahan ulang atau review manusia yang dicatat. |
| 2026-12-13 | Codex | Bagas meminta brainstorming Read-Your-Writes, perbandingan opsi saat Bandung tertinggal, pertanyaan dan kerangka interaksi untuk Brian. | Gunakan versi minimum per dompet, bandingkan menunggu, mengarahkan baca ke Jakarta dan memilih replika yang memenuhi versi. | Codex mencatat ide dan kerangka sesuai Level 2. Pengolahan mandiri anggota belum tercatat. Pengguna menyampaikan izin lisan penggunaan AI secara bebas, tanpa konfirmasi tertulis khusus Tugas 7 di dokumen yang diperiksa. |
| 2026-12-13 | ChatGPT/Codex | Brainstorm komponen dan urutan untuk dua sequence diagram Tugas 7, mekanisme Read-Your-Writes, versi/timestamp, pilihan saat Bandung tertinggal, trade-off, dan checklist; jangan hasilkan diagram Mermaid final atau ubah README. | Diagram tanpa jaminan perlu memperlihatkan write di Jakarta, replikasi tertunda, read saldo lama di Bandung dan titik penolakan. Diagram solusi perlu membawa versi minimum per dompet, membandingkan versi yang sudah diterapkan di Bandung, lalu menunggu terbatas atau mengarahkan read ke replika yang memenuhi versi sebelum saldo dievaluasi. Gunakan versi monotonik, bedakan pesan diterima dari perubahan yang sudah diterapkan, dan ingat bahwa Read-Your-Writes tidak membuat debit atomik. | Belum diolah menjadi diagram oleh anggota dalam sesi ini. Anggota perlu menentukan pilihan akhir kelompok, menyusun diagram sendiri, dan mencocokkannya dengan README. Pengguna menyampaikan dosen pernah mengizinkan AI secara bebas; sesi ini mengikuti batas brainstorming yang tertulis. Tidak ada diskusi atau review manusia yang diklaim. |
| 2026-12-17 | ChatGPT | Brainstorming tiga skenario tambahan konsistensi data pada FoodGo, pemilihan model konsistensi, dampak bisnis, mekanisme, dan trade-off. | Mempertimbangkan Eventual Consistency untuk rating restoran, Read-Your-Writes untuk perubahan alamat pelanggan, serta Sequential Consistency untuk pembaruan status pengiriman. | ChatGPT memberikan ide dan kerangka tiga skenario sebagai bahan diskusi kelompok. Pemilihan skenario akhir dan pengolahan analisis untuk README belum dilakukan. Tidak ada implementasi kode atau pengujian simulasi dalam sesi ini. |
| 2026-12-17 | Antigravity AI | Melakukan audit integrasi `README.md` & `JURNAL.md` Tugas 7 terhadap rubrik serta menyusun checklist implementasi manual untuk simulasi opsional `src/replica_simulation.py` bagi M Gibran Khalilullah sesuai batas Level 2. | AI memetakan bagian yang sudah ada di `README.md` (analisis Aria) vs bagian yang masih berupa draf brainstorming di `JURNAL.md` (Bagas, Brian, M Andra) serta menyusun checklist langkah manual untuk TODO 1–3 `replica_simulation.py`. | AI mencatat hasil audit dan checklist di `JURNAL.md` tanpa mengubah `README.md` atau mengisi kode `# TODO` di `src/replica_simulation.py`, mengikuti kebijakan Level 2 yang tertulis di repository. Finalisasi manual `README.md` dan simulasi tetap perlu dilakukan anggota kelompok. |
| 2026-12-18 | ChatGPT | Meminta bantuan memilih salah satu dari tiga skenario konsistensi data yang telah disusun. | Merekomendasikan skenario rating restoran dengan Eventual Consistency dan memberikan kerangka pembahasan. | Digunakan sebagai bahan pemilihan skenario dan penyusunan analisis README.md. |
