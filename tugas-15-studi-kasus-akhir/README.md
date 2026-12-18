# Tugas 15 (Pekan 15) — Studi Kasus Akhir: Prototipe "Smart City"

**Materi terkait:** Integrasi Sistem Terdistribusi + Komputasi Awan (proyek akhir).

## Studi Kasus

Bangun prototipe sederhana sistem **Smart City**: banyak **sensor** (simulasi lampu jalan pintar, sensor kualitas udara, sensor parkir, dll.) mengirim data secara berkala, dan data tersebut harus **disimpan di penyimpanan mirip-cloud** agar bisa diakses dashboard kota nanti.

Ini proyek **integrasi**: kalian **wajib menggabungkan minimal satu konsep dari Bagian 1 (Tugas 1–7)** ke dalam infrastruktur ala-cloud (konsep dari Tugas 9–14), dalam satu repositori yang rapi.

## Arsitektur Default yang Disediakan

Skeleton di repo ini memakai kombinasi berikut (kalian **boleh menggantinya** dengan konsep lain dari Tugas 1-7, jelaskan alasannya di README jika berbeda dari default):

- **Message Queue (konsep Tugas 4)** — sensor mem-publish data ke RabbitMQ lokal (via Docker), bukan menulis langsung ke storage (supaya sensor tetap bisa "mengirim" walau storage sedang sibuk/restart — *asynchronous decoupling*).
- **MinIO (S3-compatible object storage, lokal via Docker)** sebagai simulasi **cloud storage** — MinIO adalah software open-source gratis yang menyediakan API yang sama seperti Amazon S3, tapi jalan 100% di laptop kalian, tanpa akun cloud apa pun.

```
[Sensor 1] --\
[Sensor 2] ---> [RabbitMQ (broker lokal)] --> [Processor] --> [MinIO (storage lokal, S3-compatible)]
[Sensor N] --/
```

### Konsep Alternatif yang Bisa Kalian Pilih (Ganti Message Queue)

Jika kelompok ingin mengintegrasikan konsep lain sebagai pengganti Message Queue, misalnya:
- **Bully Algorithm (Tugas 5)**: beberapa "gateway" sensor bersaing menjadi koordinator yang mengumpulkan data sebelum dikirim ke storage.
- **DHT/Chord (Tugas 6)**: memetakan `sensor_id` ke node gateway mana yang bertanggung jawab menampungnya.
- **Consistency (Tugas 7)**: dua region storage (mis. "Jakarta" dan "Bandung" MinIO) dengan strategi konsistensi tertentu.

Silakan pilih salah satu dan jelaskan kenapa di `README.md` — yang penting **ada satu konsep sistem terdistribusi yang benar-benar terlihat bekerja**, bukan cuma disebut di teks.

## Yang Disediakan di Skeleton

- `docker-compose.yml` — menjalankan RabbitMQ + MinIO lokal.
- `sensors/sensor_publisher.py` — skeleton simulasi beberapa sensor (thread berbeda) mengirim data periodik ke RabbitMQ.
- `processor/consumer_to_storage.py` — skeleton yang subscribe ke RabbitMQ dan menyimpan tiap data sensor sebagai object JSON ke bucket MinIO.

### Cara Menjalankan

```bash
docker compose up -d          # jalankan RabbitMQ + MinIO
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt

python3 processor/consumer_to_storage.py    # terminal 1
python3 sensors/sensor_publisher.py         # terminal 2
```

Dashboard MinIO (lihat object yang tersimpan): `http://localhost:9001` (login default `minioadmin`/`minioadmin`).
Dashboard RabbitMQ: `http://localhost:15672` (login default `guest`/`guest`).

## Tugas Kelompok

