# Tugas 6 (Pekan 6) — Penamaan & Resolusi Lokasi

**Materi terkait:** Flat Naming, Structured Naming (DNS), Distributed Hash Table (DHT)/Chord.

## Studi Kasus

Pelanggan FoodGo kesulitan menemukan alamat IP server kurir yang **dinamis** (kurir berpindah lokasi/jaringan, IP-nya sering berubah). FoodGo butuh cara memetakan **ID Kurir** (identitas tetap) ke **alamat IP terkininya** tanpa server pusat tunggal yang jadi bottleneck/single point of failure.

## Tugas Kelompok

Implementasikan **simulasi Chord DHT** sederhana (single-process, tidak perlu jaringan sungguhan — cukup simulasi struktur data & algoritma di satu program Python) yang memetakan ID Kurir ke alamat IP mereka.

Konsep yang harus terlihat jalan dalam simulasi kalian:
1. **Consistent hashing**: ID Kurir dan ID Node di-hash ke ruang angka yang sama (mis. 0–255 untuk kesederhanaan, `m=8` bit).
2. **Ring topology**: node-node diurutkan melingkar berdasarkan hasil hash-nya.
3. **Lookup**: fungsi `lookup(kurir_id)` yang menemukan node mana yang bertanggung jawab menyimpan mapping ID Kurir tersebut → alamat IP-nya (aturan Chord: node dengan ID hash **terkecil yang lebih besar atau sama dengan** hash key, disebut *successor*).
4. **Perubahan topologi**: simulasikan minimal satu node baru bergabung (`join`) atau satu node keluar (`leave`), tunjukkan bagaimana mapping berpindah tanggung jawab ke node lain.

Skeleton disediakan di `src/chord_simulation.py` dengan fungsi hashing dan struktur ring sudah ada — bagian `lookup()`, `join()`, dan `leave()` sengaja dikosongkan.

### Cara Menjalankan

```bash
python3 src/chord_simulation.py
```

## Tugas Analisis (`README.md`)

1. Jelaskan **kenapa DHT/Chord** lebih cocok untuk kasus ini dibanding **flat naming sederhana** (mis. tabel pusat ID→IP) atau **DNS konvensional** — kaitkan dengan sifat "IP kurir sering berubah" dan kebutuhan tanpa titik gagal tunggal.
2. Gambarkan (boleh pakai Mermaid, lihat Tugas 2) ring topology dari simulasi kalian, tandai node mana yang bertanggung jawab atas ID Kurir mana.
3. Jelaskan apa yang terjadi pada mapping saat sebuah node **keluar** dari ring (siapa yang mengambil alih tanggung jawabnya) — dukung dengan output program.

## Struktur Submission

```
tugas-06-penamaan-dht/
├── README.md      # Analisis + diagram ring
├── JURNAL.md
├── src/
│   └── chord_simulation.py
└── bukti/          # Output program (screenshot/log) untuk skenario join & leave
```

## Rubrik Penilaian (Tugas 6)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Implementasi lookup/join/leave benar | 35% | Consistent hashing & successor lookup sesuai aturan Chord |
| Bukti perubahan topologi (join/leave) | 25% | Output menunjukkan mapping berpindah dengan benar |
| Analisis kenapa DHT vs flat naming/DNS | 25% | Argumen spesifik ke kasus IP kurir dinamis, bukan definisi umum |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya konsep umum consistent hashing/Chord ke AI; **tidak boleh** meminta AI menuliskan isi `# TODO` di `src/chord_simulation.py` (`find_successor`, `join`, `leave`, dst). Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `README.md` wajib menelusuri manual (langkah demi langkah) bagaimana `lookup()` menemukan successor untuk salah satu ID Kurir contoh yang dipakai di `chord_simulation.py` — bukan cuma menempelkan output program.

---

# Laporan Implementasi & Analisis Chord DHT — M Gibran Khalilullah

## 1. Mengapa DHT/Chord Lebih Cocok dibanding Flat Naming Sederhana dan DNS Konvensional

Pada studi kasus FoodGo, setiap kurir memiliki identitas tetap (`kurir_id`), tetapi alamat IP perangkatnya **dinamis** karena berpindah jaringan/lokasi. Selain itu, sistem tidak boleh bergantung pada satu server direktori pusat yang menjadi *bottleneck* maupun *single point of failure* (SPOF).

