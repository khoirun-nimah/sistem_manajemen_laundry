# Implementasi OOP

| Konsep | Implementasi |
|---|---|
| Class | `LayananLaundry`, `LaundryReguler`, `LaundryExpress`, `LaundryManager` |
| Object | Setiap pesanan adalah object child, misalnya `new LaundryReguler("ORD-001", "Budi", 4.2, true, false)` |
| Atribut | `nomorPesanan`, `namaPelanggan`, `beratInput`, `beratTagihan`, `statusAnggota`, `layananAntar`, `statusPesanan`, `persenDiskon`, `nominalDiskon`, `biayaAntar`, `totalPembayaran` |
| Constructor | Parent memvalidasi nomor, nama, berat, dan status lalu menghitung berat tagihan. Child memanggil constructor parent kemudian `hitungTagihan()`. Manager menginisialisasi array dengan `nullptr` |
| Destructor | Parent `virtual ~LayananLaundry()`, `~LaundryManager()` menghapus semua object |
| Encapsulation | Atribut `protected` atau `private`, akses lewat getter, `ubahBerat()`, `ubahStatus()`, yang memvalidasi sebelum menyimpan. Jika input tidak valid, object tidak berubah |
| Access modifier | `public` untuk antarmuka, `protected` untuk atribut dan helper validasi (agar child dapat memakai), `private` untuk array manager |
| Inheritance | `LaundryReguler` dan `LaundryExpress` mewarisi `LayananLaundry` |
| Method virtual | `getJenisLayanan()`, `getTarifPerKg()` (murni, wajib di-override), `hitungBiayaLayanan()`, `hitungTagihan()`, `tampilkanRincian()` |
| Polymorphism | `daftarPesanan[i]->hitungTagihan()` memakai tarif child yang sesuai tanpa percabangan jenis |

## Method Wajib

| Kebutuhan | Method |
|---|---|
| Menampilkan | `tampilkanRincian()`, `tampilkanSemua()` |
| Menghitung | `hitungBeratTagihan()`, `hitungBiayaLayanan()`, `hitungTagihan()` |
| Mengubah | `ubahBerat()`, `ubahStatus()` |
| Memvalidasi | `validasiIdentitas()`, `validasiBerat()`, `validasiStatus()` |
| Menghasilkan informasi | `tampilkanRekapitulasi()`, `getJenisLayanan()`, `menuInformasi()` pada aplikasi |

## Perilaku Khusus Child

| Child | Perilaku khusus |
|---|---|
| `LaundryReguler` | Jenis "Reguler", tarif Rp7.000/kg |
| `LaundryExpress` | Jenis "Express", tarif Rp11.000/kg |

## Alur Perhitungan Tagihan (method `hitungTagihan`)

```mermaid
flowchart TD
    A[Mulai hitung tagihan] --> B[biaya layanan = berat tagihan x tarif child]
    B --> C{Anggota dan berat tagihan ≥ 5?}
    C -->|Ya| D[diskon 5%]
    C -->|Tidak| E{Nonanggota dan berat tagihan ≥ 10?}
    E -->|Ya| F[diskon 3%]
    E -->|Tidak| G[diskon 0%]
    D --> H[nominal diskon = biaya layanan x persen / 100]
    F --> H
    G --> H
    H --> I{Layanan antar?}
    I -->|Ya| J[biaya antar Rp8.000]
    I -->|Tidak| K[biaya antar Rp0]
    J --> L[total = layanan - diskon + antar]
    K --> L
    L --> M[Selesai]
```
