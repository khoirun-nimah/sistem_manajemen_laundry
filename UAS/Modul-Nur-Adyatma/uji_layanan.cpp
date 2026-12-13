#include "layanan_laundry.hpp"

#include <cassert>
#include <cmath>
#include <iostream>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <string>

#ifdef NDEBUG
#error "Jangan definisikan NDEBUG: pengujian ini menggunakan assert."
#endif

template <typename Callable>
void harusMenolak(Callable aksi, const std::string& namaUji) {
    bool ditolak = false;
    try {
        aksi();
    } catch (const std::invalid_argument&) {
        ditolak = true;
    }
    assert(ditolak && "Input tidak valid harus menghasilkan invalid_argument.");
    std::cout << "[LULUS] " << namaUji << '\n';
}

int main() {
    {
        LaundryReguler pesanan("R001", "Sari", 4.2, true, false);
        assert(pesanan.getBeratTagihan() == 5);
        assert(pesanan.getPersenDiskon() == 5);
        assert(pesanan.getTotalPembayaran() == 33250);
        std::cout << "[LULUS] Reguler 4,2 kg anggota: pembulatan, diskon, total\n";
    }
    {
        LaundryExpress pesanan("E001", "Budi", 6.0, true, true);
        assert(pesanan.getBeratTagihan() == 6);
        assert(pesanan.getNominalDiskon() == 3300);
        assert(pesanan.getPersenDiskon() == 5);
        assert(pesanan.getBiayaAntar() == 8000);
        assert(pesanan.getTotalPembayaran() == 70700);
        std::cout << "[LULUS] Express 6 kg anggota antar: tarif, diskon, total\n";
    }
    {
        LaundryReguler pesanan("R002", "Tari", 5.0, true, false);
        assert(pesanan.getNominalDiskon() == 1750);
        assert(pesanan.getPersenDiskon() == 5);
        std::cout << "[LULUS] Anggota tepat pada ambang 5 kg\n";
    }
    {
        LaundryReguler pesanan("R003", "Dina", 9.1, false, false);
        assert(pesanan.getBeratTagihan() == 10);
        assert(pesanan.getNominalDiskon() == 2100);
        assert(pesanan.getPersenDiskon() == 3);
        std::cout << "[LULUS] Nonanggota 9,1 kg dibulatkan ke ambang 10 kg\n";
    }
    {
        LaundryReguler pesanan("R004", "Ari", 4.0, true, false);
        assert(pesanan.getNominalDiskon() == 0);
        assert(pesanan.getPersenDiskon() == 0);
        std::cout << "[LULUS] Anggota di bawah ambang diskon\n";
    }
    {
        LaundryReguler pesanan("R005", "Eka", 9.0, false, false);
        assert(pesanan.getNominalDiskon() == 0);
        assert(pesanan.getPersenDiskon() == 0);
        std::cout << "[LULUS] Nonanggota di bawah ambang diskon\n";
    }
    {
        LaundryReguler pesanan("R006", "Lia", 0.5, false, false);
        assert(pesanan.getBeratTagihan() == 2);
        std::cout << "[LULUS] Berat di bawah minimum ditagih 2 kg\n";
    }
    {
        LaundryReguler pesanan("R007", "Rian", 5.0, false, false);
        assert(pesanan.getBeratTagihan() == 5);
        std::cout << "[LULUS] Berat bulat tidak dinaikkan lagi\n";
    }
    {
        LaundryExpress pesanan("E002", "Mira", 100.0, false, false);
        assert(pesanan.getBeratTagihan() == 100);
        assert(pesanan.getTotalPembayaran() == 1067000);
        std::cout << "[LULUS] Berat maksimum 100 kg diterima\n";
    }
    {
        LaundryReguler pesanan("R008", "Nia", 4.0, false, true);
        assert(pesanan.getBiayaAntar() == 8000);
        assert(pesanan.getNominalDiskon() == 0);
        std::cout << "[LULUS] Biaya antar tidak didiskon\n";
    }
    {
        LaundryExpress pesanan("E003", "Wawan", 10.0, false, false);
        assert(pesanan.getNominalDiskon() == 3300);
        assert(pesanan.getPersenDiskon() == 3);
        std::cout << "[LULUS] Nonanggota Express tepat ambang 10 kg\n";
    }
    {
        LaundryReguler tepatDiBawah("R019", "Dara", 4.0, true, false);
        LaundryReguler tepatDiAmbang("R020", "Dara", 4.01, true, false);
        assert(tepatDiBawah.getBeratTagihan() == 4);
        assert(tepatDiBawah.getPersenDiskon() == 0);
        assert(tepatDiAmbang.getBeratTagihan() == 5);
        assert(tepatDiAmbang.getPersenDiskon() == 5);
        std::cout << "[LULUS] Batas anggota diuji sebelum dan sesudah pembulatan\n";
    }
    {
        LaundryExpress tepatDiBawah("E004", "Dara", 9.0, false, false);
        LaundryExpress tepatDiAmbang("E005", "Dara", 9.01, false, false);
        assert(tepatDiBawah.getBeratTagihan() == 9);
        assert(tepatDiBawah.getPersenDiskon() == 0);
        assert(tepatDiAmbang.getBeratTagihan() == 10);
        assert(tepatDiAmbang.getPersenDiskon() == 3);
        std::cout << "[LULUS] Batas nonanggota diuji sebelum dan sesudah pembulatan\n";
    }
    {
        LaundryReguler reguler("R021", "Bima", 5.0, true, false);
        LaundryExpress express("E006", "Bima", 5.0, true, false);
        LayananLaundry* daftar[] = {&reguler, &express};

        assert(daftar[0]->getJenisLayanan() == "Reguler");
        assert(daftar[0]->getTarifPerKg() == LayananLaundry::TARIF_REGULER);
        assert(daftar[0]->getTotalPembayaran() == 33250);
        assert(daftar[1]->getJenisLayanan() == "Express");
        assert(daftar[1]->getTarifPerKg() == LayananLaundry::TARIF_EXPRESS);
        assert(daftar[1]->getTotalPembayaran() == 52250);
        daftar[1]->ubahBerat(6.0);
        assert(daftar[1]->getTotalPembayaran() == 62700);
        std::cout << "[LULUS] Tarif dan hitung ulang melalui pointer parent\n";
    }
    {
        LaundryReguler pesanan("R009", "Sari", 4.0, true, false);
        pesanan.ubahBerat(5.2);
        assert(pesanan.getBeratTagihan() == 6);
        assert(pesanan.getTotalPembayaran() == 39900);
        std::cout << "[LULUS] Ubah berat menghitung ulang tagihan\n";
    }
    {
        LaundryReguler pesanan("R022", "Nadia", 5.2, true, true);
        assert(pesanan.getPersenDiskon() == 5);
        pesanan.ubahBerat(3.2);
        assert(pesanan.getBeratTagihan() == 4);
        assert(pesanan.getPersenDiskon() == 0);
        assert(pesanan.getNominalDiskon() == 0);
        assert(pesanan.getTotalPembayaran() == 36000);
        const int totalSebelumStatus = pesanan.getTotalPembayaran();
        pesanan.ubahStatus("Diproses");
        assert(pesanan.getTotalPembayaran() == totalSebelumStatus);
        std::cout << "[LULUS] Berat turun melewati ambang dan tagihan diperbarui\n";
    }
    {
        LaundryReguler pesanan("R010", "Bela", 2.0, false, false);
        pesanan.ubahStatus("Selesai");
        assert(pesanan.getStatusPesanan() == "Selesai");
        std::cout << "[LULUS] Perubahan status valid\n";
    }
    {
        const std::string statusValid[] = {
            "Menunggu", "Diproses", "Selesai", "Diambil"
        };
        for (std::size_t i = 0; i < sizeof(statusValid) / sizeof(statusValid[0]); ++i) {
            LaundryReguler pesanan("R030", "Status", 2.0, false, false,
                                   statusValid[i]);
            assert(pesanan.getStatusPesanan() == statusValid[i]);
        }
        std::cout << "[LULUS] Constructor menerima seluruh empat status yang valid\n";
    }
    {
        LaundryReguler pesanan("R023", "Sinta", 4.2, true, true, "Diproses");
        std::ostringstream rincian;
        pesanan.tampilkanRincian(rincian);
        const std::string hasil = rincian.str();

        assert(hasil.find("Nomor pesanan      : R023") != std::string::npos);
        assert(hasil.find("Sinta (Anggota)") != std::string::npos);
        assert(hasil.find("Reguler @ Rp7000/kg") != std::string::npos);
        assert(hasil.find("Berat input        : 4.2 kg") != std::string::npos);
        assert(hasil.find("Berat tagihan      : 5 kg") != std::string::npos);
        assert(hasil.find("Diskon             : Rp1750 (5%)") != std::string::npos);
        assert(hasil.find("Biaya antar        : Rp8000") != std::string::npos);
        assert(hasil.find("TOTAL BAYAR        : Rp41250") != std::string::npos);
        assert(hasil.find("Status pesanan     : Diproses") != std::string::npos);
        std::cout << "[LULUS] Rincian tagihan memuat seluruh komponen dan format\n";
    }
    harusMenolak([] { LaundryReguler p("R011", " ", 2, false, false); },
                 "Nama hanya spasi ditolak");
    harusMenolak([] { LaundryReguler p(" ", "Nama", 2, false, false); },
                 "Nomor pesanan kosong ditolak");
    harusMenolak([] { LaundryReguler p("R012", "Nama", 0, false, false); },
                 "Berat nol ditolak");
    harusMenolak([] { LaundryReguler p("R013", "Nama", -1, false, false); },
                 "Berat negatif ditolak");
    harusMenolak([] { LaundryReguler p("R014", "Nama", 100.1, false, false); },
                 "Berat lebih dari 100 kg ditolak");
    harusMenolak([] {
        LaundryReguler p("R015", "Nama", std::numeric_limits<double>::infinity(),
                         false, false);
    }, "Berat tak hingga ditolak");
    harusMenolak([] {
        LaundryReguler p("R016", "Nama", std::numeric_limits<double>::quiet_NaN(),
                         false, false);
    }, "Berat NaN ditolak");
    harusMenolak([] {
        LaundryReguler p("R017", "Nama", 2, false, false, "TidakValid");
    }, "Status constructor tidak valid ditolak");
    {
        LaundryReguler pesanan("R018", "Nina", 2.0, false, false);
        harusMenolak([&pesanan] { pesanan.ubahBerat(0.0); },
                     "Perubahan berat tidak valid ditolak");
        harusMenolak([&pesanan] { pesanan.ubahStatus("TidakValid"); },
                     "Perubahan status tidak valid ditolak");
        assert(pesanan.getBeratInput() == 2.0);
        assert(pesanan.getStatusPesanan() == "Menunggu");
        assert(pesanan.getNominalDiskon() == 0);
        assert(pesanan.getTotalPembayaran() == 14000);
        std::cout << "[LULUS] Data tetap konsisten setelah setter gagal\n";
    }

    std::cout << "Semua pengujian class berhasil.\n";
    return 0;
}
