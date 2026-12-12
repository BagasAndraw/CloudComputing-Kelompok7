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
