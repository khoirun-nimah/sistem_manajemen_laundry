# Proyek UTS dan UAS Algoritma dan Pengantar Pemrograman (SSI1144)

Program Studi Sistem Informasi, Fakultas Teknologi dan Desain, Universitas Ma Chung

## Studi Kasus

**Studi Kasus 02: Sistem Perhitungan Biaya Laundry (UTS) dan Sistem Manajemen Laundry Versi 2.0 (UAS)**

## Anggota Kelompok

| Nama | NIM | Tanggung jawab utama |
|---|---|---|
| Khoirun Ni'mah | 322610007 | Modul A (proses utama: tagihan per pelanggan) |
| Nur Adyatma Pratama | 322610016 | Modul B (rekapitulasi harian) |

## Deskripsi Singkat Program

Program konsol berbahasa C++ untuk kasir laundry. Pengguna memasukkan nama pelanggan, berat cucian, jenis layanan (Reguler atau Express), status anggota, dan pilihan layanan antar. Program membulatkan berat ke atas (minimum 2 kg), menghitung biaya layanan, menerapkan diskon anggota 5% (minimal 5 kg) atau nonanggota 3% (minimal 10 kg), menambahkan biaya antar Rp8.000 yang tidak didiskon, lalu menampilkan rincian tagihan. Pelanggan diproses berulang, dan di akhir program menampilkan rekapitulasi pendapatan harian.

## Proyek UAS: Versi 2.0

Pada UAS program UTS dikembangkan menjadi aplikasi berbasis menu dengan **array of objects**, **class** (`LayananLaundry` sebagai parent, `LaundryReguler` dan `LaundryExpress` sebagai child, `LaundryManager` sebagai pengelola), encapsulation, dan inheritance. Fitur: tambah, tampil, cari, ubah, hitung ulang, filter status, dan rekapitulasi. Pengujian: 21 skenario aplikasi, 30 pemeriksaan class, dan uji manager, semuanya lulus. Lihat menu **UAS v2.0** di samping, atau unduh `UAS/Laporan_Akhir_UAS_Laundry.pdf`.

| Anggota | Tanggung jawab utama UAS |
|---|---|
| Nur Adyatma Pratama (322610016), anggota pertama | Parent/child class, perhitungan, percabangan, validasi, pengujian class |
| Khoirun Ni'mah (322610007), anggota kedua | Class pengelola, array of objects, menu, pencarian, ubah data, rekapitulasi, pengujian integrasi |

**Perubahan peran UTS ke UAS:** pada UTS Khoirun Ni'mah adalah anggota pertama (Modul A, perhitungan tagihan) dan Nur Adyatma Pratama anggota kedua (Modul B, rekapitulasi). Pada UAS urutannya bergantian: Nur menjadi anggota pertama (parent/child class) dan Khoirun menjadi anggota kedua (class pengelola, array, menu).

## Tautan

- Repository GitHub: https://github.com/khoirun-nimah/sistem_manajemen_laundry
- GitHub Pages: https://khoirun-nimah.github.io/sistem_manajemen_laundry/
