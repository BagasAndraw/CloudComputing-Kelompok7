# PROJECT CONTEXT — Cloud Computing Kelompok 7

## 1. Informasi Proyek

**Mata kuliah:** Sistem Terdistribusi & Komputasi Awan  
**Repository:** CloudComputing-Kelompok7  
**Branch utama:** `main`  
**Tools utama:** Git, GitHub, Codex CLI, Docker, Docker Compose, Python, dan tools lain sesuai instruksi tugas.

Repository ini digunakan untuk mengerjakan tugas mata kuliah dari Tugas 1 sampai Tugas 15.

Tugas 8 merupakan UTS dan tidak termasuk pekerjaan take-home dalam alur pengerjaan kelompok ini.

## 2. Anggota Kelompok

Daftar anggota berdasarkan dokumen pembagian prompt kelompok:

1. Aria Restu Pambudi - 103072400168
2. Bagas Dwi Andra - 103072400144
3. Brian Alfredo Adhita Putra - 103072400165
4. M Andra Putra Hendriyanto - 103072400138
5. M Gibran Khalilullah - 103072430014

Catatan:
- Jangan mengarang NIM anggota.
- Lengkapi NIM berdasarkan data resmi kelompok.
- Jangan mengubah nama atau mengklaim kontribusi anggota tanpa konfirmasi.
- Pastikan pembagian pekerjaan disepakati oleh seluruh anggota.

**Catatan ketidaksesuaian:** `RUBRIK-UMUM.md` menyebut kelompok beranggotakan 3–4 mahasiswa, sedangkan dokumen pembagian prompt kelompok mencantumkan lima nama. Jangan mengubah data keanggotaan secara sepihak. Minta konfirmasi dosen atau asisten jika ketentuan jumlah anggota memengaruhi penilaian.

## 3. Gambaran Umum Tugas

Gunakan daftar berikut sebagai indeks awal. Selalu baca README dan instruksi lengkap di folder tugas sebelum bekerja.

### Bagian 1 — Sistem Terdistribusi

| Tugas | Topik | Gambaran pekerjaan |
|---|---|---|
| Tugas 1 | Identifikasi Masalah & Pitfall | Menganalisis tiga pitfall sistem terdistribusi pada studi kasus FoodGo dan solusi desain awal. |
| Tugas 2 | Perancangan Arsitektur | Merancang arsitektur FoodGo menggunakan SOA atau Publish-Subscribe. |
| Tugas 3 | Efisiensi Proses & Kontainer | Multithreading untuk simulasi pesanan dan pengemasan menggunakan Docker. |
| Tugas 4 | Komunikasi Antar Komponen | Purwarupa komunikasi menggunakan RPC atau message passing. |
| Tugas 5 | Koordinasi & Konsensus | Simulasi Bully Algorithm atau Raft sederhana pada lima node virtual. |
| Tugas 6 | Penamaan & Resolusi Lokasi | Simulasi DHT atau Chord untuk pemetaan ID kurir ke alamat IP. |
| Tugas 7 | Konsistensi Data | Analisis konsistensi data saldo e-wallet dan demonstrasi urutan read/write. |

### Tugas 8 — UTS

Tugas 8 merupakan UTS. Jangan mengerjakan atau mengubah folder ini sebagai bagian dari tugas take-home kelompok, kecuali ada instruksi khusus dari dosen.

### Bagian 2 — Komputasi Awan

