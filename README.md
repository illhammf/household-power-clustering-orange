# Analisis Pola Konsumsi Energi Listrik Rumah Tangga Menggunakan K-Means, Hierarchical Clustering, dan DBSCAN dengan Orange Data Mining

> **Status: draf bahan.** Dibuat oleh Claude Code dari `docs/FAKTA_HASIL.md`, `workflow/*.ows`, keluaran `--help` skrip, dan laporan kelompok.
> Bagian bertanda `<!-- TULIS SENDIRI -->` sengaja dikosongkan. Baca, pahami, lalu tulis ulang dengan kalimat sendiri sebelum dikumpulkan.

## 1. Identitas

| Item | Isi |
|---|---|
| Mata kuliah | Data Mining (CR001) |
| Dosen pengampu | Dr. Rahmat Budiarsa, S.Kom. (sesuai sampul laporan) |
| Program studi / universitas | Teknik Informatika, Fakultas Ilmu Komputer, Universitas Esa Unggul |
| Kelompok | Kelompok 1 (sesuai nama file laporan) |
| Anggota kelompok | [ISI OLEH PENGGUNA] |

## 2. Ringkasan proyek dan tujuan

Proyek ini mengelompokkan **hari** pemakaian listrik satu rumah tangga. Tidak ada label kelas. Karena itu pendekatannya *unsupervised learning*: kelompok dibentuk dari kemiripan data itu sendiri.

Tiga algoritma dibandingkan pada data yang sama, semuanya di Orange Data Mining:

- **k-Means**: membagi data menurut jarak ke pusat kelompok (centroid).
- **Hierarchical Clustering**: menyusun kelompok berjenjang; hubungan antarkelompok terlihat di dendrogram.
- **DBSCAN**: membentuk kelompok dari daerah yang padat dan menandai titik di daerah jarang sebagai *noise*.

Tujuan penelitian (BAB I, subbab 1.3, diringkas):

1. Menyiapkan dataset agar siap di-cluster (pemeriksaan data, nilai kosong, agregasi harian, seleksi atribut, normalisasi).
2. Menerapkan ketiga algoritma di Orange.
3. Menguraikan ciri tiap kelompok.
4. Membandingkan struktur cluster, jumlah kelompok, noise, dan ukuran evaluasi internal.
5. Menetapkan algoritma yang paling cocok berdasarkan hasil eksperimen.

> **Catatan koreksi untuk BAB I.** BAB I menulis bahwa atribut sub-metering **dijumlahkan** menjadi total harian. Workflow yang sebenarnya dijalankan memakai **rata-rata harian** (`Sub_metering_*_mean`).
> Tidak ada imputasi: hari dengan `Minutes_valid` < 1296 dibuang. BAB I perlu diperbarui agar sesuai dengan workflow.

## 3. Dataset

| Item | Isi |
|---|---|
| Nama | Individual Household Electric Power Consumption |
| Sumber | UCI Machine Learning Repository (Hebrail dan Berard, 2006; lihat Referensi [2]) |
| Isi (BAB I) | 2.075.259 catatan per menit dari satu rumah tangga di Sceaux, Prancis, Desember 2006 sampai November 2010 |
| Pendekatan | Unsupervised (tanpa label) |
| Lisensi | [ISI OLEH PENGGUNA setelah dicek di halaman dataset] |

Fakta prapemrosesan (sumber: `docs/FAKTA_HASIL.md`):

| Tahap | Nilai |
|---|---|
| Baris mentah (per menit) | 2.075.259 |
| Baris mentah yang memuat nilai hilang | 25.979 |
| Setelah agregasi harian | 1.442 hari x 15 kolom |
| Filter | `Minutes_valid` is at least 1296 (90% dari 1440 menit) |
| Hari dipakai / dibuang | 1.418 / 24 |
| Agregasi | rata-rata harian; tanpa imputasi |
| Standardisasi (Preprocess) | Standardize ke mu = 0, sigma^2 = 1 |

Pembagian kolom di widget Select Columns:

| Peran | Kolom |
|---|---|
| Fitur (7) | Global_reactive_power, Global_active_power, Voltage, Sub_metering_1_mean, Global_intensity, Sub_metering_2_mean, Sub_metering_3_mean |
| Meta (3) | Date, Month, Minutes_valid |
| Diabaikan (5) | Sub_metering_1/2/3_sum, Minutes_total, Missing_pct |

## 4. Struktur repo

```
README.md
CLAUDE.md                      aturan kerja Claude Code di repo ini
data/raw/                      data mentah .txt (diabaikan git)
data/processed/                household_power_daily.csv dan file .tab hasil widget Save Data
scripts/convert_household.py   TXT per menit -> CSV harian
workflow/*.ows                 workflow Orange
docs/laporan/                  PDF laporan kelompok
docs/img/                      screenshot per widget
docs/widgets/                  dokumentasi per widget (belum dibuat)
docs/FAKTA_HASIL.md            sumber tunggal angka terverifikasi
docs/DAFTAR_SCREENSHOT.md      peta 29 widget -> screenshot
```

