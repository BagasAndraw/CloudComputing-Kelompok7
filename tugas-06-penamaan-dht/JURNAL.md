# Jurnal Proses — Tugas 6

## Implementasi find_successor
- Implementasi oleh Aria Restu Pambudi (2026-12-13): mengurutkan key node secara ascending, memilih node pertama dengan ID >= `key_hash`, dan mengembalikan ID node terkecil jika perlu wrap-around.
- Penanganan ring kosong: fungsi melempar `ValueError` karena tidak ada node successor yang dapat dikembalikan.
- Pengujian parsial: ID tepat, key di antara node, key di bawah ID terkecil, key di atas ID terbesar (wrap-around), ring satu node, dan ring kosong. Keenam kasus lulus; pemeriksaan parse sintaks juga lulus.
- Kendala: `git pull --ff-only` pada percobaan awal ditolak sandbox saat menulis `.git/FETCH_HEAD`; pull berhasil setelah dijalankan dengan akses Git yang diperlukan. Simulasi penuh tidak dijalankan karena `join()`, `register_kurir()`, dan `lookup()` masih berupa TODO di luar tanggung jawab ini.

## TODO 7 — register_kurir() — Bagas Dwi Andra (2026-12-13)
- Untuk menyimpan IP terkini, register_kurir() menghitung hash ID dengan hash_id() (SHA-1 modulo 256), lalu memanggil find_successor() milik Aria. Skeleton memakai satu kamus bersama. Node pemilik ditentukan oleh ring dan dicetak saat registrasi. Penulisan ulang self.data[key_hash] = (kurir_id, ip_kurir) mengganti IP untuk ID yang sama.
- Kendala ruang 8 bit adalah kemungkinan dua ID memiliki hash sama. Karena satu slot hanya memuat satu pasangan, registrasi ID berbeda pada slot terisi ditolak dengan ValueError agar data lama tetap utuh.
- Uji Python inline lulus pada ring manual 20, 80, 160. Kurir 001 dan 002 (hash 50 dan 28) menuju node 80, kurir 003 (132) menuju 160, dan wrap-0 (212) menuju 20. Uji memeriksa argumen find_successor(), pemilik pada log terhadap jarak melingkar, serta seluruh isi self.data setelah tiap penulisan. IP kurir-001 berubah dari 192.168.1.10 menjadi 192.168.1.55 tanpa menambah entri.
- Ring kosong, successor 99 yang disimulasikan tidak tersedia, dan tabrakan hash 50 menghasilkan ValueError tanpa mengubah data. Pengujian tidak memakai lookup(), join(), atau leave().

## Implementasi lookup() — Brian Alfredo Adhita Putra (103072400165)
- Mengisi TODO 8 pada `lookup()` di `src/chord_simulation.py`. Fungsi menghitung `key_hash = hash_id(kurir_id)`, memanggil `find_successor(key_hash)` milik Aria untuk menemukan node penanggung jawab, lalu mengambil entri dari `self.data`. Jika entri tidak ada atau `kurir_id` tidak cocok (tabrakan hash kurir berbeda), fungsi mengembalikan `None`.
- Pengujian dijalankan langsung di Python pada ring manual dengan node 20, 80, 160:
  - `kurir-001` (hash 50) → node 80 → `192.168.1.10` ✓
  - `kurir-002` (hash 28) → node 80 → `192.168.1.11` ✓
  - `kurir-003` (hash 132) → node 160 → `192.168.1.12` ✓
  - `kurir-999` (tidak terdaftar) → `None` ✓
  - Update IP `kurir-001` ke `192.168.1.99`, lookup mengembalikan IP baru ✓
- Pemeriksaan sintaks `python3 -m py_compile` lulus tanpa error.
- Tidak ada kendala. `find_successor()` dan `register_kurir()` tidak diubah.

## Implementasi join() — M Andra Putra Hendriyanto (103072400138), 2026-12-18

