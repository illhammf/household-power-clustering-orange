# Analisis Pola Konsumsi Energi Listrik Rumah Tangga Menggunakan K-Means, Hierarchical Clustering, dan DBSCAN dengan Orange Data Mining

Repo ini berisi dokumentasi tugas kelompok mata kuliah Data Mining. Kami mengelompokkan **hari-hari** pemakaian listrik satu rumah tangga dengan tiga algoritma *clustering* di Orange Data Mining, lalu membandingkan hasilnya.

## Ringkasan cepat

| Pertanyaan | Jawaban singkat |
|---|---|
| Data apa yang dipakai? | Catatan listrik per menit satu rumah di Sceaux, Prancis, Desember 2006 sampai November 2010 (2.075.259 baris), dari UCI Machine Learning Repository. |
| Apa yang dikelompokkan? | **Hari.** Data per menit diringkas menjadi data harian, lalu disaring menjadi 1.418 hari. Setiap hari digambarkan oleh 7 angka rata-rata. |
| Metode apa saja? | k-Means, Hierarchical Clustering (Ward), dan DBSCAN. |
| Hasil k-Means | 2 kelompok: Konsumsi Tinggi 603 hari dan Konsumsi Rendah 815 hari. Silhouette 0,255. |
| Hasil Hierarchical | 2 kelompok: Konsumsi Tinggi 683 hari dan Konsumsi Rendah 735 hari. |
| Hasil DBSCAN | 1 kelompok berisi 1.319 hari, ditambah 99 hari *noise* (hari tidak biasa). |
| Kesimpulan utama | Pemakaian listrik paling mudah diringkas menjadi dua tingkat (tinggi dan rendah), tetapi batas antarkelompok tidak tegas. k-Means dengan k = 2 relatif terbaik di antara k = 2 sampai 8, tetapi silhouette-nya lemah. DBSCAN berguna untuk menandai hari tidak biasa. |

<!-- DRAF AI: TULIS ULANG SENDIRI (baris "Kesimpulan utama" pada tabel di atas ditulis AI) -->

## Daftar isi

