# Pengujian

Pengujian dilakukan pada tiga tingkat:

| Tingkat | Berkas | Jumlah | Hasil |
|---|---|---:|---|
| Class parent/child | `UAS/Modul-Nur-Adyatma/uji_layanan.cpp` | 30 pemeriksaan | Lulus semua (lihat `UAS/hasil_uji_class.md`) |
| Class manager (array) | `UAS/Modul-Khoirun-Nimah/uji_manager.cpp` | 6 kelompok uji dengan `assert` | Lulus semua |
| Aplikasi menu (integrasi) | `UAS/uji_aplikasi.py` | 21 skenario | 21 berhasil |

Menjalankan semuanya: `cd UAS && make test`.

## Cara Kerja Pengujian Aplikasi

`uji_aplikasi.py` menjalankan `laundry_app` dengan input terprogram, lalu memeriksa bahwa keluaran memuat teks yang diharapkan. Angka yang diharapkan (berat tagihan, diskon, total, rekapitulasi) **dihitung ulang secara terpisah** di Python dari aturan soal, bukan disalin dari keluaran program. Transkrip lengkap setiap skenario ada di `UAS/hasil/skenario_NN.txt`. Seluruh skenario juga dijalankan dengan AddressSanitizer dan UBSan tanpa temuan.

## Tabel Skenario Pengujian Aplikasi

| No. | Fitur | Masukan | Hasil diharapkan | Hasil aktual | Status |
|---:|---|---|---|---|---|
| 1 | Tambah data normal | Reguler, Budi, 4,2 kg, anggota, antar | Berhasil; berat tagihan 5 kg, diskon Rp1750, total Rp41250 | Berhasil; berat tagihan 5 kg, diskon Rp1750, total Rp41250 | Berhasil |
| 2 | Kode duplikat | ORD-100 ditambahkan dua kali | Penambahan kedua ditolak: nomor sudah digunakan | Penambahan kedua ditolak: nomor sudah digunakan | Berhasil |
| 3 | Array penuh | Tambah 50 pesanan lalu coba pesanan ke-51 | Pesanan ke-51 ditolak: kapasitas penuh (maksimal 50) | Pesanan ke-51 ditolak: kapasitas penuh (maksimal 50) | Berhasil |
| 4 | Array kosong | Tanpa data awal: menu 2, 3, 4, 5, 6 | Setiap menu menampilkan pesan data belum tersedia | Setiap menu menampilkan pesan data belum tersedia | Berhasil |
| 5 | Tampilkan array berisi data | Muat 10 data contoh, menu 2 | Menampilkan urutan ke-1 sampai ke-10 | Menampilkan urutan ke-1 sampai ke-10 | Berhasil |
| 6 | Cari data tersedia | Menu 3, nomor ORD-002 | Pesanan Sari ditemukan; total Rp70700 | Pesanan Sari ditemukan; total Rp70700 | Berhasil |
| 7 | Cari data tidak tersedia | Menu 3, nomor ORD-999 | Pesan pesanan tidak ditemukan | Pesan pesanan tidak ditemukan | Berhasil |
| 8 | Ubah data tersedia (berat dan status) | ORD-001 berat menjadi 6 kg; lalu status Selesai | Tagihan dihitung ulang: diskon Rp2100, total Rp39900; status berubah | Tagihan dihitung ulang: diskon Rp2100, total Rp39900; status berubah | Berhasil |
| 9 | Ubah data tidak tersedia | Menu 4, ubah berat ORD-999 | Ditolak: pesanan tidak ditemukan | Ditolak: pesanan tidak ditemukan | Berhasil |
| 10 | Input negatif, nol, huruf, dan terlalu besar | Berat -3, 0, abc, 150, lalu 3 | Empat input pertama ditolak; berat 3 diterima | Empat input pertama ditolak; berat 3 diterima | Berhasil |
| 11 | Pilihan menu tidak valid | Menu: 9, abc, 0, kosong; lalu 8 | Pilihan ditolak, program tetap berjalan sampai keluar | Pilihan ditolak, program tetap berjalan sampai keluar | Berhasil |
| 12 | Perhitungan child class pertama (Reguler) | ORD-003: Reguler 9,1 kg nonanggota tanpa antar | 10 kg, diskon 3% Rp2100, total Rp67900 | 10 kg, diskon 3% Rp2100, total Rp67900 | Berhasil |
| 13 | Perhitungan child class kedua (Express) | ORD-006: Express 10 kg nonanggota tanpa antar | Diskon 3% Rp3300, total Rp106700 | Diskon 3% Rp3300, total Rp106700 | Berhasil |
| 14 | Rekapitulasi beberapa object | 10 data contoh, menu 6 | 10 pesanan (5 reguler/5 express), pendapatan Rp578600, terbesar Rp106700 (ORD-006) | 10 pesanan (5 reguler/5 express), pendapatan Rp578600, terbesar Rp106700 (ORD-006) | Berhasil |
| 15 | Keluar dari aplikasi | Menu 8 | Pesan penutup dan program berhenti normal (kode keluar 0) | Pesan penutup dan program berhenti normal (kode keluar 0) | Berhasil |
| 16 | Batas bawah berat (0,5 kg) | ORD-007: Reguler 0,5 kg nonanggota dengan antar | Berat tagihan 2 kg, total Rp22000 | Berat tagihan 2 kg, total Rp22000 | Berhasil |
| 17 | Batas diskon anggota tepat 5 kg | ORD-008: Express 5 kg anggota | Diskon 5% Rp2750, total Rp52250 | Diskon 5% Rp2750, total Rp52250 | Berhasil |
| 18 | Validasi isian kosong dan pilihan layanan salah | Nama kosong/spasi, jenis layanan 7, anggota 'x' | Semua ditolak lalu diminta ulang; pesanan akhirnya tersimpan | Semua ditolak lalu diminta ulang; pesanan akhirnya tersimpan | Berhasil |
| 19 | Tampilkan berdasarkan status | Menu 5 > 2 > status Selesai (10 data contoh) | Hanya ORD-003, ORD-007, ORD-010 yang tampil | Hanya ORD-003, ORD-007, ORD-010 yang tampil | Berhasil |
| 20 | Hitung ulang seluruh tagihan | Menu 5 > 1 (10 data contoh), lalu rekap | 10 pesanan dihitung ulang; total pendapatan tetap Rp578600 | 10 pesanan dihitung ulang; total pendapatan tetap Rp578600 | Berhasil |
| 21 | Input berakhir mendadak (EOF) | Input dihentikan di tengah proses tambah data | Program berhenti normal tanpa crash | Program berhenti normal tanpa crash | Berhasil |