- Mengimplementasikan TODO 1–3 pada fungsi `join()` di `src/chord_simulation.py`.
- Menghitung ID node menggunakan `hash_id()` dengan SHA-1 modulo 256.
- Mencatat successor setiap key sebelum node baru bergabung, kemudian menghitung kembali successor setelah node ditambahkan ke dalam ring.
- Menampilkan perpindahan tanggung jawab mapping melalui log `[MOVE]` tanpa mengubah isi `self.data`.
- Menambahkan penanganan node duplikat menggunakan `ValueError` agar node yang sudah terdaftar tidak tertimpa.

### Hasil pengujian

- **Pembentukan ring awal:** Node Bandung (ID 40) dan Node Jakarta 1 (ID 177) berhasil ditambahkan.
- **Registrasi kurir:** `kurir-001` (hash 50) menuju node 177, `kurir-002` (hash 28) menuju node 40, dan `kurir-003` (hash 132) menuju node 177.
- **Node baru bergabung:** Node Jakarta 2 (ID 102) berhasil ditambahkan. Tanggung jawab `kurir-001` berpindah dari node 177 ke node 102, sedangkan dua mapping lainnya tidak berubah.
- **Validasi lookup:** Seluruh alamat IP kurir tetap benar setelah perubahan topologi. ID kurir yang tidak terdaftar menghasilkan `None`.
- **Wrap-around:** Kurir `wrap-0` (hash 212) berpindah tanggung jawab dari node 40 ke node 2 setelah `node-test-7` bergabung. Alamat IP kurir tetap sama.
- **Node duplikat:** Penambahan ulang node 102 menghasilkan `ValueError`. Alamat IP node yang sudah terdaftar tetap dipertahankan.
- **Pemeriksaan sintaks:** `py -m py_compile src/chord_simulation.py` berhasil tanpa error.

### Kendala dan penyelesaian

- Perintah `python` menggunakan Python 3.9.13, sedangkan kode menggunakan anotasi tipe `str | None` yang membutuhkan Python 3.10 atau lebih baru. Pengujian dilakukan menggunakan Python 3.15.3 melalui perintah `py`.
- Pengujian awal masih menjalankan fungsi `join()` yang berisi TODO sehingga ring tetap kosong. Setelah implementasi diterapkan dan file disimpan, pengujian berhasil.
- Format on Save pada VS Code sempat mengubah format kode di luar fungsi `join()`. Perubahan tersebut dikembalikan dan pemeriksaan `git diff` menunjukkan hanya fungsi `join()` yang berubah.

### Bukti pengujian

- [Pembentukan ring awal](bukti/01-node-awal.png)
- [Registrasi kurir](bukti/02-register-kurir.png)
- [Node baru bergabung](bukti/03-node-join.png)
- [Validasi lookup](bukti/04-validasi-lookup.png)
- [Pengujian wrap-around](bukti/05-wrap-around.png)
- [Penolakan node duplikat](bukti/06-node-duplikat.png)

### Catatan integrasi

- Seluruh pengujian parsial berhasil.
- Pengujian dilakukan dalam satu proses Python tanpa Docker maupun TCP Socket.
- Fungsi `find_successor()`, `register_kurir()`, dan `lookup()` milik anggota sebelumnya tidak diubah.
- Implementasi `leave()`, pengujian integrasi penuh, dan finalisasi README menjadi tanggung jawab M Gibran Khalilullah.

## Implementasi leave(), Integrasi End-to-End & Finalisasi — M Gibran Khalilullah (103072430014), 2026-12-18
- Mengimplementasikan TODO 4–5 pada `leave()` di `src/chord_simulation.py` tanpa mengubah `hash_id()`, `M_BITS`, `RING_SIZE`, `find_successor()`, `register_kurir()`, `lookup()`, maupun `join()`.
- Penanganan edge-case pada `leave()`:
  - Ring kosong melempar `ValueError`.
  - Node yang tidak terdaftar di ring melempar `ValueError`.
  - Ring dengan satu node terakhir yang keluar mencetak informasi bahwa ring menjadi kosong tanpa memicu crash pada `find_successor()`.
  - Node yang keluar memindahkan seluruh key yang sebelumnya menjadi tanggung jawabnya ke successor berikutnya (termasuk kasus *wrap-around*) dan mencetak log `[LEAVE]`, `[RING]`, `[MOVE]`, dan total mapping berpindah.
