class Alat:
    def __init__(self, kode, nama, stok):
        self.kode = kode
        self.nama = nama
        self.stok = stok

    def info(self):
        return f"{self.kode} - {self.nama} - Stok: {self.stok}"


class Elektronika(Alat):
    def info(self):
        return super().info() + " - Elektronika"


class Komputer(Alat):
    def info(self):
        return super().info() + " - Komputer"