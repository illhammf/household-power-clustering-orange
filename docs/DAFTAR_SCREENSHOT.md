# DAFTAR_SCREENSHOT.md - Peta 29 widget ke file screenshot

Penamaan file di `docs/img/` (huruf kecil, tanpa spasi, tanpa tanda kurung):
`NN_nama-widget_pengaturan.png` dan `NN_nama-widget_hasil.png` (tambahkan `_hasil2` bila ada dua tampilan hasil).
Kolom "Harus terlihat" adalah syarat sebelum screenshot dipakai di README. Judul jendela Orange harus ikut tertangkap.

| NN | Widget (nama persis di canvas) | Nama dasar file | Harus terlihat | Status |
|---|---|---|---|---|
| 01 | File | 01_file | household_power_daily.csv; 1442 instances; 15 features | siap |
| 02 | Select Rows Minutes_valid | 02_select-rows-minutes-valid | Minutes_valid is at least 1296; footer `1418 \| 24 \| 1442` | siap |
| 03 | Select Columns | 03_select-columns | 7 fitur, 3 meta, 5 diabaikan | siap |
| 04 | Data Table (Bersih) | 04_data-table-bersih | 1418 instances, tanpa missing | siap |
| 05 | Column Statistics Data Bersih | 05_column-statistics-data-bersih | skala asli; mean Voltage 240,84 | siap |
| 06 | Save Data | 06_save-data | nama file tersimpan terlihat | ambil ulang jika nama file diganti |
| 07 | Preprocess | 07_preprocess | Standardize mu=0, sigma^2=1 | siap (blok Impute tidak berpengaruh) |
| 08 | Column Statistics Preprocessing | 08_column-statistics-preprocessing | mean 0,00; max GAP 5,337602 | siap |
| 09 | k-Means | 09_k-means | k=2-8; skor 0,255 terpilih untuk k=2 | siap |
| 10 | Data Table k-Means | 10_data-table-k-means | kolom Cluster (kolom Silhouette tidak dipakai) | siap |
| 11 | Box Plot k-Means | 11_box-plot-k-means | Global_active_power per Cluster | siap |
| 12 | Silhouette Plot k-Means | 12_silhouette-plot-k-means | label C1 (0,140) dan C2 (0,340) terbaca | perbesar label |
| 13 | Edit Domain k-Means | 13_edit-domain-k-means | Month -> Categorical | siap |
| 14 | Distributions k-Means | 14_distributions-k-means | C1 = 603, C2 = 815 | siap |
| 15 | Distances | 15_distances | Rows, Euclidean | siap |
| 16 | Hierarchical Clustering | 16_hierarchical-clustering | Ward; Top N = 2; dendrogram | siap |
| 17 | Data Table Hierarchical | 17_data-table-hierarchical | kolom Cluster C1/C2 | siap |
| 18 | Box Plot Hierarchical | 18_box-plot-hierarchical | Global_active_power per Cluster | siap |
| 19 | Silhouette Plot Hierarchical | 19_silhouette-plot-hierarchical | label C1 (0,228) dan C2 (0,160) terbaca | perbesar label |
| 20 | Edit Domain Hierarchical | 20_edit-domain-hierarchical | Month -> Categorical | siap |
| 21 | Distributions Hierarchical | 21_distributions-hierarchical | C1 = 735, C2 = 683 | siap |
| 22 | DBSCAN | 22_dbscan | 14 / 1,58 / Euclidean / Normalize OFF | siap (grafik tidak dijadikan sumber angka) |
| 23 | Data Table DBSCAN | 23_data-table-dbscan | 1418 instances; 1,4% missing | siap |
| 24 | Distributions DBSCAN Cluster | 24_distributions-dbscan-cluster | C1 = 1319 (93,02%); peringatan missing values | siap |
| 25 | Select Rows DBSCAN Noise | 25_select-rows-dbscan-noise | Cluster is defined; footer `1319 \| 99 \| 1418` | siap |
| 26 | Data Table DBSCAN Noise | 26_data-table-dbscan-noise | **99 instances**; judul jendela terlihat | **WAJIB ambil ulang** (versi lama berisi 103) |
| 27 | Column Statistics DBSCAN Noise | 27_column-statistics-dbscan-noise | bagian atas tabel (GAP, Voltage, reactive) terlihat | **ambil ulang** (versi lama ter-scroll) |
| 28 | Edit Domain DBSCAN Noise | 28_edit-domain-dbscan-noise | judul jendela terlihat | **ambil ulang** (judul terpotong) |
| 29 | Distributions DBSCAN Noise | 29_distributions-dbscan-noise | jumlah per bulan total 99 | siap |

Selama status masih "WAJIB/ambil ulang", jangan memakai gambar itu di README.
