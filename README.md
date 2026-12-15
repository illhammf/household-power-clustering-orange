# Analisis Pola Konsumsi Energi Listrik Rumah Tangga Menggunakan K-Means, Hierarchical Clustering, dan DBSCAN dengan Orange Data Mining

> **Status: draf bahan.** README ini disusun Claude Code dari `docs/FAKTA_HASIL.md`, screenshot di `docs/img/`, `workflow/*.ows`, keluaran `--help` skrip, dan laporan kelompok di `docs/laporan/`.
> Bagian bertanda `<!-- TULIS SENDIRI -->` sengaja dikosongkan. Baca, pahami, lalu tulis ulang dengan kalimat sendiri sebelum dikumpulkan atau dipresentasikan.
>
> Cara membaca label di README ini:
> **Fakta** = angka atau tulisan dari `FAKTA_HASIL.md` atau terbaca di screenshot.
> **Interpretasi** = tafsiran atas fakta.
> **Dugaan** = hal yang belum terbukti.
> **Analogi** = perumpamaan sehari-hari, tanpa angka.

## Daftar isi

1. [Identitas](#1-identitas)
2. [Latar belakang, rumusan masalah, dan tujuan](#2-latar-belakang-rumusan-masalah-dan-tujuan)
3. [Dataset](#3-dataset)
4. [Prapemrosesan langkah demi langkah](#4-prapemrosesan-langkah-demi-langkah)
5. [Struktur repo](#5-struktur-repo)
6. [Cara menjalankan](#6-cara-menjalankan)
7. [Alur workflow](#7-alur-workflow)
8. [Cara membaca label dan angka](#8-cara-membaca-label-dan-angka)
9. [Glosarium angka](#9-glosarium-angka)
10. [Penjelasan per widget beserta gambar](#10-penjelasan-per-widget-beserta-gambar)
11. [Hasil ringkas dan perbandingan](#11-hasil-ringkas-dan-perbandingan)
12. [Kesimpulan](#12-kesimpulan)
13. [Keterbatasan](#13-keterbatasan)
14. [Status screenshot](#14-status-screenshot)
15. [Referensi](#15-referensi)

---

## 1. Identitas

| Item | Isi |
|---|---|
| Mata kuliah | Data Mining (CR001) |
| Dosen pengampu | Dr. Rahmat Budiarsa, S.Kom. (sesuai sampul laporan) |
| Program studi / universitas | Teknik Informatika, Fakultas Ilmu Komputer, Universitas Esa Unggul |
| Kelompok | Kelompok 1 (sesuai nama file laporan) |
| Anggota kelompok | [ISI OLEH PENGGUNA] |

---

## 2. Latar belakang, rumusan masalah, dan tujuan

Bagian ini meringkas BAB I laporan kelompok. Tidak ada isi baru yang ditambahkan.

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

Karena cara kerjanya berbeda, membandingkan ketiganya pada data yang sama memberi gambaran yang lebih utuh. Satu metode saja bisa memberi kesan yang keliru tentang struktur data.

**Analogi.** Bayangkan memilah tumpukan foto. k-Means seperti menyiapkan dua kotak lebih dulu, lalu memasukkan setiap foto ke kotak yang paling cocok. Hierarchical seperti menjodohkan foto yang paling mirip berpasangan, lalu menggabungkan pasangan menjadi kelompok yang lebih besar. DBSCAN seperti mencari kerumunan foto yang mirip, dan foto yang tidak punya cukup "teman" disisihkan.

### 2.4 Rumusan masalah (BAB I, subbab 1.2)

1. Bagaimana menyiapkan dataset agar siap dipakai untuk clustering di Orange?
2. Bagaimana k-Means, Hierarchical Clustering, dan DBSCAN diterapkan pada data ini?
3. Seperti apa ciri setiap kelompok yang terbentuk?
4. Bagaimana hasil ketiganya dibandingkan dari sisi jumlah cluster, ciri kelompok, noise, dan ukuran evaluasi internal?
5. Algoritma mana yang hasilnya paling mudah ditafsirkan dan paling cocok dengan karakter dataset?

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

## 3. Dataset

### 3.1 Identitas dataset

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

### 3.2 Tujuh variabel yang dipakai sebagai fitur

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

<!-- TULIS SENDIRI: Mengapa kelompok memilih ketujuh variabel ini sebagai fitur? Apakah ada variabel yang sebenarnya saling mirip (misalnya daya aktif dan intensitas arus)? Apa akibatnya bagi jarak Euclidean? -->

### 3.3 Kolom meta (ikut dibawa, tidak dipakai menghitung jarak)

*Meta* adalah kolom keterangan. Kolom ini ikut tampil di tabel, tetapi tidak dipakai algoritma.

| Kolom | Isi | Mengapa dijadikan meta |
|---|---|---|
| Date | Tanggal (format `yyyy-mm-dd`, diubah oleh skrip dari `dd/mm/yyyy`) | Penanda hari; tanggal bukan ukuran konsumsi |
| Month | Nomor bulan 1 sampai 12 (dibuat skrip dari Date) | Untuk melihat sebaran kelompok per bulan setelah clustering |
| Minutes_valid | Jumlah menit yang punya nilai pada hari itu | Dipakai sebagai filter kualitas data (ambang 1296), bukan ciri konsumsi |

### 3.4 Kolom yang diabaikan

| Kolom | Isi | Alasan teknis diabaikan |
|---|---|---|
| Sub_metering_1_sum, Sub_metering_2_sum, Sub_metering_3_sum | Total energi sub-meter per hari | Workflow memakai versi `_mean`. Memakai keduanya berarti informasi yang sama dihitung dua kali. Total juga mengecil bila ada menit yang kosong |
| Minutes_total | Jumlah baris menit yang tercatat pada hari itu | Kolom pemeriksaan kualitas data, bukan ciri konsumsi |
| Missing_pct | Persen menit kosong pada hari itu | Kolom pemeriksaan kualitas data, bukan ciri konsumsi |

Pembagian 7 fitur, 3 meta, dan 5 diabaikan terlihat di [gambar 03](docs/img/03_Select-Columns.png).

---

## 4. Prapemrosesan langkah demi langkah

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
- **Bagaimana:** fitur diringkas dengan rata-rata. Skrip juga mencatat `Minutes_total`, `Minutes_valid`, dan `Missing_pct`.
- **Mengapa:** jumlah baris turun drastis, tetapi gambaran konsumsi tiap hari tetap ada (alasan dari BAB I). Unit yang dikelompokkan menjadi "hari".
- **Hasil (Fakta):** 2.075.259 baris menjadi 1.442 hari x 15 kolom.

### Langkah 2 - Membuang hari dengan data kurang lengkap

- **Apa:** widget Select Rows menyaring hari dengan syarat `Minutes_valid is at least 1296`.
- **Mengapa 1296:** 1296 adalah 90% dari 1440 menit. Hari yang terlalu banyak menit kosongnya memberi rata-rata yang kurang mewakili hari itu.
- **Hasil (Fakta):** 1.418 hari dipakai, 24 hari dibuang (footer `1418 | 24 | 1442` di [gambar 02](docs/img/02_Select-Rows-Minutes_valid.png)).
- Tidak ada imputasi. Setelah langkah ini, data tidak memiliki nilai kosong ("1418 instances (no missing data)" di [gambar 04](docs/img/04_Data-Table-Bersih.png)).
- Pemeriksaan silang (Fakta, [gambar 05](docs/img/05_Column-Statistics-Data-Bersih.png)): nilai Min. `Minutes_valid` setelah filter adalah 1310, yaitu di atas ambang 1296.

### Langkah 3 - Memilih kolom

- **Apa:** widget Select Columns membagi 15 kolom menjadi 7 fitur, 3 meta, dan 5 diabaikan (lihat bagian 3.2 sampai 3.4).
- **Mengapa:** hanya ukuran konsumsi yang boleh ikut menentukan kemiripan antarhari.

### Langkah 4 - Standardisasi (z-score)

- **Apa:** widget Preprocess memakai *Normalize Features: Standardize to mu=0, sigma^2=1* ([gambar 07](docs/img/07_Preprocess.png)).
- **Bagaimana:** setiap nilai diubah dengan rumus `z = (nilai - rata-rata kolom) / simpangan baku kolom`.
- **Mengapa:** ketiga algoritma mengukur jarak Euclidean. Kolom dengan angka besar akan "menang" dalam perhitungan jarak. Contoh dari [gambar 05](docs/img/05_Column-Statistics-Data-Bersih.png): Voltage bernilai antara 231,0882 dan 247,4350, sedangkan Global_reactive_power antara 0,0578 dan 0,2902. Tanpa standardisasi, selisih tegangan akan menenggelamkan selisih daya reaktif. Setelah standardisasi, semua kolom memakai "penggaris" yang sama.
- **Hasil (Fakta):** mean semua fitur menjadi 0,00 ([gambar 08](docs/img/08_Column-Statistics-Preprocessing.png)).

**Cara membaca z-score:**

| Nilai z | Artinya |
|---|---|
| 0 | Sama dengan rata-rata kolom itu |
| +1 | Satu simpangan baku **di atas** rata-rata |
| -1 | Satu simpangan baku **di bawah** rata-rata |
| +2 atau lebih | Jauh di atas rata-rata (jarang terjadi) |

Contoh nyata (Fakta dari screenshot): pada 2006-12-23, Global_active_power bernilai 3,3149 dalam skala asli ([gambar 04](docs/img/04_Data-Table-Bersih.png), baris 7). Setelah standardisasi, nilainya 5,337602 ([gambar 10](docs/img/10_Data-Table-k-Means.png), baris 7). Artinya, hari itu berada 5,337602 simpangan baku di atas rata-rata harian (rata-rata asli 1,091300). Nilai ini adalah maksimum kolom tersebut ([gambar 08](docs/img/08_Column-Statistics-Preprocessing.png)).

**Analogi.** Standardisasi seperti mengubah nilai ujian dari mata kuliah berbeda menjadi "berapa jauh dari rata-rata kelas". Nilai 80 di ujian yang sulit bisa lebih istimewa daripada 90 di ujian yang mudah.

Catatan teknis:

- Blok *Impute Missing Values* juga ada di Preprocess, tetapi tidak berpengaruh karena data sudah tanpa nilai kosong setelah Select Rows.
- Kolom *Dispersion* di Column Statistics tampil `∞` setelah standardisasi. Itu normal (rata-rata = 0) dan tidak dipakai.

---

## 5. Struktur repo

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

## 6. Cara menjalankan

### 6.1 Konversi data mentah menjadi CSV harian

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
- Skrip mengubah format tanggal `dd/mm/yyyy` menjadi `yyyy-mm-dd` dan menambah kolom `Month`.
- Skrip konversi belum dijalankan ulang saat README ini disusun. Angka 2.075.259 dan 25.979 berasal dari keluaran terminal yang dijalankan pengguna (lihat `FAKTA_HASIL.md`).

### 6.2 Membuka workflow di Orange

1. Pasang Orange Data Mining. Versi yang dipakai: [ISI OLEH PENGGUNA].
2. Buka `workflow/ANALISIS_POLA_KONSUMSI_ENERGI_LISTRIK_RUMAH_TANGGA.ows`.
3. Pada widget **File**, arahkan sumber data ke `data/processed/household_power_daily.csv`.
4. Cek footer widget Select Rows Minutes_valid. Hasil yang benar adalah `1418 | 24 | 1442`.

---

## 7. Alur workflow

![Seluruh workflow di canvas Orange](docs/img/00_workflow.png)

*Gambar: `docs/img/00_workflow.png`. Seluruh canvas dengan 29 widget.*

Sambungan di bawah diambil dari file `workflow/*.ows`, bukan dari ingatan. Tulisan dalam kurung adalah nama saluran (*channel*) keluaran atau masukan.

### 7.1 Persiapan data

| Dari (output) | Ke |
|---|---|
| File (Data) | Select Rows Minutes_valid |
| Select Rows Minutes_valid (Matching Data) | Select Columns |
| Select Columns (Data) | Data Table (Bersih), Column Statistics Data Bersih, Preprocess, Save Data |
| Preprocess (Preprocessed Data) | Column Statistics Preprocessing, k-Means, Distances, DBSCAN |

### 7.2 Cabang k-Means

| Dari | Ke |
|---|---|
| k-Means (Data) | Data Table k-Means, Silhouette Plot k-Means, Box Plot k-Means, Edit Domain k-Means |
| Edit Domain k-Means (Data) | Distributions k-Means |

### 7.3 Cabang Hierarchical Clustering

| Dari | Ke |
|---|---|
| Preprocess (Preprocessed Data) | Distances |
| Distances (Distances) | Hierarchical Clustering |
| Hierarchical Clustering (Selected Data) | Data Table Hierarchical, Box Plot Hierarchical, Silhouette Plot Hierarchical, Edit Domain Hierarchical |
| Edit Domain Hierarchical (Data) | Distributions Hierarchical |

### 7.4 Cabang DBSCAN

| Dari | Ke |
|---|---|
| DBSCAN (Data) | Data Table DBSCAN, Distributions DBSCAN Cluster, Select Rows DBSCAN Noise |
| Select Rows DBSCAN Noise (Unmatched Data) | Data Table DBSCAN Noise, Column Statistics DBSCAN Noise, Edit Domain DBSCAN Noise |
| Edit Domain DBSCAN Noise (Data) | Distributions DBSCAN Noise |

Catatan: Select Rows DBSCAN Noise memakai syarat `Cluster is defined`. Hari yang **punya** cluster keluar lewat *Matching Data*. Hari noise (cluster kosong) keluar lewat *Unmatched Data*. Karena itu semua widget "Noise" disambungkan ke *Unmatched Data*.

---

## 8. Cara membaca label dan angka

### 8.1 C1 dan C2 hanyalah nama urutan

Orange memberi nama cluster secara otomatis: C1, C2, dan seterusnya. Nama ini **tidak punya arti**. C1 tidak berarti "lebih penting" atau "lebih tinggi". Urutan nama hanya bergantung pada cara kerja internal algoritma.

Karena itu, setiap kali menyebut cluster, sebutkan **artinya** (misalnya "konsumsi tinggi"), bukan hanya "C1".

### 8.2 Tabel label akhir per metode

| Metode | Label dari algoritma | Label kita | Ukuran (hari) | Bukti (Fakta) |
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

Rata-rata pada tabel di atas diambil dari anotasi Box Plot. Di layar Orange angka ditulis dengan titik desimal (misalnya `0.853505`). `FAKTA_HASIL.md` mencatat versi bulatnya (sekitar +0,8535; sekitar -0,6315; sekitar +0,69).

### 8.3 Kolom "DBSCAN Core"

Widget DBSCAN menambah dua kolom meta: `Cluster` dan `DBSCAN Core` ([gambar 23](docs/img/23_Data-Table-DBSCAN.png)). Kombinasi keduanya menunjukkan peran setiap hari.

| Cluster | DBSCAN Core | Peran | Arti sederhana | Contoh di gambar 23 |
|---|---|---|---|---|
| C1 | 1 | *Core point* | Hari yang punya cukup banyak tetangga mirip di sekitarnya; "inti" daerah padat | 2006-12-18 |
| C1 | 0 | *Border point* | Hari yang bukan inti, tetapi berada dekat sebuah core point, jadi ikut masuk cluster | 2006-12-19 |
| `?` | 0 | *Noise* | Hari yang bukan inti dan tidak dekat inti mana pun; tidak masuk cluster | 2006-12-17 |

Jumlah core point dan border point: [BELUM ADA DATA].

Tanda `?` adalah cara Orange menampilkan nilai kosong. Itu sebabnya [gambar 23](docs/img/23_Data-Table-DBSCAN.png) menampilkan "5 meta attributes (1.4 % missing data)". Interpretasi: nilai kosong ini berasal dari kolom Cluster pada hari noise, bukan dari data pengukuran.

---

## 9. Glosarium angka

"Angka ini untuk apa?" Penjelasan singkat setiap jenis angka di proyek ini.

| Angka | Artinya | Di mana terlihat | Nilai di proyek ini |
|---|---|---|---|
| **Silhouette per k** | Skor rata-rata seberapa pas setiap hari berada di cluster-nya dibanding cluster terdekat lain, dihitung untuk tiap jumlah cluster k. Rentang -1 sampai 1; makin besar makin baik | Panel k-Means ([gambar 09](docs/img/09_k-Means.png)) | k = 2 sampai 8: 0,255; 0,207; 0,208; 0,219; 0,228; 0,206; 0,211 |
| **Silhouette per cluster** | Rata-rata silhouette hari-hari di dalam satu cluster. Batang negatif berarti ada hari yang sebenarnya lebih dekat ke cluster lain | Silhouette Plot, label di samping batang | k-Means: C1 0,140, C2 0,340. Hierarchical: C1 0,228, C2 0,160 |
| **Silhouette gabungan** | Rata-rata silhouette semua hari | Panel k-Means | k-Means 0,255. Hierarchical sekitar 0,195 (**hitungan manual**, bukan keluaran widget) |
| **z-score** | Jarak sebuah nilai dari rata-rata, dalam satuan simpangan baku (lihat bagian 4) | Semua tabel setelah Preprocess | contoh: Global_active_power maks 5,337602 |
| **"in group" dan "overall"** | Di tooltip Distributions: *in group* = persentase di dalam batang yang ditunjuk; *overall* = persentase dari seluruh data. Karena batang dibagi menurut Cluster itu sendiri, *in group* selalu 100,00% | Tooltip Distributions ([gambar 14](docs/img/14_Distributions-k-Means-C1.png)) | C1 k-Means: in group 100,00%, overall 42,52% |
| **eps (Neighborhood distance)** | Jari-jari "lingkaran tetangga" di DBSCAN. Dua hari dianggap bertetangga bila jaraknya tidak lebih dari eps | Panel DBSCAN ([gambar 22](docs/img/22_DBSCAN.png)) | 1,58 (diketik di kotak) |
| **Core point neighbors** | Jumlah tetangga minimal di dalam radius eps agar sebuah hari menjadi core point [VERIFIKASI di dokumentasi Orange: apakah hari itu sendiri ikut dihitung] | Panel DBSCAN | 14 |
| **Minutes_valid** | Jumlah menit yang punya nilai dalam sehari (maksimal 1440) | Data Table, Column Statistics | Rata-rata 1439,69 setelah filter ([gambar 05](docs/img/05_Column-Statistics-Data-Bersih.png)) |
| **Ambang 1296** | Batas minimal Minutes_valid; 90% dari 1440 menit | Select Rows ([gambar 02](docs/img/02_Select-Rows-Minutes_valid.png)) | 24 hari dibuang |
| **Noise** | Hari yang tidak masuk cluster mana pun di DBSCAN (Cluster = `?`) | Select Rows DBSCAN Noise, Unmatched Data | 99 hari (6,98%) |

**Ambang interpretasi silhouette.** `FAKTA_HASIL.md` mencatat aturan umum: skor <= 0,25 berarti tidak ada struktur berarti, dan 0,26 sampai 0,50 berarti struktur lemah. [PERLU SITASI - tanyakan pengguna]. Sumber ambang ini belum ada di Daftar Pustaka laporan.

Angka yang **tidak dipakai**:

- Kolom meta `Silhouette` di Data Table k-Means ([gambar 10](docs/img/10_Data-Table-k-Means.png)) **bukan** skor silhouette sebenarnya. Kolom ini tidak dilaporkan.
- Uji-t dan p-value di Box Plot (misalnya "Student's t ... p=0.000") bersifat **melingkar**. Cluster dibentuk dari fitur yang sama, jadi perbedaannya pasti "signifikan". Angka ini tidak dipakai sebagai bukti.
- Angka pada garis grafik k-distance di DBSCAN berubah antar pembukaan jendela. Angka itu tidak dikutip.

---

## 10. Penjelasan per widget beserta gambar

Setiap widget dijelaskan dengan urutan: **apa itu, bagaimana kerjanya, mengapa dipakai, apa yang terlihat**. Alamat gambar ditulis di bawah setiap gambar. Dokumentasi yang lebih rinci akan ditaruh di `docs/widgets/NN_nama.md` (belum dibuat).

### 10.1 Persiapan data

#### 01 - File

- **Apa:** widget untuk membuka file data.
- **Pengaturan:** sumber diarahkan ke `data/processed/household_power_daily.csv`.
- **Yang seharusnya terlihat (Fakta):** 1442 instances, 15 features.
- **Gambar:** belum bisa dipakai. File `docs/img/01_file.png` ternyata identik dengan `00_workflow.png` (lihat [bagian 14](#14-status-screenshot)).

#### 02 - Select Rows Minutes_valid

![Select Rows Minutes_valid](docs/img/02_Select-Rows-Minutes_valid.png)

*Gambar: `docs/img/02_Select-Rows-Minutes_valid.png`*

- **Apa:** menyaring baris (hari) berdasarkan syarat.
- **Bagaimana:** syaratnya `Minutes_valid is at least 1296`. Hari yang memenuhi syarat keluar lewat *Matching Data*.
- **Mengapa:** membuang hari dengan data kurang lengkap (lihat bagian 4, Langkah 2).
- **Yang terlihat:** footer `1442` (masuk) dan `1418 | 24 | 1442` (lolos | dibuang | total).

**Analogi.** Seperti dosen yang hanya menilai mahasiswa dengan kehadiran minimal 90%.

#### 03 - Select Columns

![Select Columns](docs/img/03_Select-Columns.png)

*Gambar: `docs/img/03_Select-Columns.png`*

- **Apa:** menentukan peran setiap kolom: fitur, meta, target, atau diabaikan.
- **Yang terlihat:** Ignored (5), Features (7), Metas (3), Target kosong. Target kosong karena ini *unsupervised*.

#### 04 - Data Table (Bersih)

![Data Table Bersih](docs/img/04_Data-Table-Bersih.png)

*Gambar: `docs/img/04_Data-Table-Bersih.png`*

- **Apa:** menampilkan data dalam bentuk tabel.
- **Mengapa:** memastikan data hasil filter sudah benar sebelum diolah.
- **Yang terlihat:** "1418 instances (no missing data)", 7 features, 3 meta attributes. Angka masih dalam skala asli (misalnya Voltage sekitar 240-an).

#### 05 - Column Statistics Data Bersih

![Column Statistics Data Bersih](docs/img/05_Column-Statistics-Data-Bersih.png)

*Gambar: `docs/img/05_Column-Statistics-Data-Bersih.png`*

- **Apa:** ringkasan statistik setiap kolom (mean, mode, median, dispersion, min, max, missing).
- **Yang terlihat (skala asli):** mean Global_reactive_power 0,123682; Global_active_power 1,091300; Voltage 240,840842; Sub_metering_1_mean 1,121068; Global_intensity 4,626390; Sub_metering_2_mean 1,297055; Sub_metering_3_mean 6,459913. Kolom Missing semuanya 0 (0 %).

#### 06 - Save Data

- **Apa:** menyimpan data hasil Select Columns ke file. Hasilnya adalah `data/processed/household_power_daily.tab`.
- **Gambar:** `docs/img/06_Save-Data.png` belum memenuhi syarat karena nama file tersimpan tidak terlihat (lihat [bagian 14](#14-status-screenshot)).

#### 07 - Preprocess

![Preprocess](docs/img/07_Preprocess.png)

*Gambar: `docs/img/07_Preprocess.png`*

- **Apa:** mengubah data sebelum dimodelkan.
- **Pengaturan:** Normalize Features = *Standardize to mu=0, sigma^2=1*. Ada juga blok Impute Missing Values (*Average/Most frequent*), tetapi blok ini tidak berpengaruh karena data sudah tanpa nilai kosong.
- **Mengapa:** lihat bagian 4, Langkah 4.

#### 08 - Column Statistics Preprocessing

![Column Statistics Preprocessing](docs/img/08_Column-Statistics-Preprocessing.png)

*Gambar: `docs/img/08_Column-Statistics-Preprocessing.png`*

- **Apa:** statistik kolom setelah standardisasi.
- **Yang terlihat:** mean semua fitur 0,00. Nilai ekstrem (z): Global_active_power max 5,337602; Voltage min -4,800452; Sub_metering_1_mean max 6,013858; Global_reactive_power max 4,89442; Global_intensity max 5,452092; Sub_metering_2_mean max 4,888140; Sub_metering_3_mean max 3,924569.
- Kolom Dispersion tampil `∞`. Ini normal setelah standardisasi dan tidak dipakai.

### 10.2 Cabang k-Means

#### 09 - k-Means

![k-Means](docs/img/09_k-Means.png)

*Gambar: `docs/img/09_k-Means.png`*

- **Apa:** algoritma yang membagi data menjadi k kelompok.
- **Bagaimana:** (1) pilih k titik pusat awal; (2) setiap hari masuk ke pusat terdekat; (3) pusat dipindah ke rata-rata anggotanya; (4) ulangi sampai stabil.

| Parameter | Nilai |
|---|---|
| Number of Clusters | From 2 to 8 |
| Normalize columns | OFF (data sudah distandardisasi di Preprocess) |
| Initialization | KMeans++ |
| Re-runs | 10 |
| Maximum iterations | 500 |

- **Yang terlihat:** daftar silhouette untuk k = 2 sampai 8. k = 2 terpilih dengan skor tertinggi, 0,255. Footer `1418 | 2`.

**Analogi.** Seperti menempatkan dua tempat sampah di lapangan, lalu setiap orang membuang sampah ke tempat terdekat. Tempat sampah kemudian digeser ke tengah kerumunan penggunanya, dan proses diulang.

<!-- TULIS SENDIRI: Selisih silhouette antara k = 2 (0,255) dan k lain kecil. Apakah pemilihan k = 2 tetap masuk akal? Apa pertimbangan lain selain skor? -->

#### 10 - Data Table k-Means

![Data Table k-Means](docs/img/10_Data-Table-k-Means.png)

*Gambar: `docs/img/10_Data-Table-k-Means.png`*

- **Yang terlihat:** "1418 instances (no missing data)", 5 meta attributes. Kolom baru: `Cluster` dan `Silhouette`.
- **Penting:** kolom meta `Silhouette` di tabel ini **tidak dipakai** (lihat bagian 9).

#### 11 - Box Plot k-Means

![Box Plot k-Means](docs/img/11_Box-Plot-k-Means.png)

*Gambar: `docs/img/11_Box-Plot-k-Means.png`*

- **Apa:** grafik kotak yang menunjukkan sebaran satu variabel per kelompok.
- **Pengaturan:** Variable = Global_active_power, Subgroups = Cluster, Compare means.
- **Yang terlihat:** rata-rata C1 = 0,853505 dan C2 = -0,631489 (z-score). Karena itu C1 = Konsumsi Tinggi dan C2 = Konsumsi Rendah.
- Uji-t di bawah grafik tidak dipakai (lihat bagian 9).

#### 12 - Silhouette Plot k-Means

![Silhouette Plot k-Means](docs/img/12_Silhouette-Plot-k-Means.png)

*Gambar: `docs/img/12_Silhouette-Plot-k-Means.png` (jendela utama)*

![Detail Silhouette Plot k-Means](docs/img/12_Detail-Silhouette-Plot-k-Means.png)

*Gambar: `docs/img/12_Detail-Silhouette-Plot-k-Means.png` (tampilan penuh kedua cluster)*

- **Apa:** setiap hari digambar sebagai satu batang horizontal. Panjang batang = skor silhouette hari itu.
- **Cara membaca:** batang panjang ke kanan berarti hari itu cocok di cluster-nya. Batang ke kiri (negatif) berarti hari itu sebenarnya lebih dekat ke cluster lain.
- **Yang terlihat:** label C1 (0.140) dan C2 (0.340). Pada C1 terdapat batang negatif.

#### 13 - Edit Domain k-Means

![Edit Domain k-Means](docs/img/13_Edit-Domain-k-Means.png)

*Gambar: `docs/img/13_Edit-Domain-k-Means.png`*

- **Apa:** mengubah tipe atau nama variabel.
- **Pengaturan:** `Month` diubah dari numerik menjadi **Categorical** (nilai 1 sampai 12).
- **Mengapa:** agar bulan diperlakukan sebagai kategori (Januari, Februari, ...), bukan angka yang bisa dirata-rata. Dengan begitu widget Distributions bisa menampilkan sebaran per bulan.

#### 14 - Distributions k-Means

![Distributions k-Means C1](docs/img/14_Distributions-k-Means-C1.png)

*Gambar: `docs/img/14_Distributions-k-Means-C1.png`*

![Distributions k-Means C2](docs/img/14_Distributions-k-Means-C2.png)

*Gambar: `docs/img/14_Distributions-k-Means-C2.png`*

- **Apa:** diagram batang jumlah data per kategori.
- **Yang terlihat:** C1 = 603 hari (42,52% overall), C2 = 815 hari (57,48% overall).

### 10.3 Cabang Hierarchical Clustering

#### 15 - Distances

![Distances](docs/img/15_Distances.png)

*Gambar: `docs/img/15_Distances.png`*

- **Apa:** menghitung jarak antara setiap pasangan hari.
- **Pengaturan:** Compare = Rows, Distance Metric = Euclidean (bukan versi *normalized*, karena data sudah distandardisasi).
- **Yang terlihat:** keluaran berupa matriks `1418×1418` (setiap hari dibandingkan dengan setiap hari lain).
- **Mengapa perlu widget terpisah:** Hierarchical Clustering di Orange menerima matriks jarak, bukan tabel data.

#### 16 - Hierarchical Clustering

![Hierarchical Clustering](docs/img/16_Hierarchical-Clustering.png)

*Gambar: `docs/img/16_Hierarchical-Clustering.png`*

![Detail dendrogram](docs/img/16_Detail-Hierarchical-Clustering.png)

*Gambar: `docs/img/16_Detail-Hierarchical-Clustering.png` (dendrogram penuh, dua cabang berwarna)*

- **Apa:** menggabungkan hari secara bertahap, mulai dari pasangan paling mirip, sampai semuanya bergabung menjadi satu pohon (dendrogram).
- **Pengaturan:**

| Parameter | Nilai |
|---|---|
| Linkage | Ward (menggabungkan dua kelompok yang penggabungannya paling sedikit menambah keragaman di dalam kelompok) |
| Annotations | Date |
| Pruning | None |
| Selection | Top N = 2 |

- **Cara membaca dendrogram:** sumbu horizontal menunjukkan jarak penggabungan. Makin jauh ke kiri sebuah cabang bergabung, makin berbeda kedua kelompok itu. *Top N = 2* berarti pohon dipotong menjadi dua cabang teratas.

**Analogi.** Seperti menyusun silsilah keluarga dari bawah: saudara kandung digabung dulu, lalu sepupu, dan seterusnya, sampai menjadi satu keluarga besar.

#### 17 - Data Table Hierarchical

![Data Table Hierarchical](docs/img/17_Data-Table-Hierarchical.png)

*Gambar: `docs/img/17_Data-Table-Hierarchical.png`*

- **Yang terlihat:** "1418 instances (no missing data)", 4 meta attributes. Kolom baru: `Cluster` (C1/C2). Tidak ada kolom Silhouette di sini.

#### 18 - Box Plot Hierarchical

![Box Plot Hierarchical](docs/img/18_Box-Plot-Hierarchical.png)

*Gambar: `docs/img/18_Box-Plot-Hierarchical.png`*

- **Yang terlihat:** rata-rata Global_active_power C1 = -0,640621 dan C2 = 0,689394 (z-score). Karena itu **C1 = Konsumsi Rendah** dan **C2 = Konsumsi Tinggi**. Ini kebalikan dari k-Means.

#### 19 - Silhouette Plot Hierarchical

![Silhouette Plot Hierarchical](docs/img/19_Silhouette-Plot-Hierarchical.png)

*Gambar: `docs/img/19_Silhouette-Plot-Hierarchical.png` (jendela utama)*

![Detail Silhouette Plot Hierarchical](docs/img/19_Detail-Silhouette-Plot-Hierarchical.png)

*Gambar: `docs/img/19_Detail-Silhouette-Plot-Hierarchical.png` (tampilan penuh kedua cluster)*

- **Yang terlihat:** C1 (0.228) dan C2 (0.160). Kedua cluster punya batang negatif.

#### 20 - Edit Domain Hierarchical

![Edit Domain Hierarchical](docs/img/20_Edit-Domain-Hierarchical.png)

*Gambar: `docs/img/20_Edit-Domain-Hierarchical.png`*

- Sama dengan widget 13: `Month` diubah menjadi Categorical.

#### 21 - Distributions Hierarchical

![Distributions Hierarchical C1](docs/img/21_Distributions-Hierarchical-C1.png)

*Gambar: `docs/img/21_Distributions-Hierarchical-C1.png`*

![Distributions Hierarchical C2](docs/img/21_Distributions-Hierarchical-C2.png)

*Gambar: `docs/img/21_Distributions-Hierarchical-C2.png`*

- **Yang terlihat:** C1 = 735 hari (51,83%), C2 = 683 hari (48,17%).

### 10.4 Cabang DBSCAN

#### 22 - DBSCAN

![DBSCAN](docs/img/22_DBSCAN.png)

*Gambar: `docs/img/22_DBSCAN.png`*

- **Apa:** algoritma berbasis kepadatan. Cluster adalah daerah tempat banyak hari saling berdekatan.
- **Bagaimana:** (1) untuk setiap hari, hitung berapa tetangga dalam radius eps; (2) hari dengan tetangga cukup menjadi *core point*; (3) core point yang saling berdekatan disambung menjadi satu cluster; (4) hari yang dekat core point menjadi *border point*; (5) sisanya menjadi *noise*.

| Parameter | Nilai |
|---|---|
| Core point neighbors | 14 |
| Neighborhood distance (eps) | 1,58 |
| Distance Metric | Euclidean |
| Normalize features | OFF |

- **Grafik di kanan** adalah grafik *k-distance*: jarak setiap hari ke tetangga ke-k, diurutkan. Grafik ini membantu memilih eps. Grafik berubah antar pembukaan jendela, jadi **angka pada garis grafik tidak dikutip**. Nilai eps yang sah adalah yang diketik di kotak (1,58).

**Analogi.** Seperti mencari keramaian di alun-alun. Orang yang dikelilingi banyak orang dalam jarak dekat adalah pusat keramaian. Orang di pinggir keramaian ikut terhitung. Orang yang berdiri sendirian jauh dari siapa pun adalah noise.

<!-- TULIS SENDIRI: Bagaimana kelompok memilih eps 1,58 dan Core point neighbors 14? Ceritakan prosesnya dengan kalimat sendiri. -->

#### 23 - Data Table DBSCAN

![Data Table DBSCAN](docs/img/23_Data-Table-DBSCAN.png)

*Gambar: `docs/img/23_Data-Table-DBSCAN.png`*

- **Yang terlihat:** 1418 instances, "5 meta attributes (1.4 % missing data)". Kolom baru: `Cluster` dan `DBSCAN Core` (lihat bagian 8.3).

#### 24 - Distributions DBSCAN Cluster

![Distributions DBSCAN Cluster](docs/img/24_Distributions-DBSCAN-Cluster.png)

*Gambar: `docs/img/24_Distributions-DBSCAN-Cluster.png`*

- **Yang terlihat:** hanya satu batang, C1 = 1319 (93,02%).
- Ada peringatan "Data instances with missing values are ignored". Artinya, hari noise (Cluster = `?`) tidak digambar di sini. Untuk melihat noise, dipakai cabang Select Rows DBSCAN Noise.

#### 25 - Select Rows DBSCAN Noise

![Select Rows DBSCAN Noise](docs/img/25_Select-Rows-DBSCAN-Noise.png)

*Gambar: `docs/img/25_Select-Rows-DBSCAN-Noise.png`*

- **Pengaturan:** `Cluster is defined`.
- **Yang terlihat:** footer `1319 | 99 | 1418`. Sebanyak 1.319 hari punya cluster (*Matching Data*). Sebanyak 99 hari noise keluar lewat *Unmatched Data*.
- Footer ini adalah **bukti utama** jumlah noise.

#### 26 - Data Table DBSCAN Noise

- **Apa:** tabel 99 hari noise.
- **Gambar:** `docs/img/26_Data-Table-DBSCAN-Noise.png`. Isinya sudah benar (99 instances), tetapi judul jendela kosong. Status: ambil ulang (lihat [bagian 14](#14-status-screenshot)).

#### 27 - Column Statistics DBSCAN Noise

![Column Statistics DBSCAN Noise](docs/img/27_Column-Statistics-DBSCAN-Noise.png)

*Gambar: `docs/img/27_Column-Statistics-DBSCAN-Noise.png`*

- **Apa:** statistik kolom khusus untuk 99 hari noise (masih dalam z-score).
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
- Interpretasi: rata-rata hari noise berada di atas rata-rata pada banyak fitur konsumsi. Namun noise juga memuat hari dengan tegangan sangat rendah. Jadi noise **bukan** sekadar "hari boros".

#### 28 - Edit Domain DBSCAN Noise

- Sama dengan widget 13 dan 20: `Month` diubah menjadi Categorical, untuk 99 hari noise.
- **Gambar:** `docs/img/28_Edit-Domain-DBSCAN-Noise.png`. Isinya terlihat, tetapi judul jendela tidak terbaca. Status: ambil ulang (lihat [bagian 14](#14-status-screenshot)).

#### 29 - Distributions DBSCAN Noise

![Distributions DBSCAN Noise](docs/img/29_Distributions-DBSCAN-Noise.png)

*Gambar: `docs/img/29_Distributions-DBSCAN-Noise.png`*

- **Yang terlihat:** jumlah hari noise per bulan.

| Bulan | Jan | Feb | Mar | Apr | Mei | Jun | Jul | Agu | Sep | Okt | Nov | Des | Jumlah |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hari noise | 15 | 11 | 14 | 5 | 10 | 9 | 5 | 4 | 1 | 5 | 7 | 13 | 99 |

<!-- TULIS SENDIRI: Apa yang Anda lihat dari sebaran noise per bulan? Ingat: jangan menyebut penyebab pasti. -->

---

## 11. Hasil ringkas dan perbandingan

Semua angka dari `docs/FAKTA_HASIL.md` atau screenshot yang disebutkan. Nilai fitur dalam z-score.

### 11.1 k-Means (k = 2)

| Cluster | Label kita | Hari | Persen | Silhouette cluster |
|---|---|---|---|---|
| C1 | Konsumsi Tinggi | 603 | 42,52% | 0,140 (ada batang negatif) |
| C2 | Konsumsi Rendah | 815 | 57,48% | 0,340 |

Silhouette gabungan: 0,255.

### 11.2 Hierarchical (Ward, Top N = 2)

| Cluster | Label kita | Hari | Persen | Silhouette cluster |
|---|---|---|---|---|
| C1 | Konsumsi Rendah | 735 | 51,83% | 0,228 (ada batang negatif) |
| C2 | Konsumsi Tinggi | 683 | 48,17% | 0,160 (ada batang negatif) |

Silhouette gabungan sekitar 0,195. Angka ini hitungan manual (rata-rata berbobot), **bukan** keluaran widget.

### 11.3 DBSCAN (Core point neighbors 14, eps 1,58)

| Kelompok | Label kita | Hari | Persen |
|---|---|---|---|
| C1 | Hari Normal | 1.319 | 93,02% |
| Noise | Hari Anomali | 99 | 6,98% |

Sensitivitas eps: eps 1,576 memberi 1.315 hari dalam cluster dan 103 noise (selisih 4 hari dari eps 1,58). Ini menunjukkan batas kepadatan tidak tajam. Status di `FAKTA_HASIL.md`: pengamatan sesi dengan screenshot lama.

### 11.4 Tabel perbandingan tiga metode

| Aspek | k-Means | Hierarchical (Ward) | DBSCAN |
|---|---|---|---|
| Jumlah cluster | 2 (dipilih dari k = 2 sampai 8) | 2 (Top N = 2) | 1 cluster + noise |
| Ukuran kelompok | 603 tinggi / 815 rendah | 683 tinggi / 735 rendah | 1.319 normal / 99 noise |
| Arti C1 | Konsumsi Tinggi | Konsumsi **Rendah** | Hari Normal |
| Silhouette | 0,255 (gabungan, panel) | per cluster 0,228 dan 0,160 | tidak dilaporkan |
| Noise | tidak dihasilkan | tidak dihasilkan | 99 hari |
| Parameter utama | k, KMeans++, re-runs 10 | Euclidean, Ward | eps 1,58; core 14 |
| Perlu menentukan jumlah cluster di awal? | Ya | Ya, saat memotong pohon (Top N) | Tidak; ditentukan oleh eps dan core |

Interpretasi (dari `FAKTA_HASIL.md` bagian 5; **bukan fakta mutlak**):

- Kelompok konsumsi tinggi (k-Means dan Ward) tampak dominan pada Desember sampai Maret. Kelompok rendah dominan pada Mei sampai September. Hitungan per bulan untuk k-Means dan Ward: [BELUM ADA DATA].
- Ketiga metode mengarah ke pola musiman yang kontinu, bukan cluster yang terpisah tegas.
- DBSCAN pada pengaturan ini berfungsi sebagai pendeteksi hari anomali (kepadatan rendah), bukan pembentuk beberapa cluster.

---

## 12. Kesimpulan

<!-- TULIS SENDIRI: Jawab Rumusan Masalah no. 3: ciri setiap kelompok menurut Anda. Rujuk tabel 11.1 sampai 11.3. -->

<!-- TULIS SENDIRI: Jawab Rumusan Masalah no. 4 dan 5: dari ketiga metode, mana yang hasilnya paling mudah ditafsirkan untuk data ini, dan mengapa? -->

<!-- TULIS SENDIRI: Apa arti skor silhouette yang lemah bagi kesimpulan Anda? Jangan menulis "cluster terpisah dengan baik". -->

<!-- TULIS SENDIRI: Apa makna 99 hari noise bagi pemilik rumah? Ingat: noise = hari berkepadatan rendah, bukan otomatis konsumsi tinggi, dan penyebabnya tidak bisa dibuktikan. -->

---

## 13. Keterbatasan

1. **Silhouette lemah.** Semua skor silhouette k = 2 sampai 8 berada antara 0,206 dan 0,255. Skor k-Means (0,255) tepat di perbatasan. Jangan menyimpulkan bahwa cluster terpisah dengan baik.
2. **DBSCAN hanya satu cluster.** Hasilnya sensitif terhadap eps, dan batas kepadatan tidak tajam.
3. **Tabel silang tidak dikerjakan.** Kesesuaian pengelompokan per hari antara k-Means dan Hierarchical tidak diuji. Karena itu belum bisa dinyatakan bahwa kedua metode mengelompokkan hari yang sama.
4. **24 hari dibuang** (`Minutes_valid` < 1296). Tidak ada imputasi.
5. **Satu rumah tangga.** Hasil tidak bisa digeneralisasi ke rumah lain.
6. **Penyebab noise tidak terbukti.** Data tidak memuat keterangan aktivitas penghuni atau kejadian listrik.
7. **Uji-t/p-value Box Plot melingkar**, sehingga tidak dipakai sebagai bukti signifikansi.
8. **Kolom meta `Silhouette` k-Means** bukan skor silhouette sebenarnya dan tidak dilaporkan.
9. **Arti dan satuan variabel** belum diverifikasi di halaman UCI dari dalam repo ini.

<!-- TULIS SENDIRI: Keterbatasan mana yang paling memengaruhi kesimpulan kelompok Anda? Apa yang akan dilakukan bila ada waktu lebih? -->

---

## 14. Status screenshot

Status lengkap ada di `docs/DAFTAR_SCREENSHOT.md`. Gambar berikut **belum dipakai** di README:

| NN | File | Masalah | Tindakan |
|---|---|---|---|
| 01 | `docs/img/01_file.png` | Isinya identik dengan `00_workflow.png` (checksum sama); jendela widget File tidak ada | **Wajib ambil ulang**: buka widget File, pastikan "1442 instances" dan "15 features" terlihat |
| 06 | `docs/img/06_Save-Data.png` | Nama file tersimpan tidak terlihat | Ambil ulang dengan nama file terlihat (misalnya lewat dialog Save as) |
| 26 | `docs/img/26_Data-Table-DBSCAN-Noise.png` | Isi benar (99 instances), tetapi judul jendela kosong | Ambil ulang dengan judul jendela terlihat |
| 28 | `docs/img/28_Edit-Domain-DBSCAN-Noise.png` | Judul jendela tidak terbaca | Ambil ulang dengan judul jendela terlihat |

---

## 15. Referensi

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
