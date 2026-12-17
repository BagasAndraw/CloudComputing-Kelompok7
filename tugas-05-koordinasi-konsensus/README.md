# Tugas 5 (Pekan 5) — Koordinasi & Konsensus

**Materi terkait:** Physical/Logical Clock, Election Algorithm (Bully/Raft).

## Studi Kasus

Terjadi konflik urutan waktu pada pesanan FoodGo (dua server mencatat urutan pesanan berbeda karena jam tidak sinkron), dan sistem membutuhkan satu **"Node Leader"** untuk mengelola antrean pesanan pusat agar tidak terjadi konflik pemrosesan ganda.

## Tugas Kelompok

Implementasikan simulasi **Bully Algorithm** untuk memilih leader di antara **5 node virtual** yang berjalan sebagai 5 proses Python terpisah di laptop yang sama (tiap node = satu proses di port berbeda, komunikasi lewat TCP socket di `localhost`).

Skeleton yang disediakan (`src/node.py`) sudah menangani bagian **infrastruktur jaringan** (membuka socket, menerima & mengirim pesan antar node) — bagian **algoritma Bully sendiri sengaja dikosongkan** (`# TODO`), karena itu inti pembelajaran tugas ini.

### Aturan Bully Algorithm yang harus diimplementasikan

1. Node yang mendeteksi leader tidak merespons (atau saat start pertama kali) mengirim pesan `ELECTION` ke semua node dengan ID **lebih besar** darinya.
2. Jika ada node ber-ID lebih besar yang merespons `OK`, node yang memulai election **berhenti mencalonkan diri** dan menunggu pesan `COORDINATOR`.
3. Jika **tidak ada** node ber-ID lebih besar yang merespons dalam batas waktu tertentu, node tersebut menjadi leader dan mem-broadcast `COORDINATOR` ke semua node lain.
4. Semua node mencatat siapa leader saat ini.

### Cara Menjalankan

Buka 5 terminal terpisah (satu per node):
```bash
python3 src/node.py --id 1 --port 5001 --peers 5002,5003,5004,5005
python3 src/node.py --id 2 --port 5002 --peers 5001,5003,5004,5005
python3 src/node.py --id 3 --port 5003 --peers 5001,5002,5004,5005
python3 src/node.py --id 4 --port 5004 --peers 5001,5002,5003,5005
python3 src/node.py --id 5 --port 5005 --peers 5001,5002,5003,5004
```

### Skenario Wajib Diuji & Dicatat

1. **Start normal**: nyalakan node 1–5 hampir bersamaan, catat siapa yang terpilih jadi leader (harusnya node ber-ID tertinggi, yaitu node 5).
2. **Leader mati**: matikan (Ctrl+C) proses node leader (node 5), amati node lain mendeteksi leader hilang dan memicu election baru. Catat leader baru yang terpilih (harusnya node 4).
3. Simpan log terminal (screenshot atau `> log_nodeX.txt` redirect) dari kedua skenario ke folder `bukti/`.

## Struktur Submission

```
tugas-05-koordinasi-konsensus/
├── README.md      # Analisis: kenapa perlu leader, kenapa Bully (vs Raft), hasil 2 skenario
├── JURNAL.md
├── src/
│   └── node.py
└── bukti/          # Log/screenshot skenario start normal & leader mati
```

## Rubrik Penilaian (Tugas 5)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Implementasi Bully Algorithm benar | 35% | Election, OK, COORDINATOR message bekerja sesuai aturan algoritma |
| Bukti skenario leader mati → re-election | 30% | Log jelas menunjukkan leader baru terpilih otomatis |
| Analisis (kenapa perlu leader, trade-off Bully vs Raft) | 20% | Dikaitkan ke masalah urutan pesanan di skenario FoodGo |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI tentang gambaran umum algoritma election; **tidak boleh** meminta AI menuliskan isi `# TODO` di `src/node.py` (logika `on_message`, `start_election`, `declare_leader`, `monitor_leader`). Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `README.md` wajib menjelaskan kenapa Bully Algorithm selalu memilih node ber-ID tertinggi yang masih hidup, dan apa kelemahannya dibanding algoritma lain (mis. jumlah pesan yang dikirim saat election, single point of failure sebelum leader baru terpilih) — bukan sekadar definisi generik.

