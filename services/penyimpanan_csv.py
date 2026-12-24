import csv
import os


NAMA_FILE = "data_transaksi.csv"


def simpan_transaksi(transaksi):
    """Menyimpan transaksi ke dalam file CSV."""
    file_baru = not os.path.exists(NAMA_FILE)

    with open(
        NAMA_FILE, "a", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)

        if file_baru:
            writer.writerow([
                "Tanggal",
                "Keterangan",
                "Jumlah",
                "Jenis"
            ])

        writer.writerow([
            transaksi.tanggal,
            transaksi.keterangan,
            transaksi.jumlah,
            transaksi.__class__.__name__
        ])


def baca_transaksi():
    """Membaca seluruh transaksi dari file CSV."""
    if not os.path.exists(NAMA_FILE):
        return []

    with open(
        NAMA_FILE, "r", encoding="utf-8"
    ) as file:
        return list(csv.DictReader(file))