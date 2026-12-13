#ifndef LAUNDRY_MANAGER_HPP
#define LAUNDRY_MANAGER_HPP

#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include "../Modul-Nur-Adyatma/layanan_laundry.hpp"

class LaundryManager {
private:
    static constexpr int KAPASITAS_MAKS = 50;
    LayananLaundry* daftarPesanan[KAPASITAS_MAKS];
    int jumlahData;

public:
    LaundryManager() : jumlahData(0) {
        for (int i = 0; i < KAPASITAS_MAKS; ++i) {
            daftarPesanan[i] = nullptr;
        }
    }

    ~LaundryManager() {
        for (int i = 0; i < jumlahData; ++i) {
            delete daftarPesanan[i];
            daftarPesanan[i] = nullptr;
        }
    }

    LaundryManager(const LaundryManager&) = delete;
    LaundryManager& operator=(const LaundryManager&) = delete;

    bool isKosong() const { return jumlahData == 0; }
    bool isPenuh() const { return jumlahData >= KAPASITAS_MAKS; }
    int getJumlahData() const { return jumlahData; }
    int getKapasitasMaks() const { return KAPASITAS_MAKS; }

    // Pencarian linear berdasarkan nomor pesanan unik
    int cariIndexPesanan(const std::string& nomorPesanan) const {
        for (int i = 0; i < jumlahData; ++i) {
            if (daftarPesanan[i] != nullptr &&
                daftarPesanan[i]->getNomorPesanan() == nomorPesanan) {
                return i;
            }
        }
        return -1;
    }

    // 1. Tambah pesanan (validasi array penuh & nomor pesanan duplikat)
    bool tambahPesanan(LayananLaundry* pesananBaru) {
        if (pesananBaru == nullptr) {
            std::cout << "[GAGAL] Objek pesanan tidak valid.\n";
            return false;
        }
        if (isPenuh()) {
            std::cout << "[GAGAL] Kapasitas penyimpanan penuh (maksimal "
                      << KAPASITAS_MAKS << " pesanan).\n";
            delete pesananBaru;
            return false;
        }
        if (cariIndexPesanan(pesananBaru->getNomorPesanan()) != -1) {
            std::cout << "[GAGAL] Nomor pesanan '" << pesananBaru->getNomorPesanan()
                      << "' sudah digunakan.\n";
            delete pesananBaru;
            return false;
        }

        pesananBaru->hitungTagihan();
        daftarPesanan[jumlahData] = pesananBaru;
        ++jumlahData;
        std::cout << "[BERHASIL] Pesanan '" << pesananBaru->getNomorPesanan()
                  << "' berhasil ditambahkan.\n";
        return true;
    }

    // 2. Tampilkan seluruh pesanan
    void tampilkanSemua() const {
        if (isKosong()) {
            std::cout << "[INFO] Belum ada data pesanan yang tersimpan.\n";
            return;
        }

        std::cout << "\n==================== DAFTAR SELURUH PESANAN ====================\n";
        for (int i = 0; i < jumlahData; ++i) {
            std::cout << "Urutan ke-" << (i + 1) << "\n";
            daftarPesanan[i]->tampilkanRincian();
            std::cout << "----------------------------------------------------------------\n";
        }
    }

    // 3. Cari pesanan berdasarkan nomor pesanan
    bool cariPesanan(const std::string& nomorPesanan) const {
        if (isKosong()) {
            std::cout << "[INFO] Belum ada data pesanan yang tersimpan.\n";
            return false;
        }

        int idx = cariIndexPesanan(nomorPesanan);
        if (idx == -1) {
            std::cout << "[INFO] Pesanan dengan nomor '" << nomorPesanan
                      << "' tidak ditemukan.\n";
            return false;
        }

        std::cout << "\n==================== PESANAN DITEMUKAN ========================\n";
        daftarPesanan[idx]->tampilkanRincian();
        std::cout << "================================================================\n";
        return true;
    }

    // 4a. Ubah berat cucian & hitung ulang tagihan
    bool ubahBeratPesanan(const std::string& nomorPesanan, double beratBaru) {
        if (isKosong()) {
            std::cout << "[INFO] Belum ada data pesanan yang tersimpan.\n";
            return false;
        }

        int idx = cariIndexPesanan(nomorPesanan);
        if (idx == -1) {
            std::cout << "[GAGAL] Pesanan dengan nomor '" << nomorPesanan
                      << "' tidak ditemukan.\n";
            return false;
        }

        try {
            daftarPesanan[idx]->ubahBerat(beratBaru);
            std::cout << "[BERHASIL] Berat pesanan '" << nomorPesanan
                      << "' diperbarui dan tagihan dihitung ulang.\n";
            daftarPesanan[idx]->tampilkanRincian();
            return true;
        } catch (const std::invalid_argument& e) {
            std::cout << "[GAGAL] " << e.what() << "\n";
            return false;
        }
    }

