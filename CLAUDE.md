# CLAUDE.md - Aturan kerja untuk repo ini

Repo ini adalah dokumentasi tugas akhir kelompok mata kuliah **Data Mining** (Universitas Esa Unggul):
"Analisis Pola Konsumsi Energi Listrik Rumah Tangga Menggunakan Algoritma K-Means, Hierarchical Clustering, dan DBSCAN dengan Orange Data Mining".

Dataset: UCI *Individual Household Electric Power Consumption*. Pendekatan: unsupervised (tanpa label). Tools: Orange Data Mining.
Nama anggota kelompok, versi Orange, dan lisensi dataset: **tanyakan ke pengguna, jangan ditebak.**

## Tugas utama Claude Code di repo ini

1. Menyusun `README.md` dan dokumentasi per widget di `docs/widgets/`.
2. Merujuk screenshot di `docs/img/` (lihat `docs/DAFTAR_SCREENSHOT.md`).
3. Menjelaskan alur kerja dari `workflow/*.ows` dan skrip `scripts/convert_household.py`.

## ATURAN KERAS (jangan dilanggar)

1. **Dilarang mengarang angka, hasil, parameter, nama widget, atau referensi.** Angka hanya boleh berasal dari:
   (a) `docs/FAKTA_HASIL.md`, atau (b) tulisan yang terlihat jelas di screenshot `docs/img/`.
   Kalau angka tidak ada di dua sumber itu, tulis `[BELUM ADA DATA - tanyakan pengguna]`. Jangan membulatkan atau memperkirakan.
2. **Jangan mengklaim sesuatu sudah dijalankan atau diuji** kecuali kamu benar-benar menjalankannya di sesi ini dan melihat hasilnya.
   Orange tidak bisa dijalankan dari sini: hasil workflow hanya dari screenshot dan `FAKTA_HASIL.md`.
3. **Jangan membaca `data/raw/`** (126 MB) dan jangan mengunduh data apa pun. Bekerja dari `data/processed/` saja.
4. **Jangan mengubah** file `.ows`, file di `data/`, atau screenshot. Tugasmu hanya menulis dokumentasi (`README.md`, `docs/widgets/*.md`).
5. **Jangan menjalankan `git add`, `git commit`, atau `git push`.** Pengguna yang melakukannya sendiri.
6. **Referensi/daftar pustaka:** hanya pakai yang ada di laporan kelompok (`docs/laporan/`). Jangan menambah DOI, URL, penulis, atau judul baru.
7. Bahasa: **Bahasa Indonesia akademik, formal, jelas.** Istilah teknis tetap bahasa Inggris (widget, silhouette, noise, core point, dst.).
8. **Bedakan fakta, interpretasi, dan asumsi.** Interpretasi diberi label "Interpretasi"; hal yang tidak terbukti diberi label "Dugaan".

## Pembagian tugas: Claude Code vs pengguna

Dosen melarang menyalin jawaban AI. Karena itu:

- Claude Code boleh menulis bagian **teknis dan faktual**: fungsi widget, posisi di alur (input/output), parameter yang dipakai, angka hasil (dari sumber sah).
- Bagian **alasan, interpretasi, dan pembahasan** jangan ditulis penuh. Tinggalkan placeholder
  `<!-- TULIS SENDIRI: ... -->` berisi pertanyaan pemandu singkat, supaya pengguna menulis dengan kalimatnya sendiri.
- Setiap draf adalah **bahan**. Pengguna wajib membaca, memahami, dan menulis ulang sebelum dikumpulkan atau dipresentasikan.

## Struktur repo

```
README.md                      (dibuat Claude Code, lalu dibaca dan diedit pengguna)
CLAUDE.md                      (file ini)
data/raw/                       (diabaikan git; data mentah .txt)
data/processed/                 (household_power_daily.csv dan file .tab hasil widget Save Data)
scripts/convert_household.py   (TXT per-menit -> CSV harian)
workflow/*.ows                 (workflow Orange)
docs/laporan/                  (PDF laporan kelompok)
docs/img/                      (screenshot PNG per widget: NN_nama_pengaturan.png / NN_nama_hasil.png)
docs/widgets/                  (dokumentasi per widget: NN_nama.md)
docs/FAKTA_HASIL.md            (sumber tunggal angka terverifikasi)
docs/DAFTAR_SCREENSHOT.md      (peta 29 widget -> file screenshot)
.claude/skills/                (skill: dokumentasi-widget, cek-angka)
```

## Kerangka README.md