| Tugas | Topik | Gambaran pekerjaan |
|---|---|---|
| Tugas 9 | Cloud Delivery & Deployment | Rekomendasi deployment model dan service model untuk sistem data kependudukan. |
| Tugas 10 | Arsitektur Cloud yang Skalabel | Rancangan load balancer, auto-scaling, serta perbandingan horizontal dan vertical scaling. |
| Tugas 11 | Implementasi IaaS | Provisioning VM dan script otomasi Bash sesuai instruksi tugas. |
| Tugas 12 | Implementasi PaaS | Deployment aplikasi web sederhana pada platform PaaS. |
| Tugas 13 | SaaS & Twelve-Factor App | Audit aplikasi berdasarkan Codebase, Dependencies, dan Config. |
| Tugas 14 | Keamanan Cloud | Pengamanan repository, GitHub Secrets, dan Shared Responsibility Model. |
| Tugas 15 | Studi Kasus Akhir | Prototipe Smart City yang mengintegrasikan konsep sistem terdistribusi dan infrastruktur cloud. |

## 4. Aturan Membaca Instruksi Tugas

Sebelum mengerjakan suatu tugas:

1. Buka folder tugas yang sesuai.
2. Baca README lengkap.
3. Baca seluruh file instruksi tambahan.
4. Periksa skeleton atau template yang disediakan.
5. Identifikasi output wajib.
6. Identifikasi batasan teknologi dan biaya.
7. Catat bagian yang belum jelas.
8. Jangan mengganti studi kasus atau teknologi yang ditentukan tanpa alasan dan persetujuan.

Daftar tugas di atas hanya ringkasan. Instruksi spesifik pada folder tugas tetap harus diperiksa.

## 5. Standar Repository

Ikuti struktur submission yang diminta masing-masing tugas.

Format umum yang disebutkan dalam `RUBRIK-UMUM.md`:

```text
tugas-XX-.../
├── README.md
├── JURNAL.md
├── src/
├── bukti/
└── file pendukung sesuai instruksi
```

Tidak semua tugas harus memiliki seluruh folder tersebut. Ikuti instruksi spesifik tugas.

## 6. Lingkungan Pengerjaan

Panduan repository menyebut penggunaan:
- Git dan GitHub untuk version control.
- Docker dan Docker Compose untuk simulasi container atau beberapa service.
- Python 3 untuk implementasi yang menggunakan Python.
- VS Code atau editor lain.
- Layanan PaaS free tier untuk Tugas 12 jika diwajibkan.

Periksa instruksi tugas untuk mengetahui tools yang benar-benar diperlukan.

Jangan membuat asumsi bahwa semua tugas membutuhkan Docker atau Python.

## 7. Kebijakan Biaya dan Infrastruktur

`README.md` dan `RUBRIK-UMUM.md` menyatakan bahwa simulasi server, node, VM, dan cluster pada umumnya dilakukan secara lokal tanpa biaya cloud.

Tugas 12 disebut membutuhkan akun PaaS free tier tanpa biaya.

Namun, `instruction.md` menyebut provisioning VM untuk Tugas 11. Karena ada perbedaan arahan, periksa README tugas 11 dan klarifikasi ketentuan yang berlaku sebelum membuat akun atau menggunakan layanan eksternal.

Jangan memasukkan kartu kredit atau menggunakan layanan berbayar tanpa persetujuan anggota dan kesesuaian dengan ketentuan tugas.

## 8. Dokumentasi dan Kontribusi

Setiap anggota harus mengerjakan bagian yang disepakati dan menggunakan identitas Git masing-masing.

Dokumentasi harus mencerminkan proses yang benar-benar terjadi, termasuk:
- Aktivitas pengerjaan.
- Keputusan teknis.
- Kendala dan debugging.
- Hasil pengujian.
- Penggunaan AI jika ada dan diizinkan.

Jangan mengarang aktivitas, hasil, atau kontribusi.

## 9. Prinsip Pengerjaan

1. Pahami masalah sebelum memilih solusi.
2. Ikuti instruksi tugas.
3. Pertahankan struktur repository.
4. Hindari perubahan yang tidak diperlukan.
5. Jangan mengganggu pekerjaan anggota lain.
6. Uji hasil secara nyata.
7. Dokumentasikan hasil secara jujur.
8. Gunakan Git secara teratur dan aman.
9. Pastikan seluruh anggota memahami kontribusinya.