## 5. Cara menjalankan

### 5.1 Konversi data mentah menjadi CSV harian

Argumen berikut disalin dari `python scripts/convert_household.py --help`:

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

- Skrip memakai `pandas` (`pip install pandas`).
- Hasil ditulis di **folder yang sama dengan file input**. Dengan `--skip-minute`, hanya `household_power_daily.csv` yang dibuat.
- Salin `household_power_daily.csv` ke `data/processed/` bila file input berada di tempat lain.
- Skrip mengubah format tanggal `dd/mm/yyyy` menjadi `yyyy-mm-dd` dan menambah kolom `Month`.
- Skrip belum dijalankan ulang di sesi penyusunan README ini. Angka 2.075.259 dan 25.979 berasal dari keluaran terminal yang dijalankan pengguna (lihat `FAKTA_HASIL.md`).

### 5.2 Membuka workflow di Orange

1. Pasang Orange Data Mining. Versi yang dipakai: [ISI OLEH PENGGUNA].
2. Buka `workflow/ANALISIS_POLA_KONSUMSI_ENERGI_LISTRIK_RUMAH_TANGGA.ows`.
3. Pada widget **File**, arahkan sumber data ke `data/processed/household_power_daily.csv`.
4. Hasil pada layar harus cocok dengan footer widget Select Rows `1418 | 24 | 1442`.

## 6. Alur workflow

Gambaran seluruh canvas: ![Workflow](docs/img/00_workflow.png)

Sambungan di bawah diambil dari `workflow/*.ows` (bukan dari ingatan). Total ada 29 widget.

### 6.1 Persiapan data

| Dari (output) | Ke (input) |
|---|---|
| File (Data) | Select Rows Minutes_valid |
| Select Rows Minutes_valid (Matching Data) | Select Columns |
| Select Columns (Data) | Data Table (Bersih), Column Statistics Data Bersih, Preprocess, Save Data |
| Preprocess (Preprocessed Data) | Column Statistics Preprocessing, k-Means, Distances, DBSCAN |

### 6.2 k-Means

| Dari | Ke |
|---|---|
| k-Means (Data) | Data Table k-Means, Silhouette Plot k-Means, Box Plot k-Means, Edit Domain k-Means |
| Edit Domain k-Means | Distributions k-Means |

### 6.3 Hierarchical Clustering

| Dari | Ke |
|---|---|
| Preprocess | Distances |
| Distances (Distances) | Hierarchical Clustering |
| Hierarchical Clustering (Selected Data) | Data Table Hierarchical, Box Plot Hierarchical, Silhouette Plot Hierarchical, Edit Domain Hierarchical |
| Edit Domain Hierarchical | Distributions Hierarchical |

### 6.4 DBSCAN

| Dari | Ke |
|---|---|
| DBSCAN (Data) | Data Table DBSCAN, Distributions DBSCAN Cluster, Select Rows DBSCAN Noise |
| Select Rows DBSCAN Noise (Unmatched Data) | Data Table DBSCAN Noise, Column Statistics DBSCAN Noise, Edit Domain DBSCAN Noise |
| Edit Domain DBSCAN Noise | Distributions DBSCAN Noise |

## 7. Penjelasan per widget

Dokumentasi per widget akan ada di `docs/widgets/NN_nama.md` (folder belum dibuat). Nomor mengikuti `docs/DAFTAR_SCREENSHOT.md`.

