import csv
from pathlib import Path

FOLDER_PROYEK = Path(__file__).resolve().parent.parent

FILE_ALAT = FOLDER_PROYEK / "alat.csv"
FILE_PINJAM = FOLDER_PROYEK / "peminjaman.csv"


def baca_csv(nama_file):
    if not nama_file.exists():
        return []

    with open(
        nama_file, "r",
        newline="", encoding="utf-8"
    ) as file:
        return list(csv.DictReader(file))


def simpan_csv(nama_file, kolom, data):
    with open(
        nama_file, "w",
        newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=kolom
        )

        writer.writeheader()
        writer.writerows(data)