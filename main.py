import logging

from models.transaksi import Pemasukan, Pengeluaran
from services.penyimpanan_csv import (
    simpan_transaksi, baca_transaksi
)
from utils.validator import (
    validasi_tanggal,
    validasi_keterangan,
    validasi_jumlah
)


logging.basicConfig(
    filename="aplikasi.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def tambah_transaksi(jenis):
    """Menambahkan transaksi baru."""
    try:
        tanggal = validasi_tanggal(
            input("Tanggal (YYYY-MM-DD): ")
        )

        keterangan = validasi_keterangan(
            input("Keterangan: ")
        )

        jumlah = validasi_jumlah(
            input("Jumlah: ")
        )

        if jenis == "pemasukan":
            transaksi = Pemasukan(
                tanggal, keterangan, jumlah
            )
        else:
            transaksi = Pengeluaran(
                tanggal, keterangan, jumlah
            )

        simpan_transaksi(transaksi)

        logging.info("Transaksi berhasil ditambahkan")
        print("Transaksi berhasil disimpan!")

    except (ValueError, OSError) as error:
        logging.error(str(error))
        print(f"Terjadi kesalahan: {error}")


def lihat_transaksi():
    """Menampilkan seluruh transaksi."""
    try:
        daftar = baca_transaksi()

        if not daftar:
            print("Belum ada transaksi.")
            return

        for data in daftar:
            print(
                f"{data['Tanggal']} | "
                f"{data['Keterangan']} | "
                f"Rp{data['Jumlah']} | "
                f"{data['Jenis']}"
            )

    except OSError as error:
        print(f"Gagal membaca data: {error}")


def main():
    """Menjalankan menu utama SIM-KAS."""
    while True:
        print("\n=== APLIKASI SIM-KAS ===")
        print("1. Tambah Pemasukan")
        print("2. Tambah Pengeluaran")
        print("3. Lihat Transaksi")
        print("4. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_transaksi("pemasukan")
        elif pilihan == "2":
            tambah_transaksi("pengeluaran")
        elif pilihan == "3":
            lihat_transaksi()
        elif pilihan == "4":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak tersedia!")


if __name__ == "__main__":
    main()