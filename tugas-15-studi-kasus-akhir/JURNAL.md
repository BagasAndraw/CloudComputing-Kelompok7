# Jurnal Proses — Tugas 15

## Catatan kontribusi Aria Restu Pambudi — 103072400168

- Bagian yang dikerjakan: `sensors/sensor_publisher.py`. README belum memuat pembagian tugas per anggota; saya mengambil publisher sebagai bagian teknis yang dapat dikerjakan terpisah. Penanggung jawab bagian anggota lain belum ditetapkan di dokumen.
- Melengkapi nilai simulasi lampu jalan (0/1), kualitas udara (AQI 20–200), dan okupansi parkir (0–50). Setiap sensor berjalan di thread tersendiri dan mengirim JSON ke antrean `data_sensor` dengan deklarasi durable serta delivery mode persistent.
- Pengujian nilai: Python 3.13.15; pengambilan sampel lampu menghasilkan 0 dan 1, sampel AQI berada di rentang 20–194, dan sampel parkir berada di rentang 0–50. Pemeriksaan sintaks `python -m py_compile sensors/sensor_publisher.py` berhasil.
- Uji publish aktual: publisher dijalankan tanpa consumer selama sekitar 13 detik ke RabbitMQ lokal yang sudah aktif (`mq-rabbitmq-1`). Sebelum run, queue `data_sensor` berisi 28 pesan; setelah run queue berisi 40 pesan dan tercatat `durable=true`. Log publisher menampilkan data dari ketiga sensor. Ini membuktikan publisher dan antrean dapat beroperasi tanpa consumer pada saat uji; pemulihan serta penyimpanan MinIO belum diuji.
- Setup Compose penuh belum berhasil: `docker compose up -d` gagal menarik image `minio/minio` (pull access denied). Percobaan menjalankan RabbitMQ dari Compose juga gagal karena port 5672 sudah dipakai container `mq-rabbitmq-1`; container tersebut tidak dihentikan. Uji publisher dilanjutkan menggunakan RabbitMQ lokal yang sedang berjalan. Compose memberi warning bahwa field `version` sudah obsolete; file tersebut tidak diubah karena bukan bagian kontribusi Aria.
- Dependency `pika==1.3.2` dan `minio==7.2.7` berhasil dipasang di virtual environment `venv` lokal yang diabaikan Git.
- Klarifikasi lisan dosen yang diterima Aria mengizinkan penggunaan AI secara bebas untuk pengerjaan tugas. Codex digunakan membantu pemeriksaan instruksi, implementasi publisher, debugging setup, dan dokumentasi. Teks kebijakan tertulis repository tidak diubah.

## Pemilihan konsep integrasi
- Konsep yang tampak pada bagian Aria: Message Queue dari Tugas 4. Sensor mem-publish pesan tanpa bergantung pada consumer saat itu. Konsep arsitektur final kelompok masih menunggu koordinasi.

## Kendala end-to-end
- ...

## Skenario gangguan (consumer mati lalu nyala lagi)
- Hasil pengamatan: ...

## Refleksi Akhir Semester
- Bagian tersulit sepanjang semester: ...
- Bagaimana 15 tugas saling terhubung (dari sudut pandang kelompok kami): ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-17 | Codex | Memeriksa starter Tugas 15, membantu implementasi publisher sensor dan pengujian RabbitMQ lokal. | Membantu menelaah skeleton, implementasi pembangkitan nilai sensor dan publish persisten, serta menganalisis kendala Compose. | Codex digunakan dalam implementasi dan debugging sesuai klarifikasi lisan dosen; hasil publish diverifikasi dengan log dan jumlah pesan di queue. |
