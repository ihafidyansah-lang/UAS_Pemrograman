"""Modul class alat laboratorium."""


class AlatLab:
    """Class induk untuk alat laboratorium."""

    def __init__(self, kode, nama, stok):
        self.kode = kode
        self.nama = nama
        self.set_stok(stok)

    def get_stok(self):
        """Mengembalikan jumlah stok alat."""
        return self.__stok

    def set_stok(self, stok):
        """Mengubah jumlah stok alat."""
        if stok < 0:
            raise ValueError("Stok tidak boleh negatif!")

        self.__stok = stok

    def hitung_denda(self, hari):
        """Menghitung denda keterlambatan."""
        return 0

    def __str__(self):
        """Menampilkan informasi alat."""
        return (
            f"Kode : {self.kode}\n"
            f"Nama : {self.nama}\n"
            f"Stok : {self.__stok}"
        )


class AlatElektronik(AlatLab):
    """Class turunan untuk alat elektronik."""

    def __init__(self, kode, nama, stok):
        super().__init__(kode, nama, stok)

    def hitung_denda(self, hari):
        """Menghitung denda Rp2.000 per hari."""
        return max(0, hari) * 2000


class AlatKomputer(AlatLab):
    """Class turunan untuk alat komputer."""

    def __init__(self, kode, nama, stok):
        super().__init__(kode, nama, stok)

    def hitung_denda(self, hari):
        """Menghitung denda Rp5.000 per hari."""
        return max(0, hari) * 5000


if __name__ == "__main__":
    alat = AlatElektronik("ALT-0001", "Multimeter", 10)
    print(alat)