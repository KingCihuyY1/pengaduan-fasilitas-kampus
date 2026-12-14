class Laporan:
    def __init__(self, id_laporan, nama_pelapor, lokasi, fasilitas, deskripsi):
        self.id_laporan = id_laporan
        self.nama_pelapor = nama_pelapor
        self.lokasi = lokasi
        self.fasilitas = fasilitas
        self.deskripsi = deskripsi
        self.status = "Menunggu"

    def tampilkan(self):
        print()
        print("ID laporan :", self.id_laporan)
        print("Pelapor    :", self.nama_pelapor)
        print("Lokasi     :", self.lokasi)
        print("Fasilitas  :", self.fasilitas)
        print("Deskripsi  :", self.deskripsi)
        print("Status     :", self.status)

    def ubah_data(self, nama, lokasi, fasilitas, deskripsi):
        if nama != "":
            self.nama_pelapor = nama
        if lokasi != "":
            self.lokasi = lokasi
        if fasilitas != "":
            self.fasilitas = fasilitas
        if deskripsi != "":
            self.deskripsi = deskripsi
