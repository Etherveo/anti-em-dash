#!/usr/bin/env python3
"""Pindai em dash (U+2014) dan en dash (U+2013) di file teks dan .docx.

Pakai: python scan_dashes.py <file-atau-folder> [...]
Kode keluar: 0 bila bersih, 1 bila ada temuan.
Saran pola bersifat heuristik, periksa sendiri sebelum mengganti.
"""
import html
import re
import sys
import zipfile
from pathlib import Path

EM, EN = "\u2014", "\u2013"
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "dist", "build"}
TEXT_EXT = {".md", ".txt", ".py", ".js", ".ts", ".tsx", ".jsx", ".json", ".html",
            ".css", ".yml", ".yaml", ".csv", ".tex", ".rst", ".xml", ".toml"}
DOCX_PART = re.compile(r"^word/(document|header\d*|footer\d*|footnotes|endnotes|comments)\.xml$")


def suggest(text, i):
    ch = text[i]
    s = text.strip()
    if re.fullmatch(r"[|\s]*[\u2014\u2013][|\s]*", s) or re.search(r"\|\s*[\u2014\u2013]\s*\|", text):
        return "sel/baris kosong: ganti '-'"
    if ch == EN and re.search(r"\w" + EN + r"\w", text[max(0, i - 1):i + 2]):
        return "rentang: tulis 'sampai' atau '-'"
    before, after = text[:i].strip(), text[i + 1:].strip()
    if not after:
        return "dash di ujung baris: hapus atau lengkapi kalimat"
    n_before = len(before.split())
    if n_before <= 6 and not re.search(r"[.!?:;,]$", before):
        return "bagian pendek di depan: ':' kalau bagian sesudahnya menerangkan bagian itu; '·' kalau keduanya setara; titik kalau bagian pertama sudah lengkap"
    if text.count(EM) + text.count(EN) >= 2:
        return "keterangan diapit: koma atau kurung"
    if re.search(r"[.!?]$", before):
        return "titik sudah ada: hapus dash"
    if n_before >= 6:
        return "bagian pertama sudah lengkap: pecah jadi dua kalimat (titik)"
    return "koma, kurung, titik, atau titik dua sesuai fungsi"


def scan_lines(lines, label, out):
    for no, line in enumerate(lines, 1):
        for m in re.finditer("[" + EM + EN + "]", line):
            i = m.start()
            ctx = line[max(0, i - 30):i + 31].replace("\n", " ")
            kind = "em" if line[i] == EM else "en"
            out.append(f"{label}:{no}: [{kind}] «{ctx}» -> {suggest(line, i)}")


def scan_docx(path, out):
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if not DOCX_PART.match(name):
                continue
            xml = z.read(name).decode("utf8", "ignore")
            paras = []
            for p in re.findall(r"<w:p[ >].*?</w:p>", xml, re.S):
                t = "".join(re.findall(r"<w:t(?: [^>]*)?>(.*?)</w:t>", p, re.S))
                paras.append(html.unescape(t))
            scan_lines(paras, f"{path}!{name}#par", out)


def scan_path(p, out):
    if p.is_dir():
        for c in sorted(p.iterdir()):
            if c.name in SKIP_DIRS:
                continue
            scan_path(c, out)
    elif p.suffix.lower() == ".docx":
        scan_docx(p, out)
    elif p.suffix.lower() in TEXT_EXT:
        try:
            scan_lines(p.read_text(encoding="utf8").splitlines(), str(p), out)
        except UnicodeDecodeError:
            pass


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    out = []
    for a in sys.argv[1:]:
        p = Path(a)
        if not p.exists():
            sys.exit(f"Tidak ditemukan: {a}")
        scan_path(p, out)
    print("\n".join(out))
    print(f"\nTotal temuan: {len(out)}")
    sys.exit(1 if out else 0)


if __name__ == "__main__":
    main()