---

# Laporan Integrasi & Analisis — M Gibran Khalilullah

## 1. Mengapa FoodGo Membutuhkan Node Leader

Pada studi kasus FoodGo, dua server yang menerima pesanan secara bersamaan mencatat urutan waktu berbeda karena jam fisik (*physical clock*) antar server tidak pernah benar-benar sinkron (mengalami *clock drift*). Jika kedua server sama-sama menulis dan memproses antrean pesanan secara independen, satu pesanan yang sama berisiko diproses ganda atau dieksekusi dalam urutan yang saling bertentangan.

Dengan menunjuk satu **Node Leader** sebagai koordinator pusat pengelolaan antrean pesanan, seluruh pengurutan (*serialization*) dan penugasan antrean melewati satu titik keputusan yang konsisten. Ketika node leader mengalami kegagalan, mekanisme *leader election* secara otomatis memilih pengganti agar layanan tetap dapat berjalan tanpa harus menunggu penunjukan manual.

## 2. Mengapa Bully Algorithm Selalu Memilih Node Ber-ID Tertinggi yang Masih Hidup

Pada Bully Algorithm (sebagaimana diimplementasikan pada `src/node.py`), setiap node hanya mengirimkan pesan `ELECTION` kepada peer yang memiliki ID lebih besar darinya:

1. Jika sebuah node ber-ID lebih kecil memicu pemilihan, seluruh node aktif dengan ID lebih tinggi akan membalas `OK` (sehingga node ber-ID lebih kecil mundur dari pencalonan) dan masing-masing node yang lebih tinggi tersebut ikut memulai putaran `start_election()`.
2. Proses ini berlanjut ke atas hingga mencapai node aktif dengan **ID terbesar** yang tidak memiliki peer ber-ID lebih tinggi yang masih hidup (atau tidak menerima `OK` dalam batas `ELECTION_TIMEOUT = 2.0` detik).
3. Node ber-ID tertinggi yang masih hidup tersebut memanggil `declare_leader()` dan menyebarkan pesan `COORDINATOR` ke seluruh peer lain.

Karena mekanisme "mengalah kepada ID lebih besar" ini bersifat deterministik, selama jaringan tidak terpartisi, pemenang akhir pemilihan pasti node aktif dengan ID tertinggi.

## 3. Perbandingan & Trade-Off: Bully Algorithm vs Raft

| Aspek | Bully Algorithm | Raft |
|---|---|---|
| **Mekanisme pemilihan** | Deterministik berdasarkan ID terbesar yang masih aktif (`ELECTION` → `OK` → `COORDINATOR`). | Berbasis *term* dan suara mayoritas (*quorum* $> N/2$ node) dengan *randomized election timeout*. |
| **Beban pesan saat election** | Tinggi pada kasus terburuk — hingga $O(N^2)$ pesan ketika node ber-ID terendah memulai pemilihan dan memicu pemilihan berantai pada semua node lebih tinggi. | Lebih terkendali — umumnya $O(N)$ pesan per putaran pemilihan karena hanya kandidat dengan *timeout* tercepat yang meminta suara. |
| **Ketahanan terhadap *network partition*** | Rentan *split-brain*: jika jaringan terbelah menjadi dua partisi, masing-masing partisi dapat memilih leader sendiri karena tidak mensyaratkan *quorum*. | Aman dari *split-brain* karena hanya partisi yang memiliki mayoritas node yang dapat memilih leader baru. |
| **Jeda saat leader gagal** | Terjadi jeda ketersediaan sementara (*temporary single point of failure*) sejak leader mati hingga `monitor_leader()` mendeteksi kegagalan dan election selesai. | Tetap memiliki jeda failover (*heartbeat timeout* + election), tetapi transisi lebih terstruktur lewat nomor *term* dan replikasi log. |
| **Kompleksitas implementasi** | Sederhana untuk simulasi koordinasi dasar seperti pemilihan satu koordinator antrean. | Lebih kompleks karena mencakup *leader election*, *log replication*, dan *safety invariant*. |

