"""manajemen_data.py - Class ManajemenLaporan (Developer 3).

Mengelola kumpulan laporan. Data disimpan dalam dictionary Python
dengan format {id_laporan: objek Laporan}.
"""

from model import STATUS_VALID


class ManajemenLaporan:
    """Pengelola data laporan: tambah, tampilkan, cari, ubah, hapus, filter."""

    def __init__(self):
        self.data = {}  # {id_laporan: Laporan}

    # ---------- tambah ----------
    def tambah_laporan(self, laporan):
        """Tambah objek Laporan. ID tidak boleh duplikat."""
        if laporan.id_laporan in self.data:
            raise ValueError(
                f"ID laporan '{laporan.id_laporan}' sudah digunakan."
            )
        self.data[laporan.id_laporan] = laporan

    # ---------- tampilkan ----------
    def semua_laporan(self):
        """Mengembalikan list seluruh laporan."""
        return list(self.data.values())

    # ---------- cari ----------
    def cari_by_id(self, id_laporan):
        """Mengembalikan objek Laporan atau None bila tidak ada."""
        return self.data.get(str(id_laporan).strip().upper())

    def cari(self, kata_kunci):
        """Cari berdasarkan ID (sama persis) atau lokasi (mengandung kata)."""
        kunci = str(kata_kunci).strip().lower()
        if not kunci:
            return []
        hasil = []
        for laporan in self.data.values():
            if (laporan.id_laporan.lower() == kunci
                    or kunci in laporan.lokasi.lower()):
                hasil.append(laporan)
        return hasil

    # ---------- ubah ----------
    def ubah_status(self, id_laporan, status_baru):
        laporan = self._ambil(id_laporan)
        laporan.ubah_status(status_baru)
        return laporan

    def ubah_data(self, id_laporan, **perubahan):
        """perubahan: nama_pelapor, lokasi, fasilitas, deskripsi."""
        laporan = self._ambil(id_laporan)
        laporan.ubah_data(**perubahan)
        return laporan

    # ---------- hapus ----------
    def hapus_laporan(self, id_laporan):
        laporan = self._ambil(id_laporan)
        del self.data[laporan.id_laporan]
        return laporan

    # ---------- filter ----------
    def filter_status(self, status):
        """Tampilkan laporan berdasarkan status."""
        status = str(status).strip().capitalize()
        if status not in STATUS_VALID:
            raise ValueError(
                "Status tidak valid. Pilih salah satu: "
                + ", ".join(STATUS_VALID) + "."
            )
        return [l for l in self.data.values() if l.status == status]

    # ---------- helper ----------
    def _ambil(self, id_laporan):
        laporan = self.cari_by_id(id_laporan)
        if laporan is None:
            raise KeyError(f"Laporan dengan ID '{id_laporan}' tidak ditemukan.")
        return laporan