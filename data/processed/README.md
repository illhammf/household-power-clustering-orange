# data/processed - Data hasil olahan

Folder ini berisi data yang **sudah diolah** dari data mentah UCI. Data mentah sendiri (`household_power_consumption.txt`) ada di `data/raw/` dan tidak ikut di-commit (lihat `.gitignore`).

> Jangan mengedit file di folder ini secara manual. Bila perlu dibuat ulang, jalankan `scripts/convert_household.py` (lihat [`scripts/README.md`](../../scripts/README.md)) atau widget Save Data di Orange.

## Ringkasan: dua file, dua tahap

| File | Dibuat oleh | Tahap | Ukuran isi | Skala angka | Dipakai untuk |
|---|---|---|---|---|---|
| `household_power_daily.csv` | skrip Python `scripts/convert_household.py` | **sebelum** Orange | 1.442 hari x 15 kolom | asli (kW, V, A, Wh) | Input widget **File** di workflow Orange |
| `household_power_daily.tab` | widget **Save Data** di Orange | **di dalam** Orange, setelah Select Rows dan Select Columns | 1.418 hari x 10 kolom (7 fitur + 3 meta) | asli (belum distandardisasi) | Arsip data bersih yang siap di-cluster |

Alurnya:

```
data/raw/household_power_consumption.txt   (per menit, pemisah ';')
        |  scripts/convert_household.py
        v
data/processed/household_power_daily.csv   (1.442 hari, 15 kolom)
        |  Orange: File -> Select Rows Minutes_valid -> Select Columns -> Save Data
        v
data/processed/household_power_daily.tab   (1.418 hari, 10 kolom)
```

**Analogi.** File `.csv` seperti bahan masakan yang sudah dipotong-potong. File `.tab` seperti bahan yang sudah dipilih dan dibuang bagian jeleknya, siap dimasak. Proses "memasak" (standardisasi dan clustering) tetap terjadi di dalam workflow dan hasilnya tidak disimpan ke folder ini.

---

## 1. `household_power_daily.csv`

### Apa itu

Ringkasan **harian** dari data per menit. Satu baris = satu hari. File ini dibuat oleh `scripts/convert_household.py`.

### Mengapa perlu

- Data mentah berisi 2.075.259 baris per menit (FAKTA). Setelah diringkas per hari, tersisa 1.442 baris.
- Data mentah memakai pemisah `;` dan tanda `?` untuk nilai kosong. CSV ini memakai pemisah koma dan sel kosong, yang langsung dikenali Orange.
- Tanggal diubah ke format `yyyy-mm-dd` agar Orange mengenalinya sebagai tanggal.

### Isi kolom (15 kolom, urutan sesuai file)

| No | Kolom | Isi | Cara dihitung oleh skrip |
|---|---|---|---|
| 1 | `Date` | Tanggal | dari `dd/mm/yyyy` diubah ke `yyyy-mm-dd` |
| 2 | `Global_active_power` | Daya aktif rata-rata harian, kilowatt [VERIFIKASI di halaman UCI] | rata-rata semua menit yang ada nilainya |
| 3 | `Global_reactive_power` | Daya reaktif rata-rata harian, kilowatt [VERIFIKASI di halaman UCI] | rata-rata harian |
| 4 | `Voltage` | Tegangan rata-rata harian, volt [VERIFIKASI di halaman UCI] | rata-rata harian |
| 5 | `Global_intensity` | Arus rata-rata harian, ampere [VERIFIKASI di halaman UCI] | rata-rata harian |
| 6 | `Sub_metering_1_mean` | Sub-meter 1 (dapur), rata-rata per menit, watt-hour [VERIFIKASI di halaman UCI] | rata-rata harian |
| 7 | `Sub_metering_1_sum` | Sub-meter 1, total sehari | jumlah semua menit |
| 8 | `Sub_metering_2_mean` | Sub-meter 2 (ruang cuci), rata-rata per menit [VERIFIKASI di halaman UCI] | rata-rata harian |
| 9 | `Sub_metering_2_sum` | Sub-meter 2, total sehari | jumlah semua menit |
| 10 | `Sub_metering_3_mean` | Sub-meter 3 (pemanas air dan AC), rata-rata per menit [VERIFIKASI di halaman UCI] | rata-rata harian |
| 11 | `Sub_metering_3_sum` | Sub-meter 3, total sehari | jumlah semua menit |
| 12 | `Minutes_total` | Jumlah baris menit yang tercatat pada hari itu | banyaknya baris per tanggal |
| 13 | `Minutes_valid` | Jumlah menit yang punya nilai `Global_active_power` | hitung menit yang tidak kosong |
| 14 | `Missing_pct` | Persen menit kosong | `(Minutes_total - Minutes_valid) / Minutes_total x 100`, dibulatkan 2 desimal |
| 15 | `Month` | Nomor bulan (1 sampai 12) | diambil dari `Date` |