| NN | Widget | Dokumen |
|---|---|---|
| 01 | File | `docs/widgets/01_file.md` (belum ada) |
| 02 | Select Rows Minutes_valid | `docs/widgets/02_select-rows-minutes-valid.md` (belum ada) |
| 03 | Select Columns | `docs/widgets/03_select-columns.md` (belum ada) |
| 04 | Data Table (Bersih) | `docs/widgets/04_data-table-bersih.md` (belum ada) |
| 05 | Column Statistics Data Bersih | `docs/widgets/05_column-statistics-data-bersih.md` (belum ada) |
| 06 | Save Data | `docs/widgets/06_save-data.md` (belum ada) |
| 07 | Preprocess | `docs/widgets/07_preprocess.md` (belum ada) |
| 08 | Column Statistics Preprocessing | `docs/widgets/08_column-statistics-preprocessing.md` (belum ada) |
| 09 | k-Means | `docs/widgets/09_k-means.md` (belum ada) |
| 10 | Data Table k-Means | `docs/widgets/10_data-table-k-means.md` (belum ada) |
| 11 | Box Plot k-Means | `docs/widgets/11_box-plot-k-means.md` (belum ada) |
| 12 | Silhouette Plot k-Means | `docs/widgets/12_silhouette-plot-k-means.md` (belum ada) |
| 13 | Edit Domain k-Means | `docs/widgets/13_edit-domain-k-means.md` (belum ada) |
| 14 | Distributions k-Means | `docs/widgets/14_distributions-k-means.md` (belum ada) |
| 15 | Distances | `docs/widgets/15_distances.md` (belum ada) |
| 16 | Hierarchical Clustering | `docs/widgets/16_hierarchical-clustering.md` (belum ada) |
| 17 | Data Table Hierarchical | `docs/widgets/17_data-table-hierarchical.md` (belum ada) |
| 18 | Box Plot Hierarchical | `docs/widgets/18_box-plot-hierarchical.md` (belum ada) |
| 19 | Silhouette Plot Hierarchical | `docs/widgets/19_silhouette-plot-hierarchical.md` (belum ada) |
| 20 | Edit Domain Hierarchical | `docs/widgets/20_edit-domain-hierarchical.md` (belum ada) |
| 21 | Distributions Hierarchical | `docs/widgets/21_distributions-hierarchical.md` (belum ada) |
| 22 | DBSCAN | `docs/widgets/22_dbscan.md` (belum ada) |
| 23 | Data Table DBSCAN | `docs/widgets/23_data-table-dbscan.md` (belum ada) |
| 24 | Distributions DBSCAN Cluster | `docs/widgets/24_distributions-dbscan-cluster.md` (belum ada) |
| 25 | Select Rows DBSCAN Noise | `docs/widgets/25_select-rows-dbscan-noise.md` (belum ada) |
| 26 | Data Table DBSCAN Noise | `docs/widgets/26_data-table-dbscan-noise.md` (belum ada) |
| 27 | Column Statistics DBSCAN Noise | `docs/widgets/27_column-statistics-dbscan-noise.md` (belum ada) |
| 28 | Edit Domain DBSCAN Noise | `docs/widgets/28_edit-domain-dbscan-noise.md` (belum ada) |
| 29 | Distributions DBSCAN Noise | `docs/widgets/29_distributions-dbscan-noise.md` (belum ada) |

## 8. Hasil ringkas

Semua angka berasal dari `docs/FAKTA_HASIL.md`. Nilai kolom hasil Preprocess berupa **z-score** (satuan sigma), bukan satuan asli.

### 8.1 k-Means (k = 2)

| Parameter | Nilai |
|---|---|
| Rentang k diuji | 2 sampai 8 |
| Normalize columns | OFF |
| Inisialisasi | KMeans++ |
| Re-runs | 10 |
| Max iterations | 500 |

Skor silhouette per k (silhouette = ukuran seberapa pas sebuah titik berada di kelompoknya dibanding kelompok lain; makin dekat 1 makin baik):

| k | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| Silhouette | 0,255 | 0,207 | 0,208 | 0,219 | 0,228 | 0,206 | 0,211 |

k = 2 dipilih karena silhouette tertinggi (0,255).

| Cluster | Arti | Jumlah hari | Persen | Silhouette cluster |
|---|---|---|---|---|
| C1 | konsumsi **tinggi** | 603 | 42,52% | 0,140 (ada batang negatif) |
| C2 | konsumsi **rendah** | 815 | 57,48% | 0,340 |

Rata-rata Global_active_power (z-score): C1 sekitar +0,8535; C2 sekitar -0,6315.

### 8.2 Hierarchical Clustering (Ward, Top N = 2)

| Parameter | Nilai |
|---|---|
| Jarak (widget Distances) | Rows, Euclidean (tidak dinormalisasi) |
| Linkage | Ward |
| Selection | Top N = 2 |

| Cluster | Arti | Jumlah hari | Persen | Silhouette cluster |
|---|---|---|---|---|
| C1 | konsumsi **rendah** | 735 | 51,83% | 0,228 (ada batang negatif) |
| C2 | konsumsi **tinggi** | 683 | 48,17% | 0,160 (ada batang negatif) |

Rata-rata Global_active_power (z-score): C1 = -0,640621; C2 sekitar +0,69.

> **Awas label terbalik.** Di k-Means, C1 = konsumsi tinggi. Di Hierarchical (Ward), C1 = konsumsi **rendah** dan C2 = konsumsi tinggi. Selalu sebut artinya, bukan hanya "C1/C2".
> Silhouette gabungan Hierarchical (sekitar 0,195) adalah hitungan manual rata-rata berbobot, **bukan** keluaran widget. Tidak dipakai sebagai skor resmi.

### 8.3 DBSCAN

| Parameter | Nilai |
|---|---|
| Core point neighbors | 14 |
| Neighborhood distance (eps) | 1,58 |
| Metrik | Euclidean |
| Normalize features | OFF |

