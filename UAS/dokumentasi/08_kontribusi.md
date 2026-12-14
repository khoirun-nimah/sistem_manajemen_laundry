# Kontribusi, Branch, dan Merge

## Pembagian Tanggung Jawab UAS

| Bagian | Penanggung jawab utama | Pemeriksa silang |
|---|---|---|
| Parent class `LayananLaundry`, child `LaundryReguler` dan `LaundryExpress`, constructor, encapsulation | Nur Adyatma Pratama (322610016) | Khoirun Ni'mah |
| Perhitungan tagihan, percabangan diskon, validasi, pengujian class | Nur Adyatma Pratama | Khoirun Ni'mah |
| `LaundryManager`, array of objects, pencarian, ubah data, rekapitulasi | Khoirun Ni'mah (322610007) | Nur Adyatma Pratama |
| Menu aplikasi, pengujian integrasi | Khoirun Ni'mah | Nur Adyatma Pratama |
| Class diagram, refactoring, integrasi, pengujian akhir, dokumentasi, presentasi | Bersama | Bersama |

**Perubahan peran UTS ke UAS:** pada UTS Khoirun Ni'mah adalah anggota pertama (Modul A, perhitungan tagihan) dan Nur Adyatma Pratama anggota kedua (Modul B, rekapitulasi). Pada UAS urutannya bergantian: Nur menjadi anggota pertama (parent/child class) dan Khoirun menjadi anggota kedua (class pengelola, array, menu).

## Riwayat Commit Periode UAS (dibaca dari repository)

| Anggota (akun GitHub) | Commit bermakna sejak `v1.0-UTS` | Cakupan |
|---|---:|---|
| Nur Adyatma Pratama (`ADYATMA-OSS`) | 10 (3 Des 2026), ditambah 1 merge Pull Request #1 | Class parent/child, perhitungan layanan, pengujian class dan batas diskon, perintah Makefile |
| Khoirun Ni'mah (`khoirun-nimah`) | 9 (14 Des 2026) | Struktur `LaundryManager`, constructor/destructor, tambah, tampil, cari, ubah, filter status, rekap, pengujian manager |

Pesan commit seluruhnya menjelaskan perubahan, sesuai ketentuan.

## Status Terhadap Ketentuan Git UAS

| Ketentuan | Status saat dokumen ini dibuat |
|---|---|
| Release `v1.0-UTS` sebelum pengembangan | Ada (tag `v1.0-UTS`). Buat juga **Release** di halaman GitHub dari tag ini |
| Branch utama `main`, branch tiap anggota | Ada: `main`, `nur-adyatma-pratama`, `khoirun-nimah` |
| Minimal 10 commit bermakna per anggota | Nur: 10, terpenuhi. Khoirun: 9, **kurang 1** sampai commit aplikasi menu dan dokumentasi dikerjakan |
| Fitur utama lewat branch lalu merge ke `main` | Baru 1 merge (PR #1, branch Nur). Commit Khoirun saat ini langsung ke `main`. **Fitur berikutnya sebaiknya lewat branch dan PR** |
| Minimal dua proses merge | Baru 1, **butuh minimal 1 lagi** (lihat `PANDUAN_PENYELESAIAN.md`) |
| Konflik merge dijelaskan | Belum ada konflik tercatat. Jika terjadi, tulis di bagian di bawah |
| Tag `v1.1-evaluation` dan `v2.0-UAS` + release dengan petunjuk menjalankan | Belum ada, dibuat di tahap akhir |

## Catatan Konflik Merge

_Belum ada konflik. Jika muncul, tuliskan: berkas yang bertabrakan, penyebab, dan cara penyelesaiannya._

## Refleksi Anggota

_Bagian ini harus ditulis sendiri oleh masing-masing anggota dari pengalamannya (kesulitan, solusi, pelajaran). Tidak diisi otomatis agar mencerminkan pemahaman masing-masing._

**Nur Adyatma Pratama:** [isi]

**Khoirun Ni'mah:** [isi]
