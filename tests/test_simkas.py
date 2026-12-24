from utils.validator import (
    validasi_tanggal,
    validasi_keterangan,
    validasi_jumlah
)


def test_tanggal_valid():
    assert validasi_tanggal(
        "2026-12-24"
    ) == "2026-12-24"


def test_keterangan_valid():
    assert validasi_keterangan(
        "Uang kas"
    ) == "Uang kas"


def test_jumlah_valid():
    assert validasi_jumlah(50000) == 50000


def test_jumlah_positif():
    assert validasi_jumlah(15000) > 0


def test_keterangan_tidak_kosong():
    try:
        validasi_keterangan("")
    except ValueError:
        assert True
    else:
        assert False


if __name__ == "__main__":
    test_tanggal_valid()
    test_keterangan_valid()
    test_jumlah_valid()
    test_jumlah_positif()
    test_keterangan_tidak_kosong()

    print("Semua 5 pengujian PASS!")