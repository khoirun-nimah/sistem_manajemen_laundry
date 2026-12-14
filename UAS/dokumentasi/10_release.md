# Release

| Versi | Isi | Tautan |
|---|---|---|
| `v1.0-UTS` | Program prosedural final UTS | https://github.com/khoirun-nimah/sistem_manajemen_laundry/releases/tag/v1.0-UTS |
| `v1.1-evaluation` | Evaluasi UTS dan perbaikan awal | dibuat saat tahap evaluasi selesai |
| `v2.0-UAS` | Aplikasi final UAS | https://github.com/khoirun-nimah/sistem_manajemen_laundry/releases/tag/v2.0-UAS |

## Petunjuk Menjalankan v2.0-UAS

Prasyarat: compiler C++17 (g++/MinGW/Clang). Python 3 hanya untuk pengujian otomatis.

```bash
git clone https://github.com/khoirun-nimah/sistem_manajemen_laundry.git
cd sistem_manajemen_laundry/UAS
g++ -std=c++17 laundry_app.cpp -o laundry_app
./laundry_app            # Windows: laundry_app.exe
```

Dengan `make`: `make run` menjalankan aplikasi, `make test` menjalankan seluruh pengujian.

Saat dimulai, jawab `y` untuk memuat 10 data contoh. Pilih menu 1 sampai 8, menu 8 untuk keluar.

## Tautan

- Laporan akhir: `UAS/Laporan_Akhir_UAS_Laundry.pdf`
- Class diagram: `UAS/gambar/class_diagram.png`
- Source code final: `UAS/laundry_app.cpp`, `UAS/Modul-Nur-Adyatma/layanan_laundry.hpp`, `UAS/Modul-Khoirun-Nimah/laundry_manager.hpp`
