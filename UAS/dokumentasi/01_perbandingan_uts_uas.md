# Perbandingan UTS dan UAS serta Evaluasi Program UTS

Studi Kasus 02: **Sistem Manajemen Laundry Versi 2.0**. Proyek UAS melanjutkan program UTS (`Integrasi/program_terintegrasi.cpp`, tag `v1.0-UTS`) dan tidak membuat proyek baru.

## Evaluasi Program UTS

| No. | Bagian UTS | Kekurangan | Dampak | Perbaikan UAS |
|---:|---|---|---|---|
| 1 | Data pelanggan diproses satu per satu | Setelah rincian tampil, data tidak disimpan, hanya diakumulasi ke variabel penghitung | Transaksi tidak dapat ditampilkan ulang, dicari, atau diperiksa | `LaundryManager` menyimpan pesanan dalam array of objects (kapasitas 50) |
| 2 | Tidak ada identitas unik transaksi | Pelanggan hanya dikenali dari nama, nama yang sama tidak bisa dibedakan | Pencarian dan koreksi tidak mungkin dilakukan, kode ganda tidak terdeteksi | Atribut `nomorPesanan` unik, pencarian linear, dan penolakan nomor duplikat |
| 3 | Program linier: input, hitung, tampil, tanya lanjut | Pengguna hanya bisa menambah data, tidak bisa mengubah atau mengoreksi kesalahan input | Salah ketik berat atau layanan tidak bisa diperbaiki setelah tagihan keluar | Aplikasi berbasis menu (8 pilihan) dengan fitur ubah berat dan ubah status, tagihan dihitung ulang otomatis |
| 4 | Seluruh logika berada di `main()` (sekitar 200 baris) | Sulit dibaca, diuji, dan dimodifikasi, perubahan tarif menyentuh banyak tempat | Risiko salah ubah tinggi saat ada perubahan ketentuan | Logika dipecah: hitung tagihan di class, penyimpanan dan rekap di manager, input di fungsi bantu |
| 5 | Blok validasi y/t dan angka ditulis berulang (copy-paste) | Duplikasi kode | Perbaikan bug harus dilakukan di banyak tempat | Fungsi bantu `bacaTeks`, `bacaPilihan`, `bacaBerat`, `bacaYaTidak` dipakai ulang |
| 6 | Percabangan `if (jenisLayanan == 1) ... else ...` tersebar di proses, output, dan rekap | Menambah jenis layanan baru berarti mengubah banyak percabangan | Rawan tidak konsisten | Inheritance dan polymorphism: tiap child class menyediakan jenis dan tarif sendiri |
| 7 | Tidak ada status pengerjaan | Sistem tidak dapat memantau pesanan (menunggu, diproses, selesai, diambil) | Kasir tidak bisa melihat pesanan yang belum selesai | Atribut `statusPesanan` dan tampilan berdasarkan status |
| 8 | Transaksi terbesar hanya menyimpan nilai dan nama | Tidak ada rincian yang bisa ditelusuri | Informasi rekap terbatas | Rekap membaca seluruh object, transaksi terbesar menampilkan nomor pesanan |

## Perbandingan Komponen

| Komponen | UTS | UAS |
|---|---|---|
| Struktur program | Prosedural, satu `main()` | Class dan object (`LayananLaundry`, `LaundryReguler`, `LaundryExpress`, `LaundryManager`) |
| Data | Variabel tunggal | Atribut `protected` dalam object |
| Penyimpanan | Tidak ada | Array of objects (maks. 50) selama program berjalan |
| Perulangan | Perulangan input pelanggan | Perulangan menu dan perulangan mengakses array |
| Percabangan | Percabangan dasar | `switch` menu, submenu bersarang, percabangan di dalam method |
| Alur | Linier | Berbasis menu, berhenti hanya jika memilih Keluar |
| Rekapitulasi | Akumulator saat input | Dihitung dari seluruh object di array |
| Pencarian | Tidak ada | Pencarian linear berdasarkan nomor pesanan |
| Dokumentasi | Flowchart prosedural | Flowchart dan class diagram |
| Git | Commit bertahap, tag `v1.0-UTS` | Branch per anggota, merge, tag `v1.1-evaluation` dan `v2.0-UAS` |

## Aturan Perhitungan yang Dipertahankan dari UTS

Tarif Reguler Rp7.000/kg dan Express Rp11.000/kg, berat dibulatkan ke atas dengan minimum 2 kg, diskon anggota 5% (minimal 5 kg), diskon nonanggota 3% (minimal 10 kg) dari biaya layanan saja, dan biaya antar Rp8.000 tanpa diskon. Batas diskon memakai **berat tagihan** (setelah pembulatan), sama seperti UTS.
