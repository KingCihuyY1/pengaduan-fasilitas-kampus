STATUS_VALID = ("Menunggu", "Diproses", "Selesai")

class Laporan:
    """Satu laporan pengaduan fasilitas kampus."""

    def __init__(self, id_laporan, nama_pelapor, lokasi, fasilitas,
                 deskripsi, status="Menunggu"):
        self.id_laporan = self._wajib_isi(id_laporan, "ID laporan")
        self.nama_pelapor = self._wajib_isi(nama_pelapor, "Nama pelapor")
        self.lokasi = self._wajib_isi(lokasi, "Lokasi")
        self.fasilitas = self._wajib_isi(fasilitas, "Fasilitas")
        self.deskripsi = self._wajib_isi(deskripsi, "Deskripsi masalah")
        self._status = self._cek_status(status)

    @staticmethod
    def _wajib_isi(nilai, nama_field):
        nilai = str(nilai).strip()
        if not nilai:
            raise ValueError(f"{nama_field} tidak boleh kosong.")
        return nilai

    @staticmethod
    def _cek_status(status):
        status = str(status).strip().capitalize()
        if status not in STATUS_VALID:
            raise ValueError(
                "Status tidak valid. Pilih salah satu: "
                + ", ".join(STATUS_VALID) + "."
            )
        return status

    @property
    def status(self):
        return self._status

    def ubah_status(self, status_baru):
        """Ubah status: Menunggu / Diproses / Selesai."""
        self._status = self._cek_status(status_baru)

    def ubah_data(self, nama_pelapor=None, lokasi=None, fasilitas=None,
                  deskripsi=None):
        """Ubah informasi laporan. Field yang bernilai None tidak diubah.
        ID laporan tidak boleh diubah karena menjadi kunci dictionary."""
        if nama_pelapor is not None:
            self.nama_pelapor = self._wajib_isi(nama_pelapor, "Nama pelapor")
        if lokasi is not None:
            self.lokasi = self._wajib_isi(lokasi, "Lokasi")
        if fasilitas is not None:
            self.fasilitas = self._wajib_isi(fasilitas, "Fasilitas")
        if deskripsi is not None:
            self.deskripsi = self._wajib_isi(deskripsi, "Deskripsi masalah")

    def to_dict(self):
        return {
            "id_laporan": self.id_laporan,
            "nama_pelapor": self.nama_pelapor,
            "lokasi": self.lokasi,
            "fasilitas": self.fasilitas,
            "deskripsi": self.deskripsi,
            "status": self.status,
        }

    def __str__(self):
        return (
            f"ID Laporan : {self.id_laporan}\n"
            f"Pelapor    : {self.nama_pelapor}\n"
            f"Lokasi     : {self.lokasi}\n"
            f"Fasilitas  : {self.fasilitas}\n"
            f"Deskripsi  : {self.deskripsi}\n"
            f"Status     : {self.status}"
        )