Untuk kebutuhan pembelajaran dan simulasi pemilihan koordinator sederhana di Tugas 5, Bully Algorithm memadai untuk memperlihatkan deteksi kegagalan dan *re-election* otomatis. Namun, untuk sistem produksi FoodGo yang rawan partisi jaringan dan butuh konsistensi state antrean pesanan lintas replika, **Raft** lebih tepat karena menjamin *quorum* dan replikasi log.

## 4. Audit Integrasi Kode (`src/node.py`)

Audit terhadap keempat TODO (`on_message`, `start_election`, `declare_leader`, `monitor_leader`) pada `src/node.py`:

- **Thread-safety & bebas deadlock:** Seluruh akses dan pembaruan `self.leader_id` serta `self.ok_received` dilindungi oleh `self.lock` / `self.election_changed = threading.Condition(self.lock)`. Operasi jaringan (`send_message` dan `socket.create_connection`) dijalankan di luar lock sehingga tidak menahan lock saat menunggu I/O jaringan.
- **Pencegahan election tumpang tindih:** `self.election_lock.acquire(blocking=False)` mencegah satu node menjalankan beberapa putaran `start_election()` bersamaan, dan `on_message("ELECTION")` menjalankan `start_election()` pada thread daemon terpisah agar handler socket tidak terblokir.
- **Perlindungan klaim leader:** `declare_leader()` menolak klaim ulang jika `self.leader_id == self.node_id` atau jika leader ber-ID lebih tinggi sudah tercatat.
- **Pemantauan leader:** `monitor_leader()` memeriksa port leader setiap 3 detik dengan timeout koneksi 1 detik, melewati pemeriksaan jika node sendiri adalah leader, dan memeriksa ulang `leader_id` sebelum memicu `start_election()`.

## 5. Hasil Pengujian Dua Skenario

Verifikasi didasarkan pada bukti eksekusi nyata 5 proses Python terpisah (`--id 1..5`, port `5001..5005`) yang tersimpan di folder `bukti/`:

1. **Skenario 1 — Start Normal ([`bukti/01_leader_normal.png`](bukti/01_leader_normal.png)):**
   - Lima proses node dijalankan pada terminal terpisah.
   - Node 1 mengirim `ELECTION` ke node 2, 3, 4, dan 5, menerima `OK` dari node ber-ID lebih tinggi, lalu mencatat `[Node 1] Leader baru: node 5`.
   - Node 5 terpilih sebagai leader awal sesuai aturan ID tertinggi.
2. **Skenario 2 — Leader Dimatikan & Re-Election ([`bukti/02-leader-stop.png`](bukti/02-leader-stop.png), [`bukti/03-leader-ganti.png`](bukti/03-leader-ganti.png)):**
   - Proses Node 5 yang sedang menjadi leader dihentikan dengan `Ctrl+C` (`KeyboardInterrupt`).
   - `monitor_leader()` pada Node 1 mendeteksi kegagalan (`[Node 1] Leader 5 tidak terjangkau. Memulai election ulang.`) dan mengirim `ELECTION` ke node 2, 3, 4, dan 5.
   - Node 2, 3, dan 4 membalas `OK`, Node 5 tercatat tidak terjangkau (`[Node 1] Node 5 tidak terjangkau`), dan Node 4 terpilih sebagai leader baru (`[Node 1] Leader baru: node 4`).
