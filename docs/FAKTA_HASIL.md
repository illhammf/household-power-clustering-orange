# FAKTA_HASIL.md - Sumber tunggal angka terverifikasi

Aturan: hanya angka di file ini (atau yang terlihat jelas di `docs/img/`) yang boleh masuk README dan dokumentasi.
Kolom **Sumber**: `PDF hlm. N` = halaman PDF "Widget dan Isi - Fiks" (screenshot Orange); `Terminal` = keluaran `convert_household.py` yang dijalankan pengguna;
`Catatan sesi` = temuan dari sesi analisis yang **belum** terbukti oleh screenshot final (verifikasi dulu sebelum dipakai).
Satuan: kolom hasil Preprocess berupa **z-score (σ)**, bukan satuan asli.

## 1. Data dan prapemrosesan

| Fakta | Nilai | Sumber |
|---|---|---|
| Periode data | 2006-2010 (Desember 2006 sampai November 2010) | BAB I laporan kelompok (`docs/laporan/`) |
| Baris data mentah (per menit) | 2.075.259 | Terminal |
| Baris mentah yang memuat nilai hilang | 25.979 | Terminal |
| Hari setelah agregasi harian | 1.442 hari x 15 kolom | Terminal; PDF hlm. 2 (File: 1442 instances, 15 features) |
| Filter Select Rows | `Minutes_valid` is at least 1296 (90% dari 1440 menit) | PDF hlm. 2 |
| Hasil filter | 1.418 hari dipakai, 24 hari dibuang | PDF hlm. 2 (footer `1418 \| 24 \| 1442`) |
| Fitur (7) | Global_reactive_power, Global_active_power, Voltage, Sub_metering_1_mean, Global_intensity, Sub_metering_2_mean, Sub_metering_3_mean | PDF hlm. 3 |
| Meta (3) | Date, Month, Minutes_valid | PDF hlm. 3 |
| Kolom diabaikan (5) | Sub_metering_1/2/3_sum, Minutes_total, Missing_pct | PDF hlm. 3 |
| Agregasi | rata-rata harian (bukan penjumlahan); tanpa imputasi | Konfirmasi pengguna di sesi analisis |
| Preprocess | Normalize Features: Standardize ke mu=0, sigma^2=1 | PDF hlm. 4 |

Statistik data bersih (skala asli, 1.418 hari; PDF hlm. 4): mean Global_reactive_power 0,123682; Global_active_power 1,091300; Voltage 240,840842;
Sub_metering_1_mean 1,121068; Global_intensity 4,626390; Sub_metering_2_mean 1,297055; Sub_metering_3_mean 6,459913.
Nilai ekstrem terstandardisasi (PDF hlm. 5): Global_active_power max 5,337602; Voltage min -4,800452; Sub_metering_1 max 6,013858; Global_reactive_power max 4,89442;
Global_intensity max 5,452092; Sub_metering_2 max 4,888140; Sub_metering_3 max 3,924569.

## 2. k-Means (k = 2)

| Fakta | Nilai | Sumber |
|---|---|---|
| Pengaturan | k = 2-8 diuji; Normalize columns OFF; KMeans++; re-runs 10; max iterations 500 | PDF hlm. 5 |
| Silhouette per k (2 sampai 8) | 0,255; 0,207; 0,208; 0,219; 0,228; 0,206; 0,211 | PDF hlm. 5 |
| k terpilih | 2 (silhouette tertinggi, 0,255) | PDF hlm. 5 |
| Data Table k-Means | 1418 instances (no missing data) | PDF hlm. 6; screenshot `10_Data-Table-k-Means.png` |
| Ukuran cluster | C1 = 603 hari (42,52%) = **konsumsi tinggi**; C2 = 815 hari (57,48%) = **konsumsi rendah** | PDF hlm. 9-10 |
| Rata-rata Global_active_power (z) | C1 0,853505; C2 -0,631489 | PDF hlm. 6 (Box Plot); gambar 11 (`docs/img/11_Box-Plot-k-Means.png`) |
| Silhouette per cluster | C1 = 0,140 (ada batang negatif); C2 = 0,340 | Screenshot Silhouette Plot k-Means (label kecil di PDF hlm. 7-8; pastikan terbaca) |
| Silhouette gabungan | 0,255 (= skor panel) | PDF hlm. 5 |

## 3. Hierarchical Clustering (Ward, Euclidean, Top N = 2)