1. Judul, anggota kelompok (`[ISI OLEH PENGGUNA]`), mata kuliah, dosen.
2. Ringkasan proyek dan tujuan (ambil dari BAB I di `docs/laporan/`; **lihat catatan koreksi di bawah**).
3. Dataset dan sumber (UCI). Lisensi: `[ISI OLEH PENGGUNA setelah dicek di halaman dataset]`.
4. Struktur repo.
5. Cara menjalankan: (a) `python scripts/convert_household.py ...` (cek argumen yang benar dengan `--help`, jangan menebak),
   (b) buka `workflow/*.ows` di Orange (versi: `[ISI OLEH PENGGUNA]`), arahkan widget File ke `data/processed/household_power_daily.csv`.
6. Alur workflow (tabel urutan widget; ambil sambungan dari `.ows`, bukan dari ingatan).
7. Penjelasan per widget (tautan ke `docs/widgets/`).
8. Hasil ringkas (hanya dari `FAKTA_HASIL.md`) dan perbandingan tiga metode.
9. Keterbatasan.
10. Referensi (hanya dari laporan).

## Koreksi dan jebakan yang sudah diketahui (WAJIB dipatuhi)

- **BAB I laporan masih usang:** menulis sub-metering "dijumlahkan". Workflow memakai **rata-rata harian** (`Sub_metering_*_mean`).
  Tidak ada imputasi; hari dengan `Minutes_valid < 1296` dibuang. Tulis sesuai workflow dan beri catatan bahwa BAB I perlu diperbarui.
- **Arti label cluster berlawanan:** pada k-Means C1 = konsumsi **tinggi**; pada Hierarchical (Ward) C2 = konsumsi **tinggi**. Selalu sebut arti, bukan hanya "C1/C2".
- Kolom meta `Silhouette` di Data Table k-Means **bukan** skor silhouette sebenarnya. Jangan dilaporkan. Skor sah: panel k-Means (0,255 untuk k=2) dan Silhouette Plot.
- Uji-t / p-value di Box Plot **melingkar** (cluster dibentuk dari fitur yang sama). Jangan dipakai sebagai bukti signifikansi.
- Kolom *Dispersion* di Column Statistics tampil `∞` setelah standardisasi (mean = 0). Itu normal dan tidak dipakai.
- Blok *Impute Missing Values* di Preprocess tidak berpengaruh (data tanpa missing setelah Select Rows).
- DBSCAN: nilai eps yang sah adalah yang **diketik di kotak (1,58)** dan diverifikasi lewat footer Select Rows (`1319 | 99 | 1418`).
  Grafik k-distance berubah antar pembukaan jendela; jangan mengutip puncak kurva atau posisi garisnya.
  eps 1,576 memberi 1315 + 103 noise (selisih 4 hari), yang menunjukkan batas kepadatan tidak tajam.
- **Noise DBSCAN bukan sama dengan "konsumsi tinggi":** noise = hari berkepadatan rendah (ekstrem pada fitur mana pun, termasuk tegangan sangat rendah).
  Penyebab anomali tidak bisa dibuktikan dari data ini; jangan menyebut penyebab pasti.
- Silhouette semua k (2-8) lemah (0,206-0,255). Jangan menulis "cluster terpisah dengan baik".
- Tabel silang k-Means x Hierarchical **tidak dikerjakan**. Jangan menulis bahwa kedua metode mengelompokkan hari yang sama. Tulis sebagai keterbatasan.
- Output Select Rows bernama **Matching Data / Unmatched Data** (di Orange pengguna).

## Gaya penjelasan (agar mudah dipahami)

- Pembaca: mahasiswa Teknik Informatika yang baru belajar clustering. Mulai dari konsep dasar, naik bertahap.
- Kalimat pendek, satu ide per kalimat. Paragraf maksimal 5 kalimat.
- Istilah teknis Inggris (silhouette, noise, core point, dst.) dijelaskan dengan bahasa Indonesia sederhana saat pertama muncul.
- Urutan tiap penjelasan: apa itu -> bagaimana cara kerjanya -> mengapa dipakai di proyek ini -> apa yang terlihat di hasil.
- Boleh memberi satu analogi sehari-hari per widget (diberi label "Analogi", tanpa angka). Analogi harus benar secara teknis.
- Kemudahan tidak boleh mengubah fakta: jangan menyederhanakan sampai keliru, jangan membulatkan angka.
- Parameter ditulis dalam tabel kecil. Bagian alasan dan interpretasi tetap `<!-- TULIS SENDIRI -->`.