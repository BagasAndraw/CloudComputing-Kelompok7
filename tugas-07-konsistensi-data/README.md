# Tugas 7 (Pekan 7) — Konsistensi Data

**Materi terkait:** Data-Centric Consistency (Sequential, Eventual), Client-Centric Consistency.

## Studi Kasus

Data saldo *e-wallet* pelanggan FoodGo berbeda antara server wilayah **Jakarta** dan **Bandung** karena replikasi antar server berjalan lambat. Contoh kasus nyata: pelanggan top-up saldo lewat server Jakarta, lalu dalam hitungan detik memesan makanan lewat aplikasi yang tersambung ke server Bandung — saldo belum ter-update, transaksi ditolak padahal saldo sebenarnya cukup.

## Tugas Kelompok

### Bagian 1 — Analisis (wajib)

1. Tentukan: apakah kasus ini **membutuhkan Sequential Consistency** (semua replika melihat urutan operasi yang sama) atau **cukup Eventual Consistency** (replika akan konsisten "pada akhirnya", boleh sementara berbeda)? Berikan argumen berbasis dampak bisnis (mis. kasus saldo *e-wallet* jauh lebih sensitif dibanding kasus "jumlah like" di media sosial).
2. Jika kalian menyimpulkan Eventual Consistency saja **tidak cukup** untuk skenario ini, usulkan pendekatan **Client-Centric Consistency** yang relevan (mis. *Read-Your-Writes*: pelanggan yang baru top-up harus selalu melihat saldo terbarunya sendiri, walau replika lain belum sinkron).
3. Gambarkan **diagram alir urutan (sequence diagram)** yang menunjukkan operasi read/write antara pelanggan, server Jakarta, server Bandung, dan proses replikasi — untuk skenario **tanpa** jaminan konsistensi (bug terjadi) DAN skenario **dengan** solusi yang kalian usulkan (bug teratasi). Pakai Mermaid (`sequenceDiagram`) di `README.md` — lihat contoh cara pakai di Tugas 2.

### Bagian 2 — Simulasi (opsional, nilai tambah)

Skeleton `src/replica_simulation.py` mensimulasikan dua replika (Jakarta & Bandung) dengan delay replikasi buatan. Lengkapi TODO untuk:
1. Menunjukkan kondisi **inconsistent read** (replika Bandung masih menunjukkan saldo lama walau Jakarta sudah update).
2. Mengimplementasikan mekanisme **Read-Your-Writes** sederhana (mis. dengan version/timestamp per client) yang memperbaiki masalah tersebut.

```bash
python3 src/replica_simulation.py
```

## Struktur Submission

```
tugas-07-konsistensi-data/
├── README.md      # Analisis konsistensi + sequence diagram Mermaid
├── JURNAL.md
├── src/            # (opsional) simulasi replikasi
└── bukti/          # (jika mengerjakan simulasi) output program
```

## Rubrik Penilaian (Tugas 7)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Ketepatan pemilihan model konsistensi | 30% | Argumen berbasis dampak bisnis nyata, bukan hafalan definisi |
| Kualitas sequence diagram | 30% | Menunjukkan jelas titik kegagalan & titik perbaikan |
| Usulan solusi client-centric | 25% | Solusi konkret dan dapat diimplementasikan (bukan wacana abstrak) |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history (+ bonus jika simulasi dikerjakan) |

## Analisis Pemilihan Model Konsistensi — Aria Restu Pambudi

Untuk saldo e-wallet, dari dua pilihan ini **Sequential Consistency lebih sesuai** daripada Eventual Consistency. Replika perlu menerapkan operasi saldo dalam satu urutan yang sama sambil mempertahankan urutan operasi tiap pelanggan. Dalam skenario FoodGo, top-up yang diterima Jakarta harus mendahului pembacaan saldo untuk checkout berikutnya di Bandung.

Eventual Consistency hanya menjamin replika akan menyatu pada akhirnya; model ini tidak menjamin kapan Bandung melihat top-up. Karena itu, model tersebut tidak cukup untuk memutuskan apakah saldo saat ini mencukupi. Pada contoh skenario, saldo lama yang lebih rendah dapat menolak pesanan yang sebenarnya mampu dibayar, menyebabkan checkout gagal, pelanggan mengulang atau membatalkan pesanan, dan menurunkan kepercayaan terhadap saldo e-wallet. Jika nilai stale justru lebih tinggi setelah debit sebelumnya, sistem berisiko menyetujui pengeluaran melebihi saldo yang tersisa dan menimbulkan selisih pencatatan.

Sequential Consistency lebih tepat untuk keputusan saldo karena replika tidak semestinya mengambil keputusan berdasarkan urutan operasi yang saling bertentangan. Namun, jaminan ini tidak menyatakan bahwa semua replika langsung mengetahui operasi terbaru menurut waktu nyata, dan tidak dengan sendirinya membuat pemeriksaan saldo serta debit menjadi satu operasi atomik. Transaksi debit bersamaan tetap perlu perlindungan agar saldo tidak dibelanjakan dua kali. Replikasi yang harus berkoordinasi juga dapat menambah latensi atau menunda keputusan saat wilayah lain tidak dapat dijangkau.

Karena pelanggan melakukan top-up di Jakarta lalu berpindah ke Bandung, diperlukan pula jaminan client-centric **Read-Your-Writes**: pelanggan tidak boleh membaca saldo yang lebih lama daripada top-up miliknya yang sudah berhasil. Detail mekanisme jaminan client-centric menjadi bagian analisis anggota yang bertanggung jawab atas bagian tersebut.

## Skenario Tambahan — M Andra Putra Hendriyanto (103072400138)

### Rating dan Ulasan Restoran

**Permasalahan:**
- Pelanggan mengganti rating restoran dari server jakarta.
- Karena aplikasinya ngehang, server bandung menampilkan rating restoran yang lama.

**Model Konsistensi:**
- Eventual Consistency.

**Alasan Pemilihan:**
- karena sementara ratingnya dapat dibiarkan/toleransi.
- Tidak berpengaruh pada keaslian transaksi pembayaran .
- Seluruh replika akan mencapai kondisi konsisten setelah pembaruan selesai direplikasi, apabila tidak ada pembaruan baru.

**Dampak Bisnis:**
- pencarian resto masih bisa digunakan.
- Pelanggan mungkin terpengaruh terhadap rating resto yang berbeda.

**Trade-off:**
- Respons sistem tetap cepat tanpa harus menunggu sinkronisasi seluruh replika.
- Informasi rating tidak selalu mencerminkan pembaruan terbaru.

---

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya konsep umum consistency model ke AI untuk brainstorming; **tidak boleh** meminta AI menuliskan analisis akhir/sequence diagram atau isi `# TODO` di `src/replica_simulation.py` yang tinggal ditempel. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Sebagai bukti pemahaman konsep (bukan hafalan jawaban skenario FoodGo saja), `README.md` wajib menyertakan **satu skenario tambahan** yang kalian buat sendiri (mis. kasus lain di aplikasi ojek online) dan menentukan model konsistensi yang tepat untuk skenario tambahan tersebut.
