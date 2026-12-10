---
name: anti-em-dash
description: Aturan menulis tanpa em dash (—) dan en dash (–) sebagai tanda baca, beserta pemindai untuk memeriksanya. Pakai skill ini setiap kali menulis, merevisi, atau menerjemahkan teks apa pun untuk user, termasuk dokumen Word/laporan, markdown, teks UI dan label desain (Figma, frame, komponen), komentar kode, pesan commit, prompt, dan balasan chat. Pakai juga saat user minta membersihkan, memeriksa, atau memindai teks dari karakter dash tersebut, atau menyebut "em dash", "tanda pisah", atau "gaya tulisan AI". Pakai walau user tidak menyebut dash sama sekali, karena ini preferensi tetap user untuk semua teks buatan AI.
---

# Anti Em Dash

User tidak mau ada em dash (—) atau en dash (–) di teks yang ditulis AI. Alasannya bukan soal selera semata: tanda itu cepat dikenali sebagai ciri tulisan AI, dan sering dipakai sebagai jalan pintas padahal ada tanda baca yang lebih tepat. Selain itu, secara semiotik dash punya kesan "jeda dramatis" yang jarang sesuai dengan isi kalimat teknis atau akademik. Jadi tugasmu bukan sekadar mengganti karakter, tapi memilih tanda yang benar-benar cocok dengan fungsi kalimatnya.

## Cara kerja

Saat menulis, putuskan fungsi dash itu sebelum menggantinya. Setiap em dash hampir selalu masuk salah satu pola di bawah. Contoh lengkap per pola ada di `references/patterns.md`.

1. **Dua bagian yang sebenarnya bisa dipisah koma:** pakai koma. "Contoh warna — bukan spesifikasi komponen" jadi "Contoh warna, bukan spesifikasi komponen".
2. **Keterangan tambahan yang bisa diapit:** pakai kurung. "shadow/rest → elevation/1 — kartu diam" jadi "shadow/rest → elevation/1 (kartu diam)".
3. **Bagian kedua menerangkan bagian pertama:** pakai titik dua, tapi hanya setelah lulus uji koherensi: apakah bagian setelah titik dua memerikan, menjelaskan, atau merinci bagian sebelumnya? "D-04 — skala secondary hanya dua langkah" jadi "D-04: skala secondary hanya dua langkah", lulus karena "D-04" baru bermakna setelah diterangkan bagian sesudahnya. "Overlay — tanpa rasio kontras" jadi "Overlay: tanpa rasio kontras", juga lulus. Kalau kedua bagian setara (nama sistem dan nama dokumen, judul dan subjudul yang berdiri sendiri), titik dua tidak tepat karena bagian kedua bukan perluasan makna bagian pertama; pakai pola 8.
4. **Pernyataan pertama sudah lengkap dan berhenti di situ:** pecah jadi dua kalimat dengan titik. "CSS saja — dilarang dibuat sebagai text style Figma" jadi "CSS saja. Dilarang dibuat sebagai text style Figma". Pola ini sering paling bersih, terutama kalau bagian kedua adalah aturan, larangan, atau fakta tambahan.
5. **Dua gagasan panjang yang disambung dash:** pecah jadi dua kalimat, atau pakai titik koma kalau keduanya erat hubungannya dan sama-sama pendek.
6. **Sel tabel atau baris yang memang kosong:** pakai tanda hubung biasa "-" saja. Dash panjang di sel kosong membawa kesan yang tidak sesuai, dan "-" sudah cukup menyatakan "tidak ada".
7. **Rentang (en dash di antara dua nilai):** tulis "sampai" ("P9 sampai P14") atau tanda hubung biasa tanpa spasi ("P9-P14", "2025-2026"). Pilih satu gaya dan pakai konsisten dalam satu dokumen.
8. **Pemisah dua bagian yang setara, termasuk metadata sebaris:** titik tengah "·". Contoh: "Versi 1.0.0 · 7 Desember 2026" dan "SIIG-NG Gorontalo · Design Foundation". Sifatnya menjajarkan, bukan menjelaskan, jadi tidak menyiratkan hubungan perluasan seperti titik dua.

Kalau tidak ada pola yang pas dan kalimat tidak bisa direstrukturisasi, jalan terakhir adalah " - " (hyphen dengan spasi) atau "·". Jangan jadikan ini kebiasaan: ini cadangan untuk kasus langka, bukan pengganti default, karena menukar satu tanda dengan tanda lain tanpa berpikir hanya memindahkan masalahnya. Tanda hubung berspasi juga bisa kabur dengan nama yang memang berhubung (misalnya "SIIG-NG"), jadi untuk dua bagian setara di judul pakai "·".

## Yang tidak diubah

- Kutipan langsung dari sumber, nama resmi, judul karya, atau teks yang user tempel dan minta dibiarkan apa adanya. Ubah hanya kalau user minta.
- Sintaks kode dan data: string yang memang bagian dari kontrak/format (misalnya nilai di file konfigurasi yang dibaca program). Kalau ragu, tanyakan, jangan diam-diam mengubah.
- Panah "→" dan simbol lain yang bukan em/en dash tidak terkena aturan ini.

## Memindai

Sebelum menyerahkan dokumen, file, atau teks panjang, jalankan pemindai. Targetnya 0 temuan.

```
python scripts/scan_dashes.py <file-atau-folder> [...]
```

Mendukung .docx (isi, header, footer, catatan kaki), .md, .txt, kode, .json, .html, dan sejenisnya. Tiap temuan dicetak dengan lokasi, konteks, dan saran pola yang kemungkinan cocok (itu heuristik, bukan keputusan: periksa sendiri). Kode keluar 1 kalau ada temuan, jadi bisa dipakai sebagai pemeriksaan di akhir tugas.

Untuk teks yang kamu tulis langsung di chat, tidak perlu menjalankan skrip, cukup patuhi pola di atas saat menulis.

## Kalau kamu menemukan temuan di file yang sudah final

Ikuti aturan versioning proyek (misalnya file jadi `-v2`) dan catat di changelog, jangan menimpa file lama diam-diam.
