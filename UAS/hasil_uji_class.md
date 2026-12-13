# Hasil Pengujian Class Laundry

Perintah yang dijalankan:

```bash
make clean test
make clean
```

Hasil eksekusi final: **30 pemeriksaan lulus**, proses berakhir dengan `Semua pengujian class berhasil.`

| No. | Kasus | Hasil yang diverifikasi |
|---:|---|---|
| 1 | Reguler 4,2 kg anggota, tanpa antar | Berat 5 kg, diskon Rp1.750, total Rp33.250 |
| 2 | Express 6 kg anggota, dengan antar | Diskon Rp3.300, antar Rp8.000, total Rp70.700 |
| 3 | Anggota tepat pada 5 kg | Diskon 5% diterapkan |
| 4 | Nonanggota 9,1 kg | Dibulatkan menjadi 10 kg dan mendapat diskon 3% |
| 5 | Anggota di bawah ambang | Tidak mendapat diskon |
| 6 | Nonanggota di bawah ambang | Tidak mendapat diskon |
| 7 | Berat 0,5 kg | Berat tagihan minimum 2 kg |
| 8 | Berat bulat 5 kg | Tidak dibulatkan lagi |
| 9 | Berat maksimum 100 kg | Diterima |
| 10 | Pesanan dengan antar | Biaya antar Rp8.000; tidak masuk dasar diskon |
| 11 | Express nonanggota tepat 10 kg | Diskon 3% diterapkan |
| 12 | Anggota 4 kg dibanding 4,01 kg | Diskon diterapkan hanya setelah pembulatan mencapai 5 kg |
| 13 | Nonanggota 9 kg dibanding 9,01 kg | Diskon diterapkan hanya setelah pembulatan mencapai 10 kg |
| 14 | Kedua child melalui pointer parent | Jenis, tarif, total, dan hitung ulang sesuai object |
| 15 | Berat naik dari 4 kg ke 5,2 kg | Berat dan tagihan dihitung ulang |
| 16 | Berat turun melewati ambang diskon | Diskon dihentikan dan total dihitung ulang |
| 17 | Ubah status valid | Status berubah tanpa mengubah pembayaran |
| 18 | Rincian tagihan | Nomor, pelanggan, layanan, berat, diskon, antar, total, status tersedia |
| 19 | Nama hanya spasi | Ditolak |
| 20 | Nomor pesanan kosong/spasi | Ditolak |
| 21 | Berat nol | Ditolak |
| 22 | Berat negatif | Ditolak |
| 23 | Berat lebih dari 100 kg | Ditolak |
| 24 | Berat tak hingga | Ditolak |
| 25 | Berat NaN | Ditolak |
| 26 | Status constructor tidak dikenal | Ditolak |
| 27 | Constructor menerima empat status valid | Seluruhnya diterima |
| 28 | Setter menerima berat nol | Ditolak |
| 29 | Setter menerima status tidak dikenal | Ditolak |
| 30 | Setelah setter invalid | Berat, diskon, pembayaran, dan status tetap konsisten |

Pengujian ini mencakup class, percabangan perhitungan, nilai ambang, polymorphism, rincian output, validasi, dan setter. Pengujian integrasi dengan `LaundryManager` adalah tanggung jawab tahap berikutnya.