| Fakta | Nilai | Sumber |
|---|---|---|
| Pengaturan | Distances: Rows, Euclidean (tidak dinormalisasi); Linkage Ward; Selection Top N = 2 | PDF hlm. 10-11 |
| Ukuran cluster | C1 = 735 hari (51,83%) = **konsumsi rendah**; C2 = 683 hari (48,17%) = **konsumsi tinggi** | PDF hlm. 16-17 |
| Rata-rata Global_active_power (z) | C1 = -0,640621; C2 = 0,689394 | PDF hlm. 13 (Box Plot); gambar 18 (`docs/img/18_Box-Plot-Hierarchical.png`) |
| Silhouette per cluster | C1 = 0,228; C2 = 0,160 (batang negatif di kedua cluster) | Screenshot Silhouette Plot Hierarchical (label kecil di PDF hlm. 14-15) |
| Silhouette gabungan | sekitar 0,195 | Hitungan manual (rata-rata berbobot), **bukan** keluaran widget |

## 4. DBSCAN (Core point neighbors 14, Neighborhood distance 1,58, Euclidean, Normalize features OFF)

| Fakta | Nilai | Sumber |
|---|---|---|
| Hasil utama | 1 cluster (C1) = 1.319 hari (93,02%); noise = 99 hari (6,98%) | PDF hlm. 18-19 (Data Table, Distributions, footer Select Rows `1319 \| 99 \| 1418`) |
| Noise per bulan (Jan-Des) | 15, 11, 14, 5, 10, 9, 5, 4, 1, 5, 7, 13 (jumlah 99) | PDF hlm. 21 |
| Rata-rata fitur pada noise (z) | Sub_metering_1 1,620430; Global_intensity 1,647108; Sub_metering_2 1,341772; Sub_metering_3 0,563730; Month 5,68 | PDF hlm. 20; gambar 27 (`docs/img/27_Column-Statistics-DBSCAN-Noise.png`) |
| Rata-rata GAP, reactive, Voltage pada noise (z) | Global_active_power 1,608071; Global_reactive_power 0,89953; Voltage -0,511398 | gambar 27 (`docs/img/27_Column-Statistics-DBSCAN-Noise.png`; judul jendela terbaca, footer 99) |
| Voltage minimum pada noise (z) | -4,800452 (sama dengan minimum Voltage seluruh data) | gambar 27; gambar 08 |
| Nilai ekstrem global | Global_active_power max (5,337602, hari 2006-12-23) berada di noise | PDF hlm. 5 dan 18 |
| Sensitivitas eps | eps 1,576 memberi 1.315 + 103 noise (selisih 4 hari) | Pengamatan sesi; screenshot lama (bukan PDF final) |
| Uji eps lain (sensitivitas) | eps 1,0: 2 cluster (947 dan 29), noise 442; eps 2,0: 1.392 + 26 noise; eps 2,5: 1.412 + 6 noise | Catatan sesi; **screenshot tidak ada di PDF final** |

Catatan sesi sebelumnya (rata-rata GAP sekitar 1,61; reactive sekitar 0,90; Voltage sekitar -0,51) **sudah terverifikasi** oleh gambar 27 dan diganti dengan angka persis di tabel di atas.
Catatan sesi yang **masih belum terverifikasi**: terdapat 17 hari bertegangan sangat rendah (Voltage <= -2,29 sigma; Mei-Juli 2007 dan dua hari lain).
Gambar 26 hanya menampilkan 36 baris pertama noise, jadi jumlah 17 hari itu belum bisa dibuktikan dari screenshot. Jangan dipakai sebelum ada bukti.

## 5. Temuan interpretatif (status: interpretasi, bukan fakta mutlak)

- Kelompok konsumsi tinggi di k-Means dan Ward dominan di bulan Des-Mar; kelompok rendah dominan Mei-Sep (dari grafik per bulan; hitung per bulan belum ada di dokumen ini).
- Ketiga metode mengarah ke pola musiman yang kontinu, bukan cluster yang terpisah tegas (silhouette 0,206-0,255).
- DBSCAN berfungsi sebagai pendeteksi hari anomali (kepadatan rendah), bukan pembentuk beberapa cluster pada pengaturan ini.

## 6. Keterbatasan yang harus disebut

1. Semua skor silhouette lemah (batas aturan umum: <= 0,25 tidak ada struktur berarti; 0,26-0,50 lemah). k-Means (0,255) tepat di perbatasan.
2. DBSCAN hanya membentuk satu cluster; hasil sensitif terhadap eps dan batas kepadatan tidak tajam.
3. Kesesuaian pengelompokan per hari antara k-Means dan Hierarchical tidak diuji (tabel silang tidak dikerjakan).
4. 24 hari dibuang (Minutes_valid < 1296); tidak ada imputasi.
5. Data satu rumah tangga; tidak bisa digeneralisasi.