1. Lengkapi semua `# TODO` di skeleton (atau ganti dengan implementasi konsep alternatif pilihan kalian).
2. Jalankan sistem end-to-end, buktikan data sensor benar-benar tersimpan di MinIO (screenshot dashboard MinIO menunjukkan object baru muncul, atau list via `mc`/API).
3. Simulasikan **satu skenario gangguan** (mis. matikan `consumer_to_storage.py` sementara sensor tetap mengirim, lalu nyalakan lagi — buktikan data tidak hilang karena tertampung di antrean RabbitMQ) — ini adalah pembuktian nyata konsep *asynchronous decoupling* yang dipelajari sejak Tugas 4.
4. Tulis laporan akhir di `README.md`: arsitektur final (diagram Mermaid), konsep sistem terdistribusi yang diintegrasikan dan kenapa, serta refleksi menyeluruh — apa yang paling sulit sepanjang semester, dan bagaimana 15 tugas ini saling terhubung membentuk pemahaman utuh.

## Struktur Submission

```
tugas-15-studi-kasus-akhir/
├── README.md              # Laporan akhir + diagram arsitektur final
├── JURNAL.md
├── docker-compose.yml
├── requirements.txt
├── sensors/
│   └── sensor_publisher.py
├── processor/
│   └── consumer_to_storage.py
└── bukti/                  # Screenshot dashboard MinIO/RabbitMQ, log skenario gangguan
```

## Rubrik Penilaian (Tugas 15)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Sistem end-to-end berjalan | 30% | Data sensor benar-benar sampai dan tersimpan di storage |
| Integrasi konsep sistem terdistribusi (Tugas 1-7) | 25% | Konsep benar-benar terlihat bekerja (dibuktikan lewat skenario gangguan), bukan sekadar disebut |
| Kualitas arsitektur & laporan akhir | 25% | Diagram jelas, keputusan desain dijustifikasi |
| Refleksi & proses sepanjang semester | 10% | Menunjukkan pemahaman kumulatif, bukan cuma tugas ini saja |
| Proses & kontribusi kelompok | 10% | `JURNAL.md`, commit history konsisten sepanjang pengerjaan |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI opsi konsep sistem terdistribusi mana yang cocok diintegrasikan untuk brainstorming; **tidak boleh** meminta AI menuliskan isi `# TODO` di `sensor_publisher.py`/`consumer_to_storage.py` atau laporan akhir. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena ini proyek akhir, video demo di `bukti/` wajib lebih lengkap dari tugas lain: tunjukkan sistem berjalan end-to-end, lalu jalankan skenario gangguan (mis. matikan salah satu komponen) secara langsung dalam rekaman yang sama — bukan potongan klip terpisah yang bisa disunting untuk menyembunyikan kegagalan.

## Kontribusi yang sudah dikerjakan

| Nama | NIM | Kontribusi |
|---|---|---|
| Aria Restu Pambudi | 103072400168 | Implementasi dan uji publisher sensor bertipe menggunakan thread, JSON, dan antrean RabbitMQ durable. |
| M Andra Putra Hendriyanto | 103072400138 | Menyusun diagram arsitektur Mermaid, menjelaskan integrasi Message Queue dengan MinIO, menganalisis asynchronous decoupling, serta memberikan alasan pemilihan konsep sistem terdistribusi. |
| Brian Alfredo Adhita Putra | 103072400165 | Melengkapi consumer agar mengecek/membuat bucket MinIO, menyimpan pesan sebagai JSON, dan mengirim ACK setelah upload sukses. Menjalankan Docker Compose bersama publisher dan consumer; 36 object dari tiga sensor terverifikasi tersimpan di MinIO. Nama object dirapikan agar mudah dibaca. Bukti: [Screenshot MinIO](./bukti/bukti-minio-object-tersimpan.png). |
| Bagas Dwi Andra | 103072400144 | Menguji gangguan dan pemulihan consumer RabbitMQ, memverifikasi pesan tertahan di queue dan tersimpan ke MinIO setelah consumer hidup kembali, serta mendokumentasikan hasil aktual. |
| M Gibran Khalilullah | 103072430014 | Integrasi akhir, verifikasi sintaks `sensor_publisher.py` & `consumer_to_storage.py`, audit kelengkapan bukti end-to-end & pemulihan 48 pesan, serta penyusunan refleksi lintas 15 tugas pada `README.md` dan `JURNAL.md`. |

