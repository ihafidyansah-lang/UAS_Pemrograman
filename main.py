import logging
from datetime import date

from models.alat import Elektronika, Komputer
from services.penyimpanan_csv import (
    FILE_ALAT, FILE_PINJAM,
    baca_csv, simpan_csv
)
from utils.validator import (
    validasi_kode_alat,
    validasi_nim,
    validasi_tanggal
)

logging.basicConfig(
    filename="simlab.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

DENDA_PER_HARI = 5000

kolom_alat = ["kode", "nama", "jenis", "stok"]

kolom_pinjam = [
    "kode", "nim", "tanggal_pinjam",
    "batas_kembali", "tanggal_kembali", "denda"
]

alat = baca_csv(FILE_ALAT)
pinjaman = baca_csv(FILE_PINJAM)


def simpan():
    simpan_csv(FILE_ALAT, kolom_alat, alat)
    simpan_csv(FILE_PINJAM, kolom_pinjam, pinjaman)


def cari_alat(kode):
    for a in alat:
        if a["kode"] == kode:
            return a
    return None


def tambah_alat():
    kode = validasi_kode_alat(
        input("Kode alat: ")
    )

    if cari_alat(kode):
        raise ValueError("Alat sudah terdaftar")

    nama = input("Nama alat: ").strip()

    if not nama:
        raise ValueError("Nama tidak boleh kosong")

    jenis = input(
        "Jenis (Elektronika/Komputer): "
    ).strip().lower()

    if jenis not in ["elektronika", "komputer"]:
        raise ValueError("Jenis tidak valid")

    stok = int(input("Jumlah stok: "))

    if stok < 0:
        raise ValueError("Stok tidak boleh negatif")

    alat.append({
        "kode": kode,
        "nama": nama,
        "jenis": jenis,
        "stok": stok
    })

    simpan()
    print("Alat berhasil ditambahkan")


def daftar_alat():
    if not alat:
        print("Belum ada alat")
        return

    for a in alat:
        if a["jenis"] == "elektronika":
            obj = Elektronika(
                a["kode"], a["nama"], a["stok"]
            )
        else:
            obj = Komputer(
                a["kode"], a["nama"], a["stok"]
            )

        print(obj.info())


def ubah_alat():
    kode = input("Kode alat: ")
    a = cari_alat(kode)

    if not a:
        raise ValueError("Alat tidak ditemukan")

    nama = input("Nama baru: ").strip()
    stok = int(input("Stok baru: "))

    if not nama or stok < 0:
        raise ValueError("Data tidak valid")

    a["nama"] = nama
    a["stok"] = stok

    simpan()
    print("Data alat berhasil diubah")


def hapus_alat():
    kode = input("Kode alat: ")
    a = cari_alat(kode)

    if not a:
        raise ValueError("Alat tidak ditemukan")

    for p in pinjaman:
        if p["kode"] == kode and not p["tanggal_kembali"]:
            raise ValueError("Alat sedang dipinjam")

    alat.remove(a)
    simpan()

    print("Alat berhasil dihapus")


def pinjam_alat():
    kode = validasi_kode_alat(
        input("Kode alat: ")
    )

    a = cari_alat(kode)

    if not a:
        raise ValueError("Alat tidak ditemukan")

    if int(a["stok"]) <= 0:
        raise ValueError("Stok alat habis")

    nim = validasi_nim(input("NIM: "))

    tgl = validasi_tanggal(
        input("Tanggal pinjam YYYY-MM-DD: ")
    )

    batas = validasi_tanggal(
        input("Batas kembali YYYY-MM-DD: ")
    )

    if date.fromisoformat(batas) < date.fromisoformat(tgl):
        raise ValueError("Batas kembali tidak valid")

    pinjaman.append({
        "kode": kode,
        "nim": nim,
        "tanggal_pinjam": tgl,
        "batas_kembali": batas,
        "tanggal_kembali": "",
        "denda": 0
    })

    a["stok"] = int(a["stok"]) - 1

    simpan()
    print("Peminjaman berhasil")


def kembalikan_alat():
    kode = input("Kode alat: ")
    nim = input("NIM: ")

    for p in pinjaman:
        if (
            p["kode"] == kode
            and p["nim"] == nim
            and not p["tanggal_kembali"]
        ):
            tgl = validasi_tanggal(
                input("Tanggal kembali YYYY-MM-DD: ")
            )

            kembali = date.fromisoformat(tgl)
            batas = date.fromisoformat(
                p["batas_kembali"]
            )

            if kembali < date.fromisoformat(p["tanggal_pinjam"]):
                raise ValueError("Tanggal kembali tidak valid")

            terlambat = max(
                0, (kembali - batas).days
            )

            denda = terlambat * DENDA_PER_HARI

            p["tanggal_kembali"] = tgl
            p["denda"] = denda

            a = cari_alat(kode)

            if a:
                a["stok"] = int(a["stok"]) + 1

            simpan()

            print("Pengembalian berhasil")
            print(f"Denda: Rp{denda}")
            return

    raise ValueError("Peminjaman tidak ditemukan")


def riwayat():
    if not pinjaman:
        print("Belum ada peminjaman")
        return

    for p in pinjaman:
        print(p)


def menu():
    aksi = {
        "1": tambah_alat,
        "2": daftar_alat,
        "3": ubah_alat,
        "4": hapus_alat,
        "5": pinjam_alat,
        "6": kembalikan_alat,
        "7": riwayat
    }

    while True:
        print("\n===== SIM-LAB =====")
        print("1. Tambah alat")
        print("2. Daftar alat")
        print("3. Ubah alat")
        print("4. Hapus alat")
        print("5. Pinjam alat")
        print("6. Kembalikan alat")
        print("7. Riwayat peminjaman")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "0":
            print("Program selesai")
            break

        try:
            if pilihan not in aksi:
                raise ValueError("Menu tidak valid")

            aksi[pilihan]()

            logging.info(
                "Menu %s berhasil", pilihan
            )

        except (ValueError, OSError) as e:
            print("Error:", e)
            logging.exception("Terjadi kesalahan")


if __name__ == "__main__":
    menu()