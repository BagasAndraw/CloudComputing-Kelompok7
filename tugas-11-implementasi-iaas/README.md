# Tugas 11 (Pekan 11) — Implementasi IaaS

**Materi terkait:** Infrastructure as a Service (IaaS).

## Studi Kasus

Sebuah perusahaan butuh **server Linux kustom** untuk menjalankan script otomasi internal (mis. backup rutin, pembersihan log, health check) dengan **biaya minimal**.

## Kenapa Docker, Bukan AWS/Azure Free Tier?

Materi IaaS biasanya diajarkan dengan provisioning VM sungguhan di AWS EC2/Azure Free Tier. Di kelas ini, kita **sengaja mengganti dengan Docker container** sebagai simulasi VM, supaya:
- Tidak ada risiko tidak sengaja kena biaya (VM cloud tetap bisa menagih walau "free tier" jika lupa dimatikan, kena data transfer, dsb).
- Tidak perlu kartu kredit/verifikasi identitas untuk daftar akun cloud.
- Semua bisa dikerjakan offline di laptop, kapan saja, tanpa kuota internet besar.

**Konsekuensi yang harus kalian sadari dan analisis** (bagian penting dari penilaian tugas ini): container Docker **bukan virtualisasi penuh** seperti VM sungguhan — container berbagi kernel dengan host, sedangkan VM (baik on-premise via VirtualBox maupun di cloud) punya kernel sendiri yang terisolasi penuh lewat hypervisor. Ini akan kalian bahas di bagian analisis.

## Tugas Kelompok

1. Buat `Dockerfile` yang mensimulasikan "VM Linux kustom" — mulai dari base image OS penuh (bukan `-slim`/`-alpine`), lalu install tools yang dibutuhkan skrip otomasi kalian (mis. `cron`, `rsync`, `curl`).
2. Tulis `provision.sh` — script Bash otomasi **perusahaan** yang benar-benar berguna, pilih salah satu skenario (atau buat versi kalian sendiri, jelaskan di README):
   - **Backup otomatis**: mem-backup sebuah folder ke folder lain terjadwal (pakai `cron`).
   - **Log rotation & cleanup**: menghapus/mengompres log lebih dari N hari.
   - **Health check**: mengecek periodik apakah sebuah service (mis. port tertentu) masih hidup, dan mencatat ke file log jika mati.
3. `Dockerfile` harus meng-copy `provision.sh` ke dalam image dan menjalankannya sebagai bagian dari startup container (simulasi: begitu "VM" menyala, otomasi langsung aktif — seperti *user data script* di EC2).
4. Buktikan otomasi benar-benar berjalan di dalam container (mis. tunjukkan file backup baru muncul, atau log rotation terjadi, atau health check mendeteksi service mati) — screenshot/log di `bukti/`.

## Cara Menjalankan

```bash
docker build -t foodgo-custom-vm .
docker run --rm -it foodgo-custom-vm
```

## Analisis yang Wajib Ditulis di `README.md`

1. Jelaskan mengapa skenario ini termasuk **IaaS** (bukan PaaS/SaaS) — kaitkan dengan siapa yang bertanggung jawab mengelola apa (OS, runtime, aplikasi) di model IaaS.
2. Jelaskan **perbedaan Docker container vs VM sungguhan** (isolasi kernel, overhead, use case mana yang lebih cocok untuk container vs VM) — dan kapan simulasi Docker ini **tidak cukup** merepresentasikan IaaS asli (mis. jika perusahaan butuh kernel Linux custom atau OS berbeda dari host).
3. Estimasi kasar: jika ini benar-benar di-deploy ke VM cloud (mis. AWS EC2 t2.micro Free Tier), instance seperti apa yang dibutuhkan dan berapa biayanya jika keluar dari batas free tier?

## Struktur Submission

```
tugas-11-implementasi-iaas/
├── README.md      # Analisis IaaS + perbedaan Docker vs VM
├── JURNAL.md
├── Dockerfile
├── provision.sh
└── bukti/          # Bukti otomasi berjalan (log, screenshot)
```

## Rubrik Penilaian (Tugas 11)

| Komponen | Bobot | Kriteria |
|---|---|---|
| `Dockerfile` valid & ter-build | 20% | Image berhasil dibangun dari base OS penuh |
| Script otomasi benar-benar berfungsi | 35% | Bukti nyata (log/screenshot) otomasi berjalan sesuai skenario dipilih |
| Analisis IaaS & keterbatasan simulasi Docker | 30% | Paham perbedaan container vs VM, bukan sekadar definisi |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya opsi skenario otomasi apa saja yang umum dipakai; **tidak boleh** meminta AI menuliskan isi `provision.sh` atau `Dockerfile` secara lengkap. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib menjelaskan fungsi tiap bagian `provision.sh` yang kalian tulis, termasuk apa yang terjadi jika salah satu baris dihapus (coba sendiri dan catat hasilnya).

## Analisis IaaS — Brian Alfredo Adhita Putra (103072400165)

### 1. Kenapa skenario ini termasuk IaaS, bukan PaaS atau SaaS

Pada model IaaS, penyedia cloud menyediakan infrastruktur dasar: mesin fisik,
jaringan, penyimpanan, dan hypervisor. Di atas itu, pengguna bertanggung jawab
penuh atas segalanya — mulai dari OS yang dipilih, paket yang dipasang, runtime
yang dijalankan, aplikasi yang ditulis, konfigurasi layanan, hingga data yang
dikelola.