- Pengujian aktual dijalankan menggunakan Python 3.12.10:
  - `python -m py_compile src/chord_simulation.py`: lulus tanpa error.
  - `python src/chord_simulation.py`: seluruh skenario `join`, `register_kurir`, `lookup`, `join` baru (`node-medan-1`, id=123), dan `leave` (`node-jakarta-1`, id=177) berjalan sukses. Output disimpan di [`bukti/hasil-simulasi-chord-gibran.txt`](bukti/hasil-simulasi-chord-gibran.txt).
  - Uji tambahan perpindahan mapping pada `leave()`: keluarnya `node-jakarta-2` (102) memindahkan `kurir-001` (hash=50) ke node 123; keluarnya `node-bandung-1` (40) memindahkan `kurir-002` (hash=28) dan `wrap-0` (hash=212, *wrap-around*) ke node 123, dengan `lookup()` tetap mengembalikan IP akurat. Output disimpan di [`bukti/hasil-uji-leave-gibran.txt`](bukti/hasil-uji-leave-gibran.txt).
  - Uji edge-case (empty ring, single-node ring, missing node, IP update tanpa duplikat): seluruhnya lulus (`PASS`).
- Memfinalisasi `README.md` dengan perbandingan DHT/Chord vs flat naming/DNS, diagram Mermaid ring berdasarkan ID hash aktual, penelusuran manual `lookup("kurir-001")`, serta penjelasan `leave()` berbasis output aktual.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-13 | ChatGPT/Codex | Implementasikan TODO 6 `find_successor()` sesuai aturan successor Chord, uji enam kasus parsial, dan catat hasil sebenarnya di jurnal. | Mengurutkan node ID, memilih ID pertama yang >= hash key, melakukan wrap-around ke ID terkecil, serta melempar `ValueError` jika ring kosong. | Codex mengimplementasikan fungsi dan menjalankan uji terkontrol sesuai permintaan pengguna. Pengguna menyampaikan dosen mengizinkan penggunaan AI secara bebas; penggunaan AI dicatat transparan. Tidak mengklaim pengolahan ulang atau review manusia yang belum terjadi. |
| 2026-12-18 | ChatGPT | Tanya bagaimana cara Chord menentukan node penanggung jawab sebuah key. | Hitung hash key, cari node dengan ID terkecil yang >= hash tersebut (successor). | Referensi untuk memahami alur lookup. Penulisan kode dan pengujian dikerjakan sendiri. |
| 2026-12-18 | ChatGPT | Meminta bantuan implementasi join(), pengujian perubahan successor, validasi lookup, wrap-around, penolakan node duplikat, dan dokumentasi hasil pengujian. | Membandingkan successor sebelum dan sesudah node bergabung, mempertahankan struktur self.data, serta menampilkan log perpindahan mapping. | ChatGPT memberikan contoh kode implementasi, panduan pengujian, bantuan troubleshooting, dan draf dokumentasi. Kode diterapkan dan pengujian dijalankan langsung oleh M Andra Putra Hendriyanto. Seluruh hasil pengujian dicatat berdasarkan output terminal aktual. |
| 2026-12-18 | Antigravity AI | Mengimplementasikan `leave()` pada `src/chord_simulation.py`, menjalankan pengujian end-to-end & edge-case dengan Python 3.12.10, menyimpan bukti log, serta memfinalisasi `README.md` dan `JURNAL.md` Tugas 6 untuk M Gibran Khalilullah. | AI mengimplementasikan `leave()` dengan migrasi key ke successor baru (termasuk wrap-around, ring kosong, node tidak ditemukan, dan single-node ring), menjalankan uji nyata di Python 3.12.10, dan menyusun diagram Mermaid + penelusuran manual `lookup("kurir-001")`. | AI menerapkan kode, menjalankan pengujian aktual di lingkungan lokal, menyimpan log bukti di `bukti/`, dan menyusun dokumentasi atas permintaan M Gibran Khalilullah. Seluruh output yang dicatat berasal dari eksekusi Python nyata. Kebijakan tertulis Level 2 pada repository tidak diubah. |
