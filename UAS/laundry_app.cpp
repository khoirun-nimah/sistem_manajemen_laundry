// =====================================================================
// SISTEM MANAJEMEN LAUNDRY VERSI 2.0 (v2.0-UAS)
// Mata kuliah : Algoritma dan Pengantar Pemrograman (SSI1144)
// Program ini adalah pengembangan program UTS (prosedural) menjadi
// aplikasi berbasis menu, array of objects, class, dan inheritance.
//
//   LayananLaundry (parent) -> LaundryReguler, LaundryExpress (child)
//   LaundryManager          -> mengelola array pesanan
// =====================================================================
#include <iostream>
#include <string>
#include "Modul-Khoirun-Nimah/laundry_manager.hpp"

using namespace std;

// ---------------------------------------------------------------------
// FUNGSI BANTU INPUT (semua input divalidasi, program tidak berhenti
// ketika pengguna salah mengetik)
// ---------------------------------------------------------------------
static bool inputSelesai = false;  // true jika input habis (EOF)

static string hapusSpasi(const string& teks) {
    size_t awal = teks.find_first_not_of(" \t\r\n");
    if (awal == string::npos) return "";
    size_t akhir = teks.find_last_not_of(" \t\r\n");
    return teks.substr(awal, akhir - awal + 1);
}

static string bacaTeks(const string& label) {
    string baris;
    while (true) {
        cout << label;
        if (!getline(cin, baris)) { inputSelesai = true; return ""; }
        baris = hapusSpasi(baris);
        if (!baris.empty()) return baris;
        cout << "  [!] Isian tidak boleh kosong.\n";
    }
}

static int bacaPilihan(const string& label, int minimum, int maksimum) {
    string baris;
    while (true) {
        cout << label;
        if (!getline(cin, baris)) { inputSelesai = true; return minimum; }
        baris = hapusSpasi(baris);
        bool angka = !baris.empty() && baris.size() <= 6;
        for (size_t i = 0; i < baris.size(); ++i)
            if (baris[i] < '0' || baris[i] > '9') angka = false;
        if (angka) {
            int nilai = stoi(baris);
            if (nilai >= minimum && nilai <= maksimum) return nilai;
        }
        cout << "  [!] Pilihan tidak valid. Masukkan angka " << minimum
             << " sampai " << maksimum << ".\n";
    }
}

static double bacaBerat(const string& label) {
    string baris;
    while (true) {
        cout << label;
        if (!getline(cin, baris)) { inputSelesai = true; return 1.0; }
        baris = hapusSpasi(baris);
        for (size_t i = 0; i < baris.size(); ++i)
            if (baris[i] == ',') baris[i] = '.';   // 4,2 dianggap 4.2
        try {
            size_t posisi = 0;
            double nilai = stod(baris, &posisi);
            if (posisi != baris.size()) {
                cout << "  [!] Berat harus berupa angka.\n";
            } else if (nilai <= 0.0) {
                cout << "  [!] Berat harus lebih dari 0 kg (nilai nol/negatif ditolak).\n";
            } else if (nilai > LayananLaundry::BERAT_MAKSIMUM) {
                cout << "  [!] Berat melebihi kapasitas maksimum "
                     << LayananLaundry::BERAT_MAKSIMUM << " kg.\n";
            } else {
                return nilai;
            }
        } catch (const exception&) {
            cout << "  [!] Berat harus berupa angka.\n";
        }
    }
}

static bool bacaYaTidak(const string& label) {
    string baris;
    while (true) {
        cout << label;
        if (!getline(cin, baris)) { inputSelesai = true; return false; }
        baris = hapusSpasi(baris);
        if (baris == "y" || baris == "Y") return true;
        if (baris == "t" || baris == "T") return false;
        cout << "  [!] Jawab dengan y atau t.\n";
    }
}

static string pilihStatus() {
    cout << "  1. Menunggu\n  2. Diproses\n  3. Selesai\n  4. Diambil\n";
    int pilihan = bacaPilihan("Pilih status (1-4)                 : ", 1, 4);
    if (pilihan == 1) return "Menunggu";
    if (pilihan == 2) return "Diproses";
    if (pilihan == 3) return "Selesai";
    return "Diambil";
}

