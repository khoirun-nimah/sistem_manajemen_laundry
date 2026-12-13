# Source Code dan Penjelasan Class

Source utama: `layanan_laundry.hpp`.

## Parent `LayananLaundry`

Parent menyimpan atribut pesanan yang dipakai bersama, memvalidasi identitas, berat, dan status, serta menyediakan getter/setter. Destructor virtual memastikan object child aman dihapus melalui pointer parent. Method `getJenisLayanan()` dan `getTarifPerKg()` bersifat virtual murni agar setiap child menyediakan identitas layanan dan tarifnya.

## Child `LaundryReguler` dan `LaundryExpress`

Kedua child mewarisi parent. Reguler menyediakan tarif Rp7.000/kg, sedangkan Express menyediakan Rp11.000/kg. Perhitungan umum berada pada parent dan menggunakan tarif virtual sehingga tipe object menentukan biaya layanan.

## Percabangan Diskon

Anggota dengan berat tagihan minimal 5 kg mendapat 5%. Jika kondisi itu tidak terpenuhi, nonanggota dengan berat tagihan minimal 10 kg mendapat 3%. Selain kedua kondisi tersebut, diskon 0%. Biaya antar ditambahkan setelah diskon, sehingga tidak ikut didiskon.

## Validasi dan Ketahanan Data

Berat ditolak jika nol, negatif, melebihi 100 kg, tak hingga, atau NaN. Nama dan nomor yang kosong/spasi ditolak. Status hanya boleh `Menunggu`, `Diproses`, `Selesai`, atau `Diambil`. Setter memvalidasi sebelum menyimpan agar object tidak berubah saat input invalid.

## Pengujian

`uji_layanan.cpp` menguji aturan batas, tarif, diskon, antar, pembulatan, perubahan data, input invalid, dan konsistensi object. Build dan jalankan sesuai perintah pada `README.md`.
