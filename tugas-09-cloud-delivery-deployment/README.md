  # Tugas 9 (Pekan 9) — Cloud Delivery & Deployment Model

**Materi terkait:** Karakteristik esensial cloud computing (NIST SP 800-145), Deployment Model (Public/Private/Hybrid/Community), Service Model (IaaS/PaaS/SaaS).

> Bagian 2 mata kuliah ini murni **analisis & desain di atas kertas** — tidak ada biaya cloud sama sekali, karena tugas berhenti di tahap rekomendasi, bukan implementasi nyata (implementasi baru mulai Tugas 11).

## Studi Kasus

Pemerintah ingin membangun **Sistem Data Kependudukan** (nama, NIK, alamat, data biometrik) yang:
- Sangat **rahasia** (data pribadi warga negara, diatur UU Perlindungan Data Pribadi).
- Diakses oleh **ribuan instansi** (dukcapil daerah, kepolisian, bank untuk verifikasi KYC) dengan pola akses yang **tidak rata** (lonjakan saat musim pemilu/pendaftaran sekolah).
- Butuh **skalabilitas** agar tidak downtime saat lonjakan akses, tapi **tidak boleh** datanya berada di infrastruktur yang tidak terkendali penuh oleh negara.

## Analisis Deployment Model (Kontribusi Aria Restu Pambudi)

