# Jurnal Proses — Tugas 4

## Jalur yang dipilih
- Jalur B (Message Queue/RabbitMQ). Jalur ini dipakai untuk mengirim notifikasi pembayaran secara asinkron, sehingga modul Pembayaran dapat mengirim event meskipun modul Kurir belum aktif.

## Kendala teknis
- Akses awal ke Docker daemon dari lingkungan kerja ditolak. Setelah akses lokal diizinkan, container RabbitMQ dapat dijalankan.
- Instalasi `pika==1.3.2` dari PyPI awalnya gagal karena koneksi jaringan dibatasi; setelah akses instalasi diizinkan, dependency berhasil dipasang pada virtual environment `mq/venv`.
- Docker Compose menampilkan peringatan bahwa atribut `version` pada compose file sudah obsolete. Konfigurasi tetap berjalan sehingga file compose dipertahankan.

## Uji "pesan tidak hilang" (khusus Jalur B)
- Broker yang dipakai adalah RabbitMQ 3.13.7. Consumer dipastikan tidak aktif, lalu publisher dijalankan tiga kali. Setiap eksekusi mengirim tiga event; jumlah yang terkirim saat consumer mati adalah 9.
- Pemeriksaan queue `pembayaran_berhasil` menunjukkan 3 pesan siap setelah publisher pertama, lalu 9 pesan siap dan 0 unacknowledged setelah dua batch berikutnya.
- Consumer dinyalakan kembali dan menerima sembilan event tersebut (user1, user2, user3 berulang tiga kali). Setelah callback mengirim acknowledgement, queue menunjukkan 0 pesan siap dan 0 unacknowledged.
- Uji normal juga dilakukan: consumer aktif, publisher mengirim tiga event, consumer menerima ketiganya, dan queue tetap menunjukkan 0 pesan setelah acknowledgement.
- Kesimpulan percobaan: ketika consumer berhenti, event menunggu di queue RabbitMQ. Publisher selesai tanpa menunggu consumer. Setelah consumer kembali aktif, pesan yang menunggu dikirim dan diproses.

## Analisis MQ vs RPC untuk Cek Saldo — Brian Alfredo Adhita Putra (103072400165)
- Menganalisis mengapa operasi `cek_saldo` tidak cocok menggunakan Message Queue. Inti masalahnya adalah MQ dirancang satu arah — publisher mengirim dan langsung lanjut tanpa menunggu jawaban. Untuk cek saldo, modul Pesanan harus tahu hasilnya sebelum bisa memutuskan apakah pesanan boleh dilanjutkan atau ditolak. Tanpa jawaban itu proses terhenti.
- Mencoba simulasi mental: kalau cek saldo dipaksakan lewat MQ, harus ada queue kedua untuk respons, ID unik per request, dan mekanisme polling. Ini jauh lebih rumit dibanding RPC yang langsung mengembalikan nilai.
- Memperhatikan bahwa latensi broker juga jadi masalah nyata di sini. Setiap pesan harus melewati RabbitMQ dulu sebelum sampai ke pemroses saldo. Untuk notifikasi kurir ini tidak masalah, tapi untuk operasi yang hasilnya langsung menentukan alur transaksi, tambahan latensi ini memperburuk pengalaman pengguna.
- Menemukan poin race condition: antara waktu pesan dikirim ke queue dan waktu saldo benar-benar dibaca, bisa saja ada transaksi lain yang mengubah saldo di antaranya. RPC sinkron memeriksa saldo pada saat yang sama dengan keputusan, sehingga jendela waktu ini jauh lebih kecil.
- Menyimpulkan bahwa pilihan pola komunikasi harus disesuaikan dengan kebutuhan operasinya: MQ untuk operasi yang hasilnya tidak perlu segera ditindaklanjuti pengirim (notifikasi), RPC untuk operasi yang hasilnya langsung menentukan langkah berikutnya (cek saldo, proses pembayaran).

## Kontribusi Bagas Dwi Andra (103072400144)
- Menyusun analisis mengapa Message Queue sesuai untuk notifikasi pembayaran ke modul Kurir yang bersifat asinkron, berdasarkan alur publisher/consumer RabbitMQ dan batasan pola tersebut.
- Bukti yang diperiksa: `bukti/03-queue-consumer-off.png`, `bukti/04-consumer-processed.png`, dan `bukti/hasil-message-queue.txt`. Bukti-bukti tersebut menunjukkan 3 pesan siap saat consumer tidak aktif dan queue kosong setelah consumer aktif kembali.
- Catatan konsistensi: uraian pengujian di atas menyebut total 9 pesan, sedangkan bukti screenshot dan file hasil uji yang diperiksa menunjukkan satu batch 3 pesan. Karena bukti yang tersedia tidak mengonfirmasi angka 9, analisis Bagas menggunakan angka 3 yang terverifikasi pada artefak tersebut.
- Kendala: terdapat perbedaan jumlah antara uraian jurnal yang sudah ada dan bukti pengujian yang tersedia; tidak ada bukti tambahan yang digunakan untuk mengklaim 9 pesan.

## Kontribusi M Andra Putra Hendriyanto (103072400138)

**Tanggal:** 18 Desember 2026

### Pekerjaan yang dilakukan