Pembagian tugas dan kontribusi anggota lainnya dicatat oleh kelompok masing-masing.

## Arsitektur Smart City dan Integrasi Message Queue — M Andra Putra Hendriyanto (103072400138)

### 1. Diagram Arsitektur

Diagram berikut menggambarkan rancangan target sistem Smart City yang mengintegrasikan Message Queue dengan object storage berbasis cloud.

```mermaid
flowchart TD
    subgraph Publisher["Sensor Publisher - Python Multithreading"]
        S1["Sensor Lampu Jalan"]
        S2["Sensor Kualitas Udara"]
        S3["Sensor Okupansi Parkir"]
    end

    subgraph Broker["RabbitMQ - Docker Container"]
        Q["Queue: data_sensor<br/>Durable Queue"]
    end

    subgraph Processing["Data Processing"]
        C["Consumer<br/>consumer_to_storage.py"]
    end

    subgraph Storage["MinIO - Docker Container"]
        B["Bucket: smart-city-data"]
        V["Persistent Volume: minio-data"]
        D["MinIO Dashboard<br/>Port 9001"]
    end

    S1 -->|JSON| Q
    S2 -->|JSON| Q
    S3 -->|JSON| Q

    Q -->|Consume Message| C
    C -->|Upload JSON - Port 9000| B
    C -.->|ACK setelah penyimpanan berhasil| Q

    B --> V
    B --> D
```

### 2. Komponen Arsitektur

| Komponen | Teknologi | Fungsi |
|---|---|---|
| Sensor Publisher | Python, threading, Pika | Menghasilkan dan mengirim data sensor secara berkala |
| Message Broker | RabbitMQ | Menerima dan menampung pesan dari sensor |
| Message Queue | data_sensor | Menyimpan antrean pesan sebelum diproses consumer |
| Consumer | Python, Pika, MinIO SDK | Dirancang untuk menerima pesan dan menyimpannya sebagai object JSON |
| Object Storage | MinIO | Menyediakan penyimpanan lokal yang kompatibel dengan API Amazon S3 |
| Persistent Volume | Docker Volume | Mempertahankan data MinIO di luar siklus hidup container |
| Dashboard | MinIO Console | Memeriksa object yang tersimpan |

### 3. Alur Kerja Sistem

Sistem menggunakan tiga jenis sensor yang berjalan pada thread berbeda, yaitu sensor lampu jalan, kualitas udara, dan okupansi parkir.

Setiap sensor menghasilkan data secara berkala dengan interval acak antara dua hingga lima detik. Data tersebut dikemas dalam format JSON yang berisi sensor_id, tipe, nilai, dan timestamp.

Publisher mengirimkan pesan menuju antrean data_sensor melalui RabbitMQ. Dengan mekanisme ini, sensor tidak perlu berkomunikasi secara langsung dengan penyimpanan MinIO.

Pada rancangan consumer, pesan diterima dari RabbitMQ, dibaca, kemudian disimpan sebagai object JSON pada bucket smart-city-data. Nama object menggunakan ID sensor dan timestamp agar setiap data dapat disimpan secara terpisah.

Acknowledgement atau ACK dirancang untuk dikirimkan kepada RabbitMQ setelah data berhasil disimpan. Dengan demikian, pesan yang belum mendapatkan acknowledgement dapat dikirimkan kembali apabila koneksi consumer terputus sebelum penyimpanan selesai.

### 4. Integrasi Konsep Message Queue

Konsep sistem terdistribusi yang dipilih adalah Message Queue dari Tugas 4. RabbitMQ digunakan sebagai perantara komunikasi antara sensor publisher dan consumer.

Komunikasi tersebut bersifat asynchronous karena publisher tidak perlu menunggu consumer selesai memproses setiap pesan sebelum mengirim pesan berikutnya.

Pendekatan ini menciptakan asynchronous decoupling, yaitu pemisahan ketergantungan langsung antara penghasil data dan komponen yang memproses data.

