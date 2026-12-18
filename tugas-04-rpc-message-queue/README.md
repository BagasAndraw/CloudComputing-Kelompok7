# Tugas 4 (Pekan 4) — Komunikasi Antar Komponen

**Materi terkait:** Remote Procedure Call (RPC), Message-Oriented Middleware (MOM)/Message Queue.

## Studi Kasus

Modul **Pembayaran** dan modul **Pesanan** FoodGo harus berkomunikasi secara reliabel. Untuk beberapa operasi (mis. cek status saldo) respons dibutuhkan **seketika** (sinkron). Untuk operasi lain (mis. kirim notifikasi "pembayaran berhasil" ke modul kurir) sistem **tidak boleh menunggu** — modul pembayaran harus tetap responsif walau modul kurir sedang sibuk/down (asinkron).

## Pilihan Tugas

Kelompok **wajib memilih salah satu jalur** di bawah (boleh mengerjakan keduanya untuk nilai eksplorasi tambahan, tapi minimal satu harus selesai penuh dengan bukti jalan):

### Jalur A — RPC (Sinkron)

Skeleton di folder `rpc/` memakai `xmlrpc` — bagian dari Python standard library, **tidak perlu install apa pun**.

- `rpc/server.py`: mensimulasikan modul Pembayaran, expose fungsi `cek_saldo(user_id)` dan `proses_pembayaran(user_id, jumlah)` lewat RPC.
- `rpc/client.py`: mensimulasikan modul Pesanan yang memanggil fungsi RPC di atas dan menunggu hasilnya.

Jalankan (dua terminal terpisah, di laptop yang sama):
```bash
python3 rpc/server.py      # terminal 1
python3 rpc/client.py      # terminal 2
```

### Jalur B — Message Queue / MOM (Asinkron)

Skeleton di folder `mq/` memakai **RabbitMQ** yang dijalankan **lokal lewat Docker** (image resmi RabbitMQ, gratis, tidak perlu daftar akun apa pun) + library Python `pika`.

```bash
cd mq
docker compose up -d           # jalankan broker RabbitMQ lokal
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python3 consumer.py            # terminal 1: jalankan dulu consumer (modul kurir)
python3 publisher.py           # terminal 2: kirim event (modul pembayaran)
```

- `mq/publisher.py`: mensimulasikan modul Pembayaran yang mem-publish event `pembayaran_berhasil` tanpa menunggu balasan.
- `mq/consumer.py`: mensimulasikan modul Kurir/Notifikasi yang subscribe dan memproses event tersebut kapan pun siap.

Dashboard manajemen RabbitMQ (untuk lihat antrean secara visual) otomatis aktif di `http://localhost:15672` (login default `guest`/`guest`) — sertakan screenshot dashboard ini sebagai bukti tambahan.

## Tugas Kelompok

1. Lengkapi bagian `# TODO` di jalur yang dipilih.
2. Buktikan program benar-benar berjalan (screenshot 2 terminal berdampingan, atau video).
3. Untuk Jalur B, matikan dulu `consumer.py`, jalankan `publisher.py` beberapa kali, lalu nyalakan `consumer.py` — buktikan pesan **tetap diproses** (tidak hilang) karena antrean menyimpannya. Ini adalah inti pembelajaran *asynchronous decoupling*.
4. Tulis analisis: kenapa jalur ini (RPC atau MQ) cocok untuk skenario yang kalian pilih, dan apa yang terjadi jika dipakai untuk skenario yang salah (mis. RPC dipakai untuk notifikasi kurir → modul pembayaran ikut lambat kalau kurir down).

## Struktur Submission

```
tugas-04-rpc-message-queue/
├── README.md      # Analisis: kenapa sinkron/asinkron, hasil uji "pesan tidak hilang"
├── JURNAL.md
├── rpc/            # Jalur A (jika dikerjakan)
├── mq/             # Jalur B (jika dikerjakan)
└── bukti/
```

## Analisis Kontribusi Bagas

Message Queue cocok untuk notifikasi pembayaran berhasil kepada modul Kurir karena notifikasi ini bersifat asinkron: modul Pembayaran perlu tetap responsif dan tidak perlu menunggu Kurir memproses setiap event. Pada implementasi ini, `publisher.py` mengirim event ke queue RabbitMQ `pembayaran_berhasil`, sedangkan `consumer.py` menerima dan memprosesnya ketika aktif. Queue menjadi perantara sehingga publisher dan consumer tidak harus berjalan pada waktu yang sama.

Bukti yang tersedia menunjukkan bahwa saat consumer tidak aktif, RabbitMQ menampilkan 3 pesan siap (`messages_ready`), 0 pesan unacknowledged, dan 0 consumer. Setelah consumer dijalankan kembali, bukti menunjukkan queue kembali ke 0 pesan siap dan 0 unacknowledged. Ini mendukung bahwa tiga event menunggu di queue dan kemudian dikonsumsi setelah consumer pulih. Message Queue mengurangi ketergantungan langsung antarmodul; sebaliknya, RPC sinkron untuk notifikasi ini akan membuat modul Pembayaran menunggu respons Kurir dan dapat tertahan jika Kurir lambat atau tidak tersedia.

