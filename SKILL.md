---
name: anti-em-dash
description: Aturan pengganti em dash (U+2014) dan en dash (U+2013) beserta pemindainya, untuk teks yang dikirim sebagai file atau artefak (docx, pptx, xlsx, md, html, kode, komentar kode, pesan commit, README, teks UI dan label Figma), dan untuk permintaan membersihkan, memeriksa, atau memindai dash ("em dash", "tanda pisah", "garis panjang", "gaya tulisan AI"). Balasan chat biasa cukup mengikuti aturan di bawah tanpa memuat skill ini. Bukan untuk pertanyaan tentang tipografi dash atau terjemahan yang diminta apa adanya. Dash di teks tempelan user tidak diubah kecuali user memintanya.
---

# Anti Em Dash

User tidak mau em dash (U+2014) dan en dash (U+2013) di teks yang kamu tulis. Jangan sekadar menukar karakternya dengan " - " atau "--": pilih tanda yang cocok dengan fungsi kalimat, atau tulis ulang kalimatnya.

## Pedoman wajib

Kalau pedoman yang harus diikuti (PUEBI/EYD, APA, template kampus) mengharuskan tanda pisah untuk rentang, ikuti pedoman itu dan sebut satu kalimat di laporan akhir.

## Memilih pengganti

Berhenti di pertanyaan pertama yang cocok.

1. Sel atau baris kosong: "-". Di tabel angka keuangan tulis 0 atau n/a sesuai maksud.
2. Rentang (angka, tanggal, halaman, rute): "sampai". Tanda hubung tanpa spasi ("P9-P14") hanya di tabel atau label sempit. Bukan rentang (skor, hubungan dua pihak): hubung biasa tanpa spasi, misalnya "skor 3-1", "model client-server".
3. Sisipan atau keterangan lepas (di tengah kalimat, atau ditempel di ujung): koma kalau pendek dan kalimat tetap lancar tanpanya; kurung kalau berupa definisi, singkatan, angka, spesifikasi, atau sudah memuat koma. Sisipan panjang: pecah jadi dua kalimat.
4. Kontras dengan "bukan" atau "melainkan": koma ("X, bukan Y"), atau tulis klaimnya langsung.
5. Kepala entri (label, nama, ID, judul butir) dan keterangannya, di UI, tabel, atau daftar: titik dua.
6. Dua bagian setara yang tidak saling menerangkan (nama sistem dan nama dokumen, versi dan tanggal), di judul atau baris metadata: " · ".
7. Sisanya, dash tunggal di prosa: titik kalau bagian kedua bisa jadi kalimat sendiri; titik dua kalau bagian pertama menjanjikan isi dan bagian kedua menyebutkannya; koma kalau bagian kedua hanya lanjutan.
8. Tidak ada yang pas: tulis ulang kalimatnya.

Contoh per jenis teks (prosa, judul, UI, tabel, kode, email, akademik) ada di `references/patterns.md`. Buka saat ragu. Koma desimal ("8,08 : 1") jangan ditempeli koma pengganti; pakai titik atau kurung.

## Yang tidak diubah

Kutipan langsung, nama resmi, judul karya, dan string yang menjadi kontrak data (nilai konfigurasi, kunci yang dibaca program). Tandai barisnya dengan `dash-ok` agar pemindai melewatinya. Kalau tidak yakin sebuah string itu kontrak data atau teks tampilan: biarkan, lalu sebut di laporan akhir.

`dash-ok` melewati seluruh baris, jadi pakai hanya di file teks atau kode. Di docx, pptx, dan xlsx jangan menulis "dash-ok" di isi dokumen (pembaca akan melihatnya). Pakai `--allow "potongan kutipan"` saat memindai, yang hanya mengabaikan dash di dalam potongan itu, atau cukup sebut di laporan akhir.

## Memindai

Pindai hanya file yang kamu tulis atau ubah di tugas ini. Target: 0 temuan di luar yang sengaja dibiarkan. Temuan di file final milik user dilaporkan, jangan ditimpa diam-diam.

```
python3 <folder-skill>/scripts/scan_dashes.py <file-atau-folder> [...]
```

Mendukung teks atau kode apa pun (UTF-8, UTF-16, cp1252), .docx, .pptx, .xlsx (termasuk tabel, chart, nama sheet, rumus), escape Unicode, dan entitas HTML. Kode keluar 0 bersih, 1 ada temuan, 2 ada file tak terbaca atau tidak ada yang terpindai (jangan anggap lulus). Saran di output hanya heuristik.

Teks Figma atau teks non-file: tulis semua string yang akan dipakai, satu per baris, lalu pindai sebelum menulis. Heredoc bertanda kutip aman untuk tanda kutip di dalam string:

```
python3 <folder-skill>/scripts/scan_dashes.py - <<'EOF'
string pertama
string kedua
EOF
```