| Pendekatan | Cara Kerja | Kelemahan pada Kasus IP Kurir Dinamis FoodGo |
|---|---|---|
| **Flat Naming Sederhana (Tabel Pusat ID → IP)** | Satu server pusat menyimpan seluruh peta `kurir_id → ip_kurir`. | Menjadi **SPOF dan bottleneck**: ketika trafik lonjakan makan siang meningkat atau server pusat mati, seluruh resolusi lokasi kurir lumpuh. |
| **DNS Konvensional (Structured Naming)** | Hierarki zona nama dengan caching berbasis TTL (*Time-To-Live*). | Dirancang untuk pemetaan nama domain yang **jarang berubah**. Jika IP kurir sering berganti, TTL panjang menghasilkan alamat IP usang (*stale cache*), sedangkan TTL sangat pendek membebani server DNS otoritatif. |
| **DHT / Chord (*Consistent Hashing*)** | ID node dan ID kurir dipetakan dengan fungsi hash yang sama (SHA-1 mod 256 pada simulasi) ke ruang melingkar (`0..255`). Tiap key disimpan di node *successor*-nya. | **Tepat untuk FoodGo**: tidak ada server pusat tunggal, pembaruan IP kurir langsung menimpa entri pada node penanggung jawab tanpa menunggu kedaluwarsa cache global, dan ketika node *join*/*leave* hanya sebagian kecil key yang berpindah tanggung jawab (*consistent hashing*). |

## 2. Diagram Topologi Ring Chord (Berdasarkan ID Hash Aktual)

Dari eksekusi aktual `python src/chord_simulation.py` (ruang 8-bit `0..255`, `SHA-1 mod 256`), diperoleh ID node dan key kurir berikut:

- **Node awal (4 node):** `node-bandung-1` (**40**), `node-jakarta-2` (**102**), `node-surabaya-1` (**136**), `node-jakarta-1` (**177**).
- **Node tambahan (`join`):** `node-medan-1` (**123**).
- **Kurir terdaftar:** `kurir-002` (hash **28** → node **40**), `kurir-001` (hash **50** → node **102**), `kurir-003` (hash **132** → node **136**).

```mermaid
flowchart LR
  N40["Node 40 (node-bandung-1)<br/>Tanggung jawab: kurir-002 (hash=28)"]
  N102["Node 102 (node-jakarta-2)<br/>Tanggung jawab: kurir-001 (hash=50)"]
  N123["Node 123 (node-medan-1)<br/>Join baru (rentang 103..123)"]
  N136["Node 136 (node-surabaya-1)<br/>Tanggung jawab: kurir-003 (hash=132)"]
  N177["Node 177 (node-jakarta-1)<br/>Rentang 137..177 (keluar saat leave)"]

  N40 --> N102
  N102 --> N123
  N123 --> N136
  N136 --> N177
  N177 -->|"wrap-around (178..255, 0..40)"| N40
```

## 3. Penelusuran Manual Langkah Demi Langkah `lookup("kurir-001")`

Berikut penelusuran manual bagaimana `lookup("kurir-001")` menemukan node penanggung jawab dan alamat IP-nya pada ring aktif `[40, 102, 136, 177]`:

1. **Hitung hash key:** `hash_id("kurir-001")` menghitung digest SHA-1 dari string `"kurir-001"`, mengonversinya menjadi integer *big-endian*, lalu mengambil modulo `RING_SIZE = 256`. Hasil aktualnya adalah **`key_hash = 50`**.
2. **Urutkan daftar node aktif di ring:** `find_successor(50)` mengurutkan `self.nodes.keys()` secara menaik menjadi `[40, 102, 136, 177]`.
3. **Cari node pertama dengan `node_id >= key_hash`:**
   - Cek `40 >= 50` → **Salah** (lewati).
   - Cek `102 >= 50` → **Benar**! Node **102** (`node-jakarta-2`) ditetapkan sebagai *successor* dari hash `50`.
   - *(Jika tidak ada node yang `>= key_hash`, misalnya untuk `wrap-0` dengan hash `212 > 177`, `find_successor()` melakukan **wrap-around** ke node ber-ID terkecil, yaitu node **40**.)*
4. **Ambil mapping pada `self.data`:** `lookup()` memeriksa `self.data.get(50)` → ditemukan pasangan `("kurir-001", "192.168.1.10")`. Karena `entry[0] == "kurir-001"` cocok, `lookup()` mengembalikan **`"192.168.1.10"`**.

## 4. Perilaku Mapping Saat Node Keluar (`leave`) & Bukti Output

Saat sebuah node keluar melalui `leave(node_name)`:
1. Sistem memvalidasi bahwa ring tidak kosong dan `node_id` memang terdaftar pada `self.nodes` (jika tidak, melempar `ValueError`).
2. Sistem mencatat seluruh `key_hash` di `self.data` yang sebelumnya dimiliki oleh `node_id` (`find_successor(key_hash) == node_id`), lalu menghapus `node_id` dari `self.nodes`.
3. Untuk setiap key terdampak, sistem memanggil ulang `find_successor(key_hash)` agar tanggung jawabnya berpindah secara otomatis ke node *successor* berikutnya searah jarum jam (termasuk *wrap-around* jika node yang keluar berada di ujung ring).

- **Output skenario standar `main()` ([`bukti/hasil-simulasi-chord-gibran.txt`](bukti/hasil-simulasi-chord-gibran.txt)):** ketika `node-jakarta-1` (id=177) keluar, ring aktif menjadi `[40, 102, 123, 136]`. Karena tidak ada kurir dengan hash di rentang `137..177`, `Total mapping berpindah: 0` dan `lookup("kurir-001")` serta `lookup("kurir-002")` tetap mengembalikan IP yang benar.
- **Output skenario `leave()` dengan perpindahan mapping aktif & *wrap-around* ([`bukti/hasil-uji-leave-gibran.txt`](bukti/hasil-uji-leave-gibran.txt)):**
  - Saat `node-jakarta-2` (id=102) keluar, `kurir-001` (hash=50) berpindah dari **node 102 → node 123** (`Total mapping berpindah: 1`), dan `lookup("kurir-001")` tetap mengembalikan `192.168.1.10`.
  - Saat `node-bandung-1` (id=40) keluar, `kurir-002` (hash=28) dan `wrap-0` (hash=212, *wrap-around*) berpindah dari **node 40 → node 123** (`Total mapping berpindah: 2`), dan keduanya tetap dapat ditemukan tanpa kehilangan data.
