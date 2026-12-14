# Class Diagram

![Class diagram sistem manajemen laundry](../gambar/class_diagram.png)

```mermaid
classDiagram
    class LayananLaundry {
        <<abstract>>
        #string nomorPesanan
        #string namaPelanggan
        #double beratInput
        #int beratTagihan
        #bool statusAnggota
        #bool layananAntar
        #string statusPesanan
        #int persenDiskon
        #int nominalDiskon
        #int biayaAntar
        #int totalPembayaran
        +ubahBerat(double)
        +ubahStatus(string)
        +hitungBeratTagihan()
        +hitungBiayaLayanan() int
        +hitungTagihan()
        +tampilkanRincian()
        +getJenisLayanan()* string
        +getTarifPerKg()* int
    }
    class LaundryReguler {
        +getJenisLayanan() string
        +getTarifPerKg() int
    }
    class LaundryExpress {
        +getJenisLayanan() string
        +getTarifPerKg() int
    }
    class LaundryManager {
        -int KAPASITAS_MAKS
        -LayananLaundry daftarPesanan (array, maks 50)
        -int jumlahData
        +tambahPesanan(LayananLaundry*) bool
        +tampilkanSemua()
        +cariPesanan(string) bool
        +ubahBeratPesanan(string, double) bool
        +ubahStatusPesanan(string, string) bool
        +tampilkanBerdasarkanStatus(string)
        +hitungUlangSemua() int
        +tampilkanRekapitulasi()
    }
    LayananLaundry <|-- LaundryReguler
    LayananLaundry <|-- LaundryExpress
    LaundryManager o-- "0..50" LayananLaundry
```

## Penjelasan

- **`LayananLaundry` (parent, abstract)** menyimpan atribut dan logika yang sama untuk semua pesanan: validasi, pembulatan berat, diskon, biaya antar, total, dan tampilan rincian. Atributnya `protected`, perubahan nilai hanya lewat constructor dan method (`ubahBerat`, `ubahStatus`).
- **`LaundryReguler`** dan **`LaundryExpress` (child)** mewarisi seluruh logika parent. Perilaku khususnya: `getJenisLayanan()` dan `getTarifPerKg()` (Rp7.000 dan Rp11.000). Karena `hitungBiayaLayanan()` memanggil `getTarifPerKg()` yang bersifat virtual, tipe object menentukan biaya layanan (polymorphism).
- **`LaundryManager`** menyimpan pointer `LayananLaundry*` dalam array. Satu array dapat berisi object reguler dan express sekaligus karena keduanya turunan parent yang sama. Manager menghapus object di destructor.