1. [Identitas](#1-identitas)
2. [Latar belakang, rumusan masalah, dan tujuan](#2-latar-belakang-rumusan-masalah-dan-tujuan)
3. [Konsep dasar](#3-konsep-dasar)
4. [Dataset](#4-dataset)
5. [Prapemrosesan langkah demi langkah](#5-prapemrosesan-langkah-demi-langkah)
6. [Struktur repo](#6-struktur-repo)
7. [Cara menjalankan](#7-cara-menjalankan)
8. [Alur workflow](#8-alur-workflow)
9. [Cara membaca screenshot, label, dan angka](#9-cara-membaca-screenshot-label-dan-angka)
10. [Glosarium angka](#10-glosarium-angka)
11. [Penjelasan per widget beserta gambar](#11-penjelasan-per-widget-beserta-gambar)
12. [Hasil ringkas dan perbandingan](#12-hasil-ringkas-dan-perbandingan)
13. [Kesimpulan](#13-kesimpulan)
14. [Keterbatasan](#14-keterbatasan)
15. [Status screenshot](#15-status-screenshot)
16. [Referensi](#16-referensi)

---

## 1. Identitas

| Item | Isi |
|---|---|
| Mata kuliah | Data Mining (CR001) |
| Dosen pengampu | Dr. Rahmat Budiarsa, S.Kom. |
| Program studi / universitas | Teknik Informatika, Fakultas Ilmu Komputer, Universitas Esa Unggul |
| Kelompok | Kelompok 1 |

---

## 2. Latar belakang, rumusan masalah, dan tujuan

Bagian ini meringkas BAB I laporan kelompok.

### 2.1 Latar belakang (ringkasan BAB I)

- Listrik adalah kebutuhan pokok rumah tangga. Setiap peralatan memakai daya dengan pola yang berbeda, sehingga pola konsumsi pun bervariasi.
- Teknologi pengukuran kini merekam data listrik dalam jumlah besar dan interval pendek. Pola di dalam data seperti ini sulit dilihat secara langsung.
- Data besar membawa kendala: skala antar-atribut berbeda, ada nilai yang hilang, dan jumlah barisnya sangat banyak.
- *Clustering* adalah teknik *data mining* untuk mengelompokkan objek berdasarkan kemiripan ciri, **tanpa label kelas**. Karena itu clustering termasuk *unsupervised learning* [1].
- Data yang dipakai adalah *Individual Household Electric Power Consumption* dari UCI [2].

### 2.2 Kita mencari apa?

Dengan bahasa sederhana: **kita ingin tahu apakah hari-hari pemakaian listrik di satu rumah bisa dikelompokkan menjadi beberapa "tipe hari"**, misalnya hari boros dan hari hemat, dan apakah ada hari yang "aneh" dibanding hari lain.

Tidak ada kunci jawaban (label). Komputer hanya diberi angka pengukuran setiap hari, lalu algoritma mengelompokkan hari yang angkanya mirip.

### 2.3 Mengapa memakai tiga metode?

BAB I menyebut bahwa ketiga algoritma punya sifat yang berbeda. Perbedaan itulah yang menjadi dasar perbandingan.

| Metode | Cara berpikir (bahasa sederhana) | Sifat penting menurut BAB I |
|---|---|---|
| k-Means [3] | Menaruh beberapa "titik pusat", lalu setiap hari masuk ke pusat terdekat | Jumlah cluster (k) harus ditentukan di awal |
| Hierarchical Clustering [4] | Menggabungkan hari yang paling mirip sedikit demi sedikit sampai membentuk pohon (dendrogram) | Struktur kelompok terlihat bertingkat |
| DBSCAN [5] | Mencari daerah yang "ramai" (padat); hari di daerah sepi ditandai sebagai *noise* | Memakai parameter kepadatan dan bisa mendeteksi noise |

Karena cara kerjanya berbeda, membandingkan ketiganya pada data yang sama memberi gambaran yang lebih utuh. Satu metode saja bisa memberi kesan yang keliru tentang struktur data. Penjelasan lengkap setiap metode ada di [bagian 3](#3-konsep-dasar).

### 2.4 Rumusan masalah (BAB I, subbab 1.2)

1. Bagaimana menyiapkan dataset agar siap dipakai untuk clustering di Orange?
2. Bagaimana k-Means, Hierarchical Clustering, dan DBSCAN diterapkan pada data ini?
3. Seperti apa ciri setiap kelompok yang terbentuk?
4. Bagaimana hasil ketiganya dibandingkan dari sisi jumlah cluster, ciri kelompok, noise, dan ukuran evaluasi internal?
5. Algoritma mana yang hasilnya paling mudah ditafsirkan dan paling cocok dengan karakter dataset?

Jawaban setiap rumusan masalah ada di [bagian 13](#13-kesimpulan).

### 2.5 Tujuan (BAB I, subbab 1.3)

1. Menyiapkan dataset (pemeriksaan data, penanganan nilai kosong, agregasi harian, seleksi atribut, normalisasi).
2. Menerapkan ketiga algoritma di Orange.
3. Menguraikan ciri setiap kelompok.
4. Membandingkan struktur cluster, jumlah kelompok, noise, dan ukuran evaluasi internal.
5. Menetapkan algoritma yang paling cocok berdasarkan hasil eksperimen.

### 2.6 Catatan koreksi untuk BAB I

> **Catatan 1 (sub-metering).** BAB I menulis bahwa atribut sub-metering **dijumlahkan** menjadi total harian. Workflow yang sebenarnya dijalankan memakai **rata-rata harian** (`Sub_metering_*_mean`). Kolom `_sum` ada di CSV tetapi diabaikan di Select Columns (lihat [gambar 03](docs/img/03_Select-Columns.png)).
>
> **Catatan 2 (nilai kosong).** Tidak ada imputasi (pengisian nilai kosong). Hari dengan `Minutes_valid` < 1296 dibuang.
>
> **Catatan 3 (alat).** BAB I menulis seluruh tahap pengolahan dijalankan dengan Orange. Faktanya, agregasi per menit menjadi harian dilakukan oleh skrip Python `scripts/convert_household.py` sebelum data dibuka di Orange.
>
> BAB I perlu diperbarui agar sesuai dengan workflow.

---

## 3. Konsep dasar

Bagian ini menjelaskan istilah yang dipakai di seluruh README, mulai dari yang paling dasar. Baca bagian ini dulu bila baru belajar clustering.

### 3.1 Apa itu clustering?

- *Clustering* adalah cara mengelompokkan data yang mirip ke dalam satu kelompok. Kelompok itu disebut *cluster*.
- Clustering tidak memakai kunci jawaban (label). Algoritma sendiri yang menemukan kelompoknya. Karena itu clustering termasuk *unsupervised learning* [1].
- Di proyek ini, satu data = satu **hari**. Setiap hari digambarkan oleh 7 angka yang disebut *fitur*, misalnya rata-rata daya dan tegangan hari itu.
- Dua hari dianggap mirip bila ketujuh angkanya berdekatan.

**Analogi.** Memilah tumpukan baju tanpa label. Kita sendiri yang menumpuk baju yang mirip, misalnya menurut warna dan bahan, tanpa ada yang memberi tahu kategori yang benar.

### 3.2 Bagaimana komputer mengukur "mirip"?

- Bayangkan setiap hari sebagai satu titik. Kalau hanya ada 2 fitur, titik-titik itu bisa digambar di bidang datar seperti peta.
- Proyek ini memakai 7 fitur, jadi titiknya berada di "ruang 7 dimensi". Ruang ini tidak bisa digambar, tetapi cara menghitung jaraknya sama.
- Ketiga metode memakai **jarak Euclidean**, yaitu jarak garis lurus antara dua titik:

```
jarak(A, B) = akar( (a1 - b1)² + (a2 - b2)² + ... + (a7 - b7)² )
```

- `a1` sampai `a7` adalah nilai ketujuh fitur pada hari A. `b1` sampai `b7` adalah nilai pada hari B.
- Makin kecil jaraknya, makin mirip kedua hari itu.
- Rumus ini menjumlahkan selisih semua fitur. Fitur yang angkanya besar bisa mendominasi jarak. Itulah alasan data distandardisasi dulu ([bagian 5](#5-prapemrosesan-langkah-demi-langkah), Langkah 4).

**Analogi.** Jarak Euclidean seperti jarak "garis lurus" antara dua kota di peta, bukan jarak yang ditempuh lewat jalan raya.

### 3.3 k-Means

**Untuk apa?** Membagi semua hari ke dalam *k* kelompok. Setiap hari masuk ke kelompok yang pusatnya paling dekat.

**Bagaimana cara kerjanya?**

1. Pilih *k* titik pusat awal. Orange memakai *KMeans++*, yaitu cara memilih pusat awal yang saling berjauhan.
2. Masukkan setiap hari ke pusat terdekat.
3. Pindahkan setiap pusat ke rata-rata semua anggotanya. Pusat ini disebut *centroid*.
4. Ulangi langkah 2 dan 3 sampai pembagian tidak berubah lagi, atau sampai batas *Maximum iterations* (500) tercapai.
5. Seluruh proses diulang 10 kali (*Re-runs*) dengan pusat awal yang berbeda. Hasil yang dipakai adalah yang jumlah kuadrat jarak setiap hari ke pusatnya paling kecil.

**Kelemahan.** Jumlah kelompok *k* harus ditentukan sebelum algoritma berjalan (BAB I). Proyek ini mengatasinya dengan mencoba k = 2 sampai 8, lalu membandingkan skor silhouette (bagian 3.4 dan 3.5).

**Mengapa dipakai?** Cara kerjanya sederhana. Hasilnya juga mudah dibaca, karena setiap kelompok punya pusat berupa nilai rata-rata.

**Analogi.** Seperti menempatkan dua tempat sampah di lapangan. Setiap orang membuang sampah ke tempat terdekat. Tempat sampah lalu digeser ke tengah kerumunan penggunanya, dan proses diulang sampai posisinya tidak berubah.

### 3.4 Silhouette: ukuran "seberapa pas" pengelompokan

**Apa itu?** *Silhouette* adalah nilai untuk setiap hari. Nilai ini menjawab satu pertanyaan: apakah hari itu lebih dekat ke teman sekelompoknya daripada ke kelompok tetangga terdekat?

**Rumusnya:**

```
s = (b - a) / max(a, b)
```

- **a** = rata-rata jarak hari itu ke semua hari lain di kelompoknya sendiri.
- **b** = rata-rata jarak hari itu ke semua hari di kelompok lain yang paling dekat.
- Nilai *s* selalu berada antara -1 dan 1. Alasannya terlihat dari rumus: selisih (b - a) tidak pernah lebih besar daripada max(a, b), karena jarak a dan b tidak pernah negatif.

| Nilai s | Artinya |
|---|---|
| Mendekati 1 | Hari itu jauh lebih dekat ke kelompoknya sendiri. Pengelompokannya pas. |
| Sekitar 0 | Hari itu sama dekatnya ke dua kelompok. Ia berada di perbatasan. |
| Negatif | Hari itu lebih dekat ke kelompok lain. Bisa jadi ia salah kelompok. |

Ada tiga "tingkat" silhouette di proyek ini:

| Tingkat | Cara menghitung | Di mana terlihat |
|---|---|---|
| Per hari | rumus di atas untuk satu hari | satu garis tipis di Silhouette Plot |
| Per cluster | rata-rata silhouette hari-hari dalam satu cluster | label seperti `C1 (0.140)` di Silhouette Plot |
| Gabungan | rata-rata silhouette semua hari | daftar *Silhouette Scores* di panel k-Means |

Skor di panel k-Means memang rata-rata silhouette seluruh hari (dicek pada kode widget k-Means Orange).

**Analogi.** Murid baru di kantin. Kalau ia jauh lebih akrab dengan teman semejanya daripada dengan meja sebelah, nilainya tinggi. Kalau sama akrabnya dengan dua meja, nilainya mendekati nol. Kalau ternyata lebih akrab dengan meja sebelah, nilainya negatif.

### 3.5 Kenapa k = 2 terpilih?

Widget k-Means mencoba k = 2 sampai 8. Untuk setiap k, Orange menghitung silhouette gabungan, lalu otomatis memilih k dengan skor tertinggi ([gambar 09](docs/img/09_k-Means.png)).

| k | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| Silhouette | **0,255** | 0,207 | 0,208 | 0,219 | 0,228 | 0,206 | 0,211 |

- k = 2 punya skor tertinggi, yaitu 0,255. Itulah sebabnya k = 2 terpilih.
- "Paling bagus" di sini artinya **paling baik di antara tujuh pilihan yang dicoba**, bukan "bagus" secara mutlak.
- Skor 0,255 masih jauh dari nilai maksimum 1. Semua skor berada di rentang 0,206 sampai 0,255, jadi tidak ada k yang jauh lebih unggul.
- Pada k = 2, cluster Konsumsi Rendah (C2) cukup rapat (0,340). Cluster Konsumsi Tinggi (C1) kurang rapat (0,140) dan memuat hari dengan silhouette negatif ([gambar 12](docs/img/12_Detail-Silhouette-Plot-k-Means.png)).

**Interpretasi.** Data tidak membentuk gumpalan yang terpisah jelas. Membagi hari menjadi "tinggi" dan "rendah" adalah potongan terbaik di antara pilihan yang dicoba, tetapi banyak hari berada di dekat perbatasan.

**Analogi.** Memotong pelangi menjadi "warna hangat" dan "warna dingin". Pembagian itu berguna, tetapi di batasnya warna berubah sedikit demi sedikit, bukan tiba-tiba.

### 3.6 Hierarchical Clustering dan metode Ward

**Untuk apa?** Melihat susunan kelompok secara bertingkat. Hasilnya berupa pohon yang disebut *dendrogram*.

**Bagaimana cara kerjanya?** (versi *agglomerative*, yaitu "dari bawah ke atas")

1. Awalnya, setiap hari adalah kelompok sendiri.
2. Dua kelompok yang paling dekat digabung.
3. Langkah 2 diulang sampai semua hari menjadi satu kelompok besar.
4. Pohon lalu "dipotong" untuk mendapatkan jumlah kelompok yang diinginkan. Proyek ini memakai *Top N* = 2, yaitu memotong pohon menjadi dua cabang teratas.

**Apa itu Ward?** *Linkage* adalah aturan untuk menentukan dua kelompok mana yang "paling dekat". Metode *Ward* menggabungkan dua kelompok yang penggabungannya paling sedikit menambah keragaman di dalam kelompok.

**Mengapa perlu widget Distances?** Hierarchical Clustering di Orange menerima **matriks jarak**, yaitu tabel jarak antara setiap pasangan hari. Matriks ini dibuat oleh widget Distances.

**Mengapa dipakai?** Dendrogram memperlihatkan seberapa jauh kelompok-kelompok terpisah, dan susunan kelompoknya terlihat bertingkat (BAB I).

**Analogi.** Seperti menyusun silsilah keluarga dari bawah. Saudara kandung digabung dulu, lalu sepupu, dan seterusnya, sampai menjadi satu keluarga besar.

### 3.7 DBSCAN

**Untuk apa?** Menemukan daerah yang padat, yaitu tempat banyak hari mirip berkumpul. Hari yang menyendiri ditandai sebagai *noise*.

Dua parameter utama:

| Parameter di Orange | Nama umum | Arti |
|---|---|---|
| Neighborhood distance | eps | Jari-jari "lingkaran tetangga". Dua hari bertetangga bila jaraknya tidak lebih dari eps. |
| Core point neighbors | minPts | Jumlah minimal hari di dalam lingkaran itu, **termasuk hari itu sendiri**, agar sebuah hari menjadi *core point*. |

Keterangan "termasuk hari itu sendiri" berasal dari dokumentasi scikit-learn. Widget DBSCAN Orange meneruskan nilai *Core point neighbors* ke parameter `min_samples` milik scikit-learn (dicek pada kode Orange).

Setiap hari mendapat satu dari tiga peran:

| Peran | Syarat | Arti sederhana |
|---|---|---|
| *Core point* | punya cukup tetangga dalam radius eps | inti keramaian |
| *Border point* | bukan core point, tetapi berada dalam radius eps dari sebuah core point | pinggir keramaian, ikut masuk cluster |
| *Noise* | bukan core point dan tidak dekat core point mana pun | menyendiri, tidak masuk cluster |

**Bagaimana cara kerjanya?**

1. Untuk setiap hari, hitung jumlah tetangga dalam radius eps.
2. Tandai hari yang tetangganya cukup sebagai core point.
3. Sambungkan core point yang saling bertetangga menjadi satu cluster.
4. Masukkan border point ke cluster milik core point tetangganya.
5. Hari sisanya menjadi noise.

**Kelebihan dan kekurangan:**

- Tidak perlu menentukan jumlah cluster di awal (BAB I).
- Bisa mendeteksi noise (BAB I).
- Pengguna harus menentukan sendiri nilai eps dan Core point neighbors (lihat [bagian 11](#11-penjelasan-per-widget-beserta-gambar), widget 22).

**Analogi.** Seperti mencari keramaian di alun-alun. Orang yang dikelilingi banyak orang dalam jarak dekat adalah pusat keramaian. Orang di pinggir keramaian ikut terhitung. Orang yang berdiri sendirian jauh dari siapa pun adalah noise.

---

## 4. Dataset

### 4.1 Identitas dataset

| Item | Isi | Sumber |
|---|---|---|
| Nama | Individual Household Electric Power Consumption | BAB I, Referensi [2] |
| Penyedia | UCI Machine Learning Repository | Referensi [2] |
| Lokasi | Satu rumah tangga di Sceaux, Prancis | BAB I |
| Periode | 2006-2010 (Desember 2006 sampai November 2010) | FAKTA (sumber: BAB I) |
| Ukuran mentah | 2.075.259 baris per menit | FAKTA |
| Baris mentah yang memuat nilai hilang | 25.979 | FAKTA |
| Setelah agregasi harian | 1.442 hari x 15 kolom | FAKTA |
| Dipakai untuk clustering | 1.418 hari | FAKTA |
| Lisensi | [ISI OLEH PENGGUNA setelah dicek di halaman dataset] | - |

### 4.2 Tujuh variabel yang dipakai sebagai fitur

*Fitur* adalah kolom yang dipakai algoritma untuk menghitung kemiripan antarhari.

Arti dan satuan variabel diambil dari dokumentasi dataset UCI dan **belum bisa dicek dari repo ini**. Karena itu setiap baris diberi tanda [VERIFIKASI di halaman UCI].

| Nama kolom di Orange | Arti (data asli per menit) | Satuan asli | Peran dalam clustering | Cara jadi harian |
|---|---|---|---|---|
| Global_active_power | Daya aktif total rumah, rata-rata per menit [VERIFIKASI di halaman UCI] | kilowatt [VERIFIKASI di halaman UCI] | Ukuran utama besar pemakaian listrik | rata-rata semua menit dalam sehari |
| Global_reactive_power | Daya reaktif total rumah, rata-rata per menit [VERIFIKASI di halaman UCI] | kilowatt [VERIFIKASI di halaman UCI] | Ciri jenis beban listrik | rata-rata harian |
| Voltage | Tegangan rata-rata per menit [VERIFIKASI di halaman UCI] | volt [VERIFIKASI di halaman UCI] | Kondisi pasokan listrik | rata-rata harian |
| Global_intensity | Intensitas arus total rata-rata per menit [VERIFIKASI di halaman UCI] | ampere [VERIFIKASI di halaman UCI] | Besar arus yang mengalir | rata-rata harian |
| Sub_metering_1_mean | Energi aktif sub-meter 1: dapur (dishwasher, oven, microwave) [VERIFIKASI di halaman UCI] | watt-hour [VERIFIKASI di halaman UCI] | Pemakaian area dapur | rata-rata harian (`_mean`) |
| Sub_metering_2_mean | Energi aktif sub-meter 2: ruang cuci (mesin cuci, pengering, kulkas, lampu) [VERIFIKASI di halaman UCI] | watt-hour [VERIFIKASI di halaman UCI] | Pemakaian area ruang cuci | rata-rata harian (`_mean`) |
| Sub_metering_3_mean | Energi aktif sub-meter 3: pemanas air listrik dan AC [VERIFIKASI di halaman UCI] | watt-hour [VERIFIKASI di halaman UCI] | Pemakaian pemanas air dan AC | rata-rata harian (`_mean`) |

Hal penting tentang nama kolom:

- Empat kolom pertama **tidak** diberi akhiran `_mean`, tetapi isinya tetap rata-rata harian. Ini terlihat di kode `scripts/convert_household.py` (`daily = g[MEAN_ONLY].mean()`).
- Karena sub-metering di-rata-rata per menit, `Sub_metering_*_mean` berarti "rata-rata energi per menit pada hari itu", bukan total energi sehari.
- Rata-rata dihitung dari menit yang ada nilainya saja. Menit kosong dilewati (perilaku bawaan pandas `mean`).

**Mengapa tujuh variabel ini?** Menurut BAB I, setiap catatan berisi sembilan atribut: tanggal, waktu, dan tujuh atribut pengukuran. Ketujuh atribut pengukuran itulah yang dipakai sebagai fitur. Tanggal tetap disimpan sebagai keterangan, tetapi tidak dijadikan atribut numerik utama (BAB I).

**Dugaan (belum diuji).** Beberapa fitur kemungkinan saling berkaitan erat. Contohnya, daya aktif kira-kira sebanding dengan tegangan dikali arus, sehingga Global_active_power dan Global_intensity cenderung naik-turun bersama. Pada [gambar 10](docs/img/10_Data-Table-k-Means.png), keduanya sama-sama mencapai nilai tertinggi pada hari yang sama (2006-12-23). Akibatnya, aspek "besar pemakaian" bisa berbobot ganda dalam jarak Euclidean. Korelasi antarfitur belum dihitung.

### 4.3 Kolom meta (ikut dibawa, tidak dipakai menghitung jarak)

*Meta* adalah kolom keterangan. Kolom ini ikut tampil di tabel, tetapi tidak dipakai algoritma.

| Kolom | Isi | Mengapa dijadikan meta |
|---|---|---|
| Date | Tanggal (format `yyyy-mm-dd`, diubah oleh skrip dari `dd/mm/yyyy`) | Penanda hari; tanggal bukan ukuran konsumsi |
| Month | Nomor bulan 1 sampai 12 (dibuat skrip dari Date) | Untuk melihat sebaran kelompok per bulan setelah clustering |
| Minutes_valid | Jumlah menit yang punya nilai pada hari itu | Dipakai sebagai filter kualitas data (ambang 1296), bukan ciri konsumsi |

### 4.4 Kolom yang diabaikan

| Kolom | Isi | Alasan teknis diabaikan |
|---|---|---|
| Sub_metering_1_sum, Sub_metering_2_sum, Sub_metering_3_sum | Total energi sub-meter per hari | Workflow memakai versi `_mean`. Memakai keduanya berarti informasi yang sama dihitung dua kali. Total juga mengecil bila ada menit yang kosong |
| Minutes_total | Jumlah baris menit yang tercatat pada hari itu | Kolom pemeriksaan kualitas data, bukan ciri konsumsi |
| Missing_pct | Persen menit kosong pada hari itu | Kolom pemeriksaan kualitas data, bukan ciri konsumsi |

Pembagian 7 fitur, 3 meta, dan 5 diabaikan terlihat di [gambar 03](docs/img/03_Select-Columns.png). Isi lengkap file data dijelaskan di [`data/processed/README.md`](data/processed/README.md).

---

## 5. Prapemrosesan langkah demi langkah

*Prapemrosesan* adalah tahap merapikan data sebelum dianalisis.

```
2.075.259 baris per menit   (data mentah UCI)
        |  [Langkah 1] skrip Python: ringkas per hari (rata-rata)
        v
1.442 hari x 15 kolom       (household_power_daily.csv)
        |  [Langkah 2] Select Rows: Minutes_valid is at least 1296
        v
1.418 hari dipakai, 24 hari dibuang
        |  [Langkah 3] Select Columns: 7 fitur, 3 meta, 5 diabaikan
        v
        |  [Langkah 4] Preprocess: Standardize (mu = 0, sigma^2 = 1)
        v
1.418 hari x 7 fitur dalam z-score  ->  k-Means, Hierarchical, DBSCAN
```

### Langkah 1 - Agregasi harian (skrip Python)

- **Apa:** setiap 1.440 menit dalam sehari diringkas menjadi satu baris.
- **Bagaimana:** fitur diringkas dengan rata-rata. Skrip juga mencatat `Minutes_total`, `Minutes_valid`, dan `Missing_pct` (lihat [`scripts/README.md`](scripts/README.md)).
- **Mengapa:** jumlah baris turun drastis, tetapi gambaran konsumsi tiap hari tetap ada (alasan dari BAB I). Unit yang dikelompokkan menjadi "hari".
- **Hasil (Fakta):** 2.075.259 baris menjadi 1.442 hari x 15 kolom.

### Langkah 2 - Membuang hari dengan data kurang lengkap

- **Apa:** widget Select Rows menyaring hari dengan syarat `Minutes_valid is at least 1296`.
- **Mengapa 1296:** 1296 adalah 90% dari 1440 menit. Hari yang terlalu banyak menit kosongnya memberi rata-rata yang kurang mewakili hari itu.
- **Hasil (Fakta):** 1.418 hari dipakai, 24 hari dibuang (footer `1418 | 24 | 1442` di [gambar 02](docs/img/02_Select-Rows-Minutes_valid.png)).
- Tidak ada imputasi. Setelah langkah ini, data tidak memiliki nilai kosong ("1418 instances (no missing data)" di [gambar 04](docs/img/04_Data-Table-Bersih.png)).
- Pemeriksaan silang ([gambar 05](docs/img/05_Column-Statistics-Data-Bersih.png)): nilai Min. `Minutes_valid` setelah filter adalah 1310, yaitu di atas ambang 1296.

### Langkah 3 - Memilih kolom

- **Apa:** widget Select Columns membagi 15 kolom menjadi 7 fitur, 3 meta, dan 5 diabaikan (lihat bagian 4.2 sampai 4.4).
- **Mengapa:** hanya ukuran konsumsi yang boleh ikut menentukan kemiripan antarhari.

### Langkah 4 - Standardisasi (z-score)

- **Apa:** widget Preprocess memakai *Normalize Features: Standardize to μ=0, σ²=1* ([gambar 07](docs/img/07_Preprocess.png)).
- **Bagaimana:** setiap nilai diubah dengan rumus `z = (nilai - rata-rata kolom) / simpangan baku kolom`.
- **Mengapa:** ketiga algoritma mengukur jarak Euclidean, dan kolom dengan angka besar akan "menang" dalam perhitungan jarak. Contoh dari [gambar 05](docs/img/05_Column-Statistics-Data-Bersih.png): Voltage bernilai antara 231,0882 dan 247,4350, sedangkan Global_reactive_power antara 0,0578 dan 0,2902. Tanpa standardisasi, selisih tegangan akan menenggelamkan selisih daya reaktif. Setelah standardisasi, semua kolom memakai "penggaris" yang sama.
- **Hasil (Fakta):** mean semua fitur menjadi 0,00 ([gambar 08](docs/img/08_Column-Statistics-Preprocessing.png)). Kolom meta (Month, Minutes_valid) tidak ikut distandardisasi.

**Cara membaca z-score:**

| Nilai z | Artinya |
|---|---|
| 0 | Sama dengan rata-rata kolom itu |
| +1 | Satu simpangan baku **di atas** rata-rata |
| -1 | Satu simpangan baku **di bawah** rata-rata |
| +2 atau lebih | Jauh di atas rata-rata (jarang terjadi) |

*Simpangan baku* adalah ukuran seberapa jauh nilai-nilai biasanya menyebar dari rata-ratanya.

Contoh nyata: pada 2006-12-23, Global_active_power bernilai 3,3149 dalam skala asli ([gambar 04](docs/img/04_Data-Table-Bersih.png), baris 7). Setelah standardisasi, nilainya 5,337602 ([gambar 10](docs/img/10_Data-Table-k-Means.png), baris 7). Artinya, hari itu berada 5,337602 simpangan baku di atas rata-rata harian (rata-rata asli 1,091300). Nilai ini adalah maksimum kolom tersebut ([gambar 08](docs/img/08_Column-Statistics-Preprocessing.png)).

**Analogi.** Standardisasi seperti mengubah nilai ujian dari beberapa mata kuliah menjadi "berapa jauh dari rata-rata kelas, diukur dengan sebaran nilai kelas itu". Nilai yang sama tingginya di ujian yang sulit bisa lebih istimewa daripada di ujian yang mudah.

Catatan teknis:

- Blok *Impute Missing Values* juga ada di Preprocess, tetapi tidak berpengaruh karena data sudah tanpa nilai kosong setelah Select Rows.
- Kolom *Dispersion* di Column Statistics tampil `∞` setelah standardisasi. Itu normal dan tidak dipakai (penjelasan di [bagian 10](#10-glosarium-angka)).

---

## 6. Struktur repo

```
README.md                      panduan ini
CLAUDE.md                      aturan kerja Claude Code di repo ini
data/raw/                      data mentah .txt (diabaikan git)
data/processed/                household_power_daily.csv dan .tab hasil widget Save Data (+ README.md)
scripts/convert_household.py   TXT per menit -> CSV harian (+ scripts/README.md)
workflow/*.ows                 workflow Orange
docs/laporan/                  PDF laporan kelompok
docs/img/                      screenshot per widget
docs/widgets/                  dokumentasi per widget (belum dibuat)
docs/FAKTA_HASIL.md            sumber tunggal angka terverifikasi
docs/DAFTAR_SCREENSHOT.md      peta widget -> screenshot beserta statusnya
```

Penjelasan rinci tiap folder:

- [`data/processed/README.md`](data/processed/README.md): beda file `.csv` dan `.tab`, isi setiap kolom, dan file mana yang dibuka di Orange.
- [`scripts/README.md`](scripts/README.md): cara kerja `convert_household.py` langkah demi langkah.

---

## 7. Cara menjalankan

### 7.1 Konversi data mentah menjadi CSV harian

Argumen di bawah disalin dari `python scripts/convert_household.py --help`:

```
usage: convert_household.py [-h] [--skip-minute] input

positional arguments:
  input          Path file household_power_consumption.txt

options:
  -h, --help     show this help message and exit
  --skip-minute  Jangan tulis CSV per menit
```

Contoh pemakaian:

```
python scripts/convert_household.py "<path ke household_power_consumption.txt>" --skip-minute
```

Hal yang perlu diketahui (dari kode skrip):

- Skrip memerlukan `pandas` (`pip install pandas`).
- Hasil ditulis di **folder yang sama dengan file input**. Dengan `--skip-minute`, hanya `household_power_daily.csv` yang dibuat.
- Salin `household_power_daily.csv` ke `data/processed/` bila file input berada di tempat lain.
- Penjelasan langkah demi langkah ada di [`scripts/README.md`](scripts/README.md).

### 7.2 Membuka workflow di Orange

1. Pasang Orange Data Mining. Versi yang dipakai: [ISI OLEH PENGGUNA].
2. Buka `workflow/ANALISIS_POLA_KONSUMSI_ENERGI_LISTRIK_RUMAH_TANGGA.ows`.
3. Pada widget **File**, arahkan sumber data ke `data/processed/household_power_daily.csv`.
4. Cek footer widget **Select Rows Minutes_valid**. Hasil yang benar adalah `1418 | 24 | 1442`.
5. Buka widget **DBSCAN**. Ketik `1,58` di kotak *Neighborhood distance*, lalu tekan Enter.
6. Cek footer widget **Select Rows DBSCAN Noise**. Hasil yang benar adalah `1319 | 99 | 1418`.

> **Mengapa langkah 5 wajib?** Widget DBSCAN mengisi ulang kotak *Neighborhood distance* secara otomatis setiap kali menerima data, misalnya saat workflow dibuka. Nilai otomatis itu diambil dari grafik k-distance yang digambar dari sampel acak (dicek pada kode widget DBSCAN Orange, `owdbscan.py`). Nilai eps yang tersimpan di file workflow saat ini juga bukan 1,58.
> Karena itu, 1,58 harus diketik ulang **setiap kali** workflow dibuka.
> Jangan menggeser garis hitam di grafik DBSCAN, karena tindakan itu juga mengubah eps.

---

## 8. Alur workflow

![Seluruh workflow di canvas Orange](docs/img/00_workflow.png)

*Gambar: `docs/img/00_workflow.png`. Seluruh canvas dengan 29 widget.*

**Cara membaca canvas:**

1. Setiap lingkaran adalah satu widget. Nama di bawahnya adalah nama widget di canvas.
2. Garis lengkung menunjukkan aliran data, dari kiri ke kanan.
3. Tulisan di atas garis adalah nama saluran, misalnya `Matching Data → Data` (keluaran *Matching Data* masuk ke masukan *Data*).
4. Tanda segitiga kuning di atas **Distributions DBSCAN Cluster** adalah peringatan bahwa baris dengan nilai kosong (hari noise) diabaikan. Peringatan yang sama terlihat di [gambar 24](docs/img/24_Distributions-DBSCAN-Cluster.png).

Gambaran besar (disederhanakan):

```mermaid
flowchart TD
    A["File<br/>1.442 hari x 15 kolom"] --> B["Select Rows Minutes_valid<br/>lolos 1.418, dibuang 24"]
    B --> C["Select Columns<br/>7 fitur + 3 meta"]
    C --> S["Save Data<br/>household_power_daily.tab"]
    C --> D["Preprocess<br/>Standardize z-score"]
    D --> K["k-Means<br/>k = 2"]
    D --> DI["Distances<br/>Euclidean"]
    DI --> H["Hierarchical Clustering<br/>Ward, Top N = 2"]
    D --> DB["DBSCAN<br/>eps 1,58 dan core 14"]
    K --> K2["Konsumsi Tinggi 603 hari<br/>Konsumsi Rendah 815 hari"]
    H --> H2["Konsumsi Rendah 735 hari<br/>Konsumsi Tinggi 683 hari"]
    DB --> DB2["Hari Normal 1.319 hari<br/>Noise 99 hari"]
```

Sambungan lengkap di bawah diambil dari file `workflow/*.ows`. Tulisan dalam kurung adalah nama saluran keluaran.

### 8.1 Persiapan data

| Dari (output) | Ke |
|---|---|
| File (Data) | Select Rows Minutes_valid |
| Select Rows Minutes_valid (Matching Data) | Select Columns |
| Select Columns (Data) | Data Table (Bersih), Column Statistics Data Bersih, Preprocess, Save Data |
| Preprocess (Preprocessed Data) | Column Statistics Preprocessing, k-Means, Distances, DBSCAN |

### 8.2 Cabang k-Means

| Dari | Ke |
|---|---|
| k-Means (Data) | Data Table k-Means, Silhouette Plot k-Means, Box Plot k-Means, Edit Domain k-Means |
| Edit Domain k-Means (Data) | Distributions k-Means |

### 8.3 Cabang Hierarchical Clustering

| Dari | Ke |
|---|---|
| Preprocess (Preprocessed Data) | Distances |
| Distances (Distances) | Hierarchical Clustering |
| Hierarchical Clustering (Selected Data) | Data Table Hierarchical, Box Plot Hierarchical, Silhouette Plot Hierarchical, Edit Domain Hierarchical |
| Edit Domain Hierarchical (Data) | Distributions Hierarchical |

### 8.4 Cabang DBSCAN

| Dari | Ke |
|---|---|
| DBSCAN (Data) | Data Table DBSCAN, Distributions DBSCAN Cluster, Select Rows DBSCAN Noise |
| Select Rows DBSCAN Noise (Unmatched Data) | Data Table DBSCAN Noise, Column Statistics DBSCAN Noise, Edit Domain DBSCAN Noise |
| Edit Domain DBSCAN Noise (Data) | Distributions DBSCAN Noise |

Select Rows DBSCAN Noise memakai syarat `Cluster is defined`. Hari yang **punya** cluster keluar lewat *Matching Data*. Hari noise (cluster kosong) keluar lewat *Unmatched Data*. Karena itu semua widget "Noise" disambungkan ke *Unmatched Data*.

---

## 9. Cara membaca screenshot, label, dan angka

### 9.1 Bagian-bagian jendela widget

| Bagian | Letak | Isi |
|---|---|---|
| Judul jendela | paling atas | nama widget di canvas, misalnya "k-Means - Orange" |
| Panel pengaturan | kiri | parameter yang dipilih |
| Area hasil | kanan atau tengah | tabel, grafik, atau daftar hasil |
| Footer | paling bawah | jumlah data yang masuk dan keluar |

### 9.2 Membaca footer

- Ikon panah masuk diikuti jumlah data yang **diterima** widget.
- Ikon panah keluar diikuti jumlah data yang **dikirim** widget.
- Bila widget punya beberapa keluaran, angkanya dipisah tanda `|` sesuai urutan keluaran.
- Tanda `-` berarti keluaran itu kosong.

| Widget | Footer keluar | Urutan keluaran | Artinya |
|---|---|---|---|
| Select Rows Minutes_valid ([gambar 02](docs/img/02_Select-Rows-Minutes_valid.png)) | `1418 \| 24 \| 1442` | Matching Data \| Unmatched Data \| Data | 1.418 hari lolos, 24 tidak lolos, 1.442 semua |
| k-Means ([gambar 09](docs/img/09_k-Means.png)) | `1418 \| 2` | Data \| Centroids | 1.418 hari berlabel cluster, 2 pusat cluster |
| Distances ([gambar 15](docs/img/15_Distances.png)) | `1418×1418` | Distances | tabel jarak antara setiap pasangan hari |
| Hierarchical Clustering ([gambar 16](docs/img/16_Hierarchical-Clustering.png)) | `1418 \| 1418` | Selected Data \| Data | semua hari ada di salah satu dari dua cabang terpilih |
| Select Rows DBSCAN Noise ([gambar 25](docs/img/25_Select-Rows-DBSCAN-Noise.png)) | `1319 \| 99 \| 1418` | Matching Data \| Unmatched Data \| Data | 1.319 hari punya cluster, 99 noise, 1.418 semua |

Urutan keluaran setiap widget dicek pada kode widget Orange.

### 9.3 Ikon tipe kolom

| Ikon | Tipe | Contoh |
|---|---|---|
| **N** (merah) | numerik (angka) | Voltage, Minutes_valid |
| **C** (hijau) | kategori | Cluster, DBSCAN Core, Month setelah Edit Domain |
| **T** (biru) | waktu | Date |

### 9.4 Kolom meta di Data Table

Di widget Data Table, kolom meta tampil dengan **latar berwarna krem** (misalnya Date, Month, Minutes_valid, Cluster). Kolom fitur berlatar putih.

### 9.5 Format angka

- Kotak isian Orange memakai format angka Indonesia: koma untuk desimal, titik untuk ribuan. Contoh: `1,58` dan `1.296,000000` (= 1296).
- Tabel dan grafik Orange memakai titik untuk desimal. Contoh: `0.255`.
- README ini menulis desimal dengan koma (0,255).

### 9.6 C1 dan C2 hanyalah nama urutan

Orange memberi nama cluster secara otomatis: C1, C2, dan seterusnya. Nama ini **tidak punya arti**. C1 tidak berarti "lebih penting" atau "lebih tinggi".

Karena itu, setiap kali menyebut cluster, sebutkan **artinya** (misalnya "Konsumsi Tinggi"), bukan hanya "C1".

### 9.7 Tabel label akhir per metode

| Metode | Label dari algoritma | Label kita | Ukuran (hari) | Bukti |
|---|---|---|---|---|
| k-Means | C1 | **Konsumsi Tinggi** | 603 (42,52%) | Rata-rata Global_active_power C1 = 0,853505 (z), di atas nol ([gambar 11](docs/img/11_Box-Plot-k-Means.png)) |
| k-Means | C2 | **Konsumsi Rendah** | 815 (57,48%) | Rata-rata Global_active_power C2 = -0,631489 (z), di bawah nol ([gambar 11](docs/img/11_Box-Plot-k-Means.png)) |
| Hierarchical (Ward) | C1 | **Konsumsi Rendah** | 735 (51,83%) | Rata-rata Global_active_power C1 = -0,640621 (z) ([gambar 18](docs/img/18_Box-Plot-Hierarchical.png)) |
| Hierarchical (Ward) | C2 | **Konsumsi Tinggi** | 683 (48,17%) | Rata-rata Global_active_power C2 = 0,689394 (z) ([gambar 18](docs/img/18_Box-Plot-Hierarchical.png)) |
| DBSCAN | C1 | **Hari Normal** | 1.319 (93,02%) | Distributions DBSCAN Cluster ([gambar 24](docs/img/24_Distributions-DBSCAN-Cluster.png)) |
| DBSCAN | `?` (noise) | **Hari Anomali** | 99 (6,98%) | Footer `1319 \| 99 \| 1418` ([gambar 25](docs/img/25_Select-Rows-DBSCAN-Noise.png)) |

> **PERHATIAN: arti C1/C2 berlawanan antara k-Means dan Hierarchical.**
> Pada k-Means, **C1 = Konsumsi Tinggi**. Pada Hierarchical (Ward), **C1 = Konsumsi Rendah** dan **C2 = Konsumsi Tinggi**.
> Jangan membandingkan "C1 k-Means" dengan "C1 Hierarchical" seolah-olah sama.

> **"Hari Anomali" pada DBSCAN berarti hari berkepadatan rendah**, yaitu hari yang tidak punya cukup tetangga mirip. Hari seperti ini bisa ekstrem pada fitur mana pun, termasuk tegangan sangat rendah. "Anomali" **tidak sama** dengan "konsumsi tinggi", dan penyebabnya tidak bisa dibuktikan dari data ini.

Rata-rata Global_active_power di atas tercatat di `FAKTA_HASIL.md` dan terbaca pada anotasi Box Plot ([gambar 11](docs/img/11_Box-Plot-k-Means.png) dan [gambar 18](docs/img/18_Box-Plot-Hierarchical.png)).

### 9.8 Kolom "DBSCAN Core"

Widget DBSCAN menambah dua kolom meta: `Cluster` dan `DBSCAN Core` ([gambar 23](docs/img/23_Data-Table-DBSCAN.png)). Kombinasi keduanya menunjukkan peran setiap hari.

| Cluster | DBSCAN Core | Peran | Contoh di gambar 23 |
|---|---|---|---|
| C1 | 1 | *Core point* (inti daerah padat) | 2006-12-18 |
| C1 | 0 | *Border point* (pinggir, ikut masuk cluster) | 2006-12-19 |
| `?` | 0 | *Noise* (tidak masuk cluster) | 2006-12-17 |

Jumlah core point dan border point tidak dihitung dalam proyek ini (lihat [bagian 14](#14-keterbatasan)).

Tanda `?` adalah cara Orange menampilkan nilai kosong. Kode widget DBSCAN memberi nilai kosong pada kolom Cluster untuk setiap hari noise. Data sebelum DBSCAN tidak punya nilai kosong ([gambar 04](docs/img/04_Data-Table-Bersih.png)). Jadi keterangan "1.4 % missing data" di [gambar 23](docs/img/23_Data-Table-DBSCAN.png) berasal dari kolom Cluster hari noise, bukan dari data pengukuran.

---

## 10. Glosarium angka

"Angka ini untuk apa?" Penjelasan singkat setiap jenis angka di proyek ini.

| Angka | Artinya | Di mana terlihat | Nilai di proyek ini |
|---|---|---|---|
| **Silhouette per k** | Rata-rata silhouette semua hari untuk satu nilai k. Dipakai untuk memilih k | Panel k-Means ([gambar 09](docs/img/09_k-Means.png)) | k = 2 sampai 8: 0,255; 0,207; 0,208; 0,219; 0,228; 0,206; 0,211 |
| **Silhouette per cluster** | Rata-rata silhouette hari-hari dalam satu cluster | Label di samping batang Silhouette Plot | k-Means: C1 0,140, C2 0,340. Hierarchical: C1 0,228, C2 0,160 |
| **Silhouette gabungan** | Rata-rata silhouette semua hari | Panel k-Means | k-Means 0,255. Hierarchical sekitar 0,195 (**hitungan manual**, bukan keluaran widget) |
| **z-score** | Jarak sebuah nilai dari rata-rata, dalam satuan simpangan baku (bagian 5) | Semua tabel setelah Preprocess | contoh: Global_active_power maksimum 5,337602 |
| **Angka setelah ±** | Simpangan baku: seberapa menyebar nilai di sekitar rata-rata | Anotasi Box Plot | contoh: C1 k-Means 0,853505 ± 0,76536 |
| **Kuartil 1, median, kuartil 3** | Nilai pada posisi 25%, 50%, dan 75% setelah data diurutkan | Tiga angka di bawah kotak Box Plot | contoh: median Global_active_power C1 k-Means 0,681482 |
| **"in group" dan "overall"** | Di tooltip Distributions: *in group* = persentase di dalam batang yang ditunjuk; *overall* = persentase dari seluruh data | Tooltip Distributions ([gambar 14](docs/img/14_Distributions-k-Means-C1.png)) | C1 k-Means: in group 100,00%, overall 42,52% |
| **Dispersion** | Koefisien variasi = simpangan baku ÷ rata-rata (dicek pada kode Column Statistics Orange) | Column Statistics | tampil `∞` setelah standardisasi karena rata-ratanya 0 |
| **eps (Neighborhood distance)** | Jari-jari lingkaran tetangga di DBSCAN | Panel DBSCAN ([gambar 22](docs/img/22_DBSCAN.png)) | 1,58 (diketik di kotak) |
| **Core point neighbors** | Jumlah minimal hari di dalam radius eps, termasuk hari itu sendiri, agar menjadi core point | Panel DBSCAN | 14 |
| **Minutes_valid** | Jumlah menit yang punya nilai dalam sehari (maksimal 1440) | Data Table, Column Statistics | rata-rata 1439,69 setelah filter ([gambar 05](docs/img/05_Column-Statistics-Data-Bersih.png)) |
| **Ambang 1296** | Batas minimal Minutes_valid; 90% dari 1440 menit | Select Rows ([gambar 02](docs/img/02_Select-Rows-Minutes_valid.png)) | 24 hari dibuang |
| **Noise** | Hari yang tidak masuk cluster mana pun di DBSCAN (Cluster = `?`) | Select Rows DBSCAN Noise, Unmatched Data | 99 hari (6,98%) |
| **DBSCAN Core** | 1 = core point; 0 = border point atau noise | Data Table DBSCAN ([gambar 23](docs/img/23_Data-Table-DBSCAN.png)) | lihat bagian 9.8 |

**Ambang interpretasi silhouette.** `FAKTA_HASIL.md` mencatat aturan umum: skor <= 0,25 berarti tidak ada struktur berarti, dan 0,26 sampai 0,50 berarti struktur lemah.

Angka yang **tidak dipakai**, beserta alasannya:

| Angka | Alasan tidak dipakai |
|---|---|
| Kolom meta `Silhouette` di Data Table k-Means ([gambar 10](docs/img/10_Data-Table-k-Means.png)) | Kode widget k-Means Orange 3.40.0 mengubah silhouette setiap hari dengan rumus `arctan(s)/π + 0,5`. Akibatnya, nilai 0,5 di kolom ini setara silhouette 0. Angkanya tidak sama dengan skor di Silhouette Plot. *(Rumus dan konstanta 0,5 dibaca dari kode sumber, belum diverifikasi lewat dokumentasi resmi.)* |
| Uji-t dan p-value di Box Plot ("Student's t ... p=0.000") | Bersifat melingkar. Cluster dibentuk dari fitur yang sama, jadi perbedaannya pasti tampak "signifikan" |
| Angka di dekat garis grafik DBSCAN | Grafik digambar dari sampel acak, sehingga angkanya berubah setiap kali grafik dihitung ulang (bagian 11, widget 22) |
| Rata-rata Month pada noise (5,68) | Bulan adalah kategori. Rata-rata nomor bulan tidak bermakna |
| Dispersion `∞` setelah standardisasi | Hasil pembagian dengan rata-rata 0 |

---

## 11. Penjelasan per widget beserta gambar

Setiap widget dijelaskan dengan pola yang sama:

- **Untuk apa:** fungsi widget di proyek ini.
- **Cara membaca gambar:** nomor menunjuk bagian jendela.
- **Artinya:** apa yang kita pelajari dari gambar itu.

Alamat file gambar ditulis di bawah setiap gambar. Dokumentasi yang lebih rinci akan ditaruh di `docs/widgets/NN_nama.md` (belum dibuat).

### 11.1 Persiapan data

#### 01 - File

- **Untuk apa:** membuka file data dan mengirimkannya ke widget berikutnya.
- **Pengaturan:** sumber data `data/processed/household_power_daily.csv`.
- **Yang seharusnya terlihat (Fakta):** 1442 instances, 15 features.
- **Gambar:** belum tersedia. File `docs/img/01_file.png` ternyata identik dengan gambar canvas `00_workflow.png` (lihat [bagian 15](#15-status-screenshot)).

#### 02 - Select Rows Minutes_valid

![Select Rows Minutes_valid](docs/img/02_Select-Rows-Minutes_valid.png)

*Gambar: `docs/img/02_Select-Rows-Minutes_valid.png`*

- **Untuk apa:** menyaring hari. Hanya hari dengan data cukup lengkap yang diteruskan.
- **Cara membaca gambar:**
  1. Baris *Conditions*: `Minutes_valid` - `is at least` - `1.296,000000`. Kotak angka memakai format Indonesia, jadi nilainya 1296.
  2. Dua kotak centang di kiri bawah tidak dicentang, jadi tidak ada kolom atau kategori yang dibuang.
  3. Footer: masuk `1442`; keluar `1418 | 24 | 1442` (lolos | tidak lolos | semua).
- **Artinya:** 1.418 hari dipakai dan 24 hari dibuang. Hanya *Matching Data* yang diteruskan ke Select Columns.

**Analogi.** Seperti dosen yang hanya menilai mahasiswa dengan kehadiran minimal 90%.

#### 03 - Select Columns

![Select Columns](docs/img/03_Select-Columns.png)

*Gambar: `docs/img/03_Select-Columns.png`*

- **Untuk apa:** menentukan peran setiap kolom.
- **Cara membaca gambar:**
  1. Kotak kiri *Ignored (5)*: kolom yang tidak dipakai.
  2. Kotak kanan atas *Features (7)*: kolom yang dipakai untuk menghitung jarak.
  3. Kotak *Target* kosong, karena proyek ini tidak memakai label.
  4. Kotak *Metas (3)*: kolom keterangan.
- **Artinya:** hanya tujuh ukuran konsumsi yang menentukan kemiripan antarhari (bagian 4.2 sampai 4.4).

#### 04 - Data Table (Bersih)

![Data Table Bersih](docs/img/04_Data-Table-Bersih.png)

*Gambar: `docs/img/04_Data-Table-Bersih.png`*

- **Untuk apa:** melihat isi data baris demi baris.
- **Cara membaca gambar:**
  1. Panel *Info* (kiri atas): "1418 instances (no missing data)", "7 features", "No target variable", "3 meta attributes".
  2. Kolom berlatar krem (Date, Month, Minutes_valid) adalah meta.
  3. Kolom lain adalah fitur, masih dalam satuan asli.
- **Artinya:** filter berhasil dan tidak ada nilai kosong. Data belum distandardisasi.

#### 05 - Column Statistics Data Bersih

![Column Statistics Data Bersih](docs/img/05_Column-Statistics-Data-Bersih.png)

*Gambar: `docs/img/05_Column-Statistics-Data-Bersih.png`*

- **Untuk apa:** melihat ringkasan statistik setiap kolom sebelum standardisasi.
- **Cara membaca gambar:** setiap baris adalah satu kolom data. Arti kolom tabelnya:

| Kolom tabel | Arti |
|---|---|
| Distribution | histogram kecil: bentuk sebaran nilai |
| Mean | rata-rata |
| Mode | nilai yang paling sering muncul |
| Median | nilai tengah setelah data diurutkan |
| Dispersion | koefisien variasi (simpangan baku ÷ rata-rata) |
| Min. / Max. | nilai terkecil / terbesar |
| Missing | jumlah sel kosong |

- **Yang terlihat (skala asli):** mean Global_reactive_power 0,123682; Global_active_power 1,091300; Voltage 240,840842; Sub_metering_1_mean 1,121068; Global_intensity 4,626390; Sub_metering_2_mean 1,297055; Sub_metering_3_mean 6,459913. Semua kolom Missing bernilai 0 (0 %). Mode Sub_metering_1_mean dan Sub_metering_2_mean adalah 0,00.
- **Artinya:** rentang angka antarfitur sangat berbeda. Inilah alasan standardisasi di widget berikutnya.

#### 06 - Save Data

- **Untuk apa:** menyimpan data hasil Select Columns ke file `data/processed/household_power_daily.tab` (lihat [`data/processed/README.md`](data/processed/README.md)).
- **Gambar:** `docs/img/06_Save-Data.png` belum memenuhi syarat karena nama file tersimpan tidak terlihat (lihat [bagian 15](#15-status-screenshot)).

#### 07 - Preprocess

![Preprocess](docs/img/07_Preprocess.png)

*Gambar: `docs/img/07_Preprocess.png`*

- **Untuk apa:** menyamakan skala semua fitur.
- **Cara membaca gambar:**
  1. Daftar kiri berisi jenis prapemrosesan yang tersedia.
  2. Kotak kanan *Normalize Features*: pilihan aktif "Standardize to μ=0, σ²=1".
  3. Kotak *Impute Missing Values*: pilihan "Average/Most frequent". Blok ini tidak berpengaruh karena data tidak punya nilai kosong.
  4. Footer: masuk 1418, keluar 1418. Jumlah hari tetap; hanya nilainya yang diubah.
- **Artinya:** lihat [bagian 5](#5-prapemrosesan-langkah-demi-langkah), Langkah 4.

#### 08 - Column Statistics Preprocessing

![Column Statistics Preprocessing](docs/img/08_Column-Statistics-Preprocessing.png)

*Gambar: `docs/img/08_Column-Statistics-Preprocessing.png`*

- **Untuk apa:** memastikan standardisasi berhasil.
- **Cara membaca gambar:**
  1. Kolom *Mean* semua fitur bernilai 0,00. Standardisasi berhasil.
  2. Kolom *Dispersion* bernilai `∞`. Dispersion adalah simpangan baku ÷ rata-rata, dan rata-ratanya 0. Ini normal dan tidak dipakai.
  3. Kolom *Min.* dan *Max.* sekarang dalam z-score. Nilai ekstremnya: Global_active_power max 5,337602; Voltage min -4,800452; Sub_metering_1_mean max 6,013858; Global_reactive_power max 4,89442; Global_intensity max 5,452092; Sub_metering_2_mean max 4,888140; Sub_metering_3_mean max 3,924569.
  4. Baris Month (6,45) dan Minutes_valid (1439,69) sama dengan gambar 05, karena kolom meta tidak ikut distandardisasi.
- **Artinya:** semua fitur kini memakai "penggaris" yang sama.

### 11.2 Cabang k-Means

#### 09 - k-Means

![k-Means](docs/img/09_k-Means.png)

*Gambar: `docs/img/09_k-Means.png`*

- **Untuk apa:** membagi 1.418 hari ke dalam k kelompok dan mencari k terbaik (konsep di bagian 3.3 sampai 3.5).

| Parameter | Nilai |
|---|---|
| Number of Clusters | From 2 to 8 |
| Normalize columns | OFF (data sudah distandardisasi di Preprocess) |
| Initialization | KMeans++ |
| Re-runs | 10 |
| Maximum iterations | 500 |

- **Cara membaca gambar:**
  1. *Number of Clusters*: pilihan "From 2 to 8" aktif, jadi Orange mencoba tujuh nilai k. Kotak "Fixed" tidak aktif.
  2. Daftar *Silhouette Scores* (kanan): angka kiri = k, angka kanan = silhouette gabungan.
  3. Garis biru muda di bawah setiap skor adalah batang yang panjangnya mengikuti besar skor (digambar oleh Orange).
  4. Baris k = 2 (`0.255`) disorot biru. Artinya baris itu dipilih otomatis karena skornya tertinggi.
  5. Footer: keluar `1418 | 2` = 1.418 hari berlabel cluster | 2 centroid.
- **Artinya:** k = 2 dipakai. Penjelasan lengkap ada di bagian 3.5 "Kenapa k = 2 terpilih?".

#### 10 - Data Table k-Means

![Data Table k-Means](docs/img/10_Data-Table-k-Means.png)

*Gambar: `docs/img/10_Data-Table-k-Means.png`*

- **Untuk apa:** melihat label cluster setiap hari.
- **Cara membaca gambar:**
  1. *Info*: "1418 instances (no missing data)", "5 meta attributes".
  2. Dua kolom meta baru dari k-Means: `Cluster` (C1 atau C2) dan `Silhouette`.
  3. Tabel diurutkan menurut kolom Cluster (ada tanda panah di judul kolom). Itu sebabnya nomor baris melompat: hari C1 tampil lebih dulu.
  4. Nilai fitur sudah dalam z-score. Contoh: baris 7 (2006-12-23) bernilai Global_active_power 5,337602.
- **Penting:** kolom `Silhouette` di tabel ini **tidak dipakai**. Angkanya adalah silhouette yang sudah diubah skalanya (lihat [bagian 10](#10-glosarium-angka)).

#### 11 - Box Plot k-Means

![Box Plot k-Means](docs/img/11_Box-Plot-k-Means.png)

*Gambar: `docs/img/11_Box-Plot-k-Means.png`*

- **Untuk apa:** membandingkan sebaran satu fitur antar-cluster.
- **Pengaturan:** Variable = Global_active_power; Subgroups = Cluster; Display = Annotate dan Compare means.
- **Cara membaca gambar** (arti setiap garis dicek pada kode widget Box Plot Orange):

| Bagian grafik | Arti |
|---|---|
| Angka di atas kotak, misalnya `C1: 0.853505 ± 0.76536` | rata-rata ± simpangan baku |
| Kotak biru | 50% hari yang berada di tengah, dari kuartil 1 sampai kuartil 3 |
| Tiga angka di bawah kotak | kuartil 1, median, kuartil 3 |
| Garis kuning di dalam kotak | median |
| Garis biru tua pendek yang tegak | rata-rata |
| Garis biru tua mendatar | rentang dari (rata-rata - simpangan baku) sampai (rata-rata + simpangan baku) |
| Garis titik-titik | rentang dari nilai terkecil sampai nilai terbesar |

- **Yang terlihat:** rata-rata C1 = 0,853505 dan C2 = -0,631489. Median C1 = 0,681482.
- **Artinya:** hari C1 rata-rata berada di atas rata-rata keseluruhan (nol), sedangkan hari C2 di bawahnya. Karena itu C1 = **Konsumsi Tinggi** dan C2 = **Konsumsi Rendah**.
- Baris "Student's t ... (p=0.000 ...)" di bawah grafik tidak dipakai sebagai bukti ([bagian 10](#10-glosarium-angka)).

#### 12 - Silhouette Plot k-Means

![Silhouette Plot k-Means](docs/img/12_Silhouette-Plot-k-Means.png)

*Gambar: `docs/img/12_Silhouette-Plot-k-Means.png` (jendela utama)*

<img src="docs/img/12_Detail-Silhouette-Plot-k-Means.png" alt="Detail Silhouette Plot k-Means" width="260">

*Gambar: `docs/img/12_Detail-Silhouette-Plot-k-Means.png` (tampilan penuh kedua cluster)*

- **Untuk apa:** melihat silhouette setiap hari, dikelompokkan per cluster.
- **Cara membaca gambar:**
  1. Panel kiri: *Distance* = Euclidean; *Grouping* = Cluster.
  2. Setiap garis tipis mendatar = satu hari. Panjang garis = silhouette hari itu.
  3. Di dalam setiap cluster, garis diurutkan dari yang terpanjang ke yang terpendek.
  4. Garis yang menjulur ke **kiri** dari angka 0 berarti silhouette negatif.
  5. Label di sisi kiri, misalnya `C1 (0.140)`, adalah rata-rata silhouette cluster itu.
  6. Jendela utama hanya memperlihatkan C1. Gambar detail memperlihatkan kedua cluster.
- **Yang terlihat:** C1 (0,140) memiliki sejumlah garis negatif di bagian bawahnya. C2 (0,340) tidak memperlihatkan garis negatif.
- **Artinya:** cluster Konsumsi Rendah (C2) lebih rapat daripada cluster Konsumsi Tinggi (C1). Sebagian hari C1 sebenarnya lebih dekat ke C2.

#### 13 - Edit Domain k-Means

![Edit Domain k-Means](docs/img/13_Edit-Domain-k-Means.png)

*Gambar: `docs/img/13_Edit-Domain-k-Means.png`*

- **Untuk apa:** mengubah tipe kolom `Month` dari angka menjadi kategori.
- **Cara membaca gambar:**
  1. Daftar kiri berisi semua kolom. Baris terpilih: "Month (reinterpreted as categorical)".
  2. Panel kanan: *Type* = Categorical. Daftar *Values* `1 → 1` sampai `12 → 12`, artinya nilainya tidak diubah, hanya tipenya.
  3. Ikon di daftar kiri menunjukkan tipe kolom (lihat bagian 9.3).
- **Artinya:** bulan diperlakukan sebagai 12 kategori, bukan angka yang bisa dirata-rata. Dengan begitu, widget Distributions bisa menampilkan sebaran per bulan.

#### 14 - Distributions k-Means

![Distributions k-Means C1](docs/img/14_Distributions-k-Means-C1.png)

*Gambar: `docs/img/14_Distributions-k-Means-C1.png`*

![Distributions k-Means C2](docs/img/14_Distributions-k-Means-C2.png)

*Gambar: `docs/img/14_Distributions-k-Means-C2.png`*

- **Untuk apa:** menghitung jumlah hari di setiap kategori.
- **Cara membaca gambar:**
  1. *Variable* = Cluster dan *Split by* = Cluster. Setiap batang = satu cluster.
  2. Sumbu tegak *Frequency* = jumlah hari.
  3. Kotak kecil (tooltip) muncul saat batang disorot, misalnya `C1:603` dan `42.52 %`.
  4. Di tooltip, kolom *in group* = persentase di dalam batang itu, dan kolom *overall* = persentase dari seluruh 1.418 hari.
- **Yang terlihat:** C1 = 603 hari (42,52%) dan C2 = 815 hari (57,48%).
- Sebaran cluster per bulan (Variable = Month, Split by = Cluster) tidak dihitung dalam proyek ini (lihat [bagian 14](#14-keterbatasan)).

### 11.3 Cabang Hierarchical Clustering

#### 15 - Distances

![Distances](docs/img/15_Distances.png)

*Gambar: `docs/img/15_Distances.png`*

- **Untuk apa:** membuat matriks jarak, yaitu jarak antara setiap pasangan hari.
- **Cara membaca gambar:**
  1. *Compare* = Rows: yang dibandingkan adalah baris (hari), bukan kolom.
  2. *Distance Metric* = Euclidean.
  3. Footer: masuk 1418; keluar `1418×1418`.
- **Artinya:** setiap hari dibandingkan dengan setiap hari lain. Matriks ini menjadi masukan Hierarchical Clustering.

<!-- TULIS SENDIRI: Mengapa kelompok memilih Euclidean, bukan Euclidean (normalized)? Jelaskan dengan kalimat sendiri. -->

#### 16 - Hierarchical Clustering

![Hierarchical Clustering](docs/img/16_Hierarchical-Clustering.png)

*Gambar: `docs/img/16_Hierarchical-Clustering.png`*

<img src="docs/img/16_Detail-Hierarchical-Clustering.png" alt="Detail dendrogram" width="260">

*Gambar: `docs/img/16_Detail-Hierarchical-Clustering.png` (dendrogram penuh, dua cabang berwarna)*

- **Untuk apa:** menyusun dendrogram dan memotongnya menjadi dua kelompok (konsep di bagian 3.6).

| Parameter | Nilai |
|---|---|
| Linkage | Ward |
| Annotations | Date (label daun = tanggal) |
| Pruning | None |
| Selection | Top N = 2 |

- **Cara membaca gambar:**
  1. Panel kiri menunjukkan parameter di atas. Pilihan *Height ratio* dan *Max depth* tidak aktif.
  2. Dendrogram digambar mendatar. Ujung paling kanan (daun) adalah hari-hari.
  3. Garis yang bergabung ke arah kiri menunjukkan penggabungan kelompok.
  4. Sumbu atas dan bawah adalah jarak penggabungan. Makin ke kiri titik gabungnya, makin berbeda dua kelompok yang digabung.
  5. Warna biru dan merah (lihat gambar detail) menandai dua cabang hasil Top N = 2.
  6. Footer: keluar `1418 | 1418` = *Selected Data* | *Data*. Semua hari ada di salah satu dari dua cabang terpilih.
- **Artinya:** dua cabang terbesar menjadi cluster C1 dan C2.

**Analogi.** Membaca dendrogram seperti membaca pohon silsilah yang dimiringkan: makin jauh titik pertemuan dua cabang, makin jauh "hubungan keluarga" keduanya.

#### 17 - Data Table Hierarchical

![Data Table Hierarchical](docs/img/17_Data-Table-Hierarchical.png)

*Gambar: `docs/img/17_Data-Table-Hierarchical.png`*

- **Untuk apa:** melihat label cluster setiap hari.
- **Cara membaca gambar:**
  1. *Info*: "1418 instances (no missing data)", "4 meta attributes".
  2. Kolom meta baru: `Cluster` (C1 atau C2). Tidak ada kolom Silhouette di sini.
- **Artinya:** setiap hari mendapat label C1 atau C2.

#### 18 - Box Plot Hierarchical

![Box Plot Hierarchical](docs/img/18_Box-Plot-Hierarchical.png)

*Gambar: `docs/img/18_Box-Plot-Hierarchical.png`*

- **Untuk apa:** membandingkan Global_active_power antara C1 dan C2.
- **Cara membaca gambar:** sama dengan widget 11.
- **Yang terlihat:** rata-rata C1 = -0,640621 ± 0,68848 dan C2 = 0,689394 ± 0,80569 (z-score).
- **Artinya:** **C1 = Konsumsi Rendah** dan **C2 = Konsumsi Tinggi**. Ini kebalikan dari k-Means.

#### 19 - Silhouette Plot Hierarchical

![Silhouette Plot Hierarchical](docs/img/19_Silhouette-Plot-Hierarchical.png)

*Gambar: `docs/img/19_Silhouette-Plot-Hierarchical.png` (jendela utama)*

<img src="docs/img/19_Detail-Silhouette-Plot-Hierarchical.png" alt="Detail Silhouette Plot Hierarchical" width="260">

*Gambar: `docs/img/19_Detail-Silhouette-Plot-Hierarchical.png` (tampilan penuh kedua cluster)*

- **Untuk apa:** melihat silhouette setiap hari pada hasil Hierarchical.
- **Cara membaca gambar:** sama dengan widget 12. Sumbunya dimulai dari angka negatif, karena ada hari bersilhouette negatif.
- **Yang terlihat:** C1 (0,228) dan C2 (0,160). Kedua cluster punya garis negatif di bagian bawah.
- **Artinya:** kedua cluster memuat hari yang lebih dekat ke cluster lain. Cluster Konsumsi Tinggi (C2) kurang rapat dibanding cluster Konsumsi Rendah (C1).

#### 20 - Edit Domain Hierarchical

![Edit Domain Hierarchical](docs/img/20_Edit-Domain-Hierarchical.png)

*Gambar: `docs/img/20_Edit-Domain-Hierarchical.png`*

- Sama dengan widget 13: `Month` diubah menjadi Categorical. Di daftar kolom ada `Cluster`, tetapi tidak ada `Silhouette`.

#### 21 - Distributions Hierarchical

![Distributions Hierarchical C1](docs/img/21_Distributions-Hierarchical-C1.png)

*Gambar: `docs/img/21_Distributions-Hierarchical-C1.png`*

![Distributions Hierarchical C2](docs/img/21_Distributions-Hierarchical-C2.png)

*Gambar: `docs/img/21_Distributions-Hierarchical-C2.png`*

- **Cara membaca gambar:** sama dengan widget 14.
- **Yang terlihat:** C1 = 735 hari (51,83%) dan C2 = 683 hari (48,17%).

### 11.4 Cabang DBSCAN

#### 22 - DBSCAN

![DBSCAN](docs/img/22_DBSCAN.png)

*Gambar: `docs/img/22_DBSCAN.png`*

- **Untuk apa:** mengelompokkan hari berdasarkan kepadatan dan menandai hari yang menyendiri sebagai noise (konsep di bagian 3.7).

| Parameter | Nilai |
|---|---|
| Core point neighbors | 14 |
| Neighborhood distance (eps) | 1,58 |
| Distance Metric | Euclidean |
| Normalize features | OFF (data sudah distandardisasi) |

- **Cara membaca gambar:**
  1. Panel kiri *Parameters*: dua parameter utama DBSCAN.
  2. Grafik merah adalah **grafik k-distance**:
     - Sumbu tegak: jarak setiap hari ke tetangga ke-k terdekatnya. Nilai k mengikuti *Core point neighbors*.
     - Sumbu datar: hari-hari yang diurutkan dari jarak terbesar ke terkecil.
     - Bagian kiri yang curam = hari yang jauh dari tetangganya (daerah jarang).
     - Bagian kanan yang landai = hari di daerah padat.
  3. Garis hitam tegak menandai titik pada kurva yang nilainya paling dekat dengan eps.
  4. Garis putus-putus biru menunjuk ke tinggi kurva di titik itu. Angka kecil di dekat garis adalah nilai kurva di titik tersebut.
  5. Footer: masuk 1418, keluar 1418. Semua hari diberi label, baik cluster maupun noise.
- **Penting: grafik ini memakai sampel acak.** Bila data lebih dari 1000 baris, Orange menggambar grafik dari 1000 baris yang diambil secara acak *(batas 1000 dibaca dari kode sumber widget DBSCAN Orange 3.40.0, belum diverifikasi lewat dokumentasi resmi)*. Itu sebabnya sumbu datar berhenti di 1000. Bentuk kurva dan angka di dekat garis juga bisa sedikit berubah setiap kali grafik dihitung ulang. **Hasil clustering tetap dihitung dari semua 1.418 hari.** Karena itu, angka pada grafik tidak dikutip sebagai hasil.
- **Penting: eps harus diketik ulang** setiap kali workflow dibuka (lihat [bagian 7](#7-cara-menjalankan)). Hasil 1.319 hari dan 99 noise diverifikasi lewat footer widget 25.

<!-- TULIS SENDIRI: Mengapa kelompok memilih Core point neighbors = 14 dan Neighborhood distance (eps) = 1,58? Ceritakan proses pemilihannya dengan kalimat sendiri. -->

- **Artinya:** pada pengaturan ini DBSCAN hanya menemukan satu daerah padat, dan sisanya menjadi noise (lihat widget 24 dan 25).

#### 23 - Data Table DBSCAN

![Data Table DBSCAN](docs/img/23_Data-Table-DBSCAN.png)

*Gambar: `docs/img/23_Data-Table-DBSCAN.png`*

- **Untuk apa:** melihat label DBSCAN setiap hari.
- **Cara membaca gambar:**
  1. *Info*: 1418 instances, "5 meta attributes (1.4 % missing data)".
  2. Kolom meta baru: `Cluster` dan `DBSCAN Core`.
  3. Contoh baris: 2006-12-17 (`?`, 0) = noise; 2006-12-18 (C1, 1) = core point; 2006-12-19 (C1, 0) = border point.
- **Artinya:** lihat bagian 9.8. Nilai kosong 1.4 % berasal dari kolom Cluster pada hari noise.

#### 24 - Distributions DBSCAN Cluster

![Distributions DBSCAN Cluster](docs/img/24_Distributions-DBSCAN-Cluster.png)

*Gambar: `docs/img/24_Distributions-DBSCAN-Cluster.png`*

- **Untuk apa:** menghitung jumlah hari per cluster DBSCAN.
- **Cara membaca gambar:**
  1. Hanya ada satu batang, yaitu C1 = 1319 (93.02 %).
  2. Di kanan bawah ada peringatan "Data instances with missing values are ignored".
- **Artinya:** hari noise (Cluster = `?`) tidak digambar di grafik ini. Untuk melihat noise, dipakai cabang Select Rows DBSCAN Noise.

#### 25 - Select Rows DBSCAN Noise

![Select Rows DBSCAN Noise](docs/img/25_Select-Rows-DBSCAN-Noise.png)

*Gambar: `docs/img/25_Select-Rows-DBSCAN-Noise.png`*

- **Untuk apa:** memisahkan hari noise dari hari yang punya cluster.
- **Cara membaca gambar:**
  1. Kondisi: `Cluster` - `is defined`, artinya "kolom Cluster punya nilai". Hari noise tidak punya nilai Cluster, jadi tidak memenuhi syarat ini.
  2. Footer: masuk 1418; keluar `1319 | 99 | 1418` = *Matching Data* (punya cluster) | *Unmatched Data* (noise) | *Data* (semua).
- **Artinya:** footer ini adalah **bukti utama** jumlah noise: 99 hari. Semua widget "Noise" mengambil keluaran *Unmatched Data*.

#### 26 - Data Table DBSCAN Noise

- **Untuk apa:** menampilkan tabel 99 hari noise.
- **Gambar:** `docs/img/26_Data-Table-DBSCAN-Noise.png`. Isinya sudah benar (99 instances), tetapi judul jendela kosong. Status: ambil ulang (lihat [bagian 15](#15-status-screenshot)).

#### 27 - Column Statistics DBSCAN Noise

![Column Statistics DBSCAN Noise](docs/img/27_Column-Statistics-DBSCAN-Noise.png)

*Gambar: `docs/img/27_Column-Statistics-DBSCAN-Noise.png`*

- **Untuk apa:** melihat ciri 99 hari noise lewat statistiknya (masih dalam z-score).
- **Cara membaca gambar:** kolom tabelnya sama dengan widget 05. Pada kolom *Mean*, angka positif berarti di atas rata-rata seluruh hari, dan angka negatif berarti di bawahnya.
- **Yang terlihat (rata-rata, z):**

| Fitur | Rata-rata pada noise | Sumber |
|---|---|---|
| Global_reactive_power | 0,89953 | FAKTA; gambar 27 |
| Global_active_power | 1,608071 | FAKTA; gambar 27 |
| Voltage | -0,511398 | FAKTA; gambar 27 |
| Sub_metering_1_mean | 1,620430 | FAKTA; gambar 27 |
| Global_intensity | 1,647108 | FAKTA; gambar 27 |
| Sub_metering_2_mean | 1,341772 | FAKTA; gambar 27 |
| Sub_metering_3_mean | 0,563730 | FAKTA; gambar 27 |

- Voltage pada noise punya nilai minimum -4,800452, sama dengan minimum Voltage seluruh data ([gambar 08](docs/img/08_Column-Statistics-Preprocessing.png)). Global_active_power maksimum 5,337602 (hari 2006-12-23) juga berada di noise.
- Baris Month (rata-rata 5,68) tidak ditafsirkan, karena bulan adalah kategori.
- **Interpretasi:** rata-rata hari noise berada di atas rata-rata pada banyak fitur konsumsi. Namun noise juga memuat hari dengan tegangan sangat rendah. Jadi noise **bukan** sekadar "hari boros".

#### 28 - Edit Domain DBSCAN Noise

- **Untuk apa:** sama dengan widget 13, untuk 99 hari noise.
- **Gambar:** `docs/img/28_Edit-Domain-DBSCAN-Noise.png`. Isinya terlihat, tetapi judul jendela tidak terbaca. Status: ambil ulang (lihat [bagian 15](#15-status-screenshot)).

#### 29 - Distributions DBSCAN Noise

![Distributions DBSCAN Noise](docs/img/29_Distributions-DBSCAN-Noise.png)

*Gambar: `docs/img/29_Distributions-DBSCAN-Noise.png`*

- **Untuk apa:** melihat di bulan apa saja hari noise muncul.
- **Cara membaca gambar:**
  1. *Variable* = Month dan *Split by* = Month. Setiap batang berwarna = satu bulan.
  2. Sumbu datar = nomor bulan. Sumbu tegak *Frequency* = jumlah hari noise.
  3. Footer: masuk 99.
- **Yang terlihat:**

| Bulan | Jan | Feb | Mar | Apr | Mei | Jun | Jul | Agu | Sep | Okt | Nov | Des | Jumlah |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hari noise | 15 | 11 | 14 | 5 | 10 | 9 | 5 | 4 | 1 | 5 | 7 | 13 | 99 |

- **Artinya:** Desember sampai Maret masing-masing punya 11 sampai 15 hari noise. Bulan lainnya masing-masing 1 sampai 10 hari. Jika dijumlahkan, 53 dari 99 hari noise jatuh pada Desember sampai Maret (13 + 15 + 11 + 14).
- Penyebab noise lebih sering muncul pada bulan-bulan itu tidak bisa dibuktikan dari data ini.

---

## 12. Hasil ringkas dan perbandingan

Semua angka dari `docs/FAKTA_HASIL.md` atau screenshot yang disebutkan. Nilai fitur dalam z-score.

### 12.1 k-Means (k = 2)

| Cluster | Label kita | Hari | Persen | Silhouette cluster |
|---|---|---|---|---|
| C1 | Konsumsi Tinggi | 603 | 42,52% | 0,140 (ada garis negatif) |
| C2 | Konsumsi Rendah | 815 | 57,48% | 0,340 |

Silhouette gabungan: 0,255.

### 12.2 Hierarchical (Ward, Top N = 2)

| Cluster | Label kita | Hari | Persen | Silhouette cluster |
|---|---|---|---|---|
| C1 | Konsumsi Rendah | 735 | 51,83% | 0,228 (ada garis negatif) |
| C2 | Konsumsi Tinggi | 683 | 48,17% | 0,160 (ada garis negatif) |

Silhouette gabungan sekitar 0,195. Angka ini hitungan manual (rata-rata berbobot), **bukan** keluaran widget.

### 12.3 DBSCAN (Core point neighbors 14, eps 1,58)

| Kelompok | Label kita | Hari | Persen |
|---|---|---|---|
| C1 | Hari Normal | 1.319 | 93,02% |
| Noise | Hari Anomali | 99 | 6,98% |

Catatan pengamatan: eps 1,576 memberi 1.315 hari dalam cluster dan 103 noise. Hasil ini teramati satu kali saat nilai eps terisi ulang, dan screenshot-nya adalah screenshot lama yang tidak ada di PDF final. Hasil yang dipakai di README ini adalah eps 1,58.

### 12.4 Tabel perbandingan tiga metode

| Aspek | k-Means | Hierarchical (Ward) | DBSCAN |
|---|---|---|---|
| Jumlah cluster | 2 (dipilih dari k = 2 sampai 8) | 2 (Top N = 2) | 1 cluster + noise |
| Ukuran kelompok | 603 tinggi / 815 rendah | 683 tinggi / 735 rendah | 1.319 normal / 99 noise |
| Arti C1 | Konsumsi Tinggi | Konsumsi **Rendah** | Hari Normal |
| Silhouette | 0,255 (gabungan, keluaran widget) | sekitar 0,195 (manual); per cluster 0,228 dan 0,160 | tidak dihitung |
| Hari bersilhouette negatif | ada di C1 | ada di C1 dan C2 | - |
| Noise | tidak dihasilkan | tidak dihasilkan | 99 hari |
| Parameter utama | k, KMeans++, re-runs 10 | Euclidean, Ward | eps 1,58; core 14 |
| Perlu menentukan jumlah cluster? | Ya, sebelum berjalan | Ya, saat memotong pohon (Top N) | Tidak; ditentukan oleh eps dan core |
| Kegunaan utama di proyek ini | membagi hari menjadi dua tingkat konsumsi | dua tingkat konsumsi + gambaran bertingkat (dendrogram) | menandai hari tidak biasa |

Pola bulanan yang terdokumentasi hanya untuk noise DBSCAN: 53 dari 99 hari noise jatuh pada Desember sampai Maret ([gambar 29](docs/img/29_Distributions-DBSCAN-Noise.png)). Untuk k-Means dan Hierarchical, sebaran cluster per bulan tidak dihitung dan tidak ada screenshot-nya, sehingga README ini tidak menyimpulkan pola musiman untuk kedua metode itu (lihat [bagian 14](#14-keterbatasan)).

Interpretasi (dari `FAKTA_HASIL.md` bagian 5; **bukan fakta mutlak**):

- Skor silhouette semua k lemah (0,206 sampai 0,255). Pemakaian listrik harian tampak lebih seperti gradasi daripada cluster yang terpisah tegas.
- DBSCAN pada pengaturan ini berfungsi sebagai pendeteksi hari anomali (kepadatan rendah), bukan pembentuk beberapa cluster.

---

## 13. Kesimpulan

<!-- DRAF AI: TULIS ULANG SENDIRI -->

Kesimpulan ini disusun dari hasil di `docs/FAKTA_HASIL.md` dan screenshot. Setiap poin menjawab satu rumusan masalah (bagian 2.4).

**1. Persiapan data (rumusan masalah 1).**
Data per menit (2.075.259 baris) diringkas menjadi 1.442 hari dengan rata-rata harian. Hari yang datanya kurang dari 90% (`Minutes_valid` < 1296) dibuang, sehingga tersisa 1.418 hari tanpa nilai kosong. Tujuh fitur pengukuran lalu distandardisasi menjadi z-score, agar setiap fitur berbobot setara dalam perhitungan jarak.

**2. Penerapan tiga metode (rumusan masalah 2).**
Ketiga metode dijalankan di Orange pada data yang sama:

- k-Means: k = 2 dipilih dari k = 2 sampai 8.
- Hierarchical Clustering: jarak Euclidean, linkage Ward, Top N = 2.
- DBSCAN: eps 1,58 dan Core point neighbors 14.

**3. Ciri kelompok (rumusan masalah 3).**

- k-Means dan Hierarchical sama-sama menghasilkan satu kelompok **Konsumsi Tinggi** dan satu kelompok **Konsumsi Rendah**.
- Pada kelompok tinggi, rata-rata Global_active_power berada di atas rata-rata keseluruhan (k-Means 0,853505; Hierarchical 0,689394). Pada kelompok rendah, rata-ratanya di bawah (k-Means -0,631489; Hierarchical -0,640621).
- Ciri ini hanya dilihat dari Global_active_power. Box Plot untuk fitur lain tidak dikerjakan dalam proyek ini ([bagian 14](#14-keterbatasan)).
- DBSCAN menganggap sebagian besar hari (1.319 hari, 93,02%) sebagai satu kelompok padat, dan 99 hari (6,98%) sebagai noise.
- Hari noise rata-rata berada di atas rata-rata pada beberapa fitur konsumsi (Global_active_power 1,608071; Global_intensity 1,647108; Sub_metering_1_mean 1,620430). Namun rata-rata Voltage-nya di bawah rata-rata (-0,511398), dan noise juga memuat hari dengan tegangan terendah (-4,800452). Jadi noise adalah **hari tidak biasa**, tidak selalu hari boros.
- Noise paling banyak muncul pada Januari (15 hari), Maret (14 hari), dan Desember (13 hari), dan paling sedikit pada September (1 hari). Secara keseluruhan, 53 dari 99 hari noise jatuh pada Desember sampai Maret.
- Pola bulanan hanya terdokumentasi untuk noise DBSCAN. Untuk k-Means dan Hierarchical, sebaran cluster per bulan tidak dihitung ([bagian 14](#14-keterbatasan)).

**4. Perbandingan (rumusan masalah 4).**

- **Jumlah cluster:** k-Means 2, Hierarchical 2, DBSCAN 1 ditambah noise.
- **Evaluasi internal:** silhouette k-Means (0,255, keluaran widget) lebih tinggi daripada Hierarchical (sekitar 0,195, hitungan manual). Silhouette DBSCAN tidak dihitung.
- **Kualitas pemisahan:** semua skor silhouette lemah. Skor k-Means untuk k = 2 sampai 8 hanya berkisar 0,206 sampai 0,255, dan kedua metode memiliki hari bersilhouette negatif.
- **Noise:** hanya DBSCAN yang memisahkan hari tidak biasa.
- **Kesamaan hasil:** k-Means dan Hierarchical sama-sama membentuk kelompok tinggi dan rendah dengan ukuran yang berdekatan. Apakah hari-hari yang sama masuk ke kelompok yang sama **belum diuji**, karena tabel silang tidak dikerjakan.

**5. Metode yang relatif terbaik (rumusan masalah 5).**

- Untuk **membagi hari menjadi kelompok konsumsi**, k-Means dengan k = 2 relatif terbaik di antara k = 2 sampai 8, tetapi silhouette-nya lemah (0,255). Skor ini juga lebih tinggi daripada Hierarchical (sekitar 0,195, hitungan manual). Dua kelompoknya mudah dibaca sebagai "tinggi" dan "rendah".
- **Hierarchical (Ward)** memberi pembagian dua tingkat yang serupa, ditambah gambaran bertingkat lewat dendrogram. Namun skor silhouette-nya lebih rendah.
- **DBSCAN**, dengan eps 1,58 dan Core point neighbors 14, hanya menemukan satu cluster pada data ini. Karena itu DBSCAN tidak dipakai untuk membagi hari menjadi kelompok konsumsi. Kegunaannya di proyek ini adalah **menandai hari tidak biasa** (99 hari noise).

**Pesan utama (Interpretasi).** Pemakaian listrik rumah ini lebih tepat dipahami sebagai **gradasi dari hari hemat ke hari boros**, bukan sebagai kelompok-kelompok yang terpisah tegas. Pembagian menjadi dua kelompok tetap berguna untuk meringkas pola, asalkan dibaca bersama keterbatasannya ([bagian 14](#14-keterbatasan)).

<!-- /DRAF AI: TULIS ULANG SENDIRI -->

---

## 14. Keterbatasan

1. **Silhouette lemah.** Semua skor silhouette k = 2 sampai 8 berada antara 0,206 dan 0,255. Skor k-Means (0,255) tepat di perbatasan. Hasil ini tidak boleh dibaca sebagai "cluster terpisah dengan baik".
2. **DBSCAN hanya satu cluster** pada pengaturan yang dipakai (eps 1,58; Core point neighbors 14). Pengaruh nilai eps lain tidak dianalisis dalam proyek ini.
3. **eps tidak tersimpan permanen.** Widget DBSCAN mengisi ulang eps setiap kali menerima data. Hasil 1.319 dan 99 hanya terulang bila 1,58 diketik ulang ([bagian 7](#7-cara-menjalankan)).
4. **Tabel silang tidak dikerjakan.** Kesesuaian pengelompokan per hari antara k-Means dan Hierarchical tidak diuji. Karena itu belum bisa dinyatakan bahwa kedua metode mengelompokkan hari yang sama.
5. **Box Plot fitur lain tidak dihitung dalam proyek ini.** Box Plot per cluster hanya dibuat untuk Global_active_power. Ciri cluster pada enam fitur lainnya tidak dibandingkan.
6. **Sebaran cluster per bulan tidak dihitung dalam proyek ini.** Screenshot Distributions k-Means dan Hierarchical (gambar 14 dan 21) memakai *Variable* = Cluster, bukan Month. Karena itu tidak ada kesimpulan musiman untuk k-Means dan Hierarchical. Pola bulanan hanya dilaporkan untuk noise DBSCAN (gambar 29).
7. **Jumlah core point dan border point DBSCAN tidak dihitung dalam proyek ini.** Yang dilaporkan hanya jumlah anggota cluster (1.319) dan noise (99).
8. **24 hari dibuang** (`Minutes_valid` < 1296). Tidak ada imputasi.
9. **Satu rumah tangga.** Hasil tidak bisa digeneralisasi ke rumah lain.
10. **Penyebab noise tidak terbukti.** Data tidak memuat keterangan aktivitas penghuni atau kejadian listrik.
11. **Fitur mungkin saling berkaitan (Dugaan).** Daya aktif dan arus cenderung naik-turun bersama, sehingga aspek "besar pemakaian" bisa berbobot ganda. Korelasi belum dihitung.
12. **Uji-t/p-value Box Plot melingkar**, sehingga tidak dipakai sebagai bukti signifikansi.
13. **Kolom meta `Silhouette` k-Means** bukan skor silhouette sebenarnya dan tidak dilaporkan.
14. **Arti dan satuan variabel** belum diverifikasi di halaman UCI dari dalam repo ini.

---

## 15. Status screenshot

Status lengkap ada di `docs/DAFTAR_SCREENSHOT.md`. Gambar berikut **belum dipakai** di README:

| NN | File | Masalah | Tindakan |
|---|---|---|---|
| 01 | `docs/img/01_file.png` | Isinya identik dengan `00_workflow.png`; jendela widget File tidak ada | **Wajib ambil ulang**: buka widget File, pastikan "1442 instances" dan "15 features" terlihat |
| 06 | `docs/img/06_Save-Data.png` | Nama file tersimpan tidak terlihat | Ambil ulang dengan nama file terlihat (misalnya lewat dialog *Save as*) |
| 26 | `docs/img/26_Data-Table-DBSCAN-Noise.png` | Isi benar (99 instances), tetapi judul jendela kosong | Ambil ulang dengan judul jendela terlihat |
| 28 | `docs/img/28_Edit-Domain-DBSCAN-Noise.png` | Judul jendela tidak terbaca | Ambil ulang dengan judul jendela terlihat |

Simpan gambar pengganti dengan **nama file yang sama**.

---

## 16. Referensi

Disalin dari Daftar Pustaka laporan kelompok (`docs/laporan/`), tanpa tambahan.

[1] J. Han, M. Kamber, and J. Pei, *Data Mining: Concepts and Techniques*, 3rd ed. Waltham, MA, USA: Morgan Kaufmann, 2012.

[2] G. Hebrail and A. Berard, "Individual Household Electric Power Consumption," UCI Machine Learning Repository, 2006. doi: 10.24432/C58K54.

[3] J. MacQueen, "Some methods for classification and analysis of multivariate observations," in *Proceedings of the Fifth Berkeley Symposium on Mathematical Statistics and Probability*, vol. 1, Berkeley, CA, USA: University of California Press, 1967, pp. 281-297.

[4] F. Murtagh and P. Contreras, "Algorithms for hierarchical clustering: An overview," *Wiley Interdisciplinary Reviews: Data Mining and Knowledge Discovery*, vol. 2, no. 1, pp. 86-97, 2012, doi: 10.1002/widm.53.

[5] M. Ester, H.-P. Kriegel, J. Sander, and X. Xu, "A density-based algorithm for discovering clusters in large spatial databases with noise," in *Proceedings of the Second International Conference on Knowledge Discovery and Data Mining (KDD-96)*, Portland, OR, USA, 1996, pp. 226-231.

[6] P. J. Rousseeuw, "Silhouettes: A graphical aid to the interpretation and validation of cluster analysis," *Journal of Computational and Applied Mathematics*, vol. 20, pp. 53-65, 1987, doi: 10.1016/0377-0427(87)90125-7.

[7] Orange Data Mining, "k-Means," Orange Widget Catalog. [Online]. Available: https://orangedatamining.com/widget-catalog/unsupervised/kmeans/. [Accessed: Oct. 29, 2026].

[8] Orange Data Mining, "Hierarchical Clustering," Orange Widget Catalog. [Online]. Available: https://orangedatamining.com/widget-catalog/unsupervised/hierarchicalclustering/. [Accessed: Oct. 29, 2026].

[9] Orange Data Mining, "DBSCAN," Orange Widget Catalog. [Online]. Available: https://orangedatamining.com/widget-catalog/unsupervised/DBSCAN/. [Accessed: Oct. 29, 2026].
