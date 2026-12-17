# Tugas 2 (Pekan 2) — Perancangan Arsitektur untuk FoodGo

**Materi terkait:** Architectural style (Layered, SOA, Peer-to-Peer, Publish-Subscribe).

## Studi Kasus

Melanjutkan Tugas 1: FoodGo butuh sistem yang **decoupled** agar tim kurir dan tim resto tidak saling mengganggu ketika salah satu modul diperbarui/deploy ulang. Saat ini semua modul (pesanan, pembayaran, notifikasi kurir, katalog resto) berjalan sebagai satu aplikasi monolitik — sekali deploy, semua modul ikut restart dan berisiko downtime total.

## Tugas Kelompok

1. Pilih **satu** gaya arsitektur utama: **Service-Oriented Architecture (SOA)** atau **Publish-Subscribe**. Boleh dikombinasikan (mis. SOA untuk service inti + Pub-Sub untuk notifikasi), tapi harus dijustifikasi kenapa kombinasi ini yang dipilih.
2. Gambarkan minimal 4 komponen berikut dan interaksinya: modul Pesanan, modul Pembayaran, modul Kurir/Notifikasi, modul Katalog Resto (dan message broker/API gateway jika relevan).
3. Jelaskan alur satu skenario penuh secara end-to-end di diagram (misalnya: pelanggan buat pesanan -> bayar -> resto terima notifikasi -> kurir ditugaskan) — tunjukkan komponen mana berkomunikasi dengan siapa, dan **jenis komunikasinya** (sinkron/asinkron, request-response/event).
4. Analisis tertulis: kenapa gaya ini mengatasi masalah *coupling* dari Tugas 1, dan apa trade-off-nya (mis. Pub-Sub menambah kompleksitas debugging karena alur tidak linear).

## Cara Membuat Diagram (Gratis, Cukup Laptop)

Tidak perlu software berbayar. Dua opsi:

**Opsi A — Mermaid di dalam Markdown (disarankan).** Ditulis sebagai teks biasa di `README.md`, otomatis dirender jadi diagram oleh GitHub — tidak perlu install apa pun.

````markdown
```mermaid
graph LR
  Client[Pelanggan] -->|HTTP request pesan| OrderSvc[Service Pesanan]
  OrderSvc -->|RPC sinkron| PaymentSvc[Service Pembayaran]
  OrderSvc -->|publish event OrderCreated| Broker[(Message Broker)]
  Broker -->|subscribe| NotifSvc[Service Notifikasi Kurir]
  Broker -->|subscribe| RestoSvc[Service Katalog Resto]
```
````

