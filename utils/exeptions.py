"""Modul custom exception aplikasi SIM-LAB."""


class FormatKodeError(Exception):
    """Error ketika format kode alat tidak valid."""
    pass


class FormatNIMError(Exception):
    """Error ketika format NIM tidak valid."""
    pass


class StokTidakCukupError(Exception):
    """Error ketika stok tidak mencukupi."""
    pass