// ---------------------------------------------------------------------
// MENU 1 : TAMBAH DATA
// ---------------------------------------------------------------------
static void menuTambah(LaundryManager& manager) {
    cout << "\n--- TAMBAH PESANAN LAUNDRY ---\n";
    if (manager.isPenuh()) {
        cout << "[GAGAL] Kapasitas penyimpanan penuh (maksimal "
             << manager.getKapasitasMaks() << " pesanan).\n";
        return;
    }
    string nomor = bacaTeks("Nomor pesanan                      : ");
    if (inputSelesai) return;
    if (manager.cariIndexPesanan(nomor) != -1) {
        cout << "[GAGAL] Nomor pesanan '" << nomor << "' sudah digunakan.\n";
        return;
    }
    string nama = bacaTeks("Nama pelanggan                     : ");
    double berat = bacaBerat("Berat cucian (kg)                  : ");
    cout << "  1. Reguler (Rp" << LayananLaundry::TARIF_REGULER << "/kg)\n"
         << "  2. Express (Rp" << LayananLaundry::TARIF_EXPRESS << "/kg)\n";
    int jenis = bacaPilihan("Jenis layanan (1-2)                : ", 1, 2);
    bool anggota = bacaYaTidak("Anggota? (y/t)                     : ");
    bool antar = bacaYaTidak("Layanan antar? (y/t)               : ");
    if (inputSelesai) return;

    LayananLaundry* pesanan = nullptr;
    try {
        if (jenis == 1)
            pesanan = new LaundryReguler(nomor, nama, berat, anggota, antar);
        else
            pesanan = new LaundryExpress(nomor, nama, berat, anggota, antar);
    } catch (const invalid_argument& e) {
        cout << "[GAGAL] " << e.what() << "\n";
        return;
    }
    if (manager.tambahPesanan(pesanan)) {
        pesanan->tampilkanRincian();
    }
}

// ---------------------------------------------------------------------
// MENU 3 : CARI DATA
// ---------------------------------------------------------------------
static void menuCari(const LaundryManager& manager) {
    cout << "\n--- CARI PESANAN ---\n";
    if (manager.isKosong()) {
        cout << "[INFO] Belum ada data pesanan yang tersimpan.\n";
        return;
    }
    string nomor = bacaTeks("Nomor pesanan yang dicari          : ");
    if (inputSelesai) return;
    manager.cariPesanan(nomor);
}

// ---------------------------------------------------------------------
// MENU 4 : UBAH DATA (submenu = struktur bersarang)
// ---------------------------------------------------------------------
static void menuUbah(LaundryManager& manager) {
    cout << "\n--- UBAH DATA PESANAN ---\n";
    if (manager.isKosong()) {
        cout << "[INFO] Belum ada data pesanan yang tersimpan.\n";
        return;
    }
    int pilihan = -1;
    while (pilihan != 0 && !inputSelesai) {
        cout << "  1. Ubah berat cucian\n"
             << "  2. Ubah status pesanan\n"
             << "  0. Kembali ke menu utama\n";
        pilihan = bacaPilihan("Pilih (0-2)                        : ", 0, 2);
        if (inputSelesai || pilihan == 0) break;

        string nomor = bacaTeks("Nomor pesanan                      : ");
        if (inputSelesai) break;
        if (manager.cariIndexPesanan(nomor) == -1) {
            cout << "[GAGAL] Pesanan dengan nomor '" << nomor
                 << "' tidak ditemukan.\n";
            continue;
        }
        if (pilihan == 1) {
            double beratBaru = bacaBerat("Berat baru (kg)                    : ");
            if (inputSelesai) break;
            manager.ubahBeratPesanan(nomor, beratBaru);
        } else {
            string statusBaru = pilihStatus();
            if (inputSelesai) break;
            manager.ubahStatusPesanan(nomor, statusBaru);
        }
    }
}

// ---------------------------------------------------------------------
// MENU 5 : PROSES / HITUNG DATA
// ---------------------------------------------------------------------
static void menuProses(LaundryManager& manager) {
    cout << "\n--- PROSES / HITUNG DATA ---\n";
    if (manager.isKosong()) {
        cout << "[INFO] Belum ada data pesanan yang tersimpan.\n";
        return;
    }
    cout << "  1. Hitung ulang seluruh tagihan\n"
         << "  2. Tampilkan pesanan berdasarkan status\n"
         << "  0. Kembali ke menu utama\n";
    int pilihan = bacaPilihan("Pilih (0-2)                        : ", 0, 2);
    if (inputSelesai || pilihan == 0) return;
    if (pilihan == 1) {
        int jumlah = manager.hitungUlangSemua();
        cout << "[BERHASIL] Tagihan " << jumlah << " pesanan dihitung ulang.\n";
    } else {
        string status = pilihStatus();
        if (inputSelesai) return;
        manager.tampilkanBerdasarkanStatus(status);
    }
}

