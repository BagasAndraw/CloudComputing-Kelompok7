# Tugas 1 (Pekan 1) — Identifikasi Masalah & Pitfall Sistem Terdistribusi

**Materi terkait:** Definisi sistem terdistribusi, tujuan desain (transparansi, skalabilitas, keterbukaan), *Fallacies of Distributed Computing* (pitfall klasik).

## Studi Kasus: FoodGo

Startup **FoodGo** (aplikasi pesan-antar makanan) mengalami kegagalan sistem saat pesanan melonjak (misalnya jam makan siang atau saat promo besar). Gejala yang dilaporkan tim engineering FoodGo:

- Aplikasi jadi sangat lambat, beberapa permintaan *timeout*.
- Server backend kadang *crash* total dan perlu di-restart manual.
- Tim menemukan bahwa kode mereka menulis asumsi seperti `# network is always reliable, no need for retry` dan tidak ada *timeout* sama sekali pada pemanggilan antar service (modul pesanan memanggil modul pembayaran dan menunggu tanpa batas waktu).
- Saat trafik naik, satu server yang menangani semua modul (pesanan, pembayaran, notifikasi kurir) kewalahan karena semuanya berjalan di satu proses monolitik yang sama.

Ini merupakan gejala klasik dari **kesalahan asumsi tentang jaringan dan skala** yang terkenal di literatur sebagai *Fallacies of Distributed Computing* (Peter Deutsch et al.), ditambah masalah desain terkait skalabilitas.

## Tujuan Pembelajaran

Setelah tugas ini, kelompok harus mampu:
1. Mengidentifikasi asumsi keliru spesifik (bukan generik) yang menyebabkan kegagalan sistem terdistribusi.
2. Mengaitkan tiap pitfall dengan **gejala konkret** di skenario (bukan sekadar mengutip definisi buku).
3. Mengusulkan solusi desain awal yang realistis, dengan trade-off yang disadari (bukan solusi "pasang cloud lebih besar" tanpa analisis).

## Tugas Kelompok

1. **Identifikasi minimal 3 pitfall utama** yang dialami FoodGo dari daftar *Fallacies of Distributed Computing* (referensi: "the network is reliable", "latency is zero", "bandwidth is infinite", "the network is secure", "topology doesn't change", "there is one administrator", "transport cost is zero", "the network is homogeneous") **DAN/ATAU** masalah desain sistem terdistribusi lain yang relevan (mis. *single point of failure* karena arsitektur monolitik).
2. Untuk **tiap pitfall**, tulis:
   - Kutipan/paraphrase bagian skenario yang menunjukkan pitfall ini terjadi.
   - Penjelasan **kenapa** asumsi ini keliru dalam sistem terdistribusi nyata.
   - Dampak konkret ke FoodGo (mis. "karena tidak ada timeout, satu service pembayaran yang lambat membuat seluruh thread modul pesanan tertahan, akhirnya server kehabisan resource").
3. Usulkan **solusi desain awal** (tingkat konsep, bukan kode) untuk tiap pitfall — misalnya: timeout + retry dengan backoff untuk asumsi jaringan reliabel, circuit breaker, pemisahan modul jadi service terpisah, dsb.
4. Diskusikan **satu trade-off** dari solusi yang diusulkan (solusi tidak gratis — misalnya retry bisa memperparah beban saat *cascading failure*).

## Langkah Kerja yang Disarankan

1. Kelompok diskusi tatap muka/panggilan (bukan hanya chat teks) untuk membedah skenario bersama — dokumentasikan poin diskusi di `JURNAL.md`.
2. Tiap anggota mengambil 1 pitfall sebagai tanggung jawab utama (tulis analisisnya sendiri di `README.md`, dengan nama di bagian yang ditulis).
3. Gabungkan hasil, diskusikan solusi desain bersama sebagai kelompok.
4. Review silang: tiap anggota membaca dan mengomentari analisis rekan sebelum submit (catat di `JURNAL.md`).

## Struktur Submission

```
tugas-01-identifikasi-masalah-pitfall/
├── README.md      # Isi dengan template ANALISIS-TEMPLATE.md di bawah
├── JURNAL.md       # Log diskusi & proses berpikir kelompok
└── bukti/          # (opsional untuk tugas ini) screenshot diskusi/whiteboard
```

Gunakan [`ANALISIS-TEMPLATE.md`](ANALISIS-TEMPLATE.md) sebagai kerangka — salin isinya ke `README.md` kelompok kalian lalu isi bagian `[...]`.

## Rubrik Penilaian (Tugas 1)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Ketepatan identifikasi pitfall | 25% | Pitfall yang dipilih benar-benar tercermin di skenario, bukan asal tempel definisi |
| Kedalaman analisis dampak | 30% | Menjelaskan mekanisme kegagalan (kenapa & bagaimana), bukan cuma "ini menyebabkan lambat" |
| Kualitas solusi & trade-off | 25% | Solusi realistis untuk tim kecil (bukan solusi enterprise berlebihan), trade-off disadari |
| Proses & kontribusi kelompok | 20% | `JURNAL.md` menunjukkan diskusi asli, tiap anggota terlihat kontribusinya |

## Analisis Pitfall 1: The Network Is Reliable — ditulis oleh Aria Restu Pambudi