Apabila consumer sedang berhenti atau membutuhkan waktu lebih lama untuk memproses data, publisher tetap dapat mengirimkan pesan selama RabbitMQ tersedia dan memiliki kapasitas yang mencukupi.

### 5. Alasan Pemilihan Message Queue

#### Asynchronous Communication

Sensor menghasilkan data secara terus-menerus. Apabila setiap sensor harus menunggu penyimpanan MinIO selesai sebelum menghasilkan data berikutnya, gangguan pada penyimpanan dapat menghambat pengiriman data.

Message Queue memungkinkan pengiriman dan pemrosesan data dilakukan secara terpisah.

#### Loose Coupling

Publisher tidak harus mengetahui detail implementasi consumer maupun penyimpanan MinIO. Setiap komponen dapat dikembangkan atau diperbarui secara terpisah selama format pesan dan aturan komunikasinya tetap kompatibel.

#### Penampungan Lonjakan Beban

RabbitMQ dapat menampung pesan ketika jumlah data yang dihasilkan sensor lebih tinggi daripada kemampuan consumer dalam memprosesnya untuk sementara waktu.

Antrean memberikan kesempatan kepada consumer untuk memproses pesan sesuai kapasitasnya. Namun, kapasitas antrean tetap terbatas sehingga pertumbuhan backlog perlu dipantau.

#### Ketahanan terhadap Gangguan

Publisher menggunakan queue dengan durable=True dan pesan dengan delivery_mode=2. Konfigurasi ini mendukung ketahanan antrean dan persistensi pesan.

Consumer dirancang menggunakan acknowledgement setelah penyimpanan berhasil. Jika consumer terputus sebelum memberikan acknowledgement, RabbitMQ dapat mengirimkan ulang pesan yang belum diakui.

Meskipun demikian, konfigurasi tersebut tidak menjamin bahwa seluruh pesan selalu tersimpan tanpa kehilangan atau duplikasi. Keandalan sistem juga dipengaruhi oleh publisher confirms, persistensi broker, penanganan kegagalan, dan mekanisme pemrosesan pesan berulang.

#### Skalabilitas

Apabila jumlah sensor meningkat, kapasitas pemrosesan secara konseptual dapat ditingkatkan dengan menambahkan consumer yang membaca antrean yang sama.

Hal ini berkaitan dengan konsep horizontal scaling pada Tugas 10. Penambahan consumer dapat meningkatkan kapasitas pemrosesan selama RabbitMQ dan penyimpanan mampu menangani beban tambahan.

### 6. Perbandingan Komunikasi Langsung dan Message Queue

| Aspek | Komunikasi Langsung | Message Queue |
|---|---|---|
| Hubungan komponen | Sensor terhubung langsung dengan layanan tujuan | Sensor dan consumer dipisahkan oleh broker |
| Ketergantungan waktu | Layanan tujuan perlu tersedia saat pengiriman langsung | Consumer dapat memproses pesan kemudian |
| Lonjakan data | Membebani layanan tujuan secara langsung | Pesan dapat ditampung sementara dalam antrean |
| Skalabilitas | Memerlukan pengelolaan koneksi dan kapasitas layanan tujuan | Consumer dapat ditambahkan sesuai kebutuhan |
| Penanganan gangguan | Membutuhkan mekanisme retry pada pengirim | Pesan yang belum diakui dapat dikirim ulang |
| Kompleksitas | Lebih sederhana | Membutuhkan pengelolaan message broker |

### 7. Hubungan dengan Komputasi Awan

MinIO digunakan sebagai simulasi object storage cloud yang kompatibel dengan Amazon S3.

Data sensor dirancang untuk disimpan sebagai object JSON sehingga dapat diakses kembali untuk analisis atau pengembangan dashboard Smart City.

RabbitMQ dan MinIO dijalankan melalui Docker Compose. Penggunaan container memungkinkan kelompok mempelajari integrasi sistem terdistribusi dengan infrastruktur ala-cloud tanpa menyewa layanan cloud berbayar.

