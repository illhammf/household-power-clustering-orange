---
name: cek-angka
description: Memeriksa bahwa setiap angka di README.md dan docs/widgets/*.md cocok dengan docs/FAKTA_HASIL.md atau screenshot, lalu melaporkan yang tidak cocok. Pakai sebelum pengguna meng-commit dokumentasi.
---

# Skill: cek-angka

Tujuan: audit konsistensi angka. Hanya **melaporkan**; jangan memperbaiki sendiri tanpa diminta.

## Langkah

1. Baca `CLAUDE.md` dan `docs/FAKTA_HASIL.md`.
2. Ekstrak semua angka bermakna (jumlah hari, persentase, skor silhouette, nilai eps, rata-rata, jumlah noise) dari `README.md` dan `docs/widgets/*.md`. Boleh memakai skrip Python sementara; hapus setelah selesai.
3. Untuk tiap angka, tentukan statusnya:
   - COCOK: ada persis di `FAKTA_HASIL.md` dengan arti yang sama.
   - TAK ADA SUMBER: tidak ada di `FAKTA_HASIL.md`. Cek apakah terbaca di screenshot terkait di `docs/img/`; jika tidak, tandai.
   - BERTENTANGAN: ada tetapi nilainya atau artinya berbeda (misalnya 1315/103 padahal yang sah 1319/99).
4. Periksa pula jebakan di `CLAUDE.md`: arti C1/C2 yang tertukar, klaim "sub-metering dijumlahkan", klaim kedua metode mengelompokkan hari yang sama, klaim penyebab noise yang tak terbukti, kutipan p-value Box Plot, penggunaan kolom meta `Silhouette` k-Means.
5. Keluarkan laporan berupa tabel: file, baris/kalimat, angka, status, usulan perbaikan (satu kalimat).
6. Akhiri dengan ringkasan: jumlah COCOK / TAK ADA SUMBER / BERTENTANGAN.

## Larangan

- Jangan mengubah file dokumentasi, `FAKTA_HASIL.md`, `.ows`, atau data.
- Jangan menganggap "wajar" sebagai bukti. Angka tanpa sumber tetap ditandai.
