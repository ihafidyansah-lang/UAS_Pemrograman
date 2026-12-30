import re


def validasi_tanggal(tanggal):
    """Memeriksa format tanggal YYYY-MM-DD."""
    pola = r"^\d{4}-\d{2}-\d{2}$"

    if not re.match(pola, tanggal):
        raise ValueError("Format tanggal harus YYYY-MM-DD.")

    return tanggal


def validasi_keterangan(keterangan):
    """Memeriksa apakah keterangan tidak kosong."""
    if not keterangan.strip():
        raise ValueError("Keterangan tidak boleh kosong.")

    return keterangan


def validasi_jumlah(jumlah):
    """Memeriksa apakah jumlah berupa angka positif."""
    try:
        jumlah = float(jumlah)
    except ValueError:
        raise ValueError("Jumlah harus berupa angka.")

    if jumlah <= 0:
        raise ValueError("Jumlah harus lebih dari nol.")

    return jumlah

def validasi_kode_alat(kode):
    pola = r"^ALT-\d{4}$"

    if not re.fullmatch(pola, kode):
        raise ValueError(
            "Kode alat harus berformat ALT-0001"
        )

    return kode


def validasi_nim(nim):
    pola = r"^\d{8,16}$"

    if not re.fullmatch(pola, nim):
        raise ValueError(
            "NIM harus terdiri dari 8-16 digit"
        )

    return nim