Pada tugas ini, Dockerfile dimulai dari `ubuntu:22.04` sebagai base image OS
penuh. Tim memilih OS-nya sendiri, memasang `cron` dan `rsync` sendiri, menulis
`provision.sh` sendiri, dan mengatur jadwal backup sendiri. Tidak ada platform
yang menyediakan runtime siap pakai atau antarmuka yang menyembunyikan
infrastruktur di bawahnya. Semua lapisan di atas "mesin" (dalam hal ini
container) dikelola sendiri.

Kalau dibandingkan dengan PaaS, penyedia sudah menyediakan runtime dan
lingkungan eksekusi — pengguna hanya perlu mendeploy kode atau aplikasi tanpa
mengurus OS atau paket sistem. Contoh: Heroku atau Google App Engine. Di sana
kita tidak bisa memilih versi kernel, tidak bisa pasang `cron` manual, dan tidak
bisa mengatur jadwal di level OS.

Kalau dibandingkan dengan SaaS, seluruh aplikasi sudah jadi dan bisa langsung
dipakai — pengguna tidak mengelola apapun di bawah antarmuka. Contoh: Google
Drive untuk backup file. Pengguna tidak tahu OS apa yang berjalan di belakangnya
dan tidak bisa mengubah perilaku sistemnya.

Tabel pembagian tanggung jawab berdasarkan model layanan:

| Lapisan | On-premise | IaaS | PaaS | SaaS |
|---|---|---|---|---|
| Fisik & jaringan | Pengguna | Penyedia | Penyedia | Penyedia |
| Hypervisor / mesin virtual | Pengguna | Penyedia | Penyedia | Penyedia |
| OS | Pengguna | **Pengguna** | Penyedia | Penyedia |
| Runtime & paket sistem | Pengguna | **Pengguna** | Penyedia | Penyedia |
| Aplikasi & skrip | Pengguna | **Pengguna** | **Pengguna** | Penyedia |
| Konfigurasi & jadwal | Pengguna | **Pengguna** | **Pengguna** | Penyedia |
| Data | Pengguna | **Pengguna** | **Pengguna** | **Pengguna** |

Pada tugas ini, semua baris yang dicetak tebal di kolom IaaS dikerjakan sendiri
oleh tim — mulai dari memilih Ubuntu 22.04, memasang cron dan rsync, menulis
script backup, mengatur jadwal cron, hingga menentukan direktori data. Itulah
yang membuat skenario ini masuk kategori IaaS.

### 2. Analisis Docker Container dan VM - Bagas Dwi Andra (103072400144)

Docker container mengisolasi proses dengan fitur kernel seperti namespaces dan cgroups: namespaces membatasi apa yang dapat dilihat proses, sedangkan cgroups mengatur pemakaian resource. Container tetap berbagi kernel dengan sistem Linux yang menjalankannya. VM berjalan di atas hypervisor dan memiliki guest OS beserta kernel sendiri. Akibatnya, container biasanya memakai lebih sedikit memori dan penyimpanan serta dapat dibuat dan dimulai lebih cepat karena tidak perlu menjalankan guest OS; VM membutuhkan resource tambahan untuk guest OS, tetapi memberi kendali lebih besar atas lingkungannya.

Container cocok untuk pekerjaan seperti otomasi backup pada tugas ini, layanan yang dikemas agar mudah dipindahkan, dan proses uji yang perlu dibuat ulang dengan cepat. Untuk skenario ini, Ubuntu userland dengan Cron dan rsync sudah cukup. VM lebih sesuai ketika perusahaan harus memilih atau mengubah kernel, memasang modul kernel, menjalankan OS yang berbeda, atau mengelola server dengan guest OS dan konfigurasi jaringan tersendiri. Karena container berbagi kernel host, container juga tidak menggantikan batas isolasi VM pada skenario yang mensyaratkan pemisahan mesin virtual.

Dockerfile tugas ini memakai `ubuntu:22.04`, tetapi image tersebut menyediakan userland Ubuntu, bukan kernel Ubuntu tersendiri. Kernel container berasal dari lingkungan Linux yang menjalankan Docker. Pada Docker Desktop di Windows, container Linux dijalankan melalui lingkungan Linux yang dikelola Docker Desktop; hal ini tetap bukan VM Ubuntu yang diprovisi dan dikelola sebagai server cloud oleh pengguna. Simulasi ini cukup untuk mempelajari instalasi paket dan otomasi saat startup, tetapi tidak menguji provisioning hypervisor/guest kernel, pengelolaan OS VM, atau isolasi jaringan VM cloud. Sumber dan backup juga berada di filesystem container yang sama, sehingga bukan backup persisten atau off-host.

## Pembagian Tugas

| Nama | NIM | Kontribusi |
|---|---|---|
| Aria Restu Pambudi | 103072400168 | Implementasi Dockerfile, provision.sh skenario backup otomatis, pengujian build dan run container, eksperimen hapus cron daemon, dan dokumentasi bukti. |
| Brian Alfredo Adhita Putra | 103072400165 | Analisis klasifikasi IaaS vs PaaS vs SaaS berdasarkan pembagian tanggung jawab, dikaitkan dengan implementasi Dockerfile dan provision.sh yang sudah berjalan. |
| Bagas Dwi Andra | 103072400144 | Analisis perbedaan container Docker dan VM sungguhan serta batas simulasi Docker untuk merepresentasikan IaaS. |
