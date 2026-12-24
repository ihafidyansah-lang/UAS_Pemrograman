# SIM-KAS (Sistem Informasi Manajemen Kas)

## 1. Deskripsi Aplikasi

SIM-KAS merupakan aplikasi berbasis Python yang digunakan
untuk mengelola transaksi pemasukan dan pengeluaran kas.
Aplikasi menggunakan penyimpanan data berbentuk CSV.

## 2. Fitur Aplikasi

- Menambahkan pemasukan.
- Menambahkan pengeluaran.
- Menampilkan seluruh transaksi.
- Validasi input pengguna.
- Penyimpanan data ke file CSV.
- Pencatatan aktivitas menggunakan logging.

## 3. Struktur Proyek

```text
UAS_Pemrograman/
├── models/
│   └── transaksi.py
├── services/
│   └── penyimpanan_csv.py
├── utils/
│   └── validator.py
├── tests/
│   └── test_simkas.py
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## 4. Teknologi yang Digunakan

- Python
- Object-Oriented Programming (OOP)
- CSV
- Regular Expression (RegEx)
- Exception Handling
- Logging
- Unit Testing menggunakan assert

## 5. Cara Menjalankan Aplikasi

Buka terminal pada folder utama proyek, kemudian jalankan:

```bash
python main.py
```

## 6. Pengujian Aplikasi

Jalankan perintah berikut:

```bash
python -m tests.test_simkas
```

Hasil pengujian otomatis menunjukkan 5 pengujian PASS.

## 7. Contoh Tampilan Menu

```text
=== APLIKASI SIM-KAS ===
1. Tambah Pemasukan
2. Tambah Pengeluaran
3. Lihat Transaksi
4. Keluar
```