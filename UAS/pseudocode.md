# Pseudocode Perhitungan Class Laundry

```text
KONSTRUKTOR LAYANAN_LAUNDRY
    validasi nomor dan nama tidak kosong
    validasi berat finite, > 0, dan <= 100
    validasi status termasuk Menunggu/Diproses/Selesai/Diambil
    hitung berat tagihan:
        bulatkan berat input ke atas
        jika hasil < 2, gunakan 2

KONSTRUKTOR REGULER / EXPRESS
    panggil konstruktor parent
    hitung tagihan setelah object child terbentuk

HITUNG TAGIHAN
    biaya layanan <- berat tagihan * tarif layanan
    jika anggota dan berat tagihan >= 5:
        persen diskon <- 5
    selain jika nonanggota dan berat tagihan >= 10:
        persen diskon <- 3
    selain:
        persen diskon <- 0
    nominal diskon <- biaya layanan * persen diskon / 100
    biaya antar <- 8000 jika layanan antar, selain itu 0
    total <- biaya layanan - nominal diskon + biaya antar

UBAH BERAT
    validasi berat baru
    simpan berat baru
    hitung ulang berat tagihan dan total

UBAH STATUS
    validasi status baru
    simpan status baru
```
