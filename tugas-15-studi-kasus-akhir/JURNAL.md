# Jurnal Proses — Tugas 15

## Catatan kontribusi Aria Restu Pambudi — 103072400168

- Bagian yang dikerjakan: `sensors/sensor_publisher.py`. README belum memuat pembagian tugas per anggota; saya mengambil publisher sebagai bagian teknis yang dapat dikerjakan terpisah. Penanggung jawab bagian anggota lain belum ditetapkan di dokumen.
- Melengkapi nilai simulasi lampu jalan (0/1), kualitas udara (AQI 20–200), dan okupansi parkir (0–50). Setiap sensor berjalan di thread tersendiri dan mengirim JSON ke antrean `data_sensor` dengan deklarasi durable serta delivery mode persistent.
- Pengujian nilai: Python 3.13.15; pengambilan sampel lampu menghasilkan 0 dan 1, sampel AQI berada di rentang 20–194, dan sampel parkir berada di rentang 0–50. Pemeriksaan sintaks `python -m py_compile sensors/sensor_publisher.py` berhasil.
- Uji publish aktual: publisher dijalankan tanpa consumer selama sekitar 13 detik ke RabbitMQ lokal yang sudah aktif (`mq-rabbitmq-1`). Sebelum run, queue `data_sensor` berisi 28 pesan; setelah run queue berisi 40 pesan dan tercatat `durable=true`. Log publisher menampilkan data dari ketiga sensor. Ini membuktikan publisher dan antrean dapat beroperasi tanpa consumer pada saat uji; pemulihan serta penyimpanan MinIO belum diuji.
- Setup Compose penuh belum berhasil: `docker compose up -d` gagal menarik image `minio/minio` (pull access denied). Percobaan menjalankan RabbitMQ dari Compose juga gagal karena port 5672 sudah dipakai container `mq-rabbitmq-1`; container tersebut tidak dihentikan. Uji publisher dilanjutkan menggunakan RabbitMQ lokal yang sedang berjalan. Compose memberi warning bahwa field `version` sudah obsolete; file tersebut tidak diubah karena bukan bagian kontribusi Aria.
- Dependency `pika==1.3.2` dan `minio==7.2.7` berhasil dipasang di virtual environment `venv` lokal yang diabaikan Git.
- Klarifikasi lisan dosen yang diterima Aria mengizinkan penggunaan AI secara bebas untuk pengerjaan tugas. Codex digunakan membantu pemeriksaan instruksi, implementasi publisher, debugging setup, dan dokumentasi. Teks kebijakan tertulis repository tidak diubah.

## Catatan kontribusi Brian Alfredo Adhita Putra - 103072400165

- Mengisi empat TODO di `processor/consumer_to_storage.py`. Consumer sekarang mengecek bucket MinIO dan membuatnya kalau belum ada, menyimpan pesan sensor sebagai file JSON, lalu mengirim ACK ke RabbitMQ setelah file berhasil tersimpan. Kalau upload gagal, ACK tidak dikirim supaya pesan tidak dianggap selesai.
- Setelah itu saya jalankan Docker Compose, publisher, dan consumer untuk mencoba alur lengkapnya. Data dari tiga sensor berhasil masuk ke bucket MinIO; hasil pengecekan menunjukkan ada 36 object, masing-masing 12 object per sensor.
- Nama file yang awalnya berupa timestamp saya rapikan jadi `data-01.json`, `data-02.json`, dan seterusnya supaya lebih gampang dibaca di dashboard. Saya juga memastikan jumlah object tetap sama dan data hasil penamaan ulang cocok dengan data sebelumnya.
- Bukti hasilnya saya simpan di [`bukti/bukti-minio-object-tersimpan.png`](./bukti/bukti-minio-object-tersimpan.png).

## Pemilihan konsep integrasi
- Konsep yang tampak pada bagian Aria: Message Queue dari Tugas 4. Sensor mem-publish pesan tanpa bergantung pada consumer saat itu. Konsep arsitektur final kelompok masih menunggu koordinasi.

## Kendala end-to-end
- ...

## Skenario gangguan (consumer mati lalu nyala lagi)
- Hasil pengamatan: Berdasarkan pengujian aktual Bagas (`bukti/bagas-consumer-recovery.log`), ketika consumer dihentikan sementara publisher tetap berjalan, 48 pesan tertahan di queue durable `data_sensor` (bucket MinIO tetap 258 object). Setelah consumer dinyalakan kembali, seluruh 48 pesan backlog diproses dan tersimpan ke MinIO (menjadi 306 object, queue kembali 0 ready) tanpa kehilangan pesan.