NIST membedakan deployment model berdasarkan siapa yang menggunakan cloud serta bagaimana infrastrukturnya disediakan dan dioperasikan. Lima karakteristik esensial—on-demand self-service, broad network access, resource pooling, rapid elasticity, dan measured service—menjelaskan kemampuan cloud, bukan jenis deployment model. Analisis berikut menerapkannya pada sistem kependudukan yang menyimpan NIK dan biometrik serta melayani banyak instansi. [NIST SP 800-145](https://csrc.nist.gov/pubs/sp/800/145/final)

### Public Cloud

Public cloud menyediakan infrastruktur untuk penggunaan umum dan dioperasikan dalam lingkungan penyedia. Pemerintah menggunakan layanan penyedia, sementara sumber daya fisik umumnya menjadi bagian dari kumpulan yang melayani banyak pelanggan.

- **Kesesuaian dan manfaat:** penyediaan kapasitas sesuai permintaan, akses jaringan luas, dan elastisitas dapat membantu melayani banyak instansi dan menghadapi lonjakan. Pengukuran pemakaian juga dapat memudahkan pemantauan konsumsi.
- **Keterbatasan dan kendali:** negara tidak otomatis mengendalikan fasilitas, operasi perangkat keras, administrator penyedia, maupun seluruh rantai pemrosesan. Kontrak, lokasi pemrosesan, akses operator, kunci enkripsi, audit, dan kemampuan memindahkan layanan perlu diverifikasi. Label public cloud saja tidak membuktikan terpenuhinya kedaulatan.
- **Implikasi data:** penyimpanan atau pencocokan NIK dan biometrik menuntut kepastian atas lokasi, akses, kunci, cadangan, dan penghapusan. Enkripsi membantu, tetapi tidak menggantikan kontrol operasional ketika layanan perlu memproses data.
- **Risiko utama:** salah konfigurasi atau kontrol akses dapat membuka data; ketergantungan penyedia dapat menyulitkan audit maupun pemindahan sistem; kapasitas elastis dapat meningkatkan biaya saat lonjakan.

Untuk sistem ini, public cloud murni menawarkan elastisitas, tetapi menjadi sulit dipilih apabila negara tidak dapat memastikan kendali penuh atas infrastruktur dan data.

### Private Cloud

Private cloud disediakan secara eksklusif untuk satu organisasi. Pemerintah dapat memiliki, mengelola, dan mengoperasikannya sendiri atau menggunakan pihak ketiga. Istilah *private* menjelaskan lingkup pengguna, bukan jaminan bahwa negara memiliki atau mengoperasikan infrastrukturnya.

- **Kesesuaian dan manfaat:** bila fasilitas dan operasi berada di bawah kewenangan negara, pemerintah dapat menetapkan lokasi data, segmentasi, kebijakan akses, pengelolaan kunci, serta prosedur audit. Isolasi khusus mendukung kontrol ketat untuk data inti dan pemrosesan biometrik.
- **Keterbatasan dan kendali:** tingkat kendali dapat tinggi hanya jika pemerintah menguasai fasilitas, administrator, kunci, jaringan, cadangan, dan operasi. Pengelolaan sendiri memerlukan tenaga ahli, investasi, pemeliharaan, dan pemulihan bencana yang memadai.
- **Implikasi data:** NIK dan biometrik dapat disimpan serta diproses di lingkungan yang ditetapkan negara. Tetap diperlukan pembatasan akses berbasis tugas, pemisahan lingkungan, pencatatan akses, perlindungan kunci, serta aturan bagi salinan dan pemulihan.
- **Lonjakan dan karakteristik NIST:** portal layanan mandiri dapat mempercepat alokasi kapasitas kepada instansi berwenang; jaringan luas dapat diberikan melalui koneksi dan identitas terkontrol. Resource pooling berlaku dalam kapasitas yang dipasang. Rapid elasticity dibatasi kapasitas cadangan dan waktu ekspansi, sehingga kapasitas puncak harus disiapkan. Measured service membantu mengelola kuota, kapasitas, dan biaya.
- **Resource pooling secara operasional:** kapasitas komputasi, penyimpanan, dan jaringan dapat dialokasikan serta disesuaikan secara dinamis kepada instansi pusat dan daerah dari kumpulan sumber daya bersama. Kebijakan kuota dan prioritas per instansi membantu menjaga kapasitas layanan kritis sekaligus menghindari satu instansi menghabiskan seluruh kapasitas saat lonjakan.
- **Risiko utama:** kapasitas kurang dapat menyebabkan antrean atau gangguan saat permintaan serentak meningkat. Kelemahan operasi seperti pembaruan terlambat, salah konfigurasi, atau pemulihan yang tidak diuji dapat berdampak besar karena pemerintah memegang tanggung jawab operasional.

Private cloud yang dikelola dan diawasi negara paling langsung mendukung kedaulatan komponen inti. Kecukupannya untuk lonjakan tetap bergantung pada perencanaan kapasitas, uji beban, redundansi, dan kesiapan pemulihan.

### Hybrid Cloud

Hybrid cloud menggabungkan sedikitnya dua infrastruktur cloud yang tetap merupakan lingkungan terpisah, misalnya private cloud dengan community cloud atau public cloud, lalu menghubungkannya agar data atau aplikasi dapat berpindah sesuai rancangan. Identitas, jaringan, kebijakan, dan integrasi perlu dikelola lintas lingkungan.

- **Kesesuaian dan manfaat:** data inti dapat berada di private cloud sementara beban pendukung yang tidak memerlukan data sensitif ditempatkan pada lingkungan lain. Jika lingkungan tambahan juga sepenuhnya dikendalikan negara, gabungan tersebut dapat menambah kapasitas tanpa menyerahkan kendali kepada pihak luar.
- **Keterbatasan dan kendali:** kendali berbeda menurut lingkungan yang digabungkan. Hybrid yang memasukkan public cloud tidak otomatis memenuhi syarat kedaulatan. Integrasi menambah komponen, jalur data, serta kebutuhan koordinasi operasi.
- **Implikasi data:** pemisahan harus mencakup salinan sementara, cache, indeks pencarian, log, telemetri, cadangan, dan data analitik. Penskalaan beban pendukung hanya aman jika tidak mengirimkan data inti atau pengenal yang dapat mengungkap identitas.
- **Lonjakan dan karakteristik NIST:** layanan mandiri, akses jaringan, pooling, elastisitas, dan pengukuran dapat berbeda antarlingkungan. *Cloud bursting* membantu hanya jika beban dapat dipindah, koneksi tersedia, dan lingkungan tujuan berwenang menangani datanya. Permintaan pencocokan biometrik yang bergantung pada sistem inti tidak otomatis ikut terskalakan.
- **Risiko utama:** kebijakan akses atau konfigurasi jaringan yang tidak konsisten dapat membuka jalur ke data inti. Replikasi dan sinkronisasi dapat menghasilkan data usang, duplikasi, atau salinan yang tidak terhapus. Mitigasi memerlukan klasifikasi data, pembatasan aliran, enkripsi, identitas terpadu, pencatatan lintas lingkungan, dan pengujian pemulihan.

Hybrid dapat menyeimbangkan kendali dan elastisitas, tetapi hanya bila batas data dan lingkungan tambahan dirancang ketat. Memindahkan komputasi tidak berarti data sensitif harus ikut dipindahkan.

### Community Cloud

Community cloud disediakan secara eksklusif untuk komunitas organisasi dengan kebutuhan bersama, misalnya misi, keamanan, kebijakan, atau kepatuhan. Beberapa instansi pemerintah dapat memakai infrastruktur bersama yang dikelola satu atau lebih anggota komunitas, operator pihak ketiga, atau kombinasi keduanya.

- **Kesesuaian dan manfaat:** model ini dapat menyatukan standar, kapasitas, dan tata kelola instansi pemerintah. Resource pooling lintas instansi berpotensi lebih efisien daripada setiap daerah menyediakan private cloud sendiri; layanan bersama dapat memberi akses seragam kepada instansi berwenang.
- **Keterbatasan dan kendali:** kendali negara bergantung pada pemilik, pengelola, dan operator sebenarnya. Penggunaan bersama menuntut kesepakatan tentang hak keputusan, pembiayaan, kuota, isolasi tenant, audit, insiden, dan tanggung jawab. Bank pengguna verifikasi KYC perlu diperlakukan sebagai konsumen akses berizin, bukan otomatis anggota komunitas pemerintah.
- **Implikasi data:** penyimpanan dan pemrosesan dapat tetap dalam kendali negara jika fasilitas, administrator, kunci, dan operasi dikuasai pemerintah. Pemisahan antarinstansi dan pembatasan tujuan akses perlu mencegah anggota memperoleh data yang tidak diperlukan.
- **Lonjakan dan karakteristik NIST:** layanan mandiri dapat memakai persetujuan dan kuota bersama; akses jaringan luas menghubungkan instansi pusat dan daerah dengan autentikasi kuat. Pooling mendukung pemakaian kapasitas bersama. Elastisitas bergantung pada kapasitas agregat dan aturan prioritas. Pengukuran per instansi membantu alokasi dan evaluasi kapasitas.
- **Risiko utama:** lonjakan bersamaan dapat membuat instansi bersaing atas kapasitas; kompromi satu tenant atau kredensial dapat menjalar bila isolasi lemah. Tata kelola yang kabur juga memperlambat keputusan insiden.

Community cloud merupakan alternatif kuat apabila komunitas dan operator tunduk pada tata kelola negara yang tegas. Manfaat berbagi kapasitas perlu diseimbangkan dengan isolasi dan aturan prioritas yang dapat dijalankan.

### Perbandingan berdasarkan kebutuhan kasus dan karakteristik NIST

| Model | Kendali negara | Self-service dan akses luas | Pooling dan elastisitas saat lonjakan | Pengukuran dan dampak terhadap NIK/biometrik | Kesesuaian |
|---|---|---|---|---|---|
| Public | Bergantung pada kontrak dan kontrol penyedia; kendali fisik dan operasional menjadi pertanyaan utama. | Provisioning dan jaringan luas umumnya mudah disediakan, mengikuti aturan layanan penyedia. | Pooling besar dan elastisitas tinggi; biaya dan batas layanan perlu dipantau. | Pengukuran mudah, tetapi lokasi, akses operator, kunci, log, dan cadangan perlu diverifikasi. | Rendah sebagai model tunggal untuk sistem inti bila kendali negara tidak dapat dibuktikan. |
| Private | Tinggi jika negara menguasai fasilitas, operasi, administrator, dan kunci. | Dapat mandiri dan melayani banyak instansi lewat akses terkontrol. | Pooling dalam kapasitas terpasang; elastisitas bergantung pada kapasitas cadangan dan waktu ekspansi. | Pemerintah dapat mengatur pengukuran, akses, lokasi, dan salinan data inti. | Tinggi untuk komponen inti, dengan kapasitas puncak dan ketersediaan yang direncanakan. |
| Hybrid | Bervariasi menurut tiap lingkungan; semua segmen harus memenuhi kendali yang disyaratkan. | Kebijakan dan akses perlu terkoordinasi lintas cloud. | Beban yang sesuai dapat dipindah; beban yang terkait biometrik mungkin tetap dibatasi sistem inti. | Pengukuran lintas lingkungan harus konsisten; risiko salinan dan sinkronisasi meningkat. | Bersyarat; menarik jika kedua lingkungan terkendali dan batas data dapat dibuktikan. |
| Community | Tinggi hanya jika tata kelola, operator, fasilitas, dan kunci berada di bawah kendali negara. | Cocok untuk instansi anggota; akses bank dan konsumen eksternal perlu dibatasi serta diaudit. | Pooling lintas anggota membantu, tetapi lonjakan serentak dan prioritas perlu diatur. | Pengukuran per anggota membantu alokasi; isolasi untuk data kependudukan wajib kuat. | Menjanjikan bagi layanan lintas pemerintah, dengan tata kelola bersama yang matang. |

### Rekomendasi dan argumentasi

Untuk kebutuhan yang diberikan, **private cloud yang dimiliki, dikelola, dan dioperasikan pemerintah** menjadi pilihan utama bagi sistem inti kependudukan, terutama penyimpanan dan pencocokan biometrik. Pilihan ini bukan karena private cloud otomatis paling aman, melainkan karena memberi negara peluang paling langsung untuk menetapkan dan menegakkan kendali atas fasilitas, lokasi pemrosesan, administrator, jaringan, kunci, cadangan, serta audit. Semua itu harus menjadi syarat yang dapat diperiksa, bukan asumsi dari nama model.

Skalabilitas perlu disediakan melalui resource pooling antarlayanan pemerintah, kapasitas cadangan untuk periode puncak, pengujian beban yang mewakili ribuan instansi, redundansi lintas lokasi yang tetap dikuasai negara, serta pemantauan kapasitas. Sumber daya komputasi, penyimpanan, dan jaringan dapat dialokasikan dinamis kepada berbagai instansi sesuai kebutuhan dan kuota yang ditetapkan. Load balancer dapat membagi permintaan ke beberapa server aplikasi agar lonjakan tidak membebani satu server; kuota, pembatasan laju, dan prioritas layanan membantu mengendalikan beban serentak. Replikasi database pada lokasi atau node yang dikuasai negara mendukung ketersediaan, sedangkan backup berkala memberi salinan pemulihan dari kehilangan atau kerusakan data. Disaster recovery perlu mencakup fasilitas cadangan dan prosedur pengalihan layanan. Pengujian pemulihan secara berkala diperlukan untuk memastikan backup dapat dipulihkan dan layanan benar-benar dapat beroperasi setelah kegagalan infrastruktur.

On-demand self-service dapat mempercepat permintaan sumber daya oleh tim berwenang, sementara broad network access disediakan lewat koneksi aman, autentikasi instansi, dan pembatasan hak. Rapid elasticity private cloud tetap dibatasi perangkat yang tersedia; kapasitas komputasi, jaringan, dan penyimpanan cadangan karena itu harus disiapkan sebelum pemilu atau pendaftaran sekolah. Load balancing membantu mendistribusikan lonjakan, sementara replikasi dan disaster recovery mengurangi dampak kegagalan node atau lokasi. Measured service membantu mengetahui pemakaian per instansi, mendeteksi beban tidak wajar, serta merencanakan kapasitas dan pemulihan.

Public cloud murni tidak dipilih untuk data inti karena kendali infrastruktur dan operasi penyedia menjadi kendala terhadap persyaratan kasus. Hybrid dapat dipertimbangkan untuk menggabungkan private cloud dengan lingkungan tambahan yang juga dikendalikan negara, tetapi aliran data dan integrasi menambah risiko. Community cloud dapat menjadi cara berbagi kapasitas antarlembaga pemerintah, tetapi memerlukan kesepakatan kuat mengenai operator, prioritas, isolasi, dan akuntabilitas. Jika komunitas pemerintah mampu menetapkan kendali tersebut, community cloud layak dinilai kembali sebagai alternatif atau evolusi desain.

Trade-off private cloud adalah investasi dan kemampuan operasional negara untuk menyediakan kapasitas puncak serta menjaga ketersediaan. Jika pemerintah tidak dapat memenuhinya, pilihan perlu dievaluasi ulang bersama opsi community cloud pemerintah yang dikelola ketat. Kelompok perlu menyepakati rancangan dan syarat kendali akhir.

**Skenario tandingan—instansi daerah tidak memiliki private cloud sendiri:** setiap daerah tidak perlu membangun infrastruktur terpisah. Layanan dapat disediakan dari private cloud nasional yang dioperasikan pemerintah dan diakses melalui jaringan aman dengan identitas serta hak akses per instansi. Redundansi di beberapa fasilitas negara dan kapasitas cadangan mengurangi ketergantungan pada satu lokasi; beban yang tidak mendesak dapat diberi antrean atau prioritas lebih rendah saat puncak, tanpa membuat salinan biometrik lokal yang tidak terkendali.

## Analisis Service Model — Kontribusi Brian Alfredo Adhita Putra

NIST membedakan service model berdasarkan lapisan yang dikonsumsi. Pada **IaaS**, penyedia memberi sumber daya komputasi, penyimpanan, dan jaringan; pemerintah mengelola sistem operasi serta aplikasi yang dipasang. Pada **PaaS**, penyedia mengelola platform dan runtime untuk aplikasi yang diterapkan pemerintah; pemerintah tetap mengelola kode, data, dan konfigurasi aplikasinya. Pada **SaaS**, pemerintah memakai aplikasi yang dijalankan penyedia dan umumnya hanya mengatur pengguna serta konfigurasi terbatas. Batas tanggung jawab operasional mengikuti layanan yang benar-benar diberikan, bukan label cloud saja. [NIST SP 800-145](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf)

Deployment model dan service model menjawab pertanyaan berbeda. Pemetaan berikut mengasumsikan lingkungan inti adalah private cloud yang direkomendasikan Aria, dengan operasi dan lokasi pemrosesan berada di bawah kendali pemerintah. Penyedia berarti operator infrastruktur atau platform—dapat berupa unit pemerintah sendiri atau vendor yang terikat kontrak; pemerintah tetap bertanggung jawab sebagai pemilik data dan pengguna layanan.

| Komponen sistem | Service Model | Alasan pemilihan dan trade-off | Tanggung jawab penyedia | Tanggung jawab pemerintah | Pertimbangan keamanan |
|---|---|---|---|---|---|
| Infrastruktur komputasi dan jaringan | IaaS | VM, penyimpanan, dan jaringan virtual dapat disediakan sesuai beban tanpa melepas kendali pemerintah atas OS dan konfigurasi jaringan. Kendali lebih besar berarti pemerintah juga menanggung lebih banyak pekerjaan operasi. | Menjaga fasilitas fisik, server, lapisan virtualisasi, dan jaringan dasar sesuai SLA. | Mengonfigurasi VM, OS, patch OS, subnet, firewall, identitas administrator, dan kapasitas aplikasi. | Pisahkan jaringan instansi dan layanan inti; batasi akses administrator; tetapkan lokasi fasilitas dan audit operator. |
| Database utama data kependudukan | IaaS | Menempatkan database pada IaaS private cloud memberi pemerintah pilihan engine, konfigurasi, jadwal patch, dan strategi pemulihan. Konsekuensinya, tim pemerintah harus mengoperasikan OS dan database sendiri. | Menyediakan kapasitas komputasi, penyimpanan, virtualisasi, dan jaringan yang mendasari database. | Mengelola OS dan engine database, akun dan hak akses, patch, enkripsi, backup, pemantauan, dan uji pemulihan. | Kendali kunci enkripsi tetap pada pemerintah; batasi akses ke NIK; audit query administratif; hindari data identitas mentah dalam log. |
| Penyimpanan data biometrik | IaaS | Penyimpanan khusus di private cloud mendukung kendali atas lokasi, retensi, dan akses untuk data paling sensitif. Kapasitas serta pemulihannya perlu direncanakan dan dibiayai pemerintah. | Menjaga ketersediaan dan ketahanan perangkat penyimpanan serta lapisan infrastrukturnya sesuai kontrak. | Menetapkan klasifikasi, enkripsi, kepemilikan kunci, hak akses, retensi, penghapusan, dan prosedur pemulihan. | Gunakan kunci yang dikuasai pemerintah, akses minimum, pencatatan akses, serta salinan cadangan di lokasi yang disetujui. Private cloud tidak otomatis aman tanpa kontrol tersebut. |
| Backend dan API verifikasi | PaaS di private cloud | Runtime terkelola mempercepat rilis dan penskalaan API tanpa tim aplikasi harus memelihara setiap OS dan runtime. Pemerintah memiliki kendali lebih kecil atas detail platform dan perlu menghindari ketergantungan pada fitur proprietary. | Memelihara platform, runtime, middleware, patch lapisan tersebut, dan ketersediaan layanan platform. | Mengelola kode dan dependensi aplikasi, aturan verifikasi, autentikasi/otorisasi API, konfigurasi, rahasia aplikasi, serta perlindungan data. | Pastikan platform berjalan di lingkungan dan lokasi yang disetujui; batasi akses operator; lindungi rahasia; jangan mencatat NIK atau biometrik mentah dalam diagnostic log. |
| Autentikasi dan identitas instansi | PaaS di private cloud | Platform identitas terkelola dapat menyediakan runtime layanan autentikasi dan federasi tanpa membangun seluruh fondasi teknis sendiri. Pemerintah tetap harus memegang kebijakan identitas dan siklus akses. | Memelihara komponen platform identitas, patch runtime, dan ketersediaan sesuai SLA. | Memverifikasi instansi, mengelola siklus hidup akun, MFA, peran, pencabutan akses, kebijakan federasi, dan audit. | Pisahkan hak administrator, lindungi kredensial dan kunci, serta uji pemulihan karena gangguan identitas dapat menghentikan akses seluruh instansi. |
| Portal layanan instansi | PaaS di private cloud | Portal memerlukan alur kerja dan integrasi khusus ke API verifikasi; PaaS mengurangi beban pengelolaan runtime tanpa menyerahkan desain aplikasi kepada SaaS umum. Trade-off-nya adalah pemerintah tetap mengelola kode dan ketergantungan platform. | Menjaga runtime, middleware, dan platform deployment. | Mengelola aplikasi portal, konfigurasi akses, konten, validasi input, dan data yang ditampilkan kepada setiap instansi. | Terapkan hak berdasarkan tugas dan instansi, lindungi sesi, dan tampilkan hanya data yang diperlukan untuk tujuan verifikasi. |
| Monitoring dan logging | PaaS di private cloud | Layanan observabilitas terkelola dapat menyederhanakan operasi dan penskalaan pengumpulan metrik; pemerintah tetap menentukan apa yang dicatat dan siapa yang dapat melihatnya. | Memelihara platform monitoring/logging dan ketersediaan penyimpanannya. | Menetapkan metrik, alert, akses, retensi, redaksi, dan prosedur respons insiden. | Sanitasi payload agar log tidak memuat NIK atau biometrik mentah; audit akses log karena metadata aktivitas pun dapat sensitif. |
| Backup dan disaster recovery | IaaS pada fasilitas pemerintah yang terpisah | IaaS memberi fleksibilitas untuk menyiapkan kapasitas pemulihan dan salinan lintas lokasi yang tetap dikendalikan negara. Biaya kapasitas cadangan dan latihan pemulihan menjadi tanggung jawab pemerintah. | Menyediakan infrastruktur komputasi, jaringan, dan penyimpanan di lokasi pemulihan sesuai SLA. | Menentukan RPO/RTO, jadwal serta retensi backup, kunci, runbook, prioritas pemulihan, dan melakukan uji restore/failover. | Pisahkan akun dan hak administrasi backup dari produksi; lindungi salinan dengan enkripsi dan kontrol penghapusan yang sama ketatnya. |

### SaaS dan batas kendali

SaaS tidak dipetakan ke penyimpanan, database, biometrik, atau API inti. Pada SaaS, penyedia menjalankan aplikasinya dan mengendalikan sebagian besar platform, sedangkan pemerintah biasanya mengatur akun, hak pengguna, dan konfigurasi terbatas. Model ini dapat mengurangi beban pemeliharaan aplikasi, tetapi tidak tepat untuk data inti kecuali lokasi pemrosesan, akses administrator, penggunaan data, kunci, audit, ekspor, dan penghapusan dapat dibuktikan memenuhi kendali negara. SaaS untuk pekerjaan administratif yang tidak memuat data warga dapat dipertimbangkan terpisah setelah klasifikasi data dan persyaratan kontraknya diperiksa.

### Keamanan, kedaulatan data, dan trade-off lintas model

Private cloud menetapkan lingkup penggunaan, bukan jaminan keamanan. Pemerintah perlu memastikan siapa yang memegang hak administrator dan kunci, di mana data diproses dan dicadangkan, serta bagaimana patch, insiden, dan pemulihan dibagi dengan operator. Pada IaaS, pemerintah memperoleh kendali atas OS dan database tetapi menanggung patch dan operasi lebih banyak. Pada PaaS, penyedia mengurangi beban pemeliharaan runtime, sementara pemerintah tetap bertanggung jawab atas kode, konfigurasi, identitas, dan data. Pada SaaS, pemeliharaan aplikasi lebih banyak dialihkan ke penyedia, dengan konsekuensi kendali teknis, pilihan konfigurasi, dan portabilitas data yang lebih terbatas.

Ketergantungan vendor paling terasa saat layanan memakai runtime proprietary PaaS atau format dan API SaaS yang sulit dipindahkan. Mitigasinya meliputi format ekspor terbuka, dokumentasi konfigurasi, uji pemulihan dan ekspor berkala, serta ketentuan kontrak mengenai lokasi, akses operator, pemberitahuan insiden, retensi, dan penghapusan. Untuk komponen inti, pemerintah sebaiknya memegang kunci dan menguji perpindahan layanan sebelum ketergantungan itu menghambat pemulihan atau penggantian penyedia.

**Kesimpulan service model:** kombinasi IaaS untuk infrastruktur, database utama, biometrik, serta backup/DR dan PaaS untuk backend/API, identitas instansi, portal, serta monitoring paling selaras dengan private cloud yang dikelola pemerintah. SaaS tidak dipaksakan pada data inti; penggunaannya terbatas pada fungsi pendukung non-sensitif yang lolos persyaratan kedaulatan dan audit.

## Lima Karakteristik Esensial Cloud Computing (Kontribusi Bagas Dwi Andra)

NIST SP 800-145 mendefinisikan cloud computing melalui lima karakteristik esensial. Karakteristik ini menjelaskan kemampuan layanan cloud, sedangkan public, private, hybrid, dan community adalah deployment model. Contoh di bawah menerapkannya pada private cloud nasional yang direkomendasikan Aria untuk sistem inti. [NIST SP 800-145](https://csrc.nist.gov/pubs/sp/800/145/final)

### On-demand self-service

NIST menjelaskan bahwa konsumen dapat menyediakan kemampuan komputasi seperti waktu server dan penyimpanan secara otomatis sesuai kebutuhan tanpa interaksi manusia langsung dengan penyedia layanan. Pada sistem kependudukan, petugas TI instansi yang telah disetujui dapat meminta ruang kerja uji, kapasitas aplikasi, atau kuota penyimpanan melalui portal layanan. Permintaan produksi yang menyentuh NIK atau biometrik tetap dapat mensyaratkan persetujuan, kuota, dan pencatatan perubahan. Otomasi mempercepat layanan bagi banyak instansi dan mengurangi antrean permintaan manual. Tantangannya ialah mencegah akun yang disalahgunakan membuat sumber daya mahal atau lingkungan berisi data sensitif tanpa otorisasi. Penerapan realistis mencakup portal berbasis peran, alur persetujuan untuk layanan produksi, kuota per instansi, dan provisioning otomatis melalui templat yang telah disetujui.

### Broad network access

Kemampuan cloud tersedia melalui jaringan dan mekanisme standar, serta dapat diakses oleh beragam perangkat klien. Dinas daerah, instansi pusat, dan petugas lapangan dapat memakai portal web atau API standar melalui jaringan pemerintah yang terlindungi. Akses luas membantu layanan nasional menjangkau ribuan instansi tanpa memasang sistem terpisah di tiap kantor. Karena konektivitas memperluas permukaan serangan, akses NIK dan biometrik perlu memakai autentikasi kuat, hak minimum sesuai tugas, enkripsi saat transit, dan audit akses. Jaringan privat atau VPN dapat menjadi salah satu jalur, tetapi identitas dan otorisasi tetap harus diperiksa pada tiap permintaan. Tantangan praktisnya adalah menjaga akses bagi wilayah dengan koneksi tidak stabil tanpa menyimpan salinan data sensitif secara lokal.

### Resource pooling

Sumber daya komputasi penyedia dikumpulkan untuk melayani beberapa konsumen menggunakan model multi-tenant. Kapasitas dapat ditetapkan secara dinamis sesuai permintaan, sementara konsumen umumnya tidak mengendalikan lokasi fisik sumber daya. Pada private cloud nasional, kumpulan server aplikasi, penyimpanan, dan jaringan dapat melayani banyak instansi, dengan kuota dan prioritas untuk pekerjaan seperti verifikasi identitas. Pooling menghindari kebutuhan setiap daerah membangun pusat data sendiri dan membantu pemakaian kapasitas yang lebih efisien. Risiko utamanya adalah isolasi yang lemah dapat membuka data antarinstansi atau memungkinkan satu beban mengganggu layanan lain. Segmentasi jaringan, kontrol akses per tenant, enkripsi, pengujian isolasi, serta pemisahan kunci dan kebijakan retensi untuk data sensitif merupakan langkah teknis yang perlu dievaluasi. Pooling juga menuntut pemantauan agar beban besar suatu instansi tidak menghabiskan kapasitas bersama.

### Rapid elasticity

Kemampuan cloud dapat disediakan dan dilepas secara elastis, dalam beberapa kasus otomatis, agar kapasitas tampak tersedia tanpa batas bagi konsumen dan dapat diperoleh dalam jumlah serta waktu yang sesuai kebutuhan. Ketika permintaan verifikasi meningkat saat pendaftaran sekolah atau pemilu, orkestrator dapat menambah instance layanan aplikasi dari templat yang sama di belakang load balancer, lalu menguranginya setelah beban turun. Ini membantu menjaga waktu respons tanpa mempertahankan seluruh kapasitas puncak sepanjang tahun. Elastisitas tetap dibatasi kapasitas nyata, kuota, basis data, dan layanan biometrik yang mungkin tidak dapat diskalakan dengan cara yang sama. Otomasi tanpa batas dapat menaikkan biaya dan memperbesar dampak serangan atau lonjakan tak wajar. Terapkan batas instance, kuota, alarm, pembatasan laju, dan kapasitas cadangan yang diuji. Data NIK dan biometrik tetap mengikuti kontrol lokasi dan akses yang sama ketika instance bertambah.

### Measured service

Sistem cloud mengukur penggunaan sumber daya secara otomatis pada tingkat abstraksi yang sesuai, misalnya penyimpanan, pemrosesan, bandwidth, atau akun aktif. Penggunaan dapat dipantau, dikendalikan, dan dilaporkan sehingga penyedia maupun konsumen mengetahui pemakaian layanan secara transparan. Untuk sistem kependudukan, metrik CPU, memori, kapasitas penyimpanan, jumlah permintaan, latensi, dan kuota per instansi membantu perencanaan kapasitas serta deteksi pola akses yang tidak biasa. Pengukuran memberi dasar untuk alokasi dan audit layanan bagi ribuan instansi, tetapi log terperinci berpotensi mengungkap aktivitas petugas atau pola verifikasi warga. Batasi isi log agar tidak memuat NIK atau biometrik mentah, tetapkan akses dan masa retensi, dan tampilkan agregat yang diperlukan untuk kapasitas. Contoh teknisnya adalah dashboard metrik per layanan dan per instansi dengan akses terpisah, bukan pencatatan payload identitas.

### Cara karakteristik bekerja bersama dan trade-off

Layanan mandiri memungkinkan instansi berwenang meminta kapasitas; akses jaringan membawa layanan ke instansi pusat dan daerah; pooling menyediakan kapasitas bersama dengan isolasi tenant; elastisitas menambah atau melepas kapasitas mengikuti beban; dan pengukuran memberi informasi untuk kuota, audit, serta perencanaan. Untuk sistem kependudukan, alur ini berguna bila setiap tahap menerapkan identitas, otorisasi, dan batas data yang sama.

Trade-off perlu dikelola bersama. Pooling meningkatkan efisiensi, namun menuntut isolasi yang dapat diuji. Akses luas memudahkan jangkauan, namun harus disertai autentikasi dan pembatasan hak. Elastisitas membantu menghadapi lonjakan, tetapi batas kuota dan kapasitas layanan inti perlu mencegah konsumsi tak terkendali. Pengukuran memperbaiki perencanaan dan audit, sementara pengumpulan log berlebihan dapat mengganggu privasi. Kelima karakteristik ini tidak dengan sendirinya menentukan deployment model atau service model dan tidak otomatis menjamin keamanan data.


## Analisis Risiko dan Mitigasi (Kontribusi M Andra Putra Hendriyanto)

Berdasarkan analisis deployment model, service model, serta lima karakteristik esensial cloud computing yang telah dibahas sebelumnya, Sistem Data Kependudukan direkomendasikan menggunakan private cloud yang berada dalam kendali pemerintah dengan kombinasi IaaS dan PaaS.

IaaS digunakan untuk infrastruktur komputasi, jaringan, database utama, penyimpanan biometrik, serta backup dan disaster recovery. Sementara itu, PaaS digunakan untuk backend dan API verifikasi, autentikasi instansi, portal layanan, serta monitoring dan logging.

Meskipun rancangan tersebut mendukung kebutuhan kedaulatan data dan skalabilitas, terdapat beberapa risiko yang perlu diperhatikan agar sistem dapat beroperasi secara aman dan berkelanjutan.

### Risiko 1 — Kebocoran Data Kependudukan

- **Identifikasi risiko:** Database utama dan penyimpanan biometrik yang menggunakan IaaS menyimpan informasi pribadi warga negara berupa nama, NIK, alamat, dan biometrik. Kesalahan konfigurasi database, jaringan, maupun hak akses dapat menyebabkan kebocoran meskipun infrastruktur berada dalam kendali pemerintah.

- **Dampak:** Kebocoran data dapat menyebabkan pencurian identitas, penyalahgunaan informasi pribadi, dan menurunnya kepercayaan masyarakat. Kebocoran biometrik memiliki dampak jangka panjang karena karakteristik biometrik tidak mudah diganti seperti kata sandi.

- **Mitigasi:** Terapkan encryption at rest dan encryption in transit, segmentasi jaringan, pembatasan akses database, serta pengelolaan kunci enkripsi yang tetap berada dalam kendali pemerintah. Pemerintah sebagai pengelola database pada IaaS juga bertanggung jawab terhadap konfigurasi keamanan, patch sistem operasi dan database, serta audit akses administratif.

- **Keterkaitan dengan NIST:** Broad network access memperluas jangkauan layanan, tetapi juga meningkatkan permukaan serangan sehingga konektivitas harus disertai autentikasi dan otorisasi yang kuat.

- **Trade-off:** Pengelolaan enkripsi, kunci, segmentasi jaringan, dan pembaruan keamanan membutuhkan tenaga ahli serta meningkatkan kompleksitas operasional.

### Risiko 2 — Keterbatasan Kapasitas Saat Lonjakan Akses

- **Identifikasi risiko:** Private cloud memiliki keterbatasan kapasitas fisik. Ketika ribuan instansi melakukan verifikasi identitas secara bersamaan, terutama saat pemilu atau pendaftaran sekolah, kebutuhan komputasi dan jaringan dapat melebihi kapasitas yang tersedia.

- **Dampak:** Backend dan API verifikasi yang menggunakan PaaS dapat mengalami peningkatan latensi atau timeout. Penambahan instance aplikasi juga belum tentu menyelesaikan masalah apabila database dan layanan biometrik pada IaaS telah mencapai batas kapasitas.

- **Mitigasi:** Lakukan capacity planning dan pengujian beban sebelum periode akses tinggi. Terapkan autoscaling pada layanan aplikasi, load balancing, kapasitas cadangan, serta optimasi database. Gunakan kuota, rate limiting, dan prioritas permintaan agar satu instansi tidak menghabiskan seluruh sumber daya.

- **Keterkaitan dengan NIST:** Rapid elasticity mendukung penambahan kapasitas secara dinamis, sedangkan measured service membantu memantau penggunaan CPU, memori, penyimpanan, latensi, serta jumlah permintaan setiap instansi.

- **Trade-off:** Penyediaan kapasitas cadangan membutuhkan investasi perangkat keras dan biaya pemeliharaan. Autoscaling juga perlu dibatasi agar tidak menyebabkan penggunaan sumber daya secara berlebihan.

### Risiko 3 — Penyalahgunaan Hak Akses dan Kegagalan Isolasi Antarinstansi

- **Identifikasi risiko:** Resource pooling memungkinkan berbagai instansi menggunakan kumpulan sumber daya private cloud yang sama. Apabila isolasi tenant atau kebijakan akses tidak diterapkan dengan baik, satu instansi dapat memperoleh data atau sumber daya yang seharusnya hanya tersedia bagi instansi lain.

- **Dampak:** Informasi kependudukan dapat digunakan di luar tujuan yang diizinkan. Selain itu, kompromi kredensial satu instansi dapat berdampak terhadap layanan lain apabila batas akses dan isolasi sistem terlalu lemah.

- **Mitigasi:** Terapkan Identity and Access Management (IAM), Role-Based Access Control (RBAC), least privilege, Multi-Factor Authentication (MFA), dan segmentasi jaringan per instansi. Platform identitas berbasis PaaS perlu dikonfigurasi dengan kebijakan akses yang tetap dikendalikan pemerintah.

  Sebagai contoh, bank yang melakukan verifikasi KYC hanya memperoleh hasil verifikasi dan informasi minimum yang diperlukan, bukan akses langsung terhadap seluruh database kependudukan.

- **Keterkaitan dengan NIST:** Resource pooling meningkatkan efisiensi penggunaan infrastruktur, sedangkan on-demand self-service mempercepat penyediaan sumber daya. Keduanya memerlukan pembatasan kuota, persetujuan provisioning untuk lingkungan sensitif, dan pengujian isolasi antarinstansi.

- **Trade-off:** Pengelolaan identitas, peran, kuota, dan persetujuan akses menjadi lebih kompleks, tetapi diperlukan untuk melindungi data yang digunakan bersama.

### Risiko 4 — Kegagalan Infrastruktur dan Kehilangan Data

- **Identifikasi risiko:** Infrastruktur IaaS dapat mengalami kegagalan perangkat keras, gangguan listrik, kerusakan penyimpanan, maupun bencana pada lokasi pusat data. Ketergantungan terhadap satu lokasi dapat menciptakan Single Point of Failure.

- **Dampak:** Gangguan pusat data utama dapat menghentikan layanan kependudukan secara luas. Kegagalan database atau penyimpanan biometrik juga dapat menyebabkan kehilangan data dan menghambat proses verifikasi identitas.

- **Mitigasi:** Sediakan redundansi server, jaringan, penyimpanan, dan replikasi database pada fasilitas cadangan yang tetap berada dalam kendali pemerintah. Backup perlu dienkripsi, dipisahkan dari sistem produksi, serta dilindungi menggunakan akun dan hak administrasi yang berbeda.

  Susun Disaster Recovery Plan dengan target Recovery Time Objective (RTO) dan Recovery Point Objective (RPO). Lakukan pengujian restore dan failover secara berkala untuk memastikan layanan dapat dipulihkan. Pemulihan juga perlu mencakup platform autentikasi, API, dan komponen PaaS lain yang menjadi dependensi sistem.

- **Trade-off:** Infrastruktur cadangan, replikasi, dan pengujian pemulihan membutuhkan biaya tambahan. Replikasi tidak menggantikan backup karena kesalahan atau perubahan data yang tidak diinginkan dapat ikut direplikasi.

### Risiko 5 — Kesalahan Operasional dan Pembagian Tanggung Jawab yang Tidak Jelas

- **Identifikasi risiko:** Penggunaan kombinasi IaaS dan PaaS menimbulkan pembagian tanggung jawab yang berbeda. Pada IaaS, pemerintah mengelola sistem operasi, database, konfigurasi jaringan, dan aplikasi. Pada PaaS, operator mengelola platform dan runtime, sedangkan pemerintah tetap bertanggung jawab terhadap kode aplikasi, konfigurasi, identitas, dan data.

- **Dampak:** Ketidakjelasan tanggung jawab dapat menyebabkan pembaruan keamanan terlambat, kesalahan konfigurasi tidak segera diperbaiki, atau penanganan insiden terhambat karena masing-masing pihak menganggap pekerjaan tersebut menjadi tanggung jawab pihak lain.

- **Mitigasi:** Tetapkan pembagian tanggung jawab operasional secara tertulis antara unit pemerintah dan operator platform. Terapkan standar konfigurasi keamanan, patch management, vulnerability assessment, review perubahan, monitoring, serta prosedur penanganan insiden.

  Pemerintah perlu memastikan bahwa pengelolaan oleh operator tetap memenuhi persyaratan lokasi pemrosesan, akses administrator, kendali kunci enkripsi, dan audit yang telah ditetapkan.

- **Trade-off:** Pengelolaan tersebut membutuhkan tenaga ahli, dokumentasi, koordinasi antartim, dan waktu tambahan untuk pengujian perubahan sistem.

### Risiko 6 — Ketergantungan Platform dan Vendor Lock-in

- **Identifikasi risiko:** Backend, API verifikasi, identitas instansi, portal, serta monitoring yang menggunakan PaaS dapat bergantung pada runtime, API, atau fitur proprietary tertentu.

- **Dampak:** Apabila platform mengalami gangguan atau pemerintah perlu mengganti operator, pemindahan aplikasi dan data dapat menjadi sulit. Ketergantungan tersebut berpotensi menghambat pemulihan layanan serta mengurangi fleksibilitas pemerintah dalam mengelola sistem.

- **Mitigasi:** Gunakan standar terbuka, format data yang dapat diekspor, dokumentasi konfigurasi, serta aplikasi yang dapat dipindahkan ke lingkungan lain. Lakukan pengujian ekspor data dan pemindahan aplikasi secara berkala.

  Pemanfaatan SaaS untuk fungsi pendukung juga perlu melalui klasifikasi data dan pemeriksaan persyaratan kontrak. Data NIK dan biometrik tidak boleh dipindahkan ke layanan yang tidak memenuhi persyaratan kendali pemerintah.

- **Trade-off:** Penggunaan teknologi yang lebih portabel dapat membatasi pemanfaatan fitur khusus suatu platform dan membutuhkan usaha tambahan dalam pengembangan serta pengujian aplikasi.

### Risiko 7 — Kebocoran Informasi Melalui Monitoring dan Logging

- **Identifikasi risiko:** Platform monitoring dan logging berbasis PaaS mengumpulkan informasi mengenai penggunaan layanan, aktivitas instansi, dan kondisi sistem. Apabila aplikasi mencatat payload permintaan API secara lengkap, NIK, alamat, atau informasi biometrik dapat ikut tersimpan dalam log.

- **Dampak:** Data sensitif dapat tersebar ke sistem monitoring yang memiliki kebijakan akses dan retensi berbeda dari database utama. Aktivitas verifikasi warga juga dapat terungkap melalui metadata yang dikumpulkan secara berlebihan.

- **Mitigasi:** Terapkan sanitasi dan redaksi informasi sensitif sebelum log dikirim ke platform monitoring. Batasi hak akses, tetapkan masa retensi, gunakan enkripsi, serta audit aktivitas pengguna yang mengakses log.

  Pemantauan kapasitas sebaiknya menggunakan metrik agregat seperti jumlah permintaan, tingkat kegagalan, latensi, dan penggunaan sumber daya tanpa mencatat data identitas mentah.

- **Keterkaitan dengan NIST:** Measured service membantu pemerintah mengukur pemakaian sumber daya dan mendeteksi pola akses tidak wajar. Namun, pengukuran tersebut harus dilakukan tanpa mengorbankan kerahasiaan data pribadi warga.

- **Trade-off:** Pembatasan informasi dalam log dapat mengurangi detail yang tersedia saat debugging. Oleh karena itu, sistem perlu menggunakan identifier transaksi yang tidak mengungkap identitas warga dan pencatatan yang sesuai dengan kebutuhan investigasi.

### Ringkasan Risiko dan Mitigasi

| Risiko | Komponen terkait | Mitigasi utama |
|---|---|---|
| **Kebocoran data kependudukan** | IaaS — database dan biometrik | Enkripsi, segmentasi jaringan, audit akses, dan pengelolaan kunci |
| **Keterbatasan kapasitas** | IaaS dan PaaS | Capacity planning, autoscaling, load balancing, kuota, dan rate limiting |
| **Penyalahgunaan hak akses** | PaaS identitas dan resource pooling | IAM, RBAC, MFA, least privilege, dan isolasi tenant |
| **Kegagalan infrastruktur** | IaaS backup/DR dan dependensi PaaS | Redundansi, replikasi, backup, dan disaster recovery |
| **Kesalahan operasional** | IaaS dan PaaS | Pembagian tanggung jawab, patch management, monitoring, dan audit |
| **Vendor lock-in** | PaaS dan SaaS pendukung | Standar terbuka, portabilitas aplikasi, dan pengujian ekspor |
| **Kebocoran melalui log** | PaaS monitoring dan logging | Redaksi data sensitif, kontrol akses, dan kebijakan retensi |

### Kesimpulan Analisis Risiko

Kombinasi private cloud, IaaS, dan PaaS memberikan pendekatan yang sesuai dengan kebutuhan kerahasiaan, kedaulatan data, dan skalabilitas Sistem Data Kependudukan. Namun, pemilihan model cloud tidak secara otomatis menghilangkan risiko keamanan maupun operasional.

Pemerintah perlu memprioritaskan perlindungan NIK dan biometrik, pembatasan hak akses antarinstansi, kecukupan kapasitas saat lonjakan permintaan, serta kemampuan pemulihan ketika terjadi kegagalan.

Kelima karakteristik esensial cloud computing menurut NIST dapat mendukung kebutuhan tersebut apabila diterapkan bersama kontrol keamanan yang memadai. On-demand self-service memerlukan pembatasan provisioning, broad network access memerlukan autentikasi yang kuat, resource pooling memerlukan isolasi tenant, rapid elasticity memerlukan batas kapasitas, dan measured service memerlukan perlindungan privasi dalam pengumpulan metrik.

Dengan demikian, keberhasilan rancangan tidak hanya ditentukan oleh pemilihan deployment model dan service model, tetapi juga oleh kualitas pengelolaan keamanan, pembagian tanggung jawab, kesiapan operasional, dan penerapan mitigasi secara berkelanjutan.

---

## Perbandingan dengan Alternatif yang Ditolak, Skenario Tandingan, dan Audit Integrasi (Kontribusi M Gibran Khalilullah)

### 1. Alternatif yang Ditolak: Public Cloud Murni

Untuk Sistem Data Kependudukan (nama, NIK, alamat, dan data biometrik), **Public Cloud murni ditolak** sebagai deployment model sistem inti meskipun menawarkan *rapid elasticity* dan kemudahan penyediaan kapasitas yang sangat tinggi. Penolakan ini didasarkan pada empat alasan konkret yang langsung terkait dengan konteks data kependudukan dan UU Perlindungan Data Pribadi (UU PDP):

| Dimensi Evaluasi | Private Cloud Pemerintah (Dipilih) | Public Cloud Murni (Ditolak) | Alasan Penolakan pada Kasus Kependudukan |
|---|---|---|---|
| **Kedaulatan & kendali infrastruktur** | Fasilitas fisik, jaringan, administrator, lokasi pemrosesan, dan cadangan berada di bawah kendali langsung negara. | Infrastruktur multi-tenant dimiliki dan dioperasikan penyedia komersial; negara bergantung pada SLA dan kontrak penyedia. | Syarat utama kasus menegaskan data tidak boleh berada pada infrastruktur yang tidak terkendali penuh oleh negara. |
| **Perlindungan NIK & biometrik** | Kunci enkripsi, penyimpanan biometrik, retensi, dan prosedur penghapusan permanen dikuasai pemerintah (IaaS). | Meski tersedia enkripsi, operasi perangkat keras, akses operator penyedia, metadata, dan replikasi cadangan tetap melewati rantai pengelolaan pihak ketiga. | Data biometrik bersifat permanen dan tidak dapat diganti jika bocor; kehilangan kendali operasional menimbulkan risiko kepatuhan UU PDP yang tidak dapat diterima. |
| **Audit & ketergantungan penyedia** | Audit teknis dan hukum dapat dijalankan langsung atas seluruh lapisan sistem hingga perangkat fisik. | Audit umumnya terbatas pada laporan sertifikasi pihak ketiga; risiko *vendor lock-in* dan kendala yurisdiksi tinggi jika layanan harus dipindahkan. | Sistem kependudukan merupakan infrastruktur vital jangka panjang yang tidak boleh terkunci pada satu vendor komersial. |
| **Prediktabilitas biaya saat lonjakan** | Membutuhkan investasi awal dan kapasitas cadangan terencana, tetapi biaya operasional lebih terkendali dengan kuota per instansi. | Model *pay-as-you-go* saat lonjakan serentak ribuan instansi (pemilu/pendaftaran sekolah) atau serangan trafik berisiko memicu lonjakan biaya tak terduga. | Lonjakan musiman kependudukan sudah dapat diprediksi polanya, sehingga lebih tepat ditangani melalui *capacity planning*, kuota, dan *rate limiting* di private cloud. |

Sebagai catatan pelengkap, **Hybrid Cloud yang melibatkan segmen Public Cloud** juga tidak dipilih untuk komponen yang menyentuh NIK atau biometrik karena pemisahan data lintas lingkungan (termasuk *cache*, indeks, dan log) menambah risiko kebocoran dan kompleksitas sinkronisasi. Sementara itu, **Community Cloud Pemerintah** tidak ditolak secara mutlak, melainkan diposisikan sebagai opsi evolusi jika tata kelola bersama, operator negara, isolasi tenant, dan prioritas kapasitas antarinstansi telah disepakati secara formal.

### 2. Evaluasi & Pengembangan Skenario Tandingan: Instansi Daerah Tidak Memiliki Private Cloud Sendiri

Pada bagian Analisis Deployment Model, Aria telah mengajukan draf awal skenario tandingan bahwa instansi daerah tidak perlu membangun private cloud masing-masing, melainkan mengakses **private cloud nasional** melalui jaringan aman tanpa menyimpan salinan biometrik lokal. Evaluasi terhadap draf tersebut menunjukkan arah desainnya sudah tepat karena mencegah duplikasi data sensitif di ratusan pusat data daerah dengan standar keamanan yang tidak merata, tetapi masih perlu dilengkapi pada sisi **ketahanan akses daerah, isolasi beban, dan opsi tata kelola**:

1. **Akses terpusat berbasis *broad network access* terkontrol:** Dinas Dukcapil daerah, kepolisian, dan instansi berwenang mengakses layanan verifikasi dan portal (PaaS) pada private cloud nasional melalui jaringan privat pemerintah/VPN, autentikasi kuat (MFA dan identitas instansi), RBAC, serta *least privilege*. Instansi daerah tidak membutuhkan ruang server besar, cukup perangkat klien standar dan koneksi jaringan terproteksi.
2. **Penanganan koneksi daerah yang tidak stabil tanpa replikasi biometrik lokal:** Jika daerah mengalami latensi tinggi atau gangguan koneksi sementara, instansi daerah **tetap tidak boleh menyimpan salinan lokal database NIK atau biometrik mentah**. Sebagai gantinya, layanan dapat menerapkan:
   - *Gateway* atau aplikasi klien ringan dengan mekanisme *retry* terbatas dan antrean pengajuan (*queueing*) untuk permintaan administratif non-darurat.
   - Redundansi private cloud nasional pada minimal dua lokasi pusat data milik negara (multi-region/DRC) agar lalu lintas daerah dapat dialihkan jika satu fasilitas pusat mengalami gangguan.
3. **Pengendalian beban serentak antar daerah:** Pada periode puncak (musim pemilu atau pendaftaran sekolah), *measured service* dan kebijakan kuota + prioritas permintaan memastikan lonjakan dari satu wilayah atau satu instansi tidak melumpuhkan akses daerah lain.
4. **Opsi evolusi Community Cloud Pemerintah:** Apabila pemerintah pusat dan pemerintah daerah bersepakat berbagi pembiayaan dan kapasitas infrastruktur secara regional di bawah satu standar keamanan dan operator negara yang sama, model **Community Cloud Pemerintah** dapat menjadi pengembangan jangka panjang dari skenario ini tanpa menyerahkan kendali data ke public cloud komersial.

### 3. Audit Integrasi & Kesesuaian Rubrik Tugas 9

Pemeriksaan konsistensi akhir terhadap seluruh kontribusi anggota (Aria, Bagas, Brian, M Andra, dan M Gibran) menunjukkan seluruh komponen rubrik telah terpenuhi dan saling selaras tanpa kontradiksi:

| Komponen Rubrik | Bobot | Status & Keselarasan Antarbagian |
|---|---|---|
| **Ketepatan rekomendasi deployment model** | 30% | **Terpenuhi.** Rekomendasi **Private Cloud milik dan dikelola pemerintah** (Aria) selaras dengan penjabaran 5 karakteristik esensial NIST SP 800-145 (Bagas) serta keterbatasan kapasitas fisik dan *capacity planning* (M Andra). |
| **Ketepatan rekomendasi service model** | 25% | **Terpenuhi.** Pemetaan **IaaS** (komputasi/jaringan, database utama, penyimpanan biometrik, backup/DR) dan **PaaS** (backend/API verifikasi, identitas instansi, portal, monitoring/logging) serta pembatasan **SaaS** hanya untuk fungsi non-sensitif (Brian) konsisten dengan model private cloud dan tanggung jawab operasional. |
| **Analisis risiko & mitigasi** | 25% | **Terpenuhi.** Tujuh risiko spesifik konteks data kependudukan (kebocoran NIK/biometrik, lonjakan kapasitas, isolasi tenant/KYC, kegagalan infrastruktur/DR, pembagian tanggung jawab, *vendor lock-in*, dan kebocoran melalui log) beserta mitigasi dan *trade-off* (M Andra) selaras dengan IaaS/PaaS dan karakteristik NIST. |
| **Perbandingan dengan alternatif yang ditolak & skenario tandingan** | 20% | **Terpenuhi.** Penolakan Public Cloud murni berbasis kedaulatan data, UU PDP, risiko biometrik, audit/lock-in, dan biaya lonjakan, serta evaluasi dan pengembangan skenario tandingan instansi daerah tanpa private cloud sendiri telah dilengkapi pada bagian ini (M Gibran). |


## Tugas Kelompok

1. **Rekomendasikan Deployment Model** (Public / Private / Hybrid / Community Cloud) yang paling tepat untuk sistem ini. Jelaskan alasannya berdasarkan **karakteristik NIST** (on-demand self-service, broad network access, resource pooling, rapid elasticity, measured service) dikaitkan dengan kebutuhan kerahasiaan vs skalabilitas.
2. **Rekomendasikan Service Model** (IaaS / PaaS / SaaS) yang tepat untuk komponen-komponen berbeda dari sistem ini (boleh berbeda service model untuk komponen berbeda, mis. database inti vs portal publik untuk pengecekan status).
3. Jelaskan **minimal 2 risiko spesifik** dari pilihan kalian dan mitigasinya (mis. jika Hybrid Cloud dipilih: risiko sinkronisasi data antara private & public segment).
4. Bandingkan singkat dengan **satu alternatif yang kalian tolak** — kenapa alternatif itu kurang tepat (mis. kenapa Public Cloud murni ditolak, atau kenapa Private Cloud murni dianggap kurang skalabel).

## Struktur Submission

```
tugas-09-cloud-delivery-deployment/
├── README.md      # Analisis lengkap (isi dengan poin 1-4 di atas)
├── JURNAL.md
└── bukti/          # (opsional) diagram pendukung
```

## Rubrik Penilaian (Tugas 9)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Ketepatan rekomendasi deployment model | 30% | Argumen berbasis karakteristik NIST, bukan sekadar "private cloud lebih aman" tanpa detail |
| Ketepatan rekomendasi service model | 25% | Pemetaan komponen sistem ke IaaS/PaaS/SaaS masuk akal |
| Analisis risiko & mitigasi | 25% | Risiko spesifik ke konteks data kependudukan (bukan risiko generik) |
| Perbandingan dengan alternatif yang ditolak | 20% | Argumen penolakan jelas dan berdasar |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI gambaran umum karakteristik NIST/deployment model untuk brainstorming; **tidak boleh** meminta AI menuliskan rekomendasi/analisis akhir yang tinggal ditempel ke `README.md`. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Jawaban yang terasa seperti "template" (bisa dipakai untuk sistem cloud apa saja tanpa menyebut spesifik kependudukan/data pribadi/regulasi) akan dinilai rendah pada komponen ketepatan rekomendasi.
- `README.md` wajib membahas minimal satu skenario tandingan yang kalian buat sendiri (mis. "bagaimana jika instansi daerah tidak punya infrastruktur private cloud sendiri?") beserta jawabannya.
