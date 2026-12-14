# Analisis Kebutuhan UAS

## Fitur

| Fitur | Status | Keterangan |
|---|---|---|
| Hitung tagihan (tarif, pembulatan, diskon, antar) | Lama | Dipindahkan ke method `hitungTagihan()` pada class |
| Validasi input | Lama, diperluas | Berat, nama, nomor, status, pilihan menu |
| Perulangan banyak pelanggan | Lama | Menjadi menu berulang |
| Rekapitulasi harian | Lama | Sekarang dibaca dari array |
| Menyimpan banyak pesanan | Baru | Array of objects |
| Nomor pesanan unik dan penolakan duplikat | Baru | `cariIndexPesanan()` |
| Cari pesanan | Baru | Pencarian linear |
| Ubah berat dan hitung ulang | Baru | `ubahBeratPesanan()` |
| Ubah dan filter status pesanan | Baru | `ubahStatusPesanan()`, `tampilkanBerdasarkanStatus()` |
| Hitung ulang seluruh tagihan | Baru | `hitungUlangSemua()` |
| Menu utama berulang | Baru | 8 pilihan |

## Data (Atribut)

Nomor pesanan, nama pelanggan, berat cucian, berat tagihan, status keanggotaan, layanan antar, status pesanan, persen diskon, nominal diskon, biaya antar, total pembayaran.

## Struktur Menu

1. Tambahkan Data
2. Tampilkan Seluruh Data
3. Cari Data
4. Ubah Data (submenu: ubah berat / ubah status)
5. Proses atau Hitung Data (submenu: hitung ulang semua / tampilkan per status)
6. Tampilkan Rekapitulasi
7. Informasi Aplikasi
8. Keluar

Menu ditampilkan terus sampai pengguna memilih 8. Pilihan di luar 1 sampai 8 ditolak tanpa menghentikan program.

## Batasan dan Asumsi

- Konsol/terminal, C++ (sama dengan UTS), tanpa database, GUI, framework, atau library eksternal.
- Data hilang saat program ditutup (penyimpanan persisten belum diwajibkan).
- Kapasitas array 50 pesanan, berat maksimum 100 kg per pesanan (asumsi desain dari UTS).
- Status pesanan: Menunggu, Diproses, Selesai, Diambil.
- Saat program dimulai, pengguna dapat memuat 10 data contoh untuk demonstrasi.
