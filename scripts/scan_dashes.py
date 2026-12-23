#!/usr/bin/env python3
"""Pindai em dash (U+2014) dan en dash (U+2013) di teks, kode, dan file Office.

Pakai: python3 scan_dashes.py [--allow "teks"]... <file-atau-folder|-> [...]
  "-" membaca stdin (untuk teks dari Figma, clipboard, dsb).
  --allow "teks": abaikan dash yang berada di dalam potongan teks itu (boleh
  diulang). Cocok untuk kutipan di docx, pptx, xlsx tanpa mengotori dokumen.

Terdeteksi: karakter literal, escape Unicode (gaya JSON, JS, PHP, Perl) dan
entitas HTML (nama, desimal, heksadesimal) untuk kedua karakter itu.
Format: teks/kode apa pun (UTF-8, UTF-16, dan cadangan cp1252), .docx, .dotx,
.pptx, .xlsx (isi, tabel, header, footer, catatan, chart, nama sheet, rumus,
judul dokumen). Bagian template (master, layout, tema) tidak dipindai.
Baris teks yang memuat "dash-ok" dilewati seluruhnya (kutipan/nama resmi yang
sengaja dibiarkan). Untuk dokumen Office pakai --allow, jangan tulis dash-ok.

Kode keluar: 0 bersih, 1 ada temuan, 2 tidak ada yang terpindai atau ada file
yang tidak bisa dibaca (jangan anggap "0 temuan" sebagai lulus).
"""
import html
import re
import sys
import zipfile
from pathlib import Path

EM, EN = chr(0x2014), chr(0x2013)  # ditulis lewat kode agar skrip ini tidak memicu dirinya sendiri
DASH = re.compile(
    "[" + EM + EN + "]"
    r"|\\u(?:2014|2013)|\\u\{0*(?:2014|2013)\}|\\x\{(?:2014|2013)\}"
    r"|&(?:mdash|ndash);|&#0*(?:8212|8211);|&#[xX]0*(?:2014|2013);",
    re.I,
)
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "dist", "build"}
BINARY_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".gz",
              ".tar", ".7z", ".woff", ".woff2", ".ttf", ".otf", ".mp3", ".mp4", ".mov",
              ".exe", ".dll", ".so", ".pyc", ".bin", ".sqlite", ".db"}
OOXML = {  # ekstensi -> pola nama bagian yang dipindai
    ".docx": r"^(word/(document|header\d*|footer\d*|footnotes|endnotes|comments|numbering)|word/charts/[^/]+|docProps/(core|app))\.xml$",
    ".xlsx": r"^(xl/(worksheets|charts|drawings)/[^/]+|xl/(workbook|sharedStrings|comments\d*)|docProps/core)\.xml$",
    ".pptx": r"^(ppt/(slides|notesSlides|charts|comments)/[^/]+|docProps/core)\.xml$",
}
OOXML[".dotx"] = OOXML[".docx"]
ALLOW = []
stats = {"scanned": 0, "unreadable": [], "skipped_binary": 0}


def kind_of(tok):
    t = tok.lower()
    return "em" if (tok == EM or "2014" in t or "8212" in t or "mdash" in t) else "en"


def suggest(line, m):
    s, e = m.start(), m.end()
    if "|" in line:
        a = line.rfind("|", 0, s) + 1
        b = line.find("|", e)
        if line[a:(b if b != -1 else len(line))].strip() == m.group():
            return "sel/baris kosong: ganti '-'"
    if kind_of(m.group()) == "en":
        l, r = line[:s].rstrip(" "), line[e:].lstrip(" ")
        if l[-1:].isalnum() and r[:1].isalnum() and (
                (line[s - 1:s] != " " and line[e:e + 1] != " ") or (l[-1:].isdigit() and r[:1].isdigit())):
            return "rentang: tulis 'sampai' atau '-'"
    if len(DASH.findall(line)) >= 2 and len(DASH.findall(line[:s])) % 2 == 0:
        return "keterangan diapit: kurung atau koma"
    if not line[e:].strip():
        return "dash di ujung baris: hapus atau lengkapi kalimat"
    return "pilih sesuai fungsi (lihat SKILL.md)"


