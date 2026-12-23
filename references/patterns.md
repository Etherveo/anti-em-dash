# Contoh pengganti per jenis teks

Contoh dikelompokkan menurut tempat dash paling sering muncul, urut dari yang paling umum. Nomor langkah merujuk ke daftar "Memilih pengganti" di SKILL.md. Baris "Asli" sengaja memuat dash dan ditandai `dash-ok` agar pemindai melewatinya. Dasar contoh ada di bagian akhir.

## Prosa: chat, laporan, artikel

Dash berpasangan mengapit sisipan (pola paling lazim, langkah 3):

- Asli: `AI tools — termasuk ChatGPT — sangat populer di kalangan mahasiswa.` <!-- dash-ok -->
- Jadi: `AI tools, termasuk ChatGPT, sangat populer di kalangan mahasiswa.`
- Asli: `Server itu — Raspberry Pi 4 dengan RAM 4 GB — cukup untuk 50 pengguna.` <!-- dash-ok -->
- Jadi: `Server itu (Raspberry Pi 4 dengan RAM 4 GB) cukup untuk 50 pengguna.`

Dash sebelum inti atau "punchline" (langkah 7, titik dua):

- Asli: `Hasilnya jelas — kinerja naik 30%.` <!-- dash-ok -->
- Jadi: `Hasilnya jelas: kinerja naik 30%.`
- Asli: `Ada satu masalah — token kedaluwarsa tidak pernah diperbarui.` <!-- dash-ok -->
- Jadi: `Ada satu masalah: token kedaluwarsa tidak pernah diperbarui.`

Varian tanda tanya ("Hasilnya? Kinerja naik 30%.") punya fungsi yang sama dengan dash ini. Tulis sebagai pernyataan dengan titik dua.

Dash menyambung dua kalimat utuh (langkah 7, titik) atau kalimat dengan lanjutan (koma):

- Asli: `Aplikasinya sudah jalan — tinggal uji coba di perangkat nyata.` <!-- dash-ok -->
- Jadi: `Aplikasinya sudah jalan. Tinggal uji coba di perangkat nyata.`
- Asli: `Fungsi ini membaca file — lalu menutupnya.` <!-- dash-ok -->
- Jadi: `Fungsi ini membaca file, lalu menutupnya.`

Kontras "bukan X, melainkan Y" (langkah 4):

- Asli: `Ini bukan sekadar bug — ini masalah desain data.` <!-- dash-ok -->
- Jadi: `Ini masalah desain data, bukan sekadar bug.`
- Lebih baik lagi: `Akar masalahnya ada di desain data.` Kalau setelah ganti tanda kalimatnya masih terdengar seperti kontras klise, tulis klaimnya langsung.

## Judul, heading, dan daftar

- Asli: `## Bab 3 — Metodologi` <!-- dash-ok -->
- Jadi: `## Bab 3: Metodologi` (langkah 5)
- Asli: `- **Validasi** — memeriksa input sebelum disimpan` <!-- dash-ok -->
- Jadi: `- **Validasi**: memeriksa input sebelum disimpan` (langkah 5)
- Asli: `Toko Maju — Laporan Penjualan Q3` <!-- dash-ok -->
- Jadi: `Toko Maju · Laporan Penjualan Q3` (langkah 6, dua nama setara)
- Asli: `Versi 1.0.0 — 7 Desember 2026` <!-- dash-ok -->
- Jadi: `Versi 1.0.0 · 7 Desember 2026` (langkah 6)

## Teks UI dan label desain (Figma, komponen, microcopy)

- Asli: `Belum ada data — mulai dengan menambahkan item pertama.` <!-- dash-ok -->
- Jadi: `Belum ada data. Mulai dengan menambahkan item pertama.`
- Asli: `Gagal menyimpan — periksa koneksi lalu coba lagi.` <!-- dash-ok -->
- Jadi: `Gagal menyimpan. Periksa koneksi lalu coba lagi.`
- Asli: `Overlay — tanpa rasio kontras` <!-- dash-ok -->
- Jadi: `Overlay: tanpa rasio kontras` (langkah 5, keterangan atribut)
- Asli: `shadow/rest → elevation/1 — kartu diam` <!-- dash-ok -->
- Jadi: `shadow/rest → elevation/1 (kartu diam)` (langkah 3, glos teknis)
- Asli: `Contoh warna — bukan spesifikasi komponen.` <!-- dash-ok -->
- Jadi: `Contoh warna, bukan spesifikasi komponen.` (langkah 4)
- Asli: `Tombol utama memakai action/primary dengan teks text/on-action — kontras 8,08 : 1 (AAA).` <!-- dash-ok -->
- Jadi: `Tombol utama memakai action/primary dengan teks text/on-action. Kontras 8,08 : 1 (AAA).` (pecah kalimat, jangan koma di dekat angka desimal)
- Asli: `Untuk: desainer — Kapan: pertama membuka file` <!-- dash-ok -->
- Jadi: `Untuk: desainer. Kapan: pertama membuka file`

Teks yang bukan file bisa dipindai sebelum ditulis lewat mode stdin (lihat SKILL.md).

## Tabel dan data

