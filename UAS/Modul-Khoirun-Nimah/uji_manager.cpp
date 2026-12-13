#include <cassert>
#include <iostream>
#include <string>
#include "laundry_manager.hpp"

int main() {
    LaundryManager manager;

    assert(manager.isKosong());
    assert(!manager.isPenuh());
    assert(manager.getJumlahData() == 0);
    assert(manager.getKapasitasMaks() == 50);

    std::cout << "=== 1. UJI ARRAY KOSONG ===\n";
    manager.tampilkanSemua();
    assert(!manager.cariPesanan("ORD-001"));
    assert(!manager.ubahStatusPesanan("ORD-001", "Selesai"));
    manager.tampilkanRekapitulasi();

    std::cout << "\n=== 2. UJI TAMBAH DATA & KODE DUPLIKAT ===\n";
    assert(manager.tambahPesanan(
        new LaundryReguler("ORD-001", "Budi", 4.0, true, false, "Menunggu")));
    assert(manager.tambahPesanan(
        new LaundryExpress("ORD-002", "Sari", 3.0, false, true, "Diproses")));
    assert(!manager.tambahPesanan(
        new LaundryReguler("ORD-001", "Duplikat", 2.0, false, false, "Menunggu")));
    assert(manager.getJumlahData() == 2);

    std::cout << "\n=== 3. UJI TAMPILKAN & CARI DATA ===\n";
    manager.tampilkanSemua();
    assert(manager.cariPesanan("ORD-002"));
    assert(!manager.cariPesanan("ORD-999"));

    std::cout << "\n=== 4. UJI UBAH BERAT, STATUS & FILTER STATUS ===\n";
    assert(manager.ubahBeratPesanan("ORD-001", 6.0));
    assert(manager.ubahStatusPesanan("ORD-001", "Selesai"));
    assert(!manager.ubahStatusPesanan("ORD-001", "StatusSalah"));
    manager.tampilkanBerdasarkanStatus("Selesai");

    std::cout << "\n=== 5. UJI REKAPITULASI ===\n";
    manager.tampilkanRekapitulasi();

    std::cout << "\n=== 6. UJI KAPASITAS PENUH ===\n";
    for (int i = 3; i <= 55; ++i) {
        std::string kode = "ORD-" + std::to_string(i);
        manager.tambahPesanan(
            new LaundryReguler(kode, "Pelanggan", 2.0, false, false, "Menunggu"));
    }
    assert(manager.isPenuh());
    assert(manager.getJumlahData() == 50);
    std::cout << "Jumlah data tersimpan: " << manager.getJumlahData()
              << "/" << manager.getKapasitasMaks() << "\n";

    std::cout << "Semua pengujian LaundryManager berhasil.\n";
    return 0;
}