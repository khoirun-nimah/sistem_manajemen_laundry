# Fitur Aplikasi

Build dan jalankan: `cd UAS && make run` (atau `g++ -std=c++17 laundry_app.cpp -o laundry_app && ./laundry_app`). Gambar di bawah adalah rekaman sesi terminal asli dari program (dibuat dengan `buat_tangkapan_layar.py`).

## Menu Utama
![Menu utama](../gambar/menu_utama.png)

## 1. Tambahkan Data
Meminta nomor pesanan (unik), nama, berat, jenis layanan, anggota, dan antar. Input salah diminta ulang. Hasil berupa konfirmasi dan rincian tagihan.

![Tambah data](../gambar/tambah_data.png)

Nomor yang sudah dipakai ditolak:

![Kode duplikat](../gambar/kode_duplikat.png)

Berat nol, negatif, huruf, atau lebih dari 100 kg ditolak, program tetap berjalan:

![Validasi input](../gambar/validasi_input.png)

## 2. Tampilkan Seluruh Data
![Tampil data](../gambar/tampil_data.png)

Jika array kosong, program menampilkan pesan informasi:

![Array kosong](../gambar/array_kosong.png)

## 3. Cari Data
Pencarian linear berdasarkan nomor pesanan.

![Cari data](../gambar/cari_data.png)

## 4. Ubah Data
Submenu bersarang: ubah berat (tagihan dihitung ulang otomatis) atau ubah status.

![Ubah data](../gambar/ubah_data.png)

## 5. Proses atau Hitung Data
Submenu: hitung ulang seluruh tagihan, atau tampilkan pesanan berdasarkan status.

## 6. Tampilkan Rekapitulasi
Dihitung dari seluruh object di array: jumlah reguler dan express, jumlah anggota, total berat tagihan, total diskon, total biaya antar, total pendapatan, dan transaksi terbesar.

![Rekapitulasi](../gambar/rekapitulasi.png)

## 7. Informasi Aplikasi
Menampilkan versi, anggota, struktur class, kapasitas terpakai, dan ringkasan ketentuan tarif.

## 8. Keluar
Menghentikan menu berulang dan menampilkan pesan penutup. Data tidak disimpan setelah program ditutup (sesuai batasan UAS).

> Catatan: untuk dokumen penilaian, ganti atau tambahkan tangkapan layar dari terminal sendiri (VS Code/CMD) saat menjalankan program di komputer kelompok.
