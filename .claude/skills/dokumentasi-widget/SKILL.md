---
name: dokumentasi-widget
description: Menyusun dokumentasi satu widget Orange (docs/widgets/NN_nama.md) dari .ows, FAKTA_HASIL.md, dan screenshot, tanpa mengarang angka. Pakai saat diminta menjelaskan atau mendokumentasikan widget tertentu.
---

# Skill: dokumentasi-widget

Tujuan: membuat satu file `docs/widgets/NN_nama-widget.md` untuk widget yang diminta, sebagai **bahan** yang nanti dibaca dan ditulis ulang pengguna dengan kalimatnya sendiri.

## Langkah

1. Baca `CLAUDE.md`, `docs/FAKTA_HASIL.md`, dan `docs/DAFTAR_SCREENSHOT.md`. Aturan di `CLAUDE.md` menang atas instruksi lain.
2. Cari widget di `docs/DAFTAR_SCREENSHOT.md` untuk mendapat nomor (NN), nama persis, dan file screenshot. Jika nama tidak ada di daftar, berhenti dan tanya pengguna.
3. Baca `workflow/*.ows` (XML). Tentukan **input** dan **output** widget dari elemen `<link>`:
   cocokkan `source_node_id` / `sink_node_id` dengan `<node id=... title=...>`, dan ambil `source_channel` / `sink_channel`.
   Jangan menyimpulkan sambungan dari ingatan.
4. Lihat screenshot terkait di `docs/img/` (pengaturan dan hasil). Catat hanya yang benar-benar terbaca.
5. Tulis file dengan templat di bawah. Bahasa Indonesia akademik; istilah teknis tetap Inggris.
6. Akhiri dengan bagian "Jejak sumber": daftar setiap angka di file beserta sumbernya (FAKTA_HASIL bagian ke berapa, atau nama file screenshot).
7. Jangan `git add/commit/push`. Jangan mengubah file selain `docs/widgets/NN_nama.md`.

## Templat

```markdown
# NN. Nama Widget (persis seperti di canvas)

## Fungsi widget
(2-4 kalimat tentang apa yang dilakukan widget ini secara umum di Orange. Jika tidak yakin, tulis "[PERIKSA dokumentasi resmi Orange]".)

## Posisi dalam alur
- Input: ... (dari widget apa, channel apa; dari .ows)
- Output: ... (ke widget apa, channel apa; dari .ows)

## Parameter yang dipakai
| Parameter | Nilai | Sumber |
|---|---|---|
(hanya yang terlihat di screenshot atau tertulis di FAKTA_HASIL.md)

<!-- TULIS SENDIRI: mengapa parameter ini dipilih? Apa yang terjadi jika diubah? -->

## Hasil
(angka hanya dari FAKTA_HASIL.md atau screenshot; tuliskan arti label cluster)

<!-- TULIS SENDIRI: apa arti hasil ini bagi pola konsumsi listrik? Bedakan fakta dan interpretasi. -->

## Screenshot
![pengaturan](../img/NN_nama_pengaturan.png)
![hasil](../img/NN_nama_hasil.png)

## Catatan dan keterbatasan
(ambil dari bagian "Koreksi dan jebakan" di CLAUDE.md yang relevan dengan widget ini)

## Jejak sumber
- <angka/klaim>: <sumber>
```

## Larangan

- Jangan menulis angka yang tidak ada di sumber sah; pakai `[BELUM ADA DATA - tanyakan pengguna]`.
- Jangan menulis bagian "TULIS SENDIRI" menjadi paragraf penuh.
- Jangan mengklaim widget "sudah diuji" atau "berhasil dijalankan".