Catatan:

- Kolom 2 sampai 5 **tidak** berakhiran `_mean`, tetapi isinya tetap rata-rata harian.
- Semua angka dibulatkan 4 desimal oleh skrip (`daily.round(4)`).
- File ini **belum difilter**. Hari dengan data tidak lengkap masih ada. Penyaringan (`Minutes_valid` >= 1296) dilakukan di Orange, bukan di skrip.
- Di workflow, kolom `_sum`, `Minutes_total`, dan `Missing_pct` diabaikan oleh widget Select Columns (lihat `README.md` utama, bagian 3.4).

---

## 2. `household_power_daily.tab`

### Apa itu

Data bersih yang disimpan dari **dalam** Orange. Widget Save Data menerima data dari Select Columns (sambungan ini terlihat di `workflow/*.ows`). Format `.tab` adalah format asli Orange, dengan pemisah tab.

### Isi

- 1.418 hari: hanya hari yang lolos filter `Minutes_valid is at least 1296` (FAKTA).
- 10 kolom: 7 fitur dan 3 meta. Lima kolom yang diabaikan di Select Columns tidak ikut tersimpan.
- Tidak ada nilai kosong.
- Angka masih dalam **skala asli**. Standardisasi (z-score) terjadi di widget Preprocess, **setelah** Save Data, dan tidak disimpan ke file.
- **Tidak berisi hasil clustering.** Kolom `Cluster`, `Silhouette`, dan `DBSCAN Core` tidak ada di file ini.

### Tiga baris judul di bagian atas

File `.tab` punya tiga baris judul sebelum data. Ini muncul karena opsi *Add type annotations to header* aktif di Save Data.

| Baris | Isi | Contoh |
|---|---|---|
| 1 | Nama kolom | `Date`, `Month`, `Minutes_valid`, `Global_reactive_power`, ... |
| 2 | Tipe data | `time` untuk Date; `continuous` (numerik) untuk kolom lain |
| 3 | Peran | `meta` untuk Date, Month, Minutes_valid; kosong = fitur |

Dengan tiga baris ini, Orange langsung tahu tipe dan peran setiap kolom saat file dibuka lagi.

Catatan: di file ini `Month` masih bertipe numerik (`continuous`). Perubahan `Month` menjadi kategori dilakukan kemudian oleh widget Edit Domain di workflow.

### File mana yang dibuka di Orange?

Workflow dirancang untuk membaca **`household_power_daily.csv`** di widget File. Langkah filter dan pemilihan kolom lalu terjadi di dalam workflow, sehingga semua tahap bisa diperiksa.

File `.tab` sudah melewati kedua langkah itu. Bila widget File diarahkan ke `.tab`, angka di footer Select Rows tidak akan sama dengan yang dilaporkan (`1418 | 24 | 1442`).

---

## 3. Pemeriksaan kecocokan dengan FAKTA_HASIL.md

Diperiksa dengan skrip Python sementara di sesi Claude Code, 15 Desember 2026. Isi kedua file dibaca, tetapi tidak diubah.

| Yang dicek | Hasil | Cocok dengan |
|---|---|---|
| CSV: jumlah baris data dan kolom | 1.442 baris, 15 kolom | FAKTA bagian 1 (1.442 hari x 15 kolom) |
| TAB: jumlah baris data | 1.418 baris | FAKTA bagian 1 (1.418 hari dipakai) |
| TAB: kolom | 10 kolom (3 meta + 7 fitur) | FAKTA bagian 1 (7 fitur, 3 meta) |
| TAB: nilai kosong | tidak ada | gambar 04 ("no missing data") |
| TAB: Minutes_valid terkecil | 1310 | gambar 05 (Min. Minutes_valid 1310) |
| TAB: rata-rata Voltage | 240,840842 | FAKTA bagian 1; gambar 05 |

## 4. File yang tidak ada di sini

- `household_power_minute.csv`: CSV per menit, opsional dari skrip. Ukurannya besar dan diabaikan oleh `.gitignore` (pola `*minute*.csv`). File ini tidak dipakai di workflow.
- Hasil clustering tidak disimpan ke file. Semua hasil hanya terlihat di widget Orange dan didokumentasikan lewat screenshot di `docs/img/`.