Queue tidak dengan sendirinya menjamin notifikasi sudah diterima atau ditindaklanjuti oleh kurir akhir. Sistem produksi masih perlu mengatur penanganan kegagalan, retry atau dead-letter, pemantauan, dan pemrosesan idempoten. Konfigurasi durable/persistent dalam kode juga bukan bukti bahwa broker tahan terhadap semua jenis kegagalan; pengujian yang tercatat hanya mematikan consumer, bukan RabbitMQ.

## Analisis Kontribusi Brian — Brian Alfredo Adhita Putra (103072400165)

### Kenapa Message Queue kurang cocok untuk pemeriksaan saldo

Pemeriksaan saldo adalah operasi yang membutuhkan jawaban langsung. Ketika modul Pesanan memanggil `cek_saldo(user_id)`, modul tersebut harus mengetahui hasilnya sebelum bisa melanjutkan — apakah saldo cukup atau tidak menentukan apakah pesanan boleh diproses. Tanpa jawaban itu, tidak ada tindakan yang bisa diambil.

Message Queue bekerja secara asinkron: pengirim (publisher) menaruh pesan di antrean dan langsung melanjutkan tanpa menunggu siapapun memproses pesan tersebut. Ini cocok untuk operasi seperti notifikasi — tidak masalah kalau kurir baru menerima pemberitahuan beberapa detik kemudian. Tapi untuk pemeriksaan saldo, pola ini menimbulkan masalah:

1. **Tidak ada mekanisme return value bawaan.** Queue dirancang untuk pengiriman satu arah. Untuk mendapatkan jawaban balik, harus membuat queue kedua khusus untuk respons, mengaitkan setiap request dengan ID unik, lalu consumer pengirim harus polling atau menunggu di queue respons. Ini bisa diimplementasikan (disebut RPC-over-MQ), tapi menambahkan kerumitan yang tidak perlu untuk operasi sederhana seperti cek saldo.

2. **Latensi tambahan.** Pesan melalui broker (RabbitMQ) sebelum sampai ke pemroses. Untuk operasi yang hasilnya langsung menentukan alur berikutnya, latensi ekstra ini memperlambat pengalaman pengguna tanpa memberikan manfaat nyata.

3. **Kompleksitas penanganan kegagalan.** Jika consumer pemroses saldo tidak aktif saat request dikirim, pesan menunggu di queue. Modul Pesanan tidak tahu harus menunggu berapa lama. Berbeda dengan RPC yang langsung melempar error jika server tidak merespons dalam timeout, sehingga pengirim bisa segera memberi tahu pengguna.

4. **Konsistensi lebih sulit dijaga.** Dalam skenario cek saldo, ada risiko race condition: antara waktu pesan dikirim dan waktu saldo benar-benar diperiksa, saldo bisa berubah karena transaksi lain. RPC sinkron memeriksa saldo pada saat yang sama dengan keputusan, mengurangi jendela waktu tersebut.

**Kesimpulan:** Pemeriksaan saldo cocok untuk RPC sinkron karena hasilnya dibutuhkan segera, langsung menentukan alur berikutnya, dan tidak ada manfaat dari pemisahan publisher-consumer. Message Queue lebih tepat untuk operasi yang hasilnya tidak perlu segera ditindaklanjuti oleh pengirim, seperti notifikasi ke modul Kurir yang sudah diimplementasikan Aria dan Bagas.

## Analisis Reliabilitas Message Queue — M Andra Putra Hendriyanto (103072400138)

## Analisis Kecocokan RPC — M Andra Putra Hendriyanto (103072400138)

### RPC untuk Pemeriksaan Saldo

Remote Procedure Call (RPC) cocok digunakan ketika suatu modul membutuhkan hasil dari modul lain secara langsung sebelum melanjutkan prosesnya.

Dalam studi kasus FoodGo, modul Pesanan perlu mengetahui saldo pengguna dari modul Pembayaran sebelum menentukan apakah transaksi dapat dilanjutkan.

RPC cocok untuk pemeriksaan saldo karena:

- **Respons sinkron:** Modul Pesanan menunggu hasil pemeriksaan saldo dari modul Pembayaran.
- **Pengambilan keputusan langsung:** Hasil pemeriksaan digunakan untuk menentukan apakah transaksi dapat dilanjutkan atau ditolak.
- **Alur komunikasi sederhana:** Modul Pesanan dapat memanggil fungsi `cek_saldo(user_id)` dan menerima nilai hasil pemeriksaan tanpa membutuhkan antrean respons tambahan.

### Contoh Skenario

