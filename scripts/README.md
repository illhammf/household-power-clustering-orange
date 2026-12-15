# scripts - Skrip Python

Folder ini berisi satu skrip: `convert_household.py`.

## Ringkasan

| Item | Isi |
|---|---|
| Nama | `convert_household.py` |
| Tugas | Mengubah data mentah UCI per menit (`.txt`) menjadi CSV **harian** yang siap dibuka di Orange |
| Input | `household_power_consumption.txt` (pemisah `;`, nilai kosong ditulis `?`) |
| Output utama | `household_power_daily.csv` (1.442 hari x 15 kolom; FAKTA) |
| Output opsional | `household_power_minute.csv` (per menit, pemisah koma); dilewati dengan `--skip-minute` |
| Lokasi output | **folder yang sama dengan file input** |
| Kebutuhan | Python dan `pandas` (`pip install pandas`). Versi Python dan pandas yang dipakai: [ISI OLEH PENGGUNA] |

## Mengapa perlu skrip ini?

BAB I laporan menyebut bahwa karena pencatatan dilakukan setiap menit, jumlah observasi perlu disesuaikan dengan kebutuhan eksperimen dan kapasitas perangkat lunak. Skrip ini menjalankan penyesuaian itu: 2.075.259 baris per menit (FAKTA) diringkas menjadi 1.442 baris harian.

Skrip ini juga merapikan format agar Orange bisa langsung membacanya:

- Pemisah `;` diganti koma.
- Tanda `?` dibaca sebagai nilai kosong.
- Tanggal `dd/mm/yyyy` diubah ke `yyyy-mm-dd`.

<!-- TULIS SENDIRI: Mengapa kelompok memilih meringkas data di Python, bukan langsung di Orange? Tulis dengan kalimat sendiri. -->

**Analogi.** Skrip ini seperti juru tulis yang membaca buku catatan meteran listrik per menit selama bertahun-tahun, lalu menyalinnya menjadi satu baris ringkasan per hari. Ia juga mencatat berapa menit yang kosong pada hari itu.

## Cara menjalankan

Argumen di bawah disalin dari `python scripts/convert_household.py --help`:

```
usage: convert_household.py [-h] [--skip-minute] input

TXT UCI -> CSV untuk Orange

positional arguments:
  input          Path file household_power_consumption.txt

options:
  -h, --help     show this help message and exit
  --skip-minute  Jangan tulis CSV per menit
```

Contoh, dari folder utama repo:

```
pip install pandas
python scripts/convert_household.py "data/raw/household_power_consumption.txt" --skip-minute
```

Hasilnya ditulis ke `data/raw/` (folder yang sama dengan input). Salin `household_power_daily.csv` ke `data/processed/` agar dibaca oleh workflow Orange.

Di Windows, perintah `py` juga bisa dipakai menggantikan `python`, seperti contoh di docstring skrip.

## Cara kerja langkah demi langkah

Nomor baris merujuk ke [`convert_household.py`](convert_household.py).

| Langkah | Baris | Yang dilakukan | Mengapa |
|---|---|---|---|
| 1. Baca argumen | 36-45 | Membaca path input dan opsi `--skip-minute`. Bila file tidak ada, skrip berhenti dengan pesan "File tidak ditemukan" | Mencegah error yang membingungkan |
| 2. Baca data mentah | 47-55 | `pd.read_csv` dengan `sep=";"` dan `na_values=["?", ""]`. Hanya kolom Date, Time, dan 7 kolom pengukuran yang dibaca, sebagai angka desimal | `?` harus dianggap kosong, bukan teks |
| 3. Laporan awal | 56-57 | Mencetak jumlah baris terbaca dan jumlah baris yang memuat nilai kosong | Gambaran kualitas data mentah |
| 4. Ubah tanggal | 59-60 | `dd/mm/yyyy` diubah ke `yyyy-mm-dd` | Agar Orange mengenali tanggal |
| 5. CSV per menit (opsional) | 62-67 | Menulis `household_power_minute.csv`, kecuali `--skip-minute` dipakai | Untuk keperluan lain; tidak dipakai workflow |
| 6. Ringkas per hari | 69-83 | Data dikelompokkan per `Date`. Empat kolom utama di-rata-rata. Tiap sub-meter dibuat versi `_mean` dan `_sum`. Lalu dihitung `Minutes_total`, `Minutes_valid`, `Missing_pct`, dan `Month` | Mengubah unit analisis dari "menit" menjadi "hari" |
| 7. Simpan CSV harian | 85-87 | Dibulatkan 4 desimal, lalu disimpan sebagai `household_power_daily.csv` | File inilah yang dibuka di Orange |
| 8. Laporan akhir | 88-89 | Mencetak jumlah hari dengan minimal 1 menit kosong dan jumlah hari dengan kosong >= 10% | Membantu menentukan ambang filter di Orange |

### Detail penting (fakta dari kode)

- **Rata-rata mengabaikan menit kosong.** Fungsi `mean()` di pandas melewati nilai kosong. Jadi rata-rata hari dengan banyak menit kosong dihitung dari menit yang tersisa saja.
- **`_sum` memakai `min_count=1`.** Bila semua menit pada hari itu kosong, hasilnya kosong, bukan 0.
- **`Minutes_valid` dihitung dari kolom `Global_active_power` saja** (`g["Global_active_power"].count()`).
- **Kolom `Time` hanya dipakai di CSV per menit.** Ringkasan harian tidak memakainya.
- **Skrip tidak membuang hari apa pun.** Filter `Minutes_valid` >= 1296 dilakukan di Orange (widget Select Rows Minutes_valid).
- **Skrip tidak melakukan standardisasi.** Standardisasi dilakukan di Orange (widget Preprocess).
- **Tidak ada unsur acak.** Input yang sama selalu menghasilkan output yang sama.

## Keluaran di terminal

Skrip mencetak beberapa baris. Angka ditulis dengan pemisah ribuan koma (format Python `{:,}`), misalnya `2,075,259`.

| Baris yang dicetak | Nilai | Sumber |
|---|---|---|
| `Baris terbaca` | 2.075.259 | FAKTA (Terminal) |
| `Baris dgn nilai kosong` | 25.979 | FAKTA (Terminal) |
| `Ditulis: ...household_power_daily.csv (... baris, ... kolom)` | 1.442 baris, 15 kolom | FAKTA (Terminal) |
| `Hari dengan >=1 menit kosong` | [BELUM ADA DATA] | belum tercatat di FAKTA |
| `Hari dengan >=10% kosong` | [BELUM ADA DATA] | belum tercatat di FAKTA |

Skrip ini **tidak dijalankan** di sesi penyusunan dokumentasi, karena data mentah di `data/raw/` tidak boleh dibaca. Yang dijalankan hanya `--help`. Angka di atas berasal dari keluaran terminal yang dijalankan pengguna.