def allowed(line, start, end):
    for a in ALLOW:
        i = line.find(a)
        while i != -1:
            if i <= start and end <= i + len(a):
                return True
            i = line.find(a, i + 1)
    return False


def scan_lines(lines, label, out):
    stats["scanned"] += 1
    for no, line in enumerate(lines, 1):
        if "dash-ok" in line:
            continue
        for m in DASH.finditer(line):
            if allowed(line, m.start(), m.end()):
                continue
            ctx = line[max(0, m.start() - 30):m.end() + 30].replace("\n", " ")
            out.append(f"{label}:{no}: [{kind_of(m.group())}] «{ctx}» -> {suggest(line, m)}")


def scan_ooxml(path, out):
    pat = re.compile(OOXML[path.suffix.lower()])
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if not pat.match(name):
                continue
            xml = z.read(name).decode("utf8", "ignore")
            paras = re.findall(r"<(?:w|a):p[ >].*?</(?:w|a):p>", xml, re.S)
            if paras:
                lines = [html.unescape("".join(re.findall(r"<(?:w|a):t(?: [^>]*)?>(.*?)</(?:w|a):t>", p, re.S)))
                         for p in paras]
            else:  # sharedStrings, numbering, core.xml: pindai per elemen
                lines = [html.unescape(c) for c in re.split(r"(?<=>)", xml)]
            scan_lines(lines, f"{path}!{name}", out)


def read_text(path):
    raw = path.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16")
    if b"\x00" in raw[:4096]:
        raise ValueError("binary")
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:  # teks lama (Windows-1252): byte 0x97 adalah em dash
        return raw.decode("cp1252", errors="replace")


def scan_path(p, out, explicit=True):
    if p.is_dir():
        for c in sorted(p.iterdir()):
            if c.name not in SKIP_DIRS:
                scan_path(c, out, explicit=False)
        return
    ext = p.suffix.lower()
    try:
        if ext in OOXML:
            scan_ooxml(p, out)
        elif ext in BINARY_EXT:
            raise ValueError("binary")
        else:
            scan_lines(read_text(p).splitlines(), str(p), out)
    except ValueError:  # biner, bukan teks
        if explicit:
            stats["unreadable"].append(str(p))
        else:
            stats["skipped_binary"] += 1
    except (zipfile.BadZipFile, OSError):
        stats["unreadable"].append(str(p))


def main():
    args, paths, i = sys.argv[1:], [], 0
    while i < len(args):
        if args[i] == "--allow":
            if i + 1 >= len(args):
                sys.exit("--allow butuh teks")
            ALLOW.append(args[i + 1])
            i += 2
        else:
            paths.append(args[i])
            i += 1
    if not paths:
        sys.exit(__doc__)
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    out = []
    for a in paths:
        if a == "-":
            scan_lines(sys.stdin.read().splitlines(), "<stdin>", out)
            continue
        p = Path(a)
        if not p.exists():
            sys.exit(f"Tidak ditemukan: {a}")
        scan_path(p, out)
    print("\n".join(out))
    print(f"\nTotal temuan: {len(out)} | bagian/file dipindai: {stats['scanned']}"
          f" | biner dilewati di folder: {stats['skipped_binary']}")
    for s in stats["unreadable"]:
        print(f"TIDAK TERBACA (bukan lulus): {s}")
    if stats["scanned"] == 0:
        print("PERINGATAN: tidak ada file yang terpindai. Ini bukan hasil bersih.")
    sys.exit(1 if out else (2 if stats["unreadable"] or stats["scanned"] == 0 else 0))


if __name__ == "__main__":
    main()
