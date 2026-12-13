#ifndef LAYANAN_LAUNDRY_HPP
#define LAYANAN_LAUNDRY_HPP

#include <cmath>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>

class LayananLaundry {
protected:
    static constexpr int DISKON_ANGGOTA = 5;
    static constexpr int DISKON_NONANGGOTA = 3;
    static constexpr int BATAS_DISKON_ANGGOTA = 5;
    static constexpr int BATAS_DISKON_NONANGGOTA = 10;

    std::string nomorPesanan;
    std::string namaPelanggan;
    double beratInput;
    int beratTagihan;
    bool statusAnggota;
    bool layananAntar;
    std::string statusPesanan;
    int persenDiskon;
    int nominalDiskon;
    int biayaAntar;
    int totalPembayaran;

    static void validasiIdentitas(const std::string& nomor,
                                  const std::string& nama) {
        if (nomor.find_first_not_of(" \t\r\n") == std::string::npos)
            throw std::invalid_argument("Nomor pesanan tidak boleh kosong.");
        if (nama.find_first_not_of(" \t\r\n") == std::string::npos)
            throw std::invalid_argument("Nama pelanggan tidak boleh kosong.");
    }

    static void validasiBerat(double berat) {
        if (!std::isfinite(berat) || berat <= 0.0 || berat > 100.0)
            throw std::invalid_argument(
                "Berat harus lebih dari 0 kg dan maksimal 100 kg.");
    }

    static void validasiStatus(const std::string& status) {
        if (status != "Menunggu" && status != "Diproses" &&
            status != "Selesai" && status != "Diambil")
            throw std::invalid_argument("Status pesanan tidak dikenal.");
    }

    int hitungPersenDiskon() const {
        if (statusAnggota && beratTagihan >= BATAS_DISKON_ANGGOTA)
            return DISKON_ANGGOTA;
        if (!statusAnggota && beratTagihan >= BATAS_DISKON_NONANGGOTA)
            return DISKON_NONANGGOTA;
        return 0;
    }

public:
    static constexpr int BERAT_MINIMUM = 2;
    static constexpr int BERAT_MAKSIMUM = 100;
    static constexpr int BIAYA_ANTAR = 8000;
    static constexpr int TARIF_REGULER = 7000;
    static constexpr int TARIF_EXPRESS = 11000;

    LayananLaundry(const std::string& nomor, const std::string& nama,
                   double berat, bool anggota, bool antar,
                   const std::string& status)
        : nomorPesanan(nomor), namaPelanggan(nama), beratInput(berat),
          beratTagihan(0), statusAnggota(anggota), layananAntar(antar),
          statusPesanan(status), persenDiskon(0), nominalDiskon(0),
          biayaAntar(0), totalPembayaran(0) {
        validasiIdentitas(nomorPesanan, namaPelanggan);
        validasiBerat(beratInput);
        validasiStatus(statusPesanan);
        hitungBeratTagihan();
    }

    virtual ~LayananLaundry() = default;

    LayananLaundry(const LayananLaundry&) = default;
    LayananLaundry& operator=(const LayananLaundry&) = default;

    std::string getNomorPesanan() const { return nomorPesanan; }
    std::string getNamaPelanggan() const { return namaPelanggan; }
    double getBeratInput() const { return beratInput; }
    int getBeratTagihan() const { return beratTagihan; }
    bool isAnggota() const { return statusAnggota; }
    bool isLayananAntar() const { return layananAntar; }
    std::string getStatusPesanan() const { return statusPesanan; }
    int getPersenDiskon() const { return persenDiskon; }
    int getNominalDiskon() const { return nominalDiskon; }
    int getBiayaAntar() const { return biayaAntar; }
    int getTotalPembayaran() const { return totalPembayaran; }

    void ubahBerat(double beratBaru) {
        validasiBerat(beratBaru);
        beratInput = beratBaru;
        hitungBeratTagihan();
        hitungTagihan();
    }

    void ubahStatus(const std::string& statusBaru) {
        validasiStatus(statusBaru);
        statusPesanan = statusBaru;
    }

    void hitungBeratTagihan() {
        beratTagihan = static_cast<int>(beratInput);
        if (beratInput > beratTagihan)
            ++beratTagihan;
        if (beratTagihan < BERAT_MINIMUM)
            beratTagihan = BERAT_MINIMUM;
    }

    virtual std::string getJenisLayanan() const = 0;
    virtual int getTarifPerKg() const = 0;

    virtual int hitungBiayaLayanan() const {
        return beratTagihan * getTarifPerKg();
    }

    virtual void hitungTagihan() {
        const int biayaLayanan = hitungBiayaLayanan();
        persenDiskon = hitungPersenDiskon();
        nominalDiskon = biayaLayanan * persenDiskon / 100;
        biayaAntar = layananAntar ? BIAYA_ANTAR : 0;
        totalPembayaran = biayaLayanan - nominalDiskon + biayaAntar;
    }

    virtual void tampilkanRincian(std::ostream& out = std::cout) const {
        out << "Nomor pesanan      : " << nomorPesanan << '\n';
        out << "Pelanggan          : " << namaPelanggan
            << (statusAnggota ? " (Anggota)\n" : " (Nonanggota)\n");
        out << "Layanan            : " << getJenisLayanan()
            << " @ Rp" << getTarifPerKg() << "/kg\n";
        out << std::fixed << std::setprecision(1);
        out << "Berat input        : " << beratInput << " kg\n";
        out << "Berat tagihan      : " << beratTagihan << " kg\n";
        out << "Biaya layanan      : Rp" << hitungBiayaLayanan() << '\n';
        out << "Diskon             : Rp" << nominalDiskon
            << " (" << persenDiskon << "%)\n";
        out << "Biaya antar        : Rp" << biayaAntar << '\n';
        out << "TOTAL BAYAR        : Rp" << totalPembayaran << '\n';
        out << "Status pesanan     : " << statusPesanan << '\n';
    }
};

class LaundryReguler : public LayananLaundry {
public:
    LaundryReguler(const std::string& nomor, const std::string& nama,
                   double berat, bool anggota, bool antar,
                   const std::string& status = "Menunggu")
        : LayananLaundry(nomor, nama, berat, anggota, antar, status) {
        hitungTagihan();
    }

    std::string getJenisLayanan() const override { return "Reguler"; }
    int getTarifPerKg() const override { return TARIF_REGULER; }
};

class LaundryExpress : public LayananLaundry {
public:
    LaundryExpress(const std::string& nomor, const std::string& nama,
                   double berat, bool anggota, bool antar,
                   const std::string& status = "Menunggu")
        : LayananLaundry(nomor, nama, berat, anggota, antar, status) {
        hitungTagihan();
    }

    std::string getJenisLayanan() const override { return "Express"; }
    int getTarifPerKg() const override { return TARIF_EXPRESS; }
};

#endif