**Opsi B — draw.io / diagrams.net** (gratis, jalan di browser tanpa akun, atau app desktop offline di [app.diagrams.net](https://app.diagrams.net/)). Ekspor sebagai `.png` dan simpan di folder `diagram/`.

## Struktur Submission

```
tugas-02-perancangan-arsitektur/
├── README.md          # Analisis + diagram Mermaid (jika Opsi A) atau referensi ke diagram/
├── JURNAL.md
└── diagram/            # File .png/.drawio jika pakai Opsi B
```

## Rubrik Penilaian (Tugas 2)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Ketepatan pemilihan gaya arsitektur | 20% | Justifikasi SOA/Pub-Sub sesuai kebutuhan *decoupling* di skenario |
| Kelengkapan & kejelasan diagram | 30% | Semua komponen kunci ada, jenis komunikasi (sinkron/asinkron) jelas ditandai |
| Analisis trade-off | 30% | Bukan hanya kelebihan — kekurangan/kompleksitas baru juga dibahas |
| Proses & kontribusi kelompok | 20% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh memakai AI untuk brainstorming komponen apa saja yang umum ada di gaya arsitektur SOA/Pub-Sub; **tidak boleh** meminta AI menggambar diagram final atau menuliskan analisis trade-off yang tinggal ditempel. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Diagram Mermaid/draw.io yang "terlalu generik" (identik dengan contoh tutorial di internet tanpa penyesuaian ke kasus FoodGo) akan dinilai rendah pada komponen kelengkapan & kejelasan diagram.
<br>
<br>

# JAWAB : 

## 1. Gaya Arsitektur yang Dipilih

Kami memilih **kombinasi SOA + Publish-Subscribe** karena alur FoodGo memiliki dua kebutuhan komunikasi yang berbeda. SOA menetapkan batas layanan untuk Pesanan, Pembayaran, dan Katalog Resto; untuk validasi menu/harga dan permintaan pembayaran pada diagram, layanan inti menggunakan *request-response* sinkron agar Service Pesanan dapat memberi hasil checkout kepada pelanggan. Sinkron di sini adalah pilihan pola komunikasi pada panggilan tersebut, bukan sifat yang diwajibkan oleh SOA.

Setelah pembayaran berhasil, Service Pesanan menerbitkan event `OrderPaid`. Service Notifikasi dan Katalog menjadi konsumen event, sedangkan penugasan kurir dan perubahan status disalurkan melalui event `CourierAssigned`. Dengan demikian, Service Pesanan tidak perlu memanggil satu per satu penerima notifikasi atau mengetahui seluruh konsumen yang merespons pesanan. Jika event sudah diterima broker, gangguan atau deployment ulang pada konsumennya tidak perlu menahan request checkout; sesuai catatan desain, broker menyimpan event sampai konsumen dapat memprosesnya.

**Kenapa kombinasi, bukan salah satu saja?**

| Pilihan | Dampaknya untuk FoodGo |
|---|---|
| SOA dengan seluruh interaksi langsung dan sinkron | Service Pesanan perlu menunggu layanan yang dipanggilnya. Jika notifikasi resto atau penugasan kurir dilakukan lewat panggilan langsung, konsumen yang lambat atau sedang di-deploy dapat menambah latensi dan mengikat ketersediaan proses checkout. Ini mempertahankan ketergantungan runtime yang ingin dikurangi FoodGo. |
| Publish-Subscribe untuk seluruh alur, termasuk checkout | Jika validasi katalog dan pembayaran juga dibuat sepenuhnya asinkron, pelanggan menerima hasil secara bertahap dan pesanan perlu memiliki status menunggu/berhasil/gagal serta korelasi antar-event. Pola itu dapat dipilih, tetapi menambah pengelolaan status untuk kebutuhan yang pada rancangan ini memerlukan hasil checkout langsung. |

Kombinasi ini menjaga panggilan langsung pada langkah yang membutuhkan jawaban untuk melanjutkan checkout, lalu memakai event untuk pekerjaan lanjutan yang tidak perlu menahan pelanggan dan dapat memiliki beberapa konsumen. Pemisahan tersebut mengurangi coupling runtime pada notifikasi dan penugasan kurir, tetapi tidak menghilangkan ketergantungan sinkron Pesanan terhadap Pembayaran dan Katalog; karena itu timeout dan penanganan kegagalan pada panggilan inti tetap diperlukan, selaras dengan temuan Tugas 1.

---

## 2. Diagram Komponen

**Garis utuh** menunjukkan permintaan sinkron dari pemanggil ke tujuan. Respons kembali melalui panggilan yang sama. **Garis putus-putus** menunjukkan komunikasi asinkron. Label *publish* dan *kirim* menandai aliran event melalui broker, sedangkan *push* menandai notifikasi ke aplikasi.

```mermaid
flowchart TB
  Pelanggan["Aplikasi Pelanggan"] -->|"HTTPS · lihat menu atau pesan"| GW["API Gateway"]

  subgraph Core["Layanan inti FoodGo (SOA)"]
    Order["Service Pesanan"]
    Catalog["Service Katalog Resto"]
    Payment["Service Pembayaran"]
  end

  GW -->|"REST · buat pesanan"| Order
  GW -->|"REST · lihat menu"| Catalog
  Order -->|"REST · validasi menu dan harga"| Catalog
  Order -->|"REST · bayar dengan kunci idempotensi"| Payment
  Payment -->|"HTTPS · proses pembayaran"| PG["Payment Gateway Eksternal"]

  Order -.->|"publish OrderPaid"| Broker[("Message Broker")]
  Broker -.->|"kirim OrderPaid"| Catalog
  Broker -.->|"kirim OrderPaid"| Notif["Service Kurir dan Notifikasi"]
  Notif -.->|"publish CourierAssigned"| Broker
  Broker -.->|"kirim CourierAssigned"| Order

  Notif -.->|"push · pesanan baru"| Resto["Aplikasi Resto"]
  Notif -.->|"push · tugas antar"| Kurir["Aplikasi Kurir"]
```

**Tanggung jawab layanan dan aliran data**

- **Checkout sinkron.** Katalog mengembalikan hasil validasi menu dan harga. Pembayaran meneruskan transaksi ke gateway eksternal dan mengembalikan status pembayaran. Pesanan menggunakan kedua hasil tersebut untuk menjawab permintaan pelanggan melalui API Gateway.
- **Penerima event `OrderPaid`.** Setelah pembayaran berhasil, Pesanan menerbitkan `OrderPaid`. Broker mengirim salinan event ke dua layanan yang berlangganan secara terpisah. Katalog mengurangi stok, sedangkan Kurir dan Notifikasi memberi tahu resto dan menugaskan kurir.
- **Pembaruan status kurir.** Setelah menentukan kurir, Service Kurir dan Notifikasi mengirim tugas ke aplikasi kurir dan menerbitkan `CourierAssigned`. Pesanan menerima event itu melalui broker untuk memperbarui status pesanan.

**Catatan desain:**

- Database per service. Pesanan, Pembayaran, dan Katalog masing-masing punya penyimpanan sendiri. Tidak ada service yang membaca tabel milik service lain, hanya lewat API atau event.
- API Gateway menjadi satu pintu masuk untuk aplikasi pelanggan, sehingga perubahan alamat atau jumlah instance di belakangnya tidak terlihat oleh klien.
- Message Broker menyimpan event secara durable, jadi jika Service Notifikasi sedang di-deploy ulang, event tetap menunggu di antrean dan diproses setelah service kembali hidup.
- Panggilan sinkron memakai perlindungan dari Tugas 1: timeout, retry berbackoff untuk operasi idempotent, dan circuit breaker.

---

## 3. Skenario Komunikasi End-to-End

Berikut alur satu pesanan dari pelanggan membuka katalog sampai status penugasan kurir tercatat. Komunikasi sinkron memakai request-response dan menunggu jawaban untuk melanjutkan langkah checkout. Komunikasi asinkron memakai event melalui Message Broker; penerbit tidak menunggu semua subscriber menyelesaikan pekerjaannya.

### Urutan satu pesanan

1. **Melihat katalog.** Aplikasi Pelanggan meminta menu melalui API Gateway. Gateway meneruskan permintaan ke Service Katalog Resto. Katalog mengembalikan daftar menu dan harga melalui respons sinkron yang diteruskan kembali ke aplikasi.
2. **Mengirim pesanan.** Setelah pelanggan memilih menu, aplikasi mengirim permintaan pembuatan pesanan melalui API Gateway ke Service Pesanan. Pesanan meminta Service Katalog Resto memvalidasi menu dan harga. Katalog mengembalikan hasil validasi; jika tidak valid, Pesanan mengembalikan kegagalan checkout dan tidak meneruskan pesanan ke pembayaran.
3. **Memproses pembayaran.** Jika validasi berhasil, Service Pesanan meminta Service Pembayaran memproses pembayaran. Pembayaran menghubungi Payment Gateway Eksternal dan menunggu status transaksi. Status itu dikembalikan ke Pesanan melalui respons sinkron. Jika pembayaran ditolak, Pesanan mengembalikan hasil gagal kepada pelanggan dan tidak menerbitkan `OrderPaid`.
4. **Menerbitkan pesanan yang sudah dibayar.** Setelah menerima status pembayaran berhasil, Service Pesanan menerbitkan event `OrderPaid` ke Message Broker. Broker mengirim event kepada subscriber Service Katalog Resto dan Service Kurir dan Notifikasi. Service Pesanan tidak menunggu kedua subscriber itu selesai memproses event sebelum melanjutkan respons checkout melalui API Gateway kepada aplikasi pelanggan.
5. **Menindaklanjuti event.** Service Katalog Resto mengurangi stok berdasarkan `OrderPaid`. Service Kurir dan Notifikasi memberi tahu Aplikasi Resto tentang pesanan baru, menentukan kurir, lalu mengirim tugas antar ke Aplikasi Kurir.
6. **Mencatat penugasan kurir.** Setelah kurir ditentukan, Service Kurir dan Notifikasi menerbitkan `CourierAssigned` ke Message Broker. Broker mengirimkannya ke Service Pesanan, yang memperbarui status pesanan. Dengan demikian, status penugasan tercatat di layanan yang mengelola pesanan; diagram tidak menggambarkan push status langsung ke Aplikasi Pelanggan.

### Komunikasi sinkron (request-response)

| Pengirim → penerima | Tujuan request | Respons yang diharapkan | Mengapa sinkron |
|---|---|---|---|
| Aplikasi Pelanggan → API Gateway → Service Katalog Resto | Meminta daftar menu dan harga | Data katalog untuk ditampilkan | Pelanggan perlu hasil untuk memilih menu. |
| Aplikasi Pelanggan → API Gateway → Service Pesanan | Membuat pesanan dan memperoleh hasil checkout | Hasil validasi, status pembayaran, dan hasil checkout | Aplikasi perlu mengetahui apakah checkout berhasil atau gagal. |
| Service Pesanan → Service Katalog Resto | Memvalidasi menu dan harga pada pesanan | Hasil valid/tidak valid | Pesanan perlu hasil validasi sebelum meminta pembayaran. |
| Service Pesanan → Service Pembayaran | Meminta pemrosesan pembayaran | Status pembayaran berhasil atau ditolak | Pada rancangan ini, hasil pembayaran menentukan apakah Pesanan menerbitkan `OrderPaid`. |
| Service Pembayaran → Payment Gateway Eksternal | Memproses transaksi pembayaran | Status transaksi dari gateway | Service Pembayaran memerlukan hasil transaksi untuk menjawab Service Pesanan. |

Respons pada panggilan-panggilan ini kembali melalui jalur request yang sama. API Gateway meneruskan hasil checkout dari Service Pesanan ke aplikasi; pelanggan tidak perlu menunggu subscriber event menyelesaikan pekerjaan lanjutan.

### Komunikasi asinkron (Publish-Subscribe)

| Event | Penerbit | Broker dan subscriber | Tindakan subscriber |
|---|---|---|---|
| `OrderPaid` | Service Pesanan | Message Broker mengirim event ke Service Katalog Resto dan Service Kurir dan Notifikasi | Katalog mengurangi stok; Kurir dan Notifikasi memberi tahu resto dan menugaskan kurir. |
| `CourierAssigned` | Service Kurir dan Notifikasi | Message Broker mengirim event ke Service Pesanan | Pesanan memperbarui status penugasan kurir. |

Penerbit mengirim event ke Message Broker, bukan membuat panggilan request-response ke setiap subscriber. Setelah broker menerima event, penerbit dapat melanjutkan tanpa menunggu semua subscriber memprosesnya. Sesuai catatan desain di atas, broker menyimpan event secara durable ketika subscriber sedang di-deploy ulang agar dapat diproses setelah subscriber kembali aktif. Karena itu, event yang telah diterbitkan tidak berarti semua tindak lanjut langsung selesai saat pelanggan menerima respons checkout.

**Batas penanganan kegagalan pada rancangan ini:** validasi katalog yang gagal menghentikan checkout sebelum pembayaran; pembayaran yang ditolak tidak menghasilkan `OrderPaid`. Jika subscriber sedang tidak aktif, event yang sudah diterima broker menunggu pemrosesan saat subscriber aktif kembali. README belum menetapkan perilaku ketika broker gagal menerima event, maupun retry atau dead-letter queue untuk subscriber; mekanisme tersebut tidak diasumsikan dalam skenario ini.

---

## 4. Analisis Coupling — ditulis oleh M Andra Putra Hendriyanto

- **Coupling pada arsitektur monolitik.** Seluruh modul FoodGo berjalan dalam satu aplikasi sehingga perubahan pada salah satu modul dapat memengaruhi modul lainnya. Ketika tim kurir melakukan pembaruan terhadap modul notifikasi, aplikasi secara keseluruhan perlu di-restart.

- **Pengurangan coupling melalui SOA.** Pemisahan tanggung jawab Service Pesanan, Service Pembayaran, Service Katalog Resto, serta Service Kurir dan Notifikasi memungkinkan setiap layanan dikembangkan dan diperbarui secara independen selama kontrak API dan event tetap dipertahankan. Penggunaan database terpisah juga mengurangi ketergantungan terhadap struktur penyimpanan layanan lain.

- **Pengurangan coupling melalui Publish-Subscribe.** Setelah pembayaran berhasil, Service Pesanan menerbitkan event `OrderPaid` melalui Message Broker tanpa harus menunggu Service Katalog Resto dan Service Kurir dan Notifikasi menyelesaikan pekerjaannya. Apabila Service Kurir dan Notifikasi sedang di-deploy ulang, event yang telah diterima broker dapat menunggu hingga layanan kembali aktif.

- **Ketergantungan yang masih tersisa.** Service Pesanan masih membutuhkan respons dari Service Katalog Resto dan Service Pembayaran untuk menyelesaikan checkout. Komunikasi asinkron juga bergantung pada ketersediaan Message Broker serta kompatibilitas struktur event antara publisher dan subscriber.

- **Keterkaitan dengan Tugas 1.** Pemisahan layanan membantu mengurangi risiko Single Point of Failure dan Scalability Bottleneck dengan membatasi dampak kegagalan serta memungkinkan peningkatan kapasitas secara terpisah. Namun, API Gateway, Message Broker, dan database tetap perlu diperhatikan agar tidak menjadi titik kegagalan tunggal yang baru.

---

## 5. Analisis Trade-off

Penggunaan kombinasi SOA dan Publish-Subscribe memberikan fleksibilitas dalam pengembangan, deployment, dan pengelolaan layanan FoodGo. Namun, pemisahan sistem menjadi beberapa layanan juga menimbulkan kompleksitas baru.

| Aspek | Keuntungan | Trade-off |
|---|---|---|
| **Deployment layanan** | Layanan dapat diperbarui secara independen. | Pengelolaan versi, konfigurasi, dan kompatibilitas API menjadi lebih kompleks. |
| **Skalabilitas** | Kapasitas setiap layanan dapat ditingkatkan secara terpisah. | Membutuhkan pengelolaan infrastruktur dan sumber daya yang lebih terencana. |
| **Komunikasi sinkron** | Hasil validasi dan pembayaran dapat diperoleh secara langsung. | Keterlambatan layanan Pembayaran dan Katalog dapat mengganggu checkout. |
| **Komunikasi asinkron** | Checkout tidak perlu menunggu notifikasi dan penugasan kurir. | Pemrosesan event dapat mengalami keterlambatan. |
| **Message Broker** | Event dapat didistribusikan kepada beberapa subscriber. | Ketersediaan broker harus dijaga untuk mencegah titik kegagalan tunggal. |
| **Konsistensi data** | Setiap layanan mengelola datanya sendiri. | Perubahan data tidak selalu terjadi bersamaan dan event dapat diproses lebih dari sekali. |
| **Monitoring dan debugging** | Gangguan dapat diidentifikasi berdasarkan layanan yang bertanggung jawab. | Penelusuran kesalahan menjadi lebih kompleks karena melibatkan beberapa layanan. |

**Pertimbangan penerapan:** Trade-off tersebut dapat diterima karena kebutuhan utama FoodGo adalah mengurangi ketergantungan antarmodul. Namun, penerapan arsitektur perlu dilakukan secara bertahap dengan memperhatikan timeout, retry terbatas, idempotensi, monitoring terpusat, serta penanganan kegagalan event.

---

## 6. Review Integrasi & Kesesuaian Rubrik — M Gibran Khalilullah

Pemeriksaan konsistensi akhir terhadap Bagian 1–5 menunjukkan seluruh komponen wajib pada rubrik telah terpenuhi dan saling selaras:

- **Pemilihan gaya arsitektur (20%):** Justifikasi kombinasi SOA + Publish-Subscribe pada Bagian 1 konsisten dengan pemisahan layanan inti (sinkron) dan distribusi event pascapembayaran (asinkron) serta perbandingan terhadap opsi tunggal.
- **Kelengkapan & kejelasan diagram (30%):** Diagram Mermaid pada Bagian 2 (`flowchart TB`) valid secara sintaks, memuat minimal 4 layanan utama FoodGo (Pesanan, Pembayaran, Katalog Resto, Kurir & Notifikasi) ditambah API Gateway dan Message Broker, serta membedakan panggilan sinkron (`-->`) dan asinkron (`-.->`).
- **Keselarasan skenario end-to-end (Bagian 3):** Seluruh langkah pada Bagian 3, termasuk event `OrderPaid` dan `CourierAssigned`, sesuai dengan panah dan komponen pada diagram Bagian 2 tanpa mengasumsikan mekanisme di luar rancangan.
- **Analisis coupling & trade-off (30%):** Bagian 4 dan 5 telah mengaitkan desain kembali ke Pitfall Tugas 1 (SPOF, scalability bottleneck, timeout/idempotensi) serta membahas trade-off operasional, ketersediaan broker, konsistensi data, dan kompleksitas debugging.