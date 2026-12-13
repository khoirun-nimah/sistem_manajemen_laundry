#!/usr/bin/env python3
"""Menjalankan program lewat pseudo-terminal (ketikan ikut tampil) lalu
merender sesi terminal menjadi gambar PNG di folder gambar/ (Linux/macOS).
Untuk dokumen resmi sebaiknya tetap ganti dengan tangkapan layar terminal sendiri."""
import os, pty, select, sys, time, re
from PIL import Image, ImageDraw, ImageFont
import importlib.util

spec = importlib.util.spec_from_file_location("u", "uji_aplikasi.py")
u = importlib.util.module_from_spec(spec); spec.loader.exec_module(u)

def sesi(stdin_text):
    lines = stdin_text.split("\n")
    if lines and lines[-1] == "": lines.pop()
    pid, fd = pty.fork()
    if pid == 0:
        os.execv("./laundry_app", ["./laundry_app"])
    out = b""
    def baca(tunggu=0.08):
        nonlocal out
        while True:
            r, _, _ = select.select([fd], [], [], tunggu)
            if not r: return
            try: d = os.read(fd, 65536)
            except OSError: return
            if not d: return
            out += d
    baca(0.3)
    for ln in lines:
        os.write(fd, (ln + "\n").encode()); baca()
    baca(0.3)
    try: os.waitpid(pid, 0)
    except ChildProcessError: pass
    return out.decode("utf-8", "replace").replace("\r\n", "\n")

def render(teks, path, judul, mulai=None, maks=46):
    baris = teks.split("\n")
    if mulai:
        for i, b in enumerate(baris):
            if mulai in b: baris = baris[i:]; break
    baris = baris[:maks]
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 15)
    lh, pad, top = 20, 16, 34
    w = max(780, int(max(len(b) for b in baris) * 9.1) + 2 * pad)
    h = top + pad + lh * len(baris)
    im = Image.new("RGB", (w, h), "#0f1c2b")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, top - 6], fill="#1a3550")
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        d.ellipse([12 + i * 20, 9, 24 + i * 20, 21], fill=c)
    d.text((86, 8), judul, font=font, fill="#bcd3de")
    for i, b in enumerate(baris):
        d.text((pad, top + i * lh), b, font=font, fill="#e3edf3")
    im.save(path)

S = {i + 1: s for i, s in enumerate(u.SKENARIO)}
os.makedirs("gambar", exist_ok=True)
tugas = [
    ("menu_utama", 11, "Menu utama", "MENU UTAMA", 14),
    ("tambah_data", 1, "Menu 1 - Tambah data", "TAMBAH PESANAN", 30),
    ("kode_duplikat", 2, "Kode duplikat ditolak", "TAMBAH PESANAN", 40),
    ("tampil_data", 5, "Menu 2 - Tampilkan seluruh data", "DAFTAR SELURUH", 40),
    ("cari_data", 6, "Menu 3 - Cari data", "CARI PESANAN", 30),
    ("ubah_data", 8, "Menu 4 - Ubah data", "UBAH DATA PESANAN", 46),
    ("validasi_input", 10, "Validasi input berat", "TAMBAH PESANAN", 30),
    ("rekapitulasi", 14, "Menu 6 - Rekapitulasi", "REKAPITULASI LAUNDRY", 16),
    ("array_kosong", 4, "Array kosong", "MENU UTAMA", 60),
]
for nama, no, judul, mulai, maks in tugas:
    t = sesi(S[no]["stdin"])
    if nama == "menu_utama":
        render(t, f"gambar/{nama}.png", judul, "SISTEM MANAJEMEN", 18)
    elif nama == "rekapitulasi":
        i = t.find("==================== REKAPITULASI")
        render(t[i - 10:], f"gambar/{nama}.png", judul, None, 14)
    elif nama == "array_kosong":
        i = t.find("Pilih menu (1-8): 2")
        render(t[i:], f"gambar/{nama}.png", judul, None, 26)
    else:
        render(t, f"gambar/{nama}.png", judul, mulai, maks)
    print("dibuat gambar/%s.png" % nama)
