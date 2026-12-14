# Flowchart dan Pseudocode Aplikasi Menu (v2.0)

## Flowchart Menu Utama

```mermaid
flowchart TD
    A([Mulai]) --> B[Buat LaundryManager]
    B --> C{Muat 10 data contoh? y/t}
    C -->|y| D[Tambahkan 10 object ke array]
    C -->|t| E
    D --> E[Tampilkan menu 1-8]
    E --> F[/Baca pilihan/]
    F --> G{Pilihan 1-8 valid?}
    G -->|Tidak| H[Tampilkan pesan salah] --> E
    G -->|Ya| I{Pilihan}
    I -->|1| J[Tambah data] --> E
    I -->|2| K[Tampilkan semua] --> E
    I -->|3| L[Cari data] --> E
    I -->|4| M[Ubah data: submenu] --> E
    I -->|5| N[Proses/hitung: submenu] --> E
    I -->|6| O[Tampilkan rekapitulasi] --> E
    I -->|7| P[Informasi aplikasi] --> E
    I -->|8| Q([Selesai])
```

## Flowchart Tambah Data (Menu 1)

```mermaid
flowchart TD
    A[Menu 1] --> B{Array penuh?}
    B -->|Ya| C[Tolak: kapasitas penuh] --> Z([Kembali ke menu])
    B -->|Tidak| D[/Baca nomor pesanan/]
    D --> E{Nomor sudah ada?}
    E -->|Ya| F[Tolak: nomor duplikat] --> Z
    E -->|Tidak| G[/Baca nama, berat, jenis, anggota, antar - ulangi jika tidak valid/]
    G --> H{Jenis layanan}
    H -->|1| I[Buat LaundryReguler]
    H -->|2| J[Buat LaundryExpress]
    I --> K[Simpan ke array, jumlahData + 1]
    J --> K
    K --> L[Tampilkan konfirmasi dan rincian tagihan] --> Z
```

## Pseudocode

```text
PROGRAM LaundryApp
    manager <- LaundryManager baru
    JIKA pengguna memilih muat data contoh MAKA tambah 10 object ke manager
    ULANGI
        tampilkan menu 1..8
        pilihan <- bacaPilihan(1, 8)      // diulang sampai valid
        PILIH pilihan
            1: menuTambah
            2: manager.tampilkanSemua
            3: menuCari
            4: menuUbah                    // submenu bersarang
            5: menuProses                  // submenu bersarang
            6: manager.tampilkanRekapitulasi
            7: menuInformasi
    SAMPAI pilihan = 8

PROSEDUR menuTambah
    JIKA manager penuh MAKA tampilkan gagal; selesai
    nomor <- bacaTeks
    JIKA nomor sudah ada MAKA tampilkan gagal; selesai
    nama <- bacaTeks; berat <- bacaBerat (>0 dan <=100); jenis <- 1|2; anggota, antar <- y|t
    pesanan <- jenis = 1 ? LaundryReguler : LaundryExpress
    manager.tambahPesanan(pesanan)         // menghitung tagihan, simpan ke array

METHOD LaundryManager.tampilkanRekapitulasi
    JIKA jumlahData = 0 MAKA tampilkan "belum ada data"; selesai
    inisialisasi penghitung, terbesar <- tagihan object pertama
    UNTUK i <- 0 SAMPAI jumlahData-1
        hitung per jenis (getJenisLayanan), anggota, berat tagihan, diskon, antar, total
        JIKA total[i] > terbesar MAKA perbarui terbesar dan nomor pesanannya
    tampilkan seluruh hasil
```
