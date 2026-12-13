# Flowchart Perhitungan Class Laundry

```mermaid
flowchart TD
    A[Mulai membuat pesanan] --> B[Validasi nomor, nama, berat, status]
    B --> C{Input valid?}
    C -->|Tidak| D[Tolak dengan invalid_argument]
    C -->|Ya| E[Bulatkan berat ke atas]
    E --> F{Berat tagihan < 2?}
    F -->|Ya| G[Gunakan minimum 2 kg]
    F -->|Tidak| H[Pertahankan berat tagihan]
    G --> I{Jenis layanan}
    H --> I
    I -->|Reguler| J[Tarif Rp7.000/kg]
    I -->|Express| K[Tarif Rp11.000/kg]
    J --> L[Hitung biaya layanan]
    K --> L
    L --> M{Anggota dan berat >= 5?}
    M -->|Ya| N[Diskon 5%]
    M -->|Tidak| O{Nonanggota dan berat >= 10?}
    O -->|Ya| P[Diskon 3%]
    O -->|Tidak| Q[Tanpa diskon]
    N --> R[Hitung antar 0 atau Rp8.000]
    P --> R
    Q --> R
    R --> S[Total = layanan - diskon + antar]
    S --> T[Tampilkan rincian]
```