| Hasil | Jumlah hari | Persen |
|---|---|---|
| Cluster C1 | 1.319 | 93,02% |
| Noise | 99 | 6,98% |

Verifikasi: footer Select Rows DBSCAN Noise menampilkan `1319 | 99 | 1418`.

Jumlah noise per bulan (Januari sampai Desember): 15, 11, 14, 5, 10, 9, 5, 4, 1, 5, 7, 13 (jumlah 99).

Rata-rata fitur pada noise (z-score): Sub_metering_1 1,620430; Global_intensity 1,647108; Sub_metering_2 1,341772; Sub_metering_3 0,563730.

Hari dengan Global_active_power tertinggi (5,337602; 2006-12-23) termasuk noise.

Rata-rata Global_active_power, Global_reactive_power, dan Voltage pada 99 noise: **[BELUM ADA DATA - perlu screenshot Column Statistics DBSCAN Noise bagian atas]**.

Sensitivitas eps: eps 1,576 memberi 1.315 hari dalam cluster dan 103 noise (selisih 4 hari dari eps 1,58). Ini menunjukkan batas kepadatan tidak tajam. (Status di `FAKTA_HASIL.md`: pengamatan sesi, screenshot lama.)

> Nilai eps yang sah adalah yang diketik di kotak (1,58), diverifikasi lewat footer Select Rows. Grafik k-distance berubah antar pembukaan jendela, jadi puncak kurvanya tidak dikutip.

### 8.4 Perbandingan tiga metode

| Aspek | k-Means | Hierarchical (Ward) | DBSCAN |
|---|---|---|---|
| Jumlah cluster | 2 (dipilih) | 2 (Top N = 2) | 1 cluster + noise |
| Ukuran | 603 (tinggi) / 815 (rendah) | 735 (rendah) / 683 (tinggi) | 1.319 / noise 99 |
| Silhouette | 0,255 (gabungan, panel) | per cluster 0,228 dan 0,160 | tidak dilaporkan |
| Noise | tidak ada | tidak ada | ada (99 hari) |
| Parameter utama | k, KMeans++, re-runs 10 | Ward, Euclidean | eps 1,58; core 14 |

Interpretasi (bukan fakta mutlak, dari `FAKTA_HASIL.md` bagian 5):

- Kelompok konsumsi tinggi (k-Means dan Ward) tampak dominan pada Desember sampai Maret; kelompok rendah dominan Mei sampai September. Penghitungan per bulan belum ada di dokumen fakta.
- Ketiga metode mengarah ke pola musiman yang kontinu, bukan cluster yang terpisah tegas.
- DBSCAN berfungsi sebagai pendeteksi hari anomali (kepadatan rendah) pada pengaturan ini.

<!-- TULIS SENDIRI: Dari ketiga metode, mana yang paling mudah ditafsirkan untuk data ini? Beri alasan dengan kalimat sendiri, merujuk tabel 8.4. (Rumusan Masalah no. 5) -->

<!-- TULIS SENDIRI: Mengapa k = 2 dipilih padahal selisih silhouette antar-k sangat kecil? Apa artinya bagi keyakinan kita pada hasil? -->

<!-- TULIS SENDIRI: Apa arti 99 hari noise? Ingat: noise berarti hari berkepadatan rendah (ekstrem pada fitur mana pun), bukan otomatis "konsumsi tinggi". -->

## 9. Keterbatasan

1. Semua skor silhouette lemah (0,206 sampai 0,255 untuk k = 2 sampai 8). Jangan menyimpulkan bahwa cluster terpisah dengan baik. Skor k-Means (0,255) tepat di perbatasan.
2. DBSCAN hanya membentuk satu cluster, dan hasilnya sensitif terhadap eps (batas kepadatan tidak tajam).
3. Kesesuaian pengelompokan per hari antara k-Means dan Hierarchical **tidak diuji** (tabel silang tidak dikerjakan). Karena itu belum bisa dinyatakan bahwa kedua metode mengelompokkan hari yang sama.
4. 24 hari dibuang (`Minutes_valid` < 1296); tidak ada imputasi.
5. Data satu rumah tangga; hasil tidak bisa digeneralisasi.
6. Penyebab hari noise tidak bisa dibuktikan dari data ini.
7. Uji-t atau p-value di Box Plot bersifat melingkar (cluster dibentuk dari fitur yang sama), jadi tidak dipakai sebagai bukti signifikansi.
8. Kolom meta `Silhouette` di Data Table k-Means bukan skor silhouette sebenarnya, dan tidak dilaporkan.

<!-- TULIS SENDIRI: Dari daftar di atas, keterbatasan mana yang paling memengaruhi kesimpulan kelompok Anda? Mengapa? -->

## 10. Referensi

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