**Bukti di skenario:**
Kode FoodGo memuat asumsi `# network is always reliable, no need for retry`. Skenario juga menyebut tidak ada penanganan kegagalan ketika modul pesanan memanggil modul pembayaran.

**Kenapa ini keliru:**
Komunikasi antar komponen yang terpisah bergantung pada jaringan. Pesan atau respons dapat terlambat, hilang, atau koneksinya terputus. Pemanggil tidak selalu dapat mengetahui apakah permintaan tidak pernah diproses atau sudah diproses tetapi responsnya gagal sampai. Karena itu, keberhasilan komunikasi tidak boleh diasumsikan dan kegagalan sementara perlu ditangani.

**Dampak ke FoodGo:**
Jika pemanggilan pembayaran gagal sementara, modul pesanan tidak memiliki mekanisme pemulihan yang disebutkan dalam skenario. Proses pesanan dapat berakhir gagal atau hasil pembayaran menjadi tidak pasti bagi alur pemesanan. Pelanggan mungkin perlu mencoba lagi, sementara kegagalan komunikasi saat lonjakan pesanan dapat memengaruhi lebih banyak transaksi. Skenario tidak memastikan apakah pembayaran yang responsnya hilang tetap diproses, sehingga risiko transaksi ganda perlu dicegah apabila permintaan dicoba ulang.

**Solusi desain awal:**
Rancang retry terbatas dengan jeda yang bertambah (*exponential backoff*) dan *jitter* untuk kegagalan sementara. Gunakan kunci idempotensi pada permintaan pembayaran agar pengulangan permintaan yang sama tidak membuat pembayaran diproses dua kali. Tetapkan batas percobaan dan jalur penanganan ketika seluruh percobaan gagal, sehingga hasilnya dapat ditandai untuk ditangani lebih lanjut alih-alih mengulang tanpa batas.

**Trade-off:**
Retry menambah permintaan dan latensi, dan bila terlalu agresif dapat memperberat service yang sedang tertekan. Pembatasan percobaan dan jeda membantu mengurangi risiko tersebut, tetapi kunci idempotensi menambah kompleksitas desain dan membutuhkan penyimpanan status agar pembayaran tidak diproses berulang.

## Pitfall 3: Scalability Bottleneck — ditulis oleh Brian Alfredo Adhita Putra

**Bukti di skenario:**
Saat trafik naik, satu server yang menangani modul pesanan, pembayaran, dan notifikasi kurir kewalahan karena semua modul berjalan dalam satu proses monolitik.

**Kenapa ini keliru:**
Kapasitas satu proses dan satu server menjadi batas bagi seluruh fungsi FoodGo. Modul-modul dengan kebutuhan komputasi berbeda tidak dapat diberi kapasitas secara terpisah: menambah kapasitas untuk notifikasi, misalnya, juga berarti menambah kapasitas proses yang sama untuk pesanan dan pembayaran. Ketika satu komponen sibuk, komponen lain ikut bersaing atas CPU, memori, thread, dan koneksi yang tersedia.

**Dampak ke FoodGo:**
Lonjakan permintaan pesanan meningkatkan pekerjaan di proses yang sama, sementara pembayaran dan pengiriman notifikasi juga memakai sumber daya server tersebut. Antrean kerja menumpuk dan waktu respons naik; setelah kapasitas server tercapai, sebagian permintaan melambat atau gagal. Karena seluruh modul berada pada satu proses, beban tinggi pada satu fungsi dapat mengurangi kapasitas fungsi lain dan mengganggu alur pesanan secara keseluruhan.

**Solusi desain awal:**
Secara bertahap pisahkan modul menjadi proses layanan yang dapat dijalankan dan ditambah kapasitasnya secara mandiri. Untuk tim kecil, pemisahan awal dapat dimulai dari notifikasi kurir sebagai pekerja asinkron, kemudian pisahkan layanan pesanan dan pembayaran bila beban menunjukkan kebutuhan. Jika suatu layanan perlu melayani lebih banyak permintaan, jalankan beberapa instans dan distribusikan permintaan ke instans tersebut; rancangan ini memerlukan komponen distribusi permintaan dan penyimpanan data bersama yang direncanakan, bukan menganggapnya sudah tersedia di FoodGo.

**Trade-off:**
Pemisahan dan penskalaan mandiri mengurangi persaingan sumber daya antar fungsi, tetapi menambah biaya operasional serta kompleksitas komunikasi dan konsistensi data. Tim kecil perlu memantau beberapa proses dan menangani kemungkinan satu layanan gagal atau tertinggal sementara layanan lain tetap berjalan.

---

## Batasan Penggunaan AI (Level 2)

Tugas ini memakai kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md) untuk aturan lengkap. Boleh memakai AI untuk brainstorming pitfall apa saja yang mungkin relevan atau menyusun outline analisis; **tidak boleh** meminta AI menuliskan analisis akhirnya (kaitan ke skenario, penjelasan dampak, usulan solusi) yang tinggal ditempel ke `README.md`. Catat setiap sesi pemakaian AI di bagian "Log Penggunaan AI" pada `JURNAL.md`.

Karena tugas ini murni analisis (rawan sekadar salin-tempel dari AI), verifikasi tambahan yang berlaku:
- Setiap pitfall harus dikaitkan dengan **kalimat spesifik** dari skenario di atas — jawaban generik yang bisa dipakai untuk skenario apa saja akan dinilai rendah pada komponen kedalaman analisis.
