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

    int cariIndexPesanan(const std::string& nomorPesanan) const {
        for (int i = 0; i < jumlahData; ++i) {
            if (daftarPesanan[i] != nullptr &&
                daftarPesanan[i]->getNomorPesanan() == nomorPesanan) {
                return i;
            }
        }
        return -1;
    }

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