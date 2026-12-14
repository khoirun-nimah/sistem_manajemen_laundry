#!/usr/bin/env python3
"""Membangun Laporan_Akhir_UAS_Laundry.pdf (jalankan dari folder UAS/laporan)."""
import os, re
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                PageBreak, Table, TableStyle, Image, Preformatted, KeepTogether)

F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DV-B", F + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DV-I", F + "DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("DVM", F + "DejaVuSansMono.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DV-B", italic="DV-I", boldItalic="DV-B")

INK = colors.HexColor("#10243a"); ACC = colors.HexColor("#0a7ea4"); SOFT = colors.HexColor("#dbe9ef")
body = ParagraphStyle("body", fontName="DV", fontSize=9.6, leading=14.2, alignment=TA_JUSTIFY, textColor=INK, spaceAfter=6)
h1 = ParagraphStyle("h1", fontName="DV-B", fontSize=15, leading=19, textColor=INK, spaceBefore=4, spaceAfter=8)
h2 = ParagraphStyle("h2", fontName="DV-B", fontSize=11.5, leading=15, textColor=ACC, spaceBefore=8, spaceAfter=4)
cell = ParagraphStyle("cell", fontName="DV", fontSize=8.2, leading=10.8, textColor=INK)
cellb = ParagraphStyle("cellb", parent=cell, fontName="DV-B")
cap = ParagraphStyle("cap", fontName="DV-I", fontSize=8.2, leading=11, alignment=TA_CENTER, textColor=colors.HexColor("#4a5d6e"), spaceAfter=8)
code = ParagraphStyle("code", fontName="DVM", fontSize=7.6, leading=9.6, textColor=INK, backColor=colors.HexColor("#f2f6f8"),
                      borderPadding=5, spaceAfter=8, leftIndent=4)
bul = ParagraphStyle("bul", parent=body, leftIndent=14, bulletIndent=3, spaceAfter=2, alignment=0)

def P(t, s=body): return Paragraph(t, s)
def B(items): return [Paragraph(i, bul, bulletText="•") for i in items]
def C(t): return Preformatted(t, code)

