# Panduan Menyelesaikan Bagian yang Hanya Bisa Dilakukan Kalian

Kode, dokumentasi, dan laporan sudah disiapkan. Beberapa ketentuan UAS menyangkut **akun GitHub masing-masing anggota** sehingga harus dikerjakan sendiri dari akun masing-masing (commit, merge, tag, release). Jangan membuat commit atas nama anggota lain.

## 1. Pastikan Dulu Berjalan di Komputer Sendiri

```bash
git pull
cd UAS
make test          # class, manager, dan 21 skenario aplikasi
make run
```

## 2. Status Ketentuan Git (per 14 Des 2026)

| Ketentuan | Status |
|---|---|
| Tag `v1.0-UTS` | Ada. Buat Release di GitHub dari tag ini |
| Commit bermakna Nur | 10 (cukup) |
| Commit bermakna Khoirun | 9, kurang 1 |
| Jumlah merge | 1, butuh minimal 2 |
| Tag `v1.1-evaluation`, `v2.0-UAS` | Belum ada |

## 3. Rencana Commit Disarankan

Pisahkan menjadi commit kecil yang bermakna (jangan satu commit besar). Tiap anggota membuat sendiri dari branch masing-masing.

**Khoirun Ni'mah** (menu, manager, integrasi), branch `khoirun-nimah`:

```bash
git checkout khoirun-nimah && git merge main        # selaraskan dulu
git add UAS/Modul-Khoirun-Nimah/laundry_manager.hpp
git commit -m "Menambahkan method hitungUlangSemua dan total biaya antar pada rekapitulasi"
git add UAS/laundry_app.cpp
git commit -m "Membuat menu utama berulang dan fungsi bantu validasi input"
git add UAS/Makefile
git commit -m "Menambahkan target build aplikasi dan pengujian pada Makefile"
git add UAS/uji_aplikasi.py UAS/hasil
git commit -m "Menambahkan 21 skenario pengujian otomatis aplikasi menu"
git push -u origin khoirun-nimah
# Buka Pull Request ke main dan merge  -> merge ke-2
```

**Nur Adyatma Pratama** (class diagram, evaluasi, dokumentasi), branch `nur-adyatma-pratama`:

```bash
git checkout nur-adyatma-pratama && git merge main
git add UAS/gambar/class_diagram.dot UAS/gambar/class_diagram.png UAS/dokumentasi/03_class_diagram.md
git commit -m "Menambahkan class diagram dan penjelasan inheritance"
git add UAS/dokumentasi/01_perbandingan_uts_uas.md
git commit -m "Menambahkan evaluasi delapan kekurangan program UTS"
git add UAS/dokumentasi/04_implementasi_array.md UAS/dokumentasi/05_implementasi_oop.md
git commit -m "Mendokumentasikan implementasi array of objects dan OOP"
git push -u origin nur-adyatma-pratama
# Pull Request ke main dan merge -> merge ke-3
```

Setelah evaluasi selesai: `git tag v1.1-evaluation && git push origin v1.1-evaluation`.

Setelah semua merge dan pengujian lulus: `git tag v2.0-UAS && git push origin v2.0-UAS`, lalu buat **Release** di GitHub (Releases > Draft a new release) dengan petunjuk menjalankan dari `UAS/dokumentasi/10_release.md`.

Aturan: jangan hapus atau menulis ulang riwayat commit; commit tidak boleh hanya dokumentasi; satu commit akhir tidak mendapat nilai penuh.

## 4. Yang Wajib Diisi atau Diganti Sendiri

1. `UAS/dokumentasi/08_kontribusi.md`: refleksi masing-masing anggota, catatan konflik merge jika ada.
2. `UAS/dokumentasi/09_penggunaan_ai.md`: baris bertanda `[isi]` (perubahan yang kalian lakukan, hasil verifikasi, refleksi).
3. Tangkapan layar dari terminal komputer sendiri (gambar yang ada adalah render dari keluaran terminal).
4. Laporan PDF: lengkapi bagian "Kontribusi", "Kendala dan solusi", dan "Pernyataan AI" dengan pengalaman kalian lalu ekspor ulang bila perlu.
5. Perbaiki NIM pada `Refleksi/refleksi.md` (baris kontribusi menuliskan Nur Adyatma Pratama dengan NIM 322610007, padahal 322610007 milik Khoirun Ni'mah).
6. Cek apakah akun `Ikepoo` (commit UTS Modul B) adalah akun Nur. Jika ya, pastikan email commit terhubung ke akun GitHub yang tampil sebagai contributor, agar kedua anggota tercatat.
7. Atur GitHub Pages (Settings > Pages > branch `main`, folder root) dan pastikan repository publik.

## 5. Persiapan Verifikasi Individual dan Parameter Kejutan

Dosen akan meminta kalian menjelaskan class, constructor, access modifier, inheritance, menelusuri pencarian, menemukan error, dan mengubah ketentuan dalam 15 sampai 20 menit. Latihan:

| Kemungkinan perubahan | Tempat mengubah |
|---|---|
| Tarif atau batas diskon baru | konstanta di `LayananLaundry` (`TARIF_*`, `DISKON_*`, `BATAS_DISKON_*`) |
| Child class baru (misal `LaundryKilat`) | tambah class turunan dengan `getJenisLayanan()` dan `getTarifPerKg()`, tambah pilihan di `menuTambah()` |
| Atribut baru (misal tanggal masuk, catatan) | atribut dan getter di parent, constructor, `tampilkanRincian()` |
| Status baru | `validasiStatus()` dan `pilihStatus()` |
| Menu pencarian berdasarkan nama | method baru di `LaundryManager` dan satu `case` di `main()` |
| Rekap baru (misal total per status) | `tampilkanRekapitulasi()` |

Berlatihlah tanpa AI: ubah satu aturan, lalu jalankan `make test` dan lihat skenario mana yang perlu berubah.
