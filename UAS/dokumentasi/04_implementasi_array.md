# Implementasi Array of Objects

Array utama berada di class `LaundryManager` (`UAS/Modul-Khoirun-Nimah/laundry_manager.hpp`):

```cpp
static constexpr int KAPASITAS_MAKS = 50;
LayananLaundry* daftarPesanan[KAPASITAS_MAKS];
int jumlahData;
```

Array berisi pointer ke object `LaundryReguler` atau `LaundryExpress` (keduanya `LayananLaundry`). `jumlahData` mencatat jumlah elemen yang terpakai, sedangkan elemen sisanya bernilai `nullptr`. Tidak ada array paralel.

| Operasi | Method | Cara kerja | Kondisi khusus |
|---|---|---|---|
| Tambah | `tambahPesanan()` | Menyimpan object di indeks `jumlahData`, lalu `jumlahData++` | Ditolak jika penuh (`jumlahData >= 50`) atau nomor sudah ada; object yang ditolak dihapus agar tidak bocor |
| Telusur | `tampilkanSemua()` | `for i = 0 .. jumlahData-1`, memanggil `tampilkanRincian()` | Array kosong menampilkan pesan informasi |
| Cari | `cariIndexPesanan()`, `cariPesanan()` | Pencarian linear: bandingkan `getNomorPesanan()` setiap elemen, kembalikan indeks atau -1 | Kosong dan tidak ditemukan ditangani |
| Ubah | `ubahBeratPesanan()`, `ubahStatusPesanan()` | Cari indeks, panggil method object, tagihan dihitung ulang | Nomor tidak ditemukan, berat/status tidak valid ditolak |
| Filter | `tampilkanBerdasarkanStatus()` | Telusur array, tampilkan yang statusnya cocok | Tidak ada yang cocok ditangani |
| Hitung ulang | `hitungUlangSemua()` | Telusur array, `hitungBeratTagihan()` lalu `hitungTagihan()` | Kosong ditangani di menu |
| Rekap | `tampilkanRekapitulasi()` | Satu perulangan menghitung jumlah per jenis, anggota, total berat, diskon, antar, pendapatan, dan transaksi terbesar | Kosong ditangani |

## Contoh Penelusuran Pencarian

Array berisi ORD-001, ORD-002, ORD-003. Pencarian `ORD-003`:

| i | nomor di array[i] | sama dengan ORD-003? | Tindakan |
|---:|---|---|---|
| 0 | ORD-001 | tidak | lanjut |
| 1 | ORD-002 | tidak | lanjut |
| 2 | ORD-003 | ya | kembalikan 2 |

Pencarian `ORD-999` melewati semua elemen tanpa kecocokan dan mengembalikan -1 (pesan "tidak ditemukan").

## Manajemen Memori

Setiap pesanan dibuat dengan `new` di menu, kepemilikannya berpindah ke manager saat `tambahPesanan()` berhasil, dan manager menghapusnya di destructor. Destructor parent bersifat `virtual` sehingga `delete` melalui pointer parent aman. Salinan manager dinonaktifkan (`= delete`). Seluruh skenario pengujian telah dijalankan dengan AddressSanitizer dan UBSan tanpa temuan.