def T(rows, widths, head=True, font=cell):
    data = [[Paragraph(str(c), cellb if (head and r == 0) else font) for c in row] for r, row in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
    st = [("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#c9d9e1")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
          ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
    if head: st.append(("BACKGROUND", (0, 0), (-1, 0), SOFT))
    t.setStyle(TableStyle(st)); return t

def IMG(path, maxw, maxh, caption):
    from PIL import Image as PI
    w, h = PI.open(path).size
    s = min(maxw / w, maxh / h)
    return KeepTogether([Image(path, w * s, h * s), P(caption, cap)])

GB = "../gambar/"
W = A4[0] - 4 * cm

def footer(c, d):
    c.saveState(); c.setFont("DV", 8); c.setFillColor(colors.HexColor("#4a5d6e"))
    c.drawString(2 * cm, 1.2 * cm, "Laporan Akhir UAS SSI1144 - Sistem Manajemen Laundry Versi 2.0")
    c.drawRightString(A4[0] - 2 * cm, 1.2 * cm, "Halaman %d" % d.page); c.restoreState()

doc = BaseDocTemplate("../Laporan_Akhir_UAS_Laundry.pdf", pagesize=A4, leftMargin=2*cm, rightMargin=2*cm,
                      topMargin=2*cm, bottomMargin=2*cm, title="Laporan Akhir UAS - Sistem Manajemen Laundry Versi 2.0",
                      author="Nur Adyatma Pratama; Khoirun Ni'mah", subject="SSI1144 Algoritma dan Pengantar Pemrograman")
doc.addPageTemplates([PageTemplate(id="p", frames=[Frame(2*cm, 2*cm, W, A4[1]-4*cm, id="f")], onPage=footer)])
S = []

# ---------------------------------------------------------------- 1 JUDUL
S += [Spacer(1, 3*cm), P("UJIAN AKHIR SEMESTER", ParagraphStyle("t0", parent=h2, alignment=TA_CENTER, fontSize=11)),
      P("LAPORAN AKHIR PROYEK<br/>ALGORITMA DAN PENGANTAR PEMROGRAMAN", ParagraphStyle("t1", parent=h1, alignment=TA_CENTER, fontSize=19, leading=25)),
      P("From Procedural Program to Object-Oriented Application", ParagraphStyle("t2", parent=body, alignment=TA_CENTER, fontName="DV-I")),
      Spacer(1, 0.6*cm),
      P("Studi Kasus 02<br/><b>Sistem Manajemen Laundry Versi 2.0</b>", ParagraphStyle("t3", parent=body, alignment=TA_CENTER, fontSize=13, leading=18)),
      Spacer(1, 1.2*cm),
      T([["Mata kuliah", "Algoritma dan Pengantar Pemrograman (SSI1144)"],
         ["Program studi", "Sistem Informasi, Fakultas Teknologi dan Desain, Universitas Ma Chung"],
         ["Semester", "Semester 1"],
         ["Anggota pertama", "Nur Adyatma Pratama (NIM 322610016) - parent/child class, perhitungan, validasi, pengujian class"],
         ["Anggota kedua", "Khoirun Ni'mah (NIM 322610007) - class pengelola, array of objects, menu, pencarian, rekapitulasi, pengujian integrasi"],
         ["Bahasa pemrograman", "C++ (sama dengan UTS)"],
         ["Repository", "https://github.com/khoirun-nimah/sistem_manajemen_laundry"],
         ["Versi", "v1.0-UTS (awal), v1.1-evaluation, v2.0-UAS (final)"]], [4.2*cm, W-4.2*cm], head=False),
      PageBreak()]

# ---------------------------------------------------------------- 2 LATAR BELAKANG
S += [P("1. Latar Belakang, Tujuan, dan Studi Kasus", h1),
      P("Pada proyek UTS, kelompok membuat program prosedural untuk menghitung tagihan laundry per pelanggan dan merekap pendapatan harian. "
        "Program tersebut menerapkan analisis input-process-output, variabel, operator, percabangan, perulangan, validasi, dan pengujian. "
        "Pada UAS, program itu dikembangkan menjadi aplikasi versi kedua yang lebih terorganisasi: berbasis menu, menyimpan banyak data pada "
        "array of objects, serta memakai class, object, constructor, encapsulation, dan inheritance."),
      P("Studi kasus yang dikerjakan adalah <b>Sistem Manajemen Laundry</b>. Aplikasi menyimpan pesanan laundry, menghitung tagihan, memantau status pengerjaan, "
        "serta menghasilkan rekapitulasi. Aturan bisnis yang dipertahankan dari UTS adalah sebagai berikut."),
      T([["Ketentuan", "Nilai"],
         ["Tarif", "Reguler Rp7.000/kg, Express Rp11.000/kg"],
         ["Berat", "Dibulatkan ke atas, kurang dari 2 kg dihitung 2 kg, maksimum 100 kg (asumsi desain UTS)"],
         ["Diskon", "Anggota dengan berat tagihan minimal 5 kg: 5%. Nonanggota minimal 10 kg: 3%. Hanya untuk biaya layanan"],
         ["Layanan antar", "Rp8.000, tidak didiskon"],
         ["Status pesanan", "Menunggu, Diproses, Selesai, Diambil"]], [3.6*cm, W-3.6*cm]),
      Spacer(1, 6),
      P("Tujuan pengembangan UAS:", h2)] + B([
        "mengevaluasi kelemahan program prosedural UTS dan merencanakan perbaikannya;",
        "membuat aplikasi berbasis menu yang berjalan berulang sampai pengguna memilih keluar;",
        "menyimpan dan mengolah data memakai array of objects, lengkap dengan pencarian, perubahan, dan rekapitulasi;",
        "merancang class berdasarkan entitas, menerapkan encapsulation dan inheritance;",
        "mengelola source code dengan Git dan GitHub (branch, commit, merge, tag), serta mendokumentasikan hasilnya."]) + [PageBreak()]

# ---------------------------------------------------------------- 3 EVALUASI UTS
S += [P("2. Evaluasi Program UTS", h1),
      P("Program UTS (<font name='DVM'>Integrasi/program_terintegrasi.cpp</font>, tag v1.0-UTS) bekerja sesuai ketentuan UTS dan lulus 12 skenario pengujian, "
        "tetapi memiliki keterbatasan struktur yang menghambat pengembangan. Tabel berikut memuat delapan kekurangan beserta dampak dan perbaikannya pada UAS."),
      T([["No.", "Bagian UTS", "Kekurangan", "Dampak", "Perbaikan UAS"],
         ["1", "Data diproses satu per satu", "Tidak disimpan, hanya diakumulasi ke penghitung", "Tidak dapat ditampilkan ulang atau dicari", "Array of objects (kapasitas 50)"],
         ["2", "Tidak ada identitas transaksi", "Hanya dikenali dari nama", "Pencarian, koreksi, dan deteksi duplikat tidak mungkin", "Nomor pesanan unik, pencarian linear, tolak duplikat"],
         ["3", "Alur linier", "Tidak bisa mengubah atau mengoreksi data", "Salah ketik tidak dapat diperbaiki", "Menu 8 pilihan, ubah berat dan status, hitung ulang otomatis"],
         ["4", "Semua logika di main() (±200 baris)", "Sulit dibaca, diuji, dimodifikasi", "Risiko salah ubah saat ketentuan berganti", "Logika dipecah ke class, manager, dan fungsi bantu"],
         ["5", "Validasi y/t dan angka ditulis berulang", "Duplikasi kode", "Perbaikan bug harus di banyak tempat", "Fungsi bantu bacaTeks, bacaPilihan, bacaBerat, bacaYaTidak"],
         ["6", "if jenisLayanan tersebar di proses, output, rekap", "Menambah layanan baru mengubah banyak tempat", "Rawan tidak konsisten", "Inheritance dan polymorphism"],
         ["7", "Tidak ada status pengerjaan", "Pesanan tidak dapat dipantau", "Kasir tidak tahu pesanan yang belum selesai", "Atribut statusPesanan dan filter berdasarkan status"],
         ["8", "Transaksi terbesar hanya nilai dan nama", "Tidak ada penelusuran", "Rekap terbatas", "Rekap dari seluruh object, menampilkan nomor pesanan"]],
        [0.8*cm, 3.0*cm, 3.4*cm, 3.6*cm, W-10.8*cm]),
      Spacer(1, 8),
      P("Perbandingan Komponen UTS dan UAS", h2),
      T([["Komponen", "UTS", "UAS"],
         ["Struktur", "Prosedural, satu main()", "4 class: LayananLaundry, LaundryReguler, LaundryExpress, LaundryManager"],
         ["Data", "Variabel tunggal", "Atribut dalam object"],
         ["Penyimpanan", "Tidak ada", "Array of objects selama program berjalan"],
         ["Perulangan", "Perulangan input pelanggan", "Perulangan menu dan perulangan akses array"],
         ["Percabangan", "Dasar", "switch menu, submenu bersarang, percabangan dalam method"],
         ["Rekapitulasi", "Akumulator saat input", "Dihitung dari seluruh object di array"],
         ["Pencarian", "Tidak ada", "Pencarian linear berdasarkan nomor pesanan"],
         ["Git", "Commit bertahap, tag v1.0-UTS", "Branch per anggota, merge, tag v1.1-evaluation dan v2.0-UAS"]], [3.2*cm, 4.8*cm, W-8*cm]),
      PageBreak()]

# ---------------------------------------------------------------- 4 ANALISIS KEBUTUHAN
S += [P("3. Analisis Kebutuhan UAS dan Struktur Menu", h1),
      P("Fitur lama dari UTS (hitung tagihan, validasi, perulangan banyak pelanggan, rekapitulasi) dipertahankan dan dipindahkan ke method. "
        "Fitur baru adalah penyimpanan banyak pesanan, nomor pesanan unik, pencarian, perubahan berat dan status, filter status, serta hitung ulang seluruh tagihan."),
      T([["Fitur", "Status", "Implementasi"],
         ["Hitung tagihan (tarif, pembulatan, diskon, antar)", "Lama", "LayananLaundry::hitungTagihan()"],
         ["Validasi input", "Lama, diperluas", "validasiBerat/Identitas/Status dan fungsi bantu input"],
         ["Rekapitulasi", "Lama", "LaundryManager::tampilkanRekapitulasi()"],
         ["Simpan banyak pesanan", "Baru", "Array daftarPesanan[50]"],
         ["Nomor pesanan unik", "Baru", "cariIndexPesanan(), tolak duplikat"],
         ["Cari pesanan", "Baru", "Pencarian linear"],
         ["Ubah berat dan status", "Baru", "ubahBeratPesanan(), ubahStatusPesanan()"],
         ["Filter status", "Baru", "tampilkanBerdasarkanStatus()"],
         ["Hitung ulang semua tagihan", "Baru", "hitungUlangSemua()"]], [6.6*cm, 2.6*cm, W-9.2*cm]),
      Spacer(1, 6),
      P("Struktur menu (menu ditampilkan terus sampai memilih 8; pilihan tidak valid ditolak tanpa menghentikan program):", h2),
      T([["Menu", "Fungsi"],
         ["1. Tambahkan Data", "Input pesanan, buat object Reguler atau Express, simpan ke array"],
         ["2. Tampilkan Seluruh Data", "Telusur array, tampilkan rincian setiap pesanan"],
         ["3. Cari Data", "Pencarian linear berdasarkan nomor pesanan"],
         ["4. Ubah Data", "Submenu bersarang: ubah berat atau ubah status"],
         ["5. Proses atau Hitung Data", "Submenu: hitung ulang seluruh tagihan, atau tampilkan berdasarkan status"],
         ["6. Tampilkan Rekapitulasi", "Jumlah per jenis, anggota, total berat, diskon, antar, pendapatan, transaksi terbesar"],
         ["7. Informasi Aplikasi", "Versi, anggota, struktur class, kapasitas, ringkasan aturan"],
         ["8. Keluar", "Mengakhiri program"]], [4.6*cm, W-4.6*cm]),
      Spacer(1, 6),
      P("Batasan: konsol/terminal, tanpa database, GUI, atau library eksternal. Data tidak disimpan setelah program ditutup. Aplikasi menangani array kosong, "
        "data tidak ditemukan, kode duplikat, dan kapasitas penuh."),
      PageBreak()]

# ---------------------------------------------------------------- 5 CLASS DIAGRAM
S += [P("4. Class Diagram dan Penjelasan Class/Inheritance", h1),
      IMG(GB + "class_diagram.png", W, 14.5*cm, "Gambar 1. Class diagram sistem manajemen laundry"),
      P("<b>LayananLaundry (parent, abstract)</b> menyimpan atribut dan logika yang sama untuk semua pesanan: validasi, pembulatan berat, penentuan diskon, biaya antar, total, "
        "dan tampilan rincian. Atributnya bersifat <i>protected</i> sehingga dapat dipakai child, tetapi tidak dapat diubah langsung dari luar. "
        "<b>LaundryReguler</b> dan <b>LaundryExpress</b> (child) mewarisi seluruh logika tersebut dan mengisi perilaku khususnya, yaitu jenis layanan dan tarif per kilogram. "
        "Karena <font name='DVM'>hitungBiayaLayanan()</font> memanggil method virtual <font name='DVM'>getTarifPerKg()</font>, tipe object menentukan biaya layanan (polymorphism)."),
      P("<b>LaundryManager</b> adalah class pengelola. Ia memegang array pointer <font name='DVM'>LayananLaundry*</font> sehingga satu array dapat berisi pesanan reguler dan express sekaligus. "
        "Hubungan manager dan parent adalah agregasi (satu manager mengelola 0 sampai 50 pesanan)."),
      PageBreak()]

S += [P("Implementasi Class dan Encapsulation", h2),
      T([["Konsep", "Implementasi"],
         ["Constructor", "Parent memvalidasi nomor, nama, berat, status, lalu menghitung berat tagihan. Child memanggil constructor parent lalu hitungTagihan(). Manager mengisi array dengan nullptr"],
         ["Destructor", "virtual ~LayananLaundry() agar delete lewat pointer parent aman. ~LaundryManager() menghapus semua object"],
         ["Encapsulation", "Atribut protected/private, perubahan hanya lewat constructor, ubahBerat(), ubahStatus() yang memvalidasi dahulu. Input tidak valid tidak mengubah object"],
         ["Access modifier", "public untuk antarmuka, protected untuk atribut dan helper validasi, private untuk array manager"],
         ["Method virtual murni", "getJenisLayanan(), getTarifPerKg() wajib di-override oleh child"],
         ["Perilaku khusus child", "Reguler: jenis \"Reguler\" tarif Rp7.000. Express: jenis \"Express\" tarif Rp11.000"]], [3.6*cm, W-3.6*cm]),
      Spacer(1, 6),
      P("Potongan kode inti (hitung tagihan pada parent):", h2),
      C("virtual void hitungTagihan() {\n"
        "    const int biayaLayanan = hitungBiayaLayanan();      // berat tagihan x tarif child\n"
        "    persenDiskon  = hitungPersenDiskon();               // 5% anggota >=5 kg, 3% nonanggota >=10 kg\n"
        "    nominalDiskon = biayaLayanan * persenDiskon / 100;\n"
        "    biayaAntar    = layananAntar ? BIAYA_ANTAR : 0;     // antar tidak didiskon\n"
        "    totalPembayaran = biayaLayanan - nominalDiskon + biayaAntar;\n"
        "}"),
      P("Potongan kode child class:", h2),
      C("class LaundryReguler : public LayananLaundry {\n"
        "public:\n"
        "    LaundryReguler(const std::string& nomor, const std::string& nama,\n"
        "                   double berat, bool anggota, bool antar,\n"
        "                   const std::string& status = \"Menunggu\")\n"
        "        : LayananLaundry(nomor, nama, berat, anggota, antar, status) { hitungTagihan(); }\n"
        "    std::string getJenisLayanan() const override { return \"Reguler\"; }\n"
        "    int getTarifPerKg() const override { return TARIF_REGULER; }   // Rp7.000\n"
        "};"),
      P("Alur perhitungan tagihan:", h2),
      T([["Langkah", "Aturan"],
         ["1", "Bulatkan berat ke atas, jika kurang dari 2 gunakan 2"],
         ["2", "Biaya layanan = berat tagihan x tarif child"],
         ["3", "Anggota dan berat tagihan >= 5: diskon 5%. Jika tidak, nonanggota dan berat tagihan >= 10: diskon 3%. Selain itu 0%"],
         ["4", "Biaya antar = Rp8.000 atau 0 (tidak didiskon)"],
         ["5", "Total = biaya layanan - diskon + biaya antar"]], [1.8*cm, W-1.8*cm]),
      PageBreak()]

# ---------------------------------------------------------------- 6 ARRAY & FITUR
S += [P("5. Array of Objects dan Fitur Aplikasi", h1),
      P("Array utama berada di <font name='DVM'>LaundryManager</font>. Array berisi pointer ke object child, dan <font name='DVM'>jumlahData</font> menyimpan jumlah elemen terpakai. "
        "Tidak ada array paralel."),
      C("static constexpr int KAPASITAS_MAKS = 50;\n"
        "LayananLaundry* daftarPesanan[KAPASITAS_MAKS];\n"
        "int jumlahData;"),
      T([["Operasi", "Method", "Cara kerja dan kondisi khusus"],
         ["Tambah", "tambahPesanan()", "Simpan di indeks jumlahData lalu tambah 1. Ditolak jika penuh atau nomor sudah ada"],
         ["Telusur", "tampilkanSemua()", "for i = 0..jumlahData-1. Kosong: pesan informasi"],
         ["Cari", "cariIndexPesanan()", "Pencarian linear, kembalikan indeks atau -1"],
         ["Ubah", "ubahBeratPesanan(), ubahStatusPesanan()", "Cari indeks, panggil method object, hitung ulang tagihan. Tidak ditemukan atau tidak valid ditolak"],
         ["Filter", "tampilkanBerdasarkanStatus()", "Telusur dan tampilkan yang statusnya cocok"],
         ["Hitung ulang", "hitungUlangSemua()", "Telusur array, hitung ulang berat tagihan dan total"],
         ["Rekap", "tampilkanRekapitulasi()", "Satu perulangan menghitung seluruh ringkasan dan transaksi terbesar"]], [2.0*cm, 5.0*cm, W-7*cm]),
      Spacer(1, 6),
      IMG(GB + "menu_utama.png", 9*cm, 5.5*cm, "Gambar 2. Menu utama aplikasi"),
      IMG(GB + "tambah_data.png", 10*cm, 8*cm, "Gambar 3. Menu 1 - tambah data dan rincian tagihan"),
      PageBreak(),
      IMG(GB + "cari_data.png", 11*cm, 7*cm, "Gambar 4. Menu 3 - cari data"),
      IMG(GB + "ubah_data.png", 11*cm, 11.5*cm, "Gambar 5. Menu 4 - ubah berat dan status, tagihan dihitung ulang"),
      PageBreak(),
      IMG(GB + "rekapitulasi.png", 11*cm, 5*cm, "Gambar 6. Menu 6 - rekapitulasi dari 10 data contoh"),
      IMG(GB + "validasi_input.png", 11*cm, 7*cm, "Gambar 7. Validasi input berat (nol, negatif, huruf, di atas 100 kg)"),
      IMG(GB + "kode_duplikat.png", 11*cm, 7*cm, "Gambar 8. Penolakan nomor pesanan duplikat"),
      PageBreak()]

# ---------------------------------------------------------------- 7 PENGUJIAN
import importlib.util
spec = importlib.util.spec_from_file_location("u", "../uji_aplikasi.py"); u = importlib.util.module_from_spec(spec); spec.loader.exec_module(u)
rows = [["No.", "Fitur", "Masukan", "Hasil diharapkan", "Hasil aktual", "Status"]]
tbl = open("../hasil/tabel_pengujian.md", encoding="utf-8").read().strip().splitlines()[2:]
for line in tbl:
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    rows.append(c)
S += [P("6. Pengujian dan Perbandingan UTS-UAS", h1),
      P("Pengujian dilakukan pada tiga tingkat: (1) class parent/child, 30 pemeriksaan, lulus semua; (2) class manager (array), enam kelompok uji dengan <font name='DVM'>assert</font>, lulus semua; "
        "(3) aplikasi menu, 21 skenario otomatis. Nilai yang diharapkan pada tingkat 3 dihitung ulang secara terpisah dari aturan soal, bukan disalin dari keluaran program. "
        "Seluruh skenario juga dijalankan dengan AddressSanitizer dan UBSan tanpa temuan. Hasil: <b>21 dari 21 skenario berhasil</b>.")]
S += [T(rows, [0.8*cm, 2.8*cm, 3.3*cm, 3.6*cm, 3.6*cm, W-14.1*cm])]
S += [Spacer(1, 6), P("Kesalahan yang ditemukan dan perbaikan", h2),
      T([["No.", "Kesalahan", "Perbaikan"],
         ["1", "Rekap manager belum menampilkan total biaya antar (ada di rekap UTS)", "Menambah totalAntar pada tampilkanRekapitulasi()"],
         ["2", "Belum ada cara menghitung ulang seluruh tagihan dari menu", "Menambah hitungUlangSemua()"],
         ["3", "Skenario 19 awalnya gagal: teks ORD-001 muncul juga pada pesan \"berhasil ditambahkan\" saat memuat data contoh", "Pemeriksaan dipersempit ke baris rincian. Program tidak salah, pengujiannya yang diperbaiki"],
         ["4", "Titik dua pada beberapa prompt tidak sejajar", "Lebar label disamakan"]], [0.8*cm, 8.4*cm, W-9.2*cm]),
      Spacer(1, 6), P("Trace table perulangan rekapitulasi (3 pesanan pertama data contoh)", h2),
      T([["i", "Nomor", "Jenis", "Anggota", "Total", "Reguler", "Express", "Anggota", "Pendapatan", "Terbesar"],
         ["0", "ORD-001", "Reguler", "ya", "33.250", "1", "0", "1", "33.250", "33.250 (ORD-001)"],
         ["1", "ORD-002", "Express", "ya", "70.700", "1", "1", "2", "103.950", "70.700 (ORD-002)"],
         ["2", "ORD-003", "Reguler", "tidak", "67.900", "2", "1", "2", "171.850", "70.700 (ORD-002)"]],
        [0.6*cm, 1.7*cm, 1.5*cm, 1.4*cm, 1.4*cm, 1.4*cm, 1.4*cm, 1.4*cm, 1.9*cm, W-12.7*cm]),
      Spacer(1, 6), P("Trace table percabangan diskon", h2),
      T([["Pesanan", "Anggota", "Berat tagihan", "Anggota dan >= 5", "Nonanggota dan >= 10", "Diskon"],
         ["ORD-001 (4,2 kg)", "ya", "5", "ya", "tidak dicek", "5%"],
         ["ORD-003 (9,1 kg)", "tidak", "10", "tidak", "ya", "3%"],
         ["ORD-009 (8 kg)", "tidak", "8", "tidak", "tidak", "0%"],
         ["ORD-004 (1,5 kg)", "tidak", "2 (minimum)", "tidak", "tidak", "0%"]], [3.4*cm, 1.8*cm, 2.4*cm, 3.0*cm, 3.6*cm, W-14.2*cm]),
      PageBreak()]

# ---------------------------------------------------------------- 8 KONTRIBUSI
S += [P("7. Kontribusi, Kendala, Solusi, dan Kesimpulan", h1),
      P("Pembagian tanggung jawab", h2),
      T([["Bagian", "Penanggung jawab utama", "Pemeriksa silang"],
         ["Parent LayananLaundry, child Reguler dan Express, perhitungan, percabangan diskon, validasi, pengujian class", "Nur Adyatma Pratama", "Khoirun Ni'mah"],
         ["LaundryManager, array of objects, pencarian, ubah data, rekapitulasi, menu aplikasi, pengujian integrasi", "Khoirun Ni'mah", "Nur Adyatma Pratama"],
         ["Class diagram, refactoring, integrasi, pengujian akhir, dokumentasi, presentasi", "Bersama", "Bersama"]], [8.4*cm, 4.4*cm, W-12.8*cm]),
      Spacer(1, 6), P("Riwayat Git periode UAS (dibaca dari repository)", h2),
      T([["Anggota (akun)", "Commit bermakna sejak v1.0-UTS", "Cakupan"],
         ["Nur Adyatma Pratama (ADYATMA-OSS)", "10, ditambah merge Pull Request #1", "Class parent/child, perhitungan, pengujian class, batas diskon, Makefile"],
         ["Khoirun Ni'mah (khoirun-nimah)", "9 sampai tanggal 14 Des 2026 (ditambah commit aplikasi menu dan dokumentasi)", "LaundryManager, tambah, tampil, cari, ubah, filter status, rekap, pengujian manager"]],
        [4.4*cm, 5.0*cm, W-9.4*cm]),
      Spacer(1, 4),
      P("Status merge dan tag diperbarui pada halaman GitHub Pages dan berkas <font name='DVM'>UAS/dokumentasi/08_kontribusi.md</font>. Tag yang disiapkan: v1.0-UTS, v1.1-evaluation, v2.0-UAS."),
      P("Kendala dan solusi", h2),
      T([["Kendala", "Solusi"],
         ["Menjaga perhitungan UAS tetap identik dengan UTS setelah dipindah ke class (batas diskon bergantung pada berat tagihan, bukan berat input)", "Uji batas 4 kg dan 4,01 kg, 9 kg dan 9,01 kg pada pengujian class dan skenario aplikasi"],
         ["Mengelola memori object yang dibuat dengan new dan disimpan di array", "Kepemilikan dipindah ke manager, object yang ditolak dihapus, destructor virtual, diperiksa dengan AddressSanitizer"],
         ["Memastikan input salah tidak menghentikan program (huruf pada kolom angka, EOF)", "Fungsi bantu input memvalidasi dan mengulang, tersedia skenario uji input berakhir mendadak"],
         ["[Isi kendala dan solusi lain dari pengalaman kelompok]", "[Isi]"]], [8.2*cm, W-8.2*cm]),
      Spacer(1, 6), P("Kesimpulan", h2),
      P("Program UTS berhasil dikembangkan menjadi aplikasi berbasis menu yang menyimpan banyak pesanan pada array of objects, memakai inheritance (satu parent dan dua child) dengan polymorphism "
        "untuk tarif, menyediakan pencarian, perubahan data, hitung ulang, filter status, dan rekapitulasi, serta menangani array kosong, data tidak ditemukan, kode duplikat, kapasitas penuh, dan input tidak valid. "
        "Seluruh pengujian class, manager, dan aplikasi lulus. Program UAS bukan sekadar salinan UTS: struktur, penyimpanan, dan fungsinya berubah seperti pada perbandingan di bagian 2."),
      PageBreak()]

# ---------------------------------------------------------------- 9 AI
S += [P("8. Pernyataan Penggunaan AI", h1),
      T([["Butir", "Keterangan"],
         ["Nama alat dan tujuan", "Claude (Anthropic). Membantu menyusun aplikasi menu (laundry_app.cpp), skrip pengujian otomatis, class diagram, dan draf dokumentasi serta laporan"],
         ["Prompt yang digunakan", "\"proyek UAS adalah lanjutan dari proyek UTS dengan studi kasus 02 sistem manajemen laundry, tolong kerjakan semuanya di repository ... Nur Adyatma Pratama anggota pertama dan Khoirun Ni'mah anggota kedua\" (disertai dokumen soal UTS dan UAS)"],
         ["Jawaban yang diadopsi", "laundry_app.cpp, uji_aplikasi.py, buat_tangkapan_layar.py, hitungUlangSemua() dan total biaya antar pada LaundryManager, Makefile, class diagram, dokumen UAS/dokumentasi, dan laporan ini"],
         ["Perubahan oleh mahasiswa", "[Isi sendiri sebelum dikumpulkan]"],
         ["Hasil pengujian", "30 pemeriksaan class, uji manager, 21 skenario aplikasi, kompilasi -Wall -Wextra -Wpedantic tanpa peringatan, AddressSanitizer dan UBSan tanpa temuan"],
         ["Refleksi manfaat dan kelemahan", "Manfaat: kerangka aplikasi, pengujian terstruktur, dokumentasi konsisten. Kelemahan: pengujian awal yang terlalu longgar (skenario 19), tangkapan layar berupa render keluaran terminal. [Tambahkan refleksi sendiri]"]],
        [4.2*cm, W-4.2*cm]),
      Spacer(1, 6),
      P("Akuntabilitas: source code yang tidak dapat dijelaskan atau dimodifikasi oleh mahasiswa dianggap tidak menunjukkan penguasaan kompetensi. Kedua anggota wajib mampu menjelaskan dan memodifikasi seluruh kode tanpa bantuan AI saat verifikasi individual."),
      P("9. Lampiran", h1),
      P("Source code lengkap tersedia pada repository dan pada release v2.0-UAS:"),
      ] + B(["<font name='DVM'>UAS/laundry_app.cpp</font> - menu dan fungsi bantu input",
             "<font name='DVM'>UAS/Modul-Nur-Adyatma/layanan_laundry.hpp</font> - parent dan child class",
             "<font name='DVM'>UAS/Modul-Khoirun-Nimah/laundry_manager.hpp</font> - class pengelola dan array of objects",
             "<font name='DVM'>UAS/uji_aplikasi.py</font>, <font name='DVM'>uji_layanan.cpp</font>, <font name='DVM'>uji_manager.cpp</font> - pengujian",
             "Repository: https://github.com/khoirun-nimah/sistem_manajemen_laundry"]) + [
      Spacer(1, 6), P("Cara menjalankan", h2),
      C("git clone https://github.com/khoirun-nimah/sistem_manajemen_laundry.git\n"
        "cd sistem_manajemen_laundry/UAS\n"
        "g++ -std=c++17 laundry_app.cpp -o laundry_app\n"
        "./laundry_app        # Windows: laundry_app.exe\n"
        "make test            # seluruh pengujian")]

doc.build(S)
print("selesai")
