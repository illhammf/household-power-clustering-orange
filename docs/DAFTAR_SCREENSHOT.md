# DAFTAR_SCREENSHOT.md - Peta 29 widget ke file screenshot

Kolom "File nyata" berisi nama file yang **sebenarnya** ada di `docs/img/` (pola: `NN_Nama-Widget.png`; tambahan `Detail-` untuk tampilan diperbesar, `-C1`/`-C2` untuk dua tampilan hasil).
Nama file tidak diganti; daftar ini menyesuaikan diri dengan file yang ada.
Kolom "Harus terlihat" adalah syarat sebelum screenshot dipakai di README. Judul jendela Orange harus ikut tertangkap.
Status diperiksa dengan membuka setiap gambar (pemeriksaan visual, 15 Desember 2026).

**Pemeriksaan ulang 01, 06, 26, 28 (15 Desember 2026, sesi berikutnya):** keempat file **belum diganti**.
Waktu modifikasi dan ukuran file sama dengan pemeriksaan pertama, dan `01_file.png` masih ber-checksum sama dengan `00_workflow.png`.
Status keempatnya tetap "ambil ulang". Simpan gambar pengganti dengan **nama file yang sama**, lalu minta pemeriksaan ulang.

| NN | Widget (nama persis di canvas) | File nyata di `docs/img/` | Harus terlihat | Hasil pemeriksaan | Status |
|---|---|---|---|---|---|
| 00 | (seluruh canvas workflow) | `00_workflow.png` | judul file .ows; semua sambungan | Judul `ANALISIS_POLA_KONSUMSI_ENERGI_LISTRIK_RUMAH_TANGGA.ows - Orange` dan 29 widget terlihat | siap |
| 01 | File | `01_file.png` | household_power_daily.csv; 1442 instances; 15 features | **Isi gambar identik dengan `00_workflow.png`** (checksum sama). Jendela widget File tidak ada | **WAJIB ambil ulang** |
| 02 | Select Rows Minutes_valid | `02_Select-Rows-Minutes_valid.png` | Minutes_valid is at least 1296; footer `1418 \| 24 \| 1442` | Terlihat semua, judul terbaca | siap |
| 03 | Select Columns | `03_Select-Columns.png` | 7 fitur, 3 meta, 5 diabaikan | Ignored (5), Features (7), Metas (3) terlihat | siap |
| 04 | Data Table (Bersih) | `04_Data-Table-Bersih.png` | 1418 instances, tanpa missing | "1418 instances (no missing data)" terlihat | siap |
| 05 | Column Statistics Data Bersih | `05_Column-Statistics-Data-Bersih.png` | skala asli; mean Voltage 240,84 | Mean Voltage 240.840842 terlihat | siap |
| 06 | Save Data | `06_Save-Data.png` | nama file tersimpan terlihat | Nama file tersimpan **tidak** terlihat; hanya tombol Save dan input 1418 | ambil ulang (nama file belum terlihat) |
| 07 | Preprocess | `07_Preprocess.png` | Standardize mu=0, sigma^2=1 | Terlihat; blok Impute Missing Values juga ada | siap (blok Impute tidak berpengaruh) |
| 08 | Column Statistics Preprocessing | `08_Column-Statistics-Preprocessing.png` | mean 0,00; max GAP 5,337602 | Terlihat; Dispersion tampil `∞` | siap |
| 09 | k-Means | `09_k-Means.png` | k=2-8; skor 0,255 terpilih untuk k=2 | Terlihat | siap |
| 10 | Data Table k-Means | `10_Data-Table-k-Means.png` | kolom Cluster (kolom Silhouette tidak dipakai) | Terlihat; "1418 instances (no missing data)" | siap |
| 11 | Box Plot k-Means | `11_Box-Plot-k-Means.png` | Global_active_power per Cluster | Terlihat | siap |
| 12 | Silhouette Plot k-Means | `12_Silhouette-Plot-k-Means.png`, `12_Detail-Silhouette-Plot-k-Means.png` | label C1 (0,140) dan C2 (0,340) terbaca | Jendela utama hanya memperlihatkan C1 (0.140); file Detail memperlihatkan C1 (0.140) dan C2 (0.340) | siap (pakai keduanya) |
| 13 | Edit Domain k-Means | `13_Edit-Domain-k-Means.png` | Month -> Categorical | Terlihat | siap |
| 14 | Distributions k-Means | `14_Distributions-k-Means-C1.png`, `14_Distributions-k-Means-C2.png` | C1 = 603, C2 = 815 | Tooltip C1:603 (42.52 %) dan C2:815 (57.48 %) terlihat | siap |
| 15 | Distances | `15_Distances.png` | Rows, Euclidean | Terlihat | siap |
| 16 | Hierarchical Clustering | `16_Hierarchical-Clustering.png`, `16_Detail-Hierarchical-Clustering.png` | Ward; Top N = 2; dendrogram | Terlihat; Detail memperlihatkan dua cabang berwarna | siap |
| 17 | Data Table Hierarchical | `17_Data-Table-Hierarchical.png` | kolom Cluster C1/C2 | Terlihat | siap |
| 18 | Box Plot Hierarchical | `18_Box-Plot-Hierarchical.png` | Global_active_power per Cluster | Terlihat | siap |
| 19 | Silhouette Plot Hierarchical | `19_Silhouette-Plot-Hierarchical.png`, `19_Detail-Silhouette-Plot-Hierarchical.png` | label C1 (0,228) dan C2 (0,160) terbaca | Label terbaca di file Detail | siap (pakai keduanya) |
| 20 | Edit Domain Hierarchical | `20_Edit-Domain-Hierarchical.png` | Month -> Categorical | Terlihat | siap |
| 21 | Distributions Hierarchical | `21_Distributions-Hierarchical-C1.png`, `21_Distributions-Hierarchical-C2.png` | C1 = 735, C2 = 683 | Tooltip C1:735 (51.83 %) dan C2:683 (48.17 %) terlihat | siap |
| 22 | DBSCAN | `22_DBSCAN.png` | 14 / 1,58 / Euclidean / Normalize OFF | Terlihat | siap (grafik tidak dijadikan sumber angka) |
| 23 | Data Table DBSCAN | `23_Data-Table-DBSCAN.png` | 1418 instances; 1,4% missing | "5 meta attributes (1.4 % missing data)" terlihat; kolom DBSCAN Core terlihat | siap |
| 24 | Distributions DBSCAN Cluster | `24_Distributions-DBSCAN-Cluster.png` | C1 = 1319 (93,02%); peringatan missing values | Terlihat | siap |
| 25 | Select Rows DBSCAN Noise | `25_Select-Rows-DBSCAN-Noise.png` | Cluster is defined; footer `1319 \| 99 \| 1418` | Terlihat | siap |
| 26 | Data Table DBSCAN Noise | `26_Data-Table-DBSCAN-Noise.png` | **99 instances**; judul jendela terlihat | "99 instances" **sudah benar**; tetapi **judul jendela kosong** (bilah judul tanpa teks) | **ambil ulang** (judul saja; isi sudah benar) |
| 27 | Column Statistics DBSCAN Noise | `27_Column-Statistics-DBSCAN-Noise.png` | bagian atas tabel (GAP, Voltage, reactive) terlihat | Judul `Column Statistics DBSCAN Noise - Orange` terbaca; baris teratas Global_reactive_power, Global_active_power, Voltage terlihat; footer 99 | siap |
| 28 | Edit Domain DBSCAN Noise | `28_Edit-Domain-DBSCAN-Noise.png` | judul jendela terlihat | Judul jendela **tidak terbaca** (hanya ikon dan karakter terpotong); isi Month -> Categorical dan footer 99 terlihat | **ambil ulang** (judul) |
| 29 | Distributions DBSCAN Noise | `29_Distributions-DBSCAN-Noise.png` | jumlah per bulan total 99 | Batang per bulan terlihat; input 99 | siap |

Selama status masih "WAJIB/ambil ulang", jangan memakai gambar itu di README.
