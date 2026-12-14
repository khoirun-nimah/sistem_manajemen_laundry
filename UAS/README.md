# Modul Anggota Pertama - Parent/Child Class dan Perhitungan

## Ruang Lingkup

Modul ini mengerjakan tanggung jawab anggota pertama:

- parent class `LayananLaundry`;
- child class `LaundryReguler` dan `LaundryExpress`;
- constructor, encapsulation, getter, setter, dan virtual method;
- pembulatan dan validasi berat;
- percabangan diskon;
- hitung biaya layanan, antar, diskon, dan total;
- pengujian unit untuk class dan input invalid.

Modul ini tidak mengambil alih `LaundryManager`, menu, pencarian, array transaksi, atau rekapitulasi final.

## Aturan Perhitungan

- Reguler: Rp7.000/kg.
- Express: Rp11.000/kg.
- Berat dibulatkan ke atas; minimum tagihan 2 kg.
- Anggota mendapat diskon 5% mulai berat tagihan 5 kg.
- Nonanggota mendapat diskon 3% mulai berat tagihan 10 kg.
- Diskon hanya diterapkan ke biaya layanan.
- Layanan antar Rp8.000 dan tidak didiskon.
- Berat input harus lebih dari 0 kg dan paling banyak 100 kg.

## Struktur

- `layanan_laundry.hpp`: parent class, dua child class, validasi, dan perhitungan.
- `uji_layanan.cpp`: 30 pemeriksaan class yang dapat dijalankan mandiri.
- `hasil_uji_class.md`: catatan hasil pemeriksaan yang sudah dijalankan.

## Build dan Jalankan Tes

```bash
make test-class    # hanya pengujian class parent/child
make test          # class, manager, dan 21 skenario aplikasi
make clean
```

Nilai ambang dan tarif mengikuti ketentuan proyek UTS Studi Kasus 02. Jika dokumen UAS menetapkan nilai berbeda, perubahan harus dicatat sebagai keputusan desain dan diuji kembali.