- Asli: `| Stack CSS | — | CSS saja |` <!-- dash-ok -->
- Jadi: `| Stack CSS | - | CSS saja |` (langkah 1)
- Asli: `| Diskon | — |` <!-- dash-ok -->
- Jadi: `| Diskon | 0 |` kalau nol, `n/a` kalau tidak berlaku. Di tabel keuangan, "-" bisa terbaca nol menurut konvensi akuntansi, jadi pilih salah satu dengan sengaja.
- Rentang (langkah 2): `P9–P14` jadi `P9 sampai P14`; `2025–2026` jadi `2025 sampai 2026`; `10–20%` jadi `10 sampai 20%`; `hlm. 12–15` jadi `hlm. 12 sampai 15`; `Jakarta–Bandung` jadi `Jakarta sampai Bandung` (di label sempit: `Jakarta-Bandung`). <!-- dash-ok -->

- Bukan rentang (langkah 2): `Skor 3–1` jadi `Skor 3-1`; `model client–server` jadi `model client-server`; `hubungan guru–murid` jadi `hubungan guru-murid`. Jangan ditulis "sampai", artinya jadi salah. <!-- dash-ok -->

Catatan: PUEBI dan EYD V memakai tanda pisah untuk makna "sampai dengan" di antara dua bilangan, tanggal, atau tempat (contoh resminya "Tahun 2010—2013", "Jakarta—Bandung"). Preferensi user menggantinya dengan "sampai" atau "-". Untuk skripsi atau dokumen yang wajib mengikuti ejaan resmi atau template kampus, lihat butir 3 di Prioritas. <!-- dash-ok -->

## Kode dan teks teknis

- Asli: `Fix login — token kedaluwarsa` (commit) <!-- dash-ok -->
- Jadi: `Fix login: token kedaluwarsa`
- Asli: `feat: tambah ekspor PDF — mendukung A4 dan Letter` <!-- dash-ok -->
- Jadi: `feat: tambah ekspor PDF (mendukung A4 dan Letter)`
- Asli: `// Hitung total — termasuk pajak` <!-- dash-ok -->
- Jadi: `// Hitung total, termasuk pajak`
- Asli: `# TODO: pecah fungsi ini — terlalu panjang` <!-- dash-ok -->
- Jadi: `# TODO: pecah fungsi ini karena terlalu panjang`
- Asli: `"""Baca konfigurasi — gagal jika file tidak ada."""` <!-- dash-ok -->
- Jadi: `"""Baca konfigurasi. Gagal jika file tidak ada."""`
- Asli: `print("Selesai — 12 file diproses")` <!-- dash-ok -->
- Jadi: `print("Selesai: 12 file diproses")`

Kalau string itu dibaca program lain (parser log, nilai konfigurasi, kunci JSON), jangan diubah. Tandai `dash-ok` dan sebut di laporan akhir.

## Email, surat, dan dokumen formal

- Asli: `Terima kasih atas kesediaan Bapak — mohon konfirmasi sebelum Jumat.` <!-- dash-ok -->
- Jadi: `Terima kasih atas kesediaan Bapak. Mohon konfirmasi sebelum Jumat.`
- Asli: `Laporan terlampir — termasuk data penjualan Oktober.` <!-- dash-ok -->
- Jadi: `Laporan terlampir, termasuk data penjualan Oktober.`

## Akademik

- Asli: `Variabel X berpengaruh — namun tidak dominan — terhadap Y.` <!-- dash-ok -->
- Jadi: `Variabel X berpengaruh terhadap Y, tetapi tidak dominan.` (sisipan berupa kontras, susun ulang)
- Asli: `Uji-t menunjukkan hasil signifikan — p < 0,05 — sehingga H1 diterima.` <!-- dash-ok -->
- Jadi: `Uji-t menunjukkan hasil signifikan (p < 0,05), sehingga H1 diterima.` (langkah 3, angka masuk kurung)

## Jebakan

- Jangan menukar dash dengan " - " atau "--". Itu memindahkan masalah, bukan menyelesaikannya.
- Tanda hubung asli bukan target: "SIIG-NG", "e-commerce", "P9-P14" yang memang kamu tulis sendiri.
- Kurung di dalam kurung: pakai koma di dalamnya.
- Dialog fiksi: pakai tanda petik, bukan tanda pisah di awal baris.
- Titik dua menandai bagian kedua yang menerangkan bagian pertama. Kalau kedua bagian setara, pakai " · " (judul atau metadata) atau pecah jadi dua kalimat.
- Kalau semua dash diganti koma, tulisan jadi monoton. Variasikan sesuai langkah 1 sampai 8, dan tulis ulang kalimat yang terlalu bergantung pada satu tanda.

## Dasar contoh

Kalimat di atas dirangkai ulang dari pola yang didokumentasikan, bukan kutipan. Polanya: dash berpasangan sebagai sisipan, dash sebelum inti kalimat, dan kontras "bukan X, melainkan Y" (analisis Washington Post atas 328.744 pesan ChatGPT, daftar anti-pola tessl "ai-anti-patterns", dan artikel olakses.com untuk contoh berbahasa Indonesia). Aturan tanda pisah untuk rentang berasal dari PUEBI (Permendikbud 50 Tahun 2015) dan materi EYD V. Kalau sudah punya sampel teks nyata dari tugas sendiri, ganti atau tambahkan di sini.
