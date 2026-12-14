# Pernyataan Penggunaan AI (UAS)

| Butir | Keterangan |
|---|---|
| Nama alat AI | Claude (Anthropic) |
| Tujuan penggunaan | Membantu menyusun aplikasi menu (`laundry_app.cpp`), skrip pengujian otomatis, class diagram, dan draf dokumentasi/laporan UAS, serta memeriksa repository UTS dan class yang sudah ada |
| Prompt utama | "proyek UAS adalah lanjutan dari proyek UTS dengan studi kasus 02 sistem manajemen laundry, tolong kerjakan semuanya di https://github.com/khoirun-nimah/sistem_manajemen_laundry.git, Nur Adyatma Pratama sebagai anggota pertama dan Khoirun Ni'mah sebagai anggota kedua" (beserta dokumen soal UTS dan UAS) |
| Jawaban yang diadopsi | `UAS/laundry_app.cpp`, `uji_aplikasi.py`, `buat_tangkapan_layar.py`, penambahan `hitungUlangSemua()` dan total biaya antar pada `LaundryManager`, `Makefile`, class diagram, dokumen di `UAS/dokumentasi/`, dan laporan PDF |
| Bagian yang sudah ada sebelum sesi ini | Class `LayananLaundry`, `LaundryReguler`, `LaundryExpress`, `LaundryManager` dasar beserta pengujiannya (commit 3 dan 14 Desember 2026). [isi: jika bagian ini juga dibantu AI, tuliskan alat dan perannya di sini] |
| Pengujian yang dijalankan terhadap hasil AI | 30 pemeriksaan class, uji manager, 21 skenario aplikasi dengan nilai harapan dihitung terpisah, kompilasi dengan `-Wall -Wextra -Wpedantic` tanpa peringatan, serta AddressSanitizer dan UBSan tanpa temuan |
| Kelemahan yang ditemukan | Skenario 19 sempat gagal karena pemeriksaan pengujian terlalu longgar (bukan karena program). Tangkapan layar yang dihasilkan skrip adalah render dari keluaran terminal, bukan tangkapan layar komputer mahasiswa |
| Perubahan oleh mahasiswa | [isi: apa yang kalian ubah, ganti nama, tambah, atau hapus setelah menerima hasil AI] |
| Hasil verifikasi mahasiswa | [isi: kompilasi dan eksekusi di komputer sendiri, hasil `make test`, penelusuran manual minimal satu skenario] |
| Refleksi manfaat dan kelemahan AI | [isi sendiri] |

**Akuntabilitas:** source code yang tidak dapat dijelaskan atau dimodifikasi oleh mahasiswa dianggap tidak menunjukkan penguasaan kompetensi. Kedua anggota wajib dapat menjelaskan dan memodifikasi seluruh kode, termasuk `laundry_app.cpp`, tanpa bantuan AI saat verifikasi individual.
