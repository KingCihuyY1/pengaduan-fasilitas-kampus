class ManajemenLaporan:
    def __init__(self):
        self.data = {}

    def cari_by_id(self, id_laporan):
        if id_laporan in self.data:
            return self.data[id_laporan]
        return None

    def tambah_laporan(self, laporan):
        if laporan.id_laporan in self.data:
            print("ID sudah digunakan.")
        else:
            self.data[laporan.id_laporan] = laporan
            print("Laporan berhasil ditambahkan.")

    def tampilkan_semua(self):
        if len(self.data) == 0:
            print("Belum ada laporan.")
        for laporan in self.data.values():
            laporan.tampilkan()

    def cari(self, kata):
        ditemukan = False
        for laporan in self.data.values():
            if kata.upper() == laporan.id_laporan or kata.lower() in laporan.lokasi.lower():
                laporan.tampilkan()
                ditemukan = True
        if ditemukan == False:
            print("Laporan tidak ditemukan.")

    def ubah_status(self, laporan, status):
        laporan.status = status
        print("Status diubah menjadi", status)

    def hapus_laporan(self, id_laporan):
        del self.data[id_laporan]
        print("Laporan berhasil dihapus.")

    def filter_status(self, status):
        ditemukan = False
        for laporan in self.data.values():
            if laporan.status == status:
                laporan.tampilkan()
                ditemukan = True
        if ditemukan == False:
            print("Tidak ada laporan dengan status", status)
