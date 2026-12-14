# Modul Anggota Kedua - Class Pengelola, Array of Objects, dan Menu

Penanggung jawab utama: **Khoirun Ni'mah (322610007)**.

## Ruang Lingkup

- class pengelola `LaundryManager` dengan array of objects (`LayananLaundry* daftarPesanan[50]`) dan penghitung `jumlahData`;
- tambah pesanan (tolak jika penuh atau nomor duplikat), tampilkan semua, cari linear, ubah berat dan status, filter status, hitung ulang semua tagihan, dan rekapitulasi;
- penanganan array kosong, data tidak ditemukan, kode duplikat, dan kapasitas penuh;
- menu aplikasi `UAS/laundry_app.cpp` (8 menu, submenu bersarang) dan pengujian integrasi.

## Struktur

- `laundry_manager.hpp`: class `LaundryManager`.
- `uji_manager.cpp`: pengujian mandiri manager.
- `../laundry_app.cpp`: menu utama dan fungsi bantu input.
- `../uji_aplikasi.py`: 21 skenario pengujian aplikasi.

## Method Utama

| Method | Fungsi |
|---|---|
| `tambahPesanan()` | Simpan object ke array, tolak penuh atau duplikat |
| `tampilkanSemua()` | Telusur array dan tampilkan rincian |
| `cariIndexPesanan()`, `cariPesanan()` | Pencarian linear berdasarkan nomor pesanan |
| `ubahBeratPesanan()`, `ubahStatusPesanan()` | Ubah data, tagihan dihitung ulang |
| `tampilkanBerdasarkanStatus()` | Filter berdasarkan status |
| `hitungUlangSemua()` | Hitung ulang seluruh tagihan |
| `tampilkanRekapitulasi()` | Jumlah per jenis, anggota, total berat, diskon, antar, pendapatan, transaksi terbesar |

Penjelasan lengkap: `UAS/dokumentasi/04_implementasi_array.md`. Alur menu: `UAS/dokumentasi/flowchart_aplikasi.md`.

## Menjalankan

```bash
cd UAS
make test    # class, manager, dan 21 skenario aplikasi
make run
```
