# Pola pengganti em dash (contoh nyata)

Contoh di bawah diambil dari teks buatan AI untuk frame Figma (fondasi desain) dan dokumen tugas, beserta penggantinya.

| Teks asli | Pengganti | Pola |
|---|---|---|
| `Overlay — tanpa rasio kontras` | `Overlay: tanpa rasio kontras` | Label dan keterangan: titik dua |
| `[PERLU KEPUTUSAN] D-04 — skala secondary hanya dua langkah` | `D-04: skala secondary hanya dua langkah` | Kode/ID dan keterangan: titik dua |
| `Foundations — dokumentasi fondasi (halaman ini).` | `Foundations: dokumentasi fondasi (halaman ini).` | Nama dan fungsi: titik dua |
| `Contoh warna — bukan spesifikasi komponen.` | `Contoh warna, bukan spesifikasi komponen.` | Dua bagian setara: koma |
| `CSS saja — dilarang dibuat sebagai text style Figma` | `CSS saja. Dilarang dibuat sebagai text style Figma` | Bagian pertama sudah lengkap: titik |
| `shadow/rest → elevation/1 — kartu diam` | `shadow/rest → elevation/1 (kartu diam)` | Keterangan tambahan: kurung |
| `Untuk: desainer — Kapan: pertama membuka file` | `Untuk: desainer; Kapan: pertama membuka file` | Dua pasangan label sebaris: titik koma |
| `\| Stack CSS \| — \| CSS saja \|` (sel kosong) | `\| Stack CSS \| - \| CSS saja \|` | Sel kosong: hyphen biasa |
| `SIIG-NG Gorontalo — Design Foundation` | `SIIG-NG Gorontalo · Design Foundation` | Dua bagian setara: titik tengah (titik dua salah karena "Design Foundation" tidak memerikan "SIIG-NG Gorontalo"; hyphen berspasi kabur dengan "-" di "SIIG-NG") |
| `Tombol utama memakai action/primary dengan teks text/on-action — kontras 8,08 : 1 (AAA).` | `Tombol utama memakai action/primary dengan teks text/on-action. Kontras 8,08 : 1 (AAA).` | Fakta tambahan berdiri sendiri: pecah kalimat |
| `P9–P14` (en dash) | `P9 sampai P14` atau `P9-P14` | Rentang |
| `Versi 1.0.0 — 7 Desember 2026` | `Versi 1.0.0 · 7 Desember 2026` | Metadata sebaris: titik tengah |

## Urutan pertimbangan

1. Apakah ini sel/baris kosong? Pakai "-".
2. Apakah ini rentang? "sampai" atau "-".
3. Apakah bagian sesudah dash menerangkan, memerikan, atau merinci bagian sebelumnya (uji koherensi)? Kalau ya, titik dua. Kalau kedua bagian setara, pakai "·".
4. Apakah bagian sebelum dash sudah kalimat utuh? Titik, lalu bagian kedua jadi kalimat sendiri.
5. Apakah bagian setelah dash hanya keterangan tambahan pendek? Kurung.
6. Apakah dua bagian setara dan mengalir? Koma.
7. Masih tidak pas? Restrukturisasi kalimatnya. Hyphen berspasi atau "·" adalah pilihan terakhir.

## Catatan kasus yang menjebak

- Di dalam kurung yang sudah ada, jangan menumpuk kurung lagi. Pakai koma atau titik koma di dalamnya.
- Angka dengan koma desimal (8,08 : 1): hindari memakai koma sebagai pemisah di dekatnya, supaya tidak ambigu. Pecah jadi dua kalimat atau pakai kurung.
- Judul yang terdiri dari nama sistem dan nama dokumen: bagian kedua bukan perluasan makna bagian pertama, jadi pakai "·", bukan titik dua atau hyphen berspasi.
- Titik dua menandai perluasan makna. Jangan dipakai hanya karena bagian pertama pendek; periksa dulu hubungan maknanya.
- Teks UI yang sempit (label tombol, kolom sempit): pilih titik dua atau kurung, bukan kalimat panjang.
