#!/usr/bin/env python3
"""
Pengujian aplikasi laundry_app (v2.0-UAS) secara otomatis.

Setiap skenario mengirim input ke program melalui stdin, lalu memeriksa
bahwa keluaran memuat teks yang diharapkan. Nilai yang diharapkan
dihitung ulang secara terpisah (fungsi referensi di bawah), bukan
disalin dari keluaran program.

Jalankan dari folder UAS :  make laundry_app && python3 uji_aplikasi.py
Hasil lengkap disimpan di folder hasil/ (transkrip tiap skenario + tabel).
"""
import math
import os
import subprocess
import sys

BIN = "./laundry_app.exe" if os.name == "nt" else "./laundry_app"
OUT = "hasil"
os.makedirs(OUT, exist_ok=True)


# ---------------------------------------------------------------- referensi
def tagihan(berat, express, anggota, antar):
    """Hitung tagihan dari aturan soal (bukan dari kode C++)."""
    bt = max(2, math.ceil(berat))
    layanan = bt * (11000 if express else 7000)
    if anggota and bt >= 5:
        persen = 5
    elif (not anggota) and bt >= 10:
        persen = 3
    else:
        persen = 0
    diskon = layanan * persen // 100
    biaya_antar = 8000 if antar else 0
    return dict(bt=bt, layanan=layanan, persen=persen, diskon=diskon,
                antar=biaya_antar, total=layanan - diskon + biaya_antar)


# (nomor, nama, berat, express, anggota, antar, status) - sama dengan data contoh
DEMO = [
    ("ORD-001", "Budi", 4.2, False, True, False, "Menunggu"),
    ("ORD-002", "Sari", 6.0, True, True, True, "Diproses"),
    ("ORD-003", "Andi", 9.1, False, False, False, "Selesai"),
    ("ORD-004", "Dewi", 1.5, True, False, True, "Menunggu"),
    ("ORD-005", "Rina", 12.0, False, True, True, "Diambil"),
    ("ORD-006", "Joko", 10.0, True, False, False, "Diproses"),
    ("ORD-007", "Maya", 0.5, False, False, True, "Selesai"),
    ("ORD-008", "Tono", 5.0, True, True, False, "Menunggu"),
    ("ORD-009", "Lina", 8.0, False, False, False, "Diproses"),
    ("ORD-010", "Heru", 3.3, True, False, True, "Selesai"),
]


def rekap_demo(data):
    t = [tagihan(d[2], d[3], d[4], d[5]) for d in data]
    terbesar = max(range(len(t)), key=lambda i: t[i]["total"])
    return dict(
        n=len(data),
        reguler=sum(1 for d in data if not d[3]),
        express=sum(1 for d in data if d[3]),
        anggota=sum(1 for d in data if d[4]),
        berat=sum(x["bt"] for x in t),
        diskon=sum(x["diskon"] for x in t),
        antar=sum(x["antar"] for x in t),
        pendapatan=sum(x["total"] for x in t),
        terbesar=(t[terbesar]["total"], data[terbesar][0]),
    )


def baris(*item):
    return "\n".join(str(i) for i in item) + "\n"


def tambah(nomor, nama, berat, jenis, anggota, antar):
    return baris(1, nomor, nama, berat, jenis, anggota, antar)


# ---------------------------------------------------------------- skenario
SKENARIO = []


def skenario(fitur, masukan_ringkas, diharapkan_ringkas, stdin, harus_ada,
             tidak_boleh_ada=()):
    SKENARIO.append(dict(fitur=fitur, masukan=masukan_ringkas,
                         diharapkan=diharapkan_ringkas, stdin=stdin,
                         ada=harus_ada, tidak=tidak_boleh_ada))


r1 = tagihan(4.2, False, True, True)
skenario("Tambah data normal",
         "Reguler, Budi, 4,2 kg, anggota, antar",
         f"Berhasil; berat tagihan {r1['bt']} kg, diskon Rp{r1['diskon']}, total Rp{r1['total']}",
         baris("t") + tambah("ORD-100", "Budi", "4.2", 1, "y", "y") + baris(8),
         ["[BERHASIL] Pesanan 'ORD-100' berhasil ditambahkan.",
          f"Berat tagihan      : {r1['bt']} kg",
          f"Diskon             : Rp{r1['diskon']} (5%)",
          f"TOTAL BAYAR        : Rp{r1['total']}"])