    // 4b. Ubah status pengerjaan pesanan
    bool ubahStatusPesanan(const std::string& nomorPesanan, const std::string& statusBaru) {
        if (isKosong()) {
            std::cout << "[INFO] Belum ada data pesanan yang tersimpan.\n";
            return false;
        }

        int idx = cariIndexPesanan(nomorPesanan);
        if (idx == -1) {
            std::cout << "[GAGAL] Pesanan dengan nomor '" << nomorPesanan
                      << "' tidak ditemukan.\n";
            return false;
        }

        try {
            daftarPesanan[idx]->ubahStatus(statusBaru);
            std::cout << "[BERHASIL] Status pesanan '" << nomorPesanan
                      << "' diubah menjadi '" << statusBaru << "'.\n";
            return true;
        } catch (const std::invalid_argument& e) {
            std::cout << "[GAGAL] " << e.what() << "\n";
            return false;
        }
    }

    // 5. Tampilkan pesanan berdasarkan status
    void tampilkanBerdasarkanStatus(const std::string& statusCari) const {
        if (isKosong()) {
            std::cout << "[INFO] Belum ada data pesanan yang tersimpan.\n";
            return;
        }

        int jumlahCocok = 0;
        std::cout << "\n============== PESANAN DENGAN STATUS: " << statusCari << " ==============\n";
        for (int i = 0; i < jumlahData; ++i) {
            if (daftarPesanan[i]->getStatusPesanan() == statusCari) {
                daftarPesanan[i]->tampilkanRincian();
                std::cout << "----------------------------------------------------------------\n";
                ++jumlahCocok;
            }
        }

        if (jumlahCocok == 0) {
            std::cout << "[INFO] Tidak ada pesanan dengan status '" << statusCari << "'.\n";
        }
    }

    // 6. Tampilkan rekapitulasi
    void tampilkanRekapitulasi() const {
        if (isKosong()) {
            std::cout << "[INFO] Belum ada data untuk direkapitulasi.\n";
            return;
        }

        int jumlahReguler = 0;
        int jumlahExpress = 0;
        int jumlahAnggota = 0;
        int totalBeratTagihan = 0;
        int totalDiskon = 0;
        int totalPendapatan = 0;
        int transaksiTerbesar = daftarPesanan[0]->getTotalPembayaran();
        std::string kodeTerbesar = daftarPesanan[0]->getNomorPesanan();

        for (int i = 0; i < jumlahData; ++i) {
            if (daftarPesanan[i]->getJenisLayanan() == "Reguler") {
                ++jumlahReguler;
            } else if (daftarPesanan[i]->getJenisLayanan() == "Express") {
                ++jumlahExpress;
            }

            if (daftarPesanan[i]->isAnggota()) {
                ++jumlahAnggota;
            }

            totalBeratTagihan += daftarPesanan[i]->getBeratTagihan();
            totalDiskon += daftarPesanan[i]->getNominalDiskon();

            int bayar = daftarPesanan[i]->getTotalPembayaran();
            totalPendapatan += bayar;
            if (bayar > transaksiTerbesar) {
                transaksiTerbesar = bayar;
                kodeTerbesar = daftarPesanan[i]->getNomorPesanan();
            }
        }

        std::cout << "\n==================== REKAPITULASI LAUNDRY ======================\n";
        std::cout << "Total Pesanan           : " << jumlahData << "\n";
        std::cout << "  - Pesanan Reguler    : " << jumlahReguler << "\n";
        std::cout << "  - Pesanan Express    : " << jumlahExpress << "\n";
        std::cout << "Jumlah Pelanggan Anggota: " << jumlahAnggota << "\n";
        std::cout << "Total Berat Tagihan     : " << totalBeratTagihan << " kg\n";
        std::cout << "Total Diskon            : Rp" << totalDiskon << "\n";
        std::cout << "Total Pendapatan        : Rp" << totalPendapatan << "\n";
        std::cout << "Transaksi Terbesar      : Rp" << transaksiTerbesar
                  << " (" << kodeTerbesar << ")\n";
        std::cout << "================================================================\n";
    }
};

#endif