## Refleksi Akhir Semester — M Gibran Khalilullah (103072430014), 2026-12-18
- **Bagian tersulit sepanjang semester:** Menjaga sinkronisasi antar-komponen terdistribusi dan lingkungan eksekusi lintas laptop anggota (perbedaan versi Python, Docker/WSL, dan koordinasi urutan commit pada satu branch `main`).
- **Bagaimana 15 tugas saling terhubung:** Tugas 1–7 membangun fondasi masalah dan mekanisme sistem terdistribusi (pitfall jaringan, arsitektur SOA + Pub-Sub, multithreading & Lock, message queue, konsensus Bully, penamaan Chord DHT, dan konsistensi data), sedangkan Tugas 9–14 menerjemahkannya ke model layanan/deployment cloud, skalabilitas, IaaS/PaaS/SaaS, Twelve-Factor App, dan keamanan cloud — yang seluruhnya menyatu pada prototipe Smart City Tugas 15 (multithreading publisher + RabbitMQ durable queue + MinIO S3-compatible storage dalam Docker Compose).
- **Verifikasi akhir Gibran:** `python -m py_compile sensors/sensor_publisher.py processor/consumer_to_storage.py` lulus (Python 3.12.10, exit code 0); seluruh bukti aktual di folder `bukti/` dan keselarasan kontribusi Aria, Brian, M Andra, dan Bagas telah diaudit dan dirangkum di `README.md`.

## Kontribusi M Andra Putra Hendriyanto (103072400138) — 2026-12-18

### Perancangan Arsitektur

- Meninjau README.md, JURNAL.md, docker-compose.yml, sensor_publisher.py, dan consumer_to_storage.py.
- Mengidentifikasi tiga jenis sensor, yaitu lampu jalan, kualitas udara, dan okupansi parkir.
- Mengidentifikasi penggunaan RabbitMQ dengan antrean data_sensor serta MinIO dengan bucket smart-city-data.
- Menyusun diagram Mermaid yang menggambarkan alur publisher, RabbitMQ, consumer, object storage, dan persistent volume.
- Menggambarkan mekanisme acknowledgement setelah penyimpanan berhasil sebagai bagian dari rancangan target.

### Analisis Konsep Sistem Terdistribusi

- Memilih Message Queue sebagai konsep integrasi sistem terdistribusi yang berasal dari Tugas 4.
- Menjelaskan asynchronous communication, loose coupling, penampungan lonjakan beban, ketahanan terhadap gangguan, dan potensi skalabilitas consumer.
- Membandingkan komunikasi langsung dengan komunikasi melalui Message Queue.
- Menghubungkan integrasi RabbitMQ dan MinIO dengan konsep penyimpanan cloud serta horizontal scaling.

### Referensi Hasil Pengujian Anggota

Berdasarkan hasil pengujian Aria yang tercatat dalam jurnal, jumlah pesan pada antrean data_sensor meningkat dari 28 menjadi 40 pesan selama sekitar 13 detik ketika consumer tidak berjalan.

Hasil tersebut digunakan sebagai referensi untuk menjelaskan pemisahan ketergantungan antara publisher dan consumer.

### Batasan dan Integrasi

- Diagram disusun berdasarkan konfigurasi dan source code yang tersedia pada repository.
- Implementasi consumer, penyimpanan MinIO, dan pengujian pemulihan masih menunggu penyelesaian anggota terkait pada saat analisis disusun.
- Tidak mengklaim keberhasilan pengujian end-to-end atau pemulihan consumer yang belum dilakukan.
- Tidak menjalankan Docker atau pengujian tambahan secara langsung karena kontribusi berfokus pada diagram dan analisis arsitektur.
- Tidak mengubah source code publisher, consumer, Docker Compose, maupun bukti pengujian anggota lainnya.
- Perubahan dilakukan pada README.md dan JURNAL.md.

## Kontribusi Bagas Dwi Andra — 103072400144

### Pengujian pemulihan consumer