MinIO menggunakan Docker volume bernama minio-data untuk mempertahankan data ketika container dibuat ulang, selama volume tersebut tidak dihapus.

### 8. Bukti Pengujian dan Batasan Implementasi

Berdasarkan JURNAL.md, pengujian publisher yang dilakukan Aria menunjukkan bahwa jumlah pesan pada antrean data_sensor meningkat dari 28 menjadi 40 pesan selama sekitar 13 detik ketika consumer tidak berjalan.

Hasil tersebut menunjukkan bahwa publisher dapat mengirimkan data ke RabbitMQ tanpa keberadaan consumer selama pengujian berlangsung.

Analisis ini disusun sebelum uji end-to-end Brian. Karena itu, diagram menjelaskan rancangan arsitektur; hasil implementasi dan verifikasi penyimpanan terbaru dicatat pada kontribusi Brian di atas. Skenario pemulihan consumer masih belum diuji.

Simulasi juga menggunakan satu RabbitMQ dan satu MinIO lokal sehingga belum merepresentasikan sistem cloud dengan high availability, replikasi lintas wilayah, atau failover otomatis.

### Kesimpulan

Message Queue dipilih karena sesuai dengan karakteristik Smart City yang menghasilkan data sensor secara berkala. Penggunaan RabbitMQ memisahkan pengiriman data dari proses penyimpanan, menyediakan antrean sementara, dan mendukung pengembangan komponen secara independen.

Integrasi RabbitMQ dengan MinIO memperlihatkan bagaimana konsep komunikasi asynchronous dalam sistem terdistribusi dapat dikombinasikan dengan penyimpanan ala-cloud dalam satu rancangan sistem.

---

## Integrasi Akhir, Verifikasi Kode & Audit Rubrik — M Gibran Khalilullah (103072430014)

Pemeriksaan integrasi akhir dilakukan terhadap seluruh komponen prototipe Smart City tanpa mengubah kode atau dokumentasi anggota sebelumnya:

- **Validasi sintaks Python:** `python -m py_compile sensors/sensor_publisher.py processor/consumer_to_storage.py` (Python 3.12.10) lulus tanpa error (exit code 0).
- **Kelengkapan alur end-to-end & bukti aktual:**
  1. **Sensor Publisher (Aria):** 3 thread sensor (lampu jalan, kualitas udara, okupansi parkir) mengirim JSON persisten ke queue durable `data_sensor` ([`bukti/aria-publisher.png`](bukti/aria-publisher.png), [`bukti/aria-rabbitmq-queue.png`](bukti/aria-rabbitmq-queue.png)).
  2. **Consumer & MinIO Object Storage (Brian):** Consumer membaca antrean, menyimpan JSON ke bucket `smart-city-data`, dan mengirim ACK hanya setelah upload berhasil ([`bukti/bukti-minio-object-tersimpan.png`](bukti/bukti-minio-object-tersimpan.png)).
  3. **Diagram Arsitektur & Analisis Message Queue (M Andra):** Diagram Mermaid dan analisis *asynchronous decoupling*, ketahanan gangguan, serta keterkaitan dengan penyimpanan ala-cloud.
  4. **Uji Pemulihan Gangguan Consumer (Bagas):** Pengujian nyata mematikan consumer saat publisher tetap berjalan membuktikan **48 pesan tertahan di queue `data_sensor`** lalu seluruhnya tersimpan ke MinIO (object bertambah dari 258 menjadi 306, **0 pesan hilang**) setelah consumer dinyalakan kembali ([`bukti/bagas-consumer-recovery.log`](bukti/bagas-consumer-recovery.log)).
- **Keterkaitan 15 Tugas:** Prototipe akhir ini merangkum konsep sistem terdistribusi dari Bagian 1 (multithreading Tugas 3, *message queue* & *asynchronous decoupling* Tugas 4, toleransi gangguan) bersama infrastruktur komputasi awan Bagian 2 (containerization & Docker Compose, *object storage* S3-compatible, skalabilitas horizontal consumer Tugas 10, dan prinsip konfigurasi/keamanan Tugas 13–14).