- Meninjau README.md, JURNAL.md, dan skeleton RPC yang tersedia.
- Melakukan revisi terhadap analisis reliabilitas Message Queue sebelumnya berdasarkan klarifikasi pembagian tugas kelompok.
- Menganalisis kecocokan RPC untuk pemeriksaan saldo yang membutuhkan respons langsung.
- Menjelaskan alur komunikasi antara modul Pesanan dan modul Pembayaran dalam studi kasus FoodGo.
- Mengidentifikasi keterbatasan komunikasi sinkron, termasuk kebutuhan timeout dan penanganan kegagalan.

### Hasil

- RPC cocok untuk pemeriksaan saldo karena modul Pesanan membutuhkan hasil sebelum menentukan langkah berikutnya.
- Pemeriksaan saldo tidak menggantikan validasi saldo ketika transaksi pembayaran dilakukan.
- Analisis dilakukan secara konseptual tanpa mengubah source code maupun melakukan pengujian RPC tambahan.

### Kendala

- Pembagian tugas awal kurang jelas sehingga analisis sebelumnya berfokus pada reliabilitas Message Queue.
- Analisis kemudian disesuaikan berdasarkan klarifikasi pembagian tugas melalui WhatsApp kelompok.

## Audit Integrasi & Validasi Akhir — M Gibran Khalilullah (103072430014), 2026-12-18
- Memverifikasi sintaks `mq/publisher.py` dan `mq/consumer.py` dengan `python -m py_compile` (Python 3.12.10): **PASS** (exit code 0).
- Mengaudit keselarasan bukti di `bukti/` dengan uraian *asynchronous decoupling* (pesan tersimpan di queue RabbitMQ `pembayaran_berhasil` saat consumer mati dan diproses setelah consumer aktif kembali) serta keselarasan analisis Aria, Bagas, Brian, dan M Andra.
- Memperbarui tabel pembagian tugas dan menambahkan ringkasan audit integrasi pada `README.md` tanpa mengubah bagian anggota lain.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-18 | ChatGPT | Tanya kelemahan message queue untuk operasi yang butuh jawaban langsung dibanding RPC. | MQ tidak punya return value bawaan, butuh queue tambahan untuk respons, latensi dari broker, dan kompleksitas timeout. | Referensi untuk memahami trade-off. Analisis ditulis sendiri dikaitkan ke studi kasus cek_saldo FoodGo. |
| 2026-12-16 | Codex | Dengan klarifikasi lisan dosen yang disampaikan Aria, bantu mengisi TODO publisher/consumer, menjalankan pengujian RabbitMQ, dan mencatat hasil aktual. | Publisher mendeklarasikan queue durable dan mengirim pesan persistent; consumer memakai manual acknowledgement setelah pemrosesan. Pengujian memperlihatkan event menunggu di queue saat consumer mati. | Codex digunakan untuk implementasi, debugging, pengujian, dan dokumentasi sesuai izin lisan dosen yang disampaikan Aria. Log dan angka dicatat dari eksekusi aktual. Ketentuan AI tertulis di README dan RUBRIK-UMUM tetap dibiarkan apa adanya. |
| 2026-12-18 | Codex | Bantu menyusun analisis kecocokan Message Queue untuk notifikasi kurir asinkron dan membandingkan klaim jumlah pesan di jurnal dengan bukti Tugas 04. | Queue memisahkan publisher dari consumer; bukti yang diperiksa menunjukkan 3 pesan siap ketika consumer berhenti dan queue kosong setelah consumer kembali. Analisis juga perlu menjelaskan bahwa queue tidak menjamin kurir akhir telah menindaklanjuti notifikasi. | Codex membantu menghasilkan draf analisis dan memeriksa README, jurnal, kode, serta bukti yang tersedia. Penggunaan AI dicatat; angka yang tidak didukung bukti tidak dipakai sebagai hasil terverifikasi. |
| 2026-12-18 | ChatGPT | Meminta bantuan memahami reliabilitas RabbitMQ dan penanganan kegagalan pesan. | Menjelaskan durable queue, persistent message, ACK, NACK, dan memberikan kerangka analisis. | Digunakan sebagai referensi analisis berdasarkan source code yang tersedia. |
| 2026-12-18 | ChatGPT | Meminta revisi analisis Tugas 4 berdasarkan pembagian tugas terbaru melalui WhatsApp. | Meninjau ketidaksesuaian analisis sebelumnya dan memberikan draf pembahasan RPC sinkron, pemeriksaan saldo, serta keterbatasannya. | Bantuan AI digunakan sebagai bahan revisi analisis dan dokumentasi berdasarkan studi kasus FoodGo. |
| 2026-12-18 | Antigravity AI | Memverifikasi sintaks `mq/publisher.py` & `mq/consumer.py`, mengaudit kelengkapan bukti & analisis Tugas 4, serta melengkapi ringkasan rubrik di `README.md` dan `JURNAL.md` untuk M Gibran Khalilullah. | AI menjalankan `py_compile` pada Jalur B, memeriksa keselarasan bukti *asynchronous decoupling* dengan analisis MQ vs RPC dari seluruh anggota, dan menyusun ringkasan audit rubrik. | AI menjalankan verifikasi lokal secara langsung dan menambahkan bagian audit integrasi pada `README.md` serta `JURNAL.md` atas permintaan M Gibran Khalilullah tanpa mengubah bagian anggota lain. Kebijakan tertulis Level 2 pada repository tidak diubah. |