1. Pengguna melakukan pemesanan dengan total pembayaran Rp20.000.
2. Modul Pesanan memanggil fungsi `cek_saldo("user1")` pada modul Pembayaran melalui RPC.
3. Modul Pembayaran mengembalikan informasi saldo sebesar Rp50.000.
4. Modul Pesanan dapat melanjutkan permintaan pembayaran karena saldo mencukupi.
5. Modul Pembayaran tetap perlu memvalidasi saldo kembali ketika memproses transaksi untuk menghindari masalah perubahan saldo secara bersamaan.

### Keterbatasan RPC

- Modul pemanggil harus menunggu respons dari layanan tujuan.
- Gangguan jaringan atau server yang tidak tersedia dapat menyebabkan permintaan gagal.
- Timeout dan penanganan error diperlukan agar modul pemanggil tidak menunggu tanpa batas.

### Kesimpulan

RPC lebih sesuai untuk operasi pemeriksaan saldo yang membutuhkan respons langsung sebagai dasar pengambilan keputusan. Pemilihan RPC didasarkan pada kebutuhan komunikasi sinkron, bukan semata-mata kecepatan komunikasi.

Analisis ini bersifat konseptual berdasarkan studi kasus FoodGo dan skeleton RPC yang tersedia. Kelompok menggunakan Jalur B (Message Queue) sebagai implementasi utama.

## Rubrik Penilaian (Tugas 4)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Implementasi berjalan (minimal 1 jalur) | 35% | RPC call sukses dapat balasan, ATAU pesan MQ sukses dikonsumsi |
| Bukti *asynchronous decoupling* (khusus Jalur B) / bukti sinkron blocking (Jalur A) | 25% | Skenario consumer mati lalu nyala lagi (B), atau bukti client menunggu response (A) |
| Analisis pemilihan pola komunikasi | 25% | Justifikasi tepat berdasarkan kebutuhan sinkron vs asinkron di skenario |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya konsep umum RPC/message queue ke AI; **tidak boleh** meminta AI menuliskan isi `# TODO` di `rpc/server.py`, `rpc/client.py`, `mq/publisher.py`, atau `mq/consumer.py`. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib menjelaskan apa yang terjadi pada request RPC jika server mati di tengah proses (Jalur A), atau ke mana pesan "hilang sementara" tersimpan saat consumer mati (Jalur B) — jawaban generik/hafalan istilah tanpa mengaitkan ke hasil percobaan sendiri akan dinilai rendah.

## Pembagian Tugas

| Nama | NIM | Kontribusi |
|---|---|---|
| Aria Restu Pambudi | 103072400168 | Implementasi Publisher dan Consumer menggunakan RabbitMQ serta pengujian asynchronous decoupling untuk memastikan pesan tetap tersimpan ketika consumer tidak aktif. |
| Bagas Dwi Andra | 103072400144 | Analisis kecocokan Message Queue untuk notifikasi kurir asinkron berdasarkan implementasi dan bukti pengujian yang tersedia. |
| Brian Alfredo Adhita Putra | 103072400165 | Analisis mengapa Message Queue kurang cocok untuk pemeriksaan saldo yang membutuhkan jawaban langsung, dan kapan RPC sinkron lebih tepat digunakan. |
| M Andra Putra Hendriyanto | 103072400138 | Analisis kapan RPC cocok digunakan untuk permintaan pemeriksaan saldo yang membutuhkan respons langsung. |
| M Gibran Khalilullah | 103072430014 | Integrasi akhir, validasi sintaks `mq/publisher.py` & `mq/consumer.py`, pemeriksaan kelengkapan bukti *asynchronous decoupling*, serta audit rubrik Tugas 4. |

## Audit Integrasi & Kesesuaian Rubrik — M Gibran Khalilullah (103072430014)

Pemeriksaan integrasi akhir dilakukan terhadap seluruh artefak Tugas 4 tanpa mengubah bagian anggota sebelumnya:

- **Validasi kode Jalur B (RabbitMQ):** `python -m py_compile mq/publisher.py mq/consumer.py` (Python 3.12.10) lulus tanpa error (exit code 0).
- **Kelengkapan bukti *asynchronous decoupling*:** Bukti di folder `bukti/` (`03-queue-consumer-off.png`, `04-consumer-processed.png`, `hasil-message-queue.txt`) memverifikasi pesan tersimpan di queue RabbitMQ `pembayaran_berhasil` saat consumer mati (3 pesan siap) dan kembali 0 setelah consumer aktif serta mengirim ACK.
- **Keselarasan analisis sinkron vs asinkron:** Analisis kecocokan Message Queue untuk notifikasi kurir (Bagas), ketidaksesuaian MQ untuk pemeriksaan saldo (Brian), serta kecocokan RPC sinkron untuk `cek_saldo` beserta kebutuhan timeout (M Andra) saling melengkapi dan memenuhi seluruh kriteria rubrik Tugas 4.