Skenario 1 sampai 15 memenuhi daftar minimal 15 skenario pada ketentuan UAS (data normal, kode duplikat, array penuh, array kosong, tampil data, cari tersedia/tidak, ubah tersedia/tidak, input negatif, menu tidak valid, child pertama, child kedua, rekapitulasi, keluar). Skenario 16 sampai 21 adalah tambahan batas nilai, validasi, filter status, hitung ulang, dan input berakhir mendadak.

## Kesalahan yang Ditemukan dan Perbaikan

| No. | Kesalahan | Ditemukan lewat | Perbaikan |
|---:|---|---|---|
| 1 | Rekapitulasi manager belum menampilkan total biaya antar (ada di rekap UTS) | Perbandingan fitur UTS dan UAS | Menambah `totalAntar` pada `tampilkanRekapitulasi()` |
| 2 | Belum ada cara menghitung ulang seluruh tagihan dari menu | Analisis kebutuhan menu 5 | Menambah `hitungUlangSemua()` |
| 3 | Skenario 19 awalnya gagal karena pemeriksaan terlalu longgar: teks `ORD-001` juga muncul pada pesan "berhasil ditambahkan" saat memuat data contoh | Menjalankan `uji_aplikasi.py` | Pemeriksaan dipersempit ke baris rincian `Nomor pesanan : ORD-001`. Program tidak salah, pengujiannya yang diperbaiki |
| 4 | Perataan titik dua pada beberapa prompt input tidak sejajar | Tangkapan layar | Lebar label disamakan |

## Trace Table Perulangan (Rekapitulasi, 3 pesanan pertama dari data contoh)

| i | nomor | jenis | anggota | total | jumlahReguler | jumlahExpress | jumlahAnggota | totalPendapatan | transaksiTerbesar |
|---:|---|---|---|---:|---:|---:|---:|---:|---|
| awal | | | | | 0 | 0 | 0 | 0 | 33250 (ORD-001, nilai awal) |
| 0 | ORD-001 | Reguler | ya | 33250 | 1 | 0 | 1 | 33250 | 33250 (ORD-001) |
| 1 | ORD-002 | Express | ya | 70700 | 1 | 1 | 2 | 103950 | 70700 (ORD-002) |
| 2 | ORD-003 | Reguler | tidak | 67900 | 2 | 1 | 2 | 171850 | 70700 (ORD-002) |

## Trace Table Percabangan (diskon, `hitungPersenDiskon`)

| Pesanan | anggota | berat tagihan | anggota dan >= 5 | nonanggota dan >= 10 | persen diskon |
|---|---|---:|---|---|---:|
| ORD-001 (4,2 kg) | ya | 5 | ya | (tidak dicek) | 5 |
| ORD-003 (9,1 kg) | tidak | 10 | tidak | ya | 3 |
| ORD-009 (8 kg) | tidak | 8 | tidak | tidak | 0 |
| ORD-004 (1,5 kg) | tidak | 2 (minimum) | tidak | tidak | 0 |