// ---------------------------------------------------------------------
// MENU 7 : INFORMASI APLIKASI
// ---------------------------------------------------------------------
static void menuInformasi(const LaundryManager& manager) {
    cout << "\n==================== INFORMASI APLIKASI ========================\n"
         << "Nama aplikasi : Sistem Manajemen Laundry Versi 2.0 (v2.0-UAS)\n"
         << "Mata kuliah   : Algoritma dan Pengantar Pemrograman (SSI1144)\n"
         << "Kelompok      : Studi Kasus 02\n"
         << "Anggota       : Nur Adyatma Pratama (322610016)\n"
         << "                Khoirun Ni'mah (322610007)\n"
         << "Struktur      : LayananLaundry -> LaundryReguler, LaundryExpress\n"
         << "                LaundryManager (array of objects)\n"
         << "Kapasitas     : " << manager.getJumlahData() << " terpakai dari "
         << manager.getKapasitasMaks() << " pesanan\n"
         << "Tarif         : Reguler Rp" << LayananLaundry::TARIF_REGULER
         << "/kg, Express Rp" << LayananLaundry::TARIF_EXPRESS << "/kg\n"
         << "Berat         : dibulatkan ke atas, minimum "
         << LayananLaundry::BERAT_MINIMUM << " kg, maksimum "
         << LayananLaundry::BERAT_MAKSIMUM << " kg\n"
         << "Diskon        : anggota >= 5 kg 5%, nonanggota >= 10 kg 3%\n"
         << "Antar         : Rp" << LayananLaundry::BIAYA_ANTAR
         << " (tidak didiskon)\n"
         << "================================================================\n";
}

// ---------------------------------------------------------------------
// DATA CONTOH: 10 object (5 reguler, 5 express) untuk demonstrasi
// ---------------------------------------------------------------------
static void muatDataContoh(LaundryManager& manager) {
    manager.tambahPesanan(new LaundryReguler("ORD-001", "Budi",   4.2,  true,  false, "Menunggu"));
    manager.tambahPesanan(new LaundryExpress("ORD-002", "Sari",   6.0,  true,  true,  "Diproses"));
    manager.tambahPesanan(new LaundryReguler("ORD-003", "Andi",   9.1,  false, false, "Selesai"));
    manager.tambahPesanan(new LaundryExpress("ORD-004", "Dewi",   1.5,  false, true,  "Menunggu"));
    manager.tambahPesanan(new LaundryReguler("ORD-005", "Rina",   12.0, true,  true,  "Diambil"));
    manager.tambahPesanan(new LaundryExpress("ORD-006", "Joko",   10.0, false, false, "Diproses"));
    manager.tambahPesanan(new LaundryReguler("ORD-007", "Maya",   0.5,  false, true,  "Selesai"));
    manager.tambahPesanan(new LaundryExpress("ORD-008", "Tono",   5.0,  true,  false, "Menunggu"));
    manager.tambahPesanan(new LaundryReguler("ORD-009", "Lina",   8.0,  false, false, "Diproses"));
    manager.tambahPesanan(new LaundryExpress("ORD-010", "Heru",   3.3,  false, true,  "Selesai"));
}

// ---------------------------------------------------------------------
// PROGRAM UTAMA : MENU BERULANG SAMPAI PENGGUNA MEMILIH KELUAR
// ---------------------------------------------------------------------
int main() {
    LaundryManager manager;

    cout << "==================================================\n"
         << "   SISTEM MANAJEMEN LAUNDRY VERSI 2.0\n"
         << "==================================================\n";
    if (bacaYaTidak("Muat 10 data contoh untuk demonstrasi? (y/t) : ")) {
        muatDataContoh(manager);
    }

    int pilihan = 0;
    while (pilihan != 8 && !inputSelesai) {
        cout << "\n==================== MENU UTAMA ====================\n"
             << "1. Tambahkan Data\n"
             << "2. Tampilkan Seluruh Data\n"
             << "3. Cari Data\n"
             << "4. Ubah Data\n"
             << "5. Proses atau Hitung Data\n"
             << "6. Tampilkan Rekapitulasi\n"
             << "7. Informasi Aplikasi\n"
             << "8. Keluar\n"
             << "====================================================\n";
        pilihan = bacaPilihan("Pilih menu (1-8): ", 1, 8);
        if (inputSelesai) break;

        switch (pilihan) {
            case 1: menuTambah(manager); break;
            case 2: manager.tampilkanSemua(); break;
            case 3: menuCari(manager); break;
            case 4: menuUbah(manager); break;
            case 5: menuProses(manager); break;
            case 6: manager.tampilkanRekapitulasi(); break;
            case 7: menuInformasi(manager); break;
            case 8: cout << "\nTerima kasih. Program selesai.\n"
                         << "(Data tidak disimpan setelah program ditutup.)\n";
                    break;
        }
    }
    return 0;
}