- Lingkungan: Windows, Python 3.10.6. Dependency `pika==1.3.2` dan `minio==7.2.7` dipasang di virtual environment `tugas-15-studi-kasus-akhir/venv`.
- Docker Desktop sempat tidak aktif; setelah dijalankan, Docker Compose berhasil menyalakan RabbitMQ dan MinIO untuk Tugas 15. Tidak ada container lain yang dihentikan. Consumer memakai queue durable `data_sensor`; publisher mengirim pesan persistent.
- Sebelum gangguan, pada 2026-12-18 13:07:16, queue berisi `0 ready / 0 unacknowledged` dan bucket `smart-city-data` berisi 238 object. Publisher dan consumer sedang berjalan.
- Consumer dihentikan dengan Ctrl+C sementara publisher tetap berjalan. Log consumer menunjukkan penyimpanan terakhir pada 13:07:40.897; setelah consumer berhenti, pada 13:08:12 queue bertambah menjadi `19 ready / 0 unacknowledged`, sementara jumlah object MinIO 258.
- Publisher kemudian dihentikan normal. Sebelum consumer dinyalakan kembali, pada 13:08:52 queue berisi `48 ready / 0 unacknowledged` dan MinIO tetap 258 object.
- Consumer dinyalakan kembali. Log menunjukkan pesan backlog disimpan sebagai object. Pada 13:09:34 queue kembali `0 ready / 0 unacknowledged`; jumlah object menjadi 306, bertambah 48 dari kondisi sebelum pemulihan, sama dengan jumlah pesan yang tertahan.
- Kesimpulan pengujian ini: dalam sesi tersebut, 48 pesan tertahan saat consumer mati dan tersimpan setelah consumer pulih; tidak ada kehilangan pesan yang teramati. Broker dan MinIO tetap berjalan selama pengujian.
- Catatan bukti: output aktual dan counter dicatat di [`bukti/bagas-consumer-recovery.log`](bukti/bagas-consumer-recovery.log). Screenshot fase sebelum/saat/sesudah belum berhasil dibuat di lingkungan eksekusi ini; tidak ada screenshot buatan yang disertakan.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-17 | Codex | Memeriksa starter Tugas 15, membantu implementasi publisher sensor dan pengujian RabbitMQ lokal. | Membantu menelaah skeleton, implementasi pembangkitan nilai sensor dan publish persisten, serta menganalisis kendala Compose. | Codex digunakan dalam implementasi dan debugging sesuai klarifikasi lisan dosen; hasil publish diverifikasi dengan log dan jumlah pesan di queue. |
| 2026-12-18 | ChatGPT | Meminta bantuan menyusun diagram arsitektur Mermaid dan menganalisis integrasi Message Queue dengan MinIO berdasarkan repository Tugas 15. | Membantu memetakan publisher, RabbitMQ, consumer, object storage, acknowledgement, asynchronous decoupling, serta keterbatasan arsitektur. | ChatGPT membantu pemeriksaan source code, penyusunan diagram, dan draf dokumentasi. Analisis menggunakan konfigurasi repository dan hasil pengujian anggota yang sudah tercatat. Tidak ada hasil pengujian baru yang diklaim. |
| 2026-12-18 | ChatGPT | Meminta bantuan melengkapi consumer, memahami alur RabbitMQ–MinIO, menjalankan pengujian end-to-end, dan memperbarui dokumentasi kontribusi Brian. | Membantu implementasi TODO consumer, menjelaskan penyimpanan JSON dan ACK, serta merapikan catatan hasil pengujian. | Hasil implementasi dan penyimpanan object diperiksa melalui pengujian end-to-end serta dashboard MinIO; bantuan AI dicatat sebagai bagian dari proses pengerjaan. |
| 2026-12-18 | Codex | Menjalankan skenario pemulihan consumer Bagas dan mencatat hasil aktual. | Membantu memeriksa service, menjalankan publisher/consumer, menghentikan dan memulai consumer, serta mengukur queue RabbitMQ dan object MinIO. | Angka di jurnal dan log bukti diambil dari RabbitMQ Management API, MinIO SDK, dan log proses pada sesi pengujian; tidak mengubah source code. |
| 2026-12-18 | Antigravity AI | Memverifikasi sintaks Python publisher & consumer, mengaudit kelengkapan bukti end-to-end dan pemulihan consumer, serta melengkapi refleksi akhir semester dan ringkasan rubrik Tugas 15 untuk M Gibran Khalilullah. | AI menjalankan `py_compile` pada `sensor_publisher.py` dan `consumer_to_storage.py`, menyatukan referensi hasil pengujian Aria, Brian, M Andra, dan Bagas, serta menyusun refleksi keterkaitan 15 tugas. | AI menjalankan `py_compile` secara langsung dan menambahkan bagian integrasi & refleksi pada `README.md` serta `JURNAL.md` atas permintaan M Gibran Khalilullah tanpa mengubah pekerjaan anggota lain. Kebijakan tertulis Level 2 pada repository tidak diubah. |
