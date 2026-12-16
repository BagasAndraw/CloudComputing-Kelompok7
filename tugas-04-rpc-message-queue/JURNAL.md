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

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Codex | Dengan klarifikasi lisan dosen yang disampaikan Aria, bantu mengisi TODO publisher/consumer, menjalankan pengujian RabbitMQ, dan mencatat hasil aktual. | Publisher mendeklarasikan queue durable dan mengirim pesan persistent; consumer memakai manual acknowledgement setelah pemrosesan. Pengujian memperlihatkan event menunggu di queue saat consumer mati. | Codex digunakan untuk implementasi, debugging, pengujian, dan dokumentasi sesuai izin lisan dosen yang disampaikan Aria. Log dan angka dicatat dari eksekusi aktual. Ketentuan AI tertulis di README dan RUBRIK-UMUM tetap dibiarkan apa adanya. |