skenario("Kode duplikat",
         "ORD-100 ditambahkan dua kali",
         "Penambahan kedua ditolak: nomor sudah digunakan",
         baris("t") + tambah("ORD-100", "Budi", "4", 1, "t", "t")
         + baris(1, "ORD-100") + baris(8),
         ["[GAGAL] Nomor pesanan 'ORD-100' sudah digunakan."])

penuh_in = baris("t")
for i in range(1, 51):
    penuh_in += tambah(f"P-{i:02d}", "Pelanggan", "2", 1, "t", "t")
penuh_in += baris(1) + baris(2) + baris(8)
skenario("Array penuh",
         "Tambah 50 pesanan lalu coba pesanan ke-51",
         "Pesanan ke-51 ditolak: kapasitas penuh (maksimal 50)",
         penuh_in,
         ["[GAGAL] Kapasitas penyimpanan penuh (maksimal 50 pesanan).",
          "Urutan ke-50"],
         ["Urutan ke-51"])

skenario("Array kosong",
         "Tanpa data awal: menu 2, 3, 4, 5, 6",
         "Setiap menu menampilkan pesan data belum tersedia",
         baris("t", 2, 3, 4, 5, 6, 8),
         ["[INFO] Belum ada data pesanan yang tersimpan.",
          "[INFO] Belum ada data untuk direkapitulasi."],
         ["Traceback", "Segmentation"])

skenario("Tampilkan array berisi data",
         "Muat 10 data contoh, menu 2",
         "Menampilkan urutan ke-1 sampai ke-10",
         baris("y", 2, 8),
         ["DAFTAR SELURUH PESANAN", "Urutan ke-1", "ORD-001", "Urutan ke-10", "ORD-010"])

r2 = tagihan(6.0, True, True, True)
skenario("Cari data tersedia",
         "Menu 3, nomor ORD-002",
         f"Pesanan Sari ditemukan; total Rp{r2['total']}",
         baris("y", 3, "ORD-002", 8),
         ["PESANAN DITEMUKAN", "Sari (Anggota)", f"TOTAL BAYAR        : Rp{r2['total']}"])

skenario("Cari data tidak tersedia",
         "Menu 3, nomor ORD-999",
         "Pesan pesanan tidak ditemukan",
         baris("y", 3, "ORD-999", 8),
         ["[INFO] Pesanan dengan nomor 'ORD-999' tidak ditemukan."],
         ["PESANAN DITEMUKAN"])

r3 = tagihan(6.0, False, True, False)
skenario("Ubah data tersedia (berat dan status)",
         "ORD-001 berat menjadi 6 kg; lalu status Selesai",
         f"Tagihan dihitung ulang: diskon Rp{r3['diskon']}, total Rp{r3['total']}; status berubah",
         baris("y", 4, 1, "ORD-001", "6", 2, "ORD-001", 3, 0, 3, "ORD-001", 8),
         ["[BERHASIL] Berat pesanan 'ORD-001' diperbarui dan tagihan dihitung ulang.",
          f"Diskon             : Rp{r3['diskon']} (5%)",
          f"TOTAL BAYAR        : Rp{r3['total']}",
          "[BERHASIL] Status pesanan 'ORD-001' diubah menjadi 'Selesai'.",
          "Status pesanan     : Selesai"])

skenario("Ubah data tidak tersedia",
         "Menu 4, ubah berat ORD-999",
         "Ditolak: pesanan tidak ditemukan",
         baris("y", 4, 1, "ORD-999", 0, 8),
         ["[GAGAL] Pesanan dengan nomor 'ORD-999' tidak ditemukan."])

