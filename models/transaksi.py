class Transaksi:
    """Class dasar untuk menyimpan data transaksi."""

    def __init__(self, tanggal, keterangan, jumlah):
        self.tanggal = tanggal
        self.keterangan = keterangan
        self.jumlah = jumlah

    def tampilkan(self):
        """Menampilkan informasi transaksi."""
        print(f"Tanggal    : {self.tanggal}")
        print(f"Keterangan : {self.keterangan}")
        print(f"Jumlah     : Rp{self.jumlah}")


class Pemasukan(Transaksi):
    """Class untuk transaksi pemasukan."""

    def tampilkan(self):
        """Menampilkan informasi pemasukan."""
        print("=== PEMASUKAN ===")
        super().tampilkan()


class Pengeluaran(Transaksi):
    """Class untuk transaksi pengeluaran."""

    def tampilkan(self):
        """Menampilkan informasi pengeluaran."""
        print("=== PENGELUARAN ===")
        super().tampilkan()