skenario("Input negatif, nol, huruf, dan terlalu besar",
         "Berat -3, 0, abc, 150, lalu 3",
         "Empat input pertama ditolak; berat 3 diterima",
         baris("t", 1, "ORD-200", "Dewi", "-3", "0", "abc", "150", "3", 2, "t", "t", 8),
         ["Berat harus lebih dari 0 kg (nilai nol/negatif ditolak).",
          "Berat harus berupa angka.",
          "Berat melebihi kapasitas maksimum 100 kg.",
          "[BERHASIL] Pesanan 'ORD-200' berhasil ditambahkan."])

skenario("Pilihan menu tidak valid",
         "Menu: 9, abc, 0, kosong; lalu 8",
         "Pilihan ditolak, program tetap berjalan sampai keluar",
         baris("t", 9, "abc", 0, "", 8),
         ["Pilihan tidak valid. Masukkan angka 1 sampai 8.",
          "Terima kasih. Program selesai."],
         ["Segmentation"])

rc1 = tagihan(9.1, False, False, False)
skenario("Perhitungan child class pertama (Reguler)",
         "ORD-003: Reguler 9,1 kg nonanggota tanpa antar",
         f"10 kg, diskon 3% Rp{rc1['diskon']}, total Rp{rc1['total']}",
         baris("y", 3, "ORD-003", 8),
         ["Reguler @ Rp7000/kg", "Berat tagihan      : 10 kg",
          f"Diskon             : Rp{rc1['diskon']} (3%)",
          f"TOTAL BAYAR        : Rp{rc1['total']}"])

rc2 = tagihan(10.0, True, False, False)
skenario("Perhitungan child class kedua (Express)",
         "ORD-006: Express 10 kg nonanggota tanpa antar",
         f"Diskon 3% Rp{rc2['diskon']}, total Rp{rc2['total']}",
         baris("y", 3, "ORD-006", 8),
         ["Express @ Rp11000/kg", "Berat tagihan      : 10 kg",
          f"Diskon             : Rp{rc2['diskon']} (3%)",
          f"TOTAL BAYAR        : Rp{rc2['total']}"])

rk = rekap_demo(DEMO)
skenario("Rekapitulasi beberapa object",
         "10 data contoh, menu 6",
         f"{rk['n']} pesanan ({rk['reguler']} reguler/{rk['express']} express), "
         f"pendapatan Rp{rk['pendapatan']}, terbesar Rp{rk['terbesar'][0]} ({rk['terbesar'][1]})",
         baris("y", 6, 8),
         [f"Total Pesanan           : {rk['n']}",
          f"  - Pesanan Reguler    : {rk['reguler']}",
          f"  - Pesanan Express    : {rk['express']}",
          f"Jumlah Pelanggan Anggota: {rk['anggota']}",
          f"Total Berat Tagihan     : {rk['berat']} kg",
          f"Total Diskon            : Rp{rk['diskon']}",
          f"Total Biaya Antar       : Rp{rk['antar']}",
          f"Total Pendapatan        : Rp{rk['pendapatan']}",
          f"Transaksi Terbesar      : Rp{rk['terbesar'][0]} ({rk['terbesar'][1]})"])

skenario("Keluar dari aplikasi",
         "Menu 8",
         "Pesan penutup dan program berhenti normal (kode keluar 0)",
         baris("t", 8),
         ["Terima kasih. Program selesai."])

rm = tagihan(0.5, False, False, True)
skenario("Batas bawah berat (0,5 kg)",
         "ORD-007: Reguler 0,5 kg nonanggota dengan antar",
         f"Berat tagihan 2 kg, total Rp{rm['total']}",
         baris("y", 3, "ORD-007", 8),
         ["Berat tagihan      : 2 kg", f"TOTAL BAYAR        : Rp{rm['total']}"])

rb = tagihan(5.0, True, True, False)
skenario("Batas diskon anggota tepat 5 kg",
         "ORD-008: Express 5 kg anggota",
         f"Diskon 5% Rp{rb['diskon']}, total Rp{rb['total']}",
         baris("y", 3, "ORD-008", 8),
         [f"Diskon             : Rp{rb['diskon']} (5%)",
          f"TOTAL BAYAR        : Rp{rb['total']}"])

skenario("Validasi isian kosong dan pilihan layanan salah",
         "Nama kosong/spasi, jenis layanan 7, anggota 'x'",
         "Semua ditolak lalu diminta ulang; pesanan akhirnya tersimpan",
         baris("t", 1, "ORD-300", "", "   ", "Eko", "2", 7, 2, "x", "y", "t", 8),
         ["Isian tidak boleh kosong.", "Pilihan tidak valid. Masukkan angka 1 sampai 2.",
          "Jawab dengan y atau t.", "[BERHASIL] Pesanan 'ORD-300' berhasil ditambahkan."])

skenario("Tampilkan berdasarkan status",
         "Menu 5 > 2 > status Selesai (10 data contoh)",
         "Hanya ORD-003, ORD-007, ORD-010 yang tampil",
         baris("y", 5, 2, 3, 8),
         ["PESANAN DENGAN STATUS: Selesai",
          "Nomor pesanan      : ORD-003", "Nomor pesanan      : ORD-007",
          "Nomor pesanan      : ORD-010"],
         ["Nomor pesanan      : ORD-001", "Nomor pesanan      : ORD-002"])

skenario("Hitung ulang seluruh tagihan",
         "Menu 5 > 1 (10 data contoh), lalu rekap",
         f"10 pesanan dihitung ulang; total pendapatan tetap Rp{rk['pendapatan']}",
         baris("y", 5, 1, 6, 8),
         ["[BERHASIL] Tagihan 10 pesanan dihitung ulang.",
          f"Total Pendapatan        : Rp{rk['pendapatan']}"])

skenario("Input berakhir mendadak (EOF)",
         "Input dihentikan di tengah proses tambah data",
         "Program berhenti normal tanpa crash",
         baris("t", 1, "ORD-400"),
         ["Nama pelanggan"],
         ["Segmentation"])

# ---------------------------------------------------------------- eksekusi
def jalankan(stdin):
    p = subprocess.run([BIN], input=stdin, capture_output=True, text=True, timeout=20)
    return p.stdout, p.returncode


def main():
    if not os.path.exists(BIN):
        print("Program belum dibuild. Jalankan: make laundry_app")
        return 2
    hasil = []
    gagal = 0
    for no, s in enumerate(SKENARIO, 1):
        keluaran, kode = jalankan(s["stdin"])
        sebab = []
        if kode != 0:
            sebab.append(f"kode keluar {kode}")
        for teks in s["ada"]:
            if teks not in keluaran:
                sebab.append(f"tidak ditemukan: {teks!r}")
        for teks in s["tidak"]:
            if teks in keluaran:
                sebab.append(f"tidak boleh muncul: {teks!r}")
        status = "Berhasil" if not sebab else "Gagal"
        if sebab:
            gagal += 1
        hasil.append((no, s, status, sebab))
        with open(f"{OUT}/skenario_{no:02d}.txt", "w", encoding="utf-8") as f:
            f.write(f"SKENARIO {no}: {s['fitur']}\nMasukan : {s['masukan']}\n"
                    f"Harapan : {s['diharapkan']}\nStatus  : {status}\n"
                    f"{'-' * 60}\n{keluaran}")
        print(f"{no:2d}. [{status:8}] {s['fitur']}")
        for x in sebab:
            print("      ->", x)

    with open(f"{OUT}/tabel_pengujian.md", "w", encoding="utf-8") as f:
        f.write("| No. | Fitur | Masukan | Hasil diharapkan | Hasil aktual | Status |\n")
        f.write("|---:|---|---|---|---|---|\n")
        for no, s, status, sebab in hasil:
            aktual = s["diharapkan"] if not sebab else "; ".join(sebab)
            f.write(f"| {no} | {s['fitur']} | {s['masukan']} | {s['diharapkan']} "
                    f"| {aktual} | {status} |\n")
    print(f"\nRingkasan: {len(SKENARIO) - gagal} berhasil, {gagal} gagal dari {len(SKENARIO)} skenario.")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
