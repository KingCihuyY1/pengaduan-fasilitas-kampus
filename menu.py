from model import Laporan


class Menu:

    def __init__(self, manajemen):
        self.manajemen = manajemen

    def tampilkan_menu(self):
        print("\n" + "=" * 46)
        print(" PENGADUAN & LAYANAN FASILITAS KAMPUS")
        print("=" * 46)
        print(" 1. Buat Laporan")
        print(" 2. Tampilkan Laporan")
        print(" 3. Cari (ID / Lokasi)")
        print(" 4. Ubah Status")
        print(" 5. Ubah Data")
        print(" 6. Hapus")
        print(" 7. Filter Status")
        print(" 0. Keluar")
        print("-" * 46)

    def jalankan(self):
        while True:
            self.tampilkan_menu()
            pilihan = input("Pilih menu: ").strip()

            if pilihan == "1":
                self.buat_laporan()
            elif pilihan == "2":
                self.manajemen.tampilkan_semua()
            elif pilihan == "3":
                kata = self.input_wajib("Masukkan ID atau lokasi: ")
                self.manajemen.cari(kata)
            elif pilihan == "4":
                laporan = self.pilih_laporan()
                if laporan != None:
                    status = self.input_status()
                    self.manajemen.ubah_status(laporan, status)
            elif pilihan == "5":
                self.ubah_data()
            elif pilihan == "6":
                self.hapus_laporan()
            elif pilihan == "7":
                status = self.input_status()
                self.manajemen.filter_status(status)
            elif pilihan == "0":
                print("Program selesai.")
                break
            else:
                print("Pilih angka 0 sampai 7.")

    def input_wajib(self, pesan):
        isi = input(pesan).strip()
        while isi == "":
            print("Data tidak boleh kosong.")
            isi = input(pesan).strip()
        return isi

    def input_status(self):
        pilihan = ["Menunggu", "Diproses", "Selesai"]
        print("Pilihan status: Menunggu, Diproses, Selesai")
        status = input("Status: ").strip().capitalize()
        while status not in pilihan:
            print("Status tidak valid.")
            status = input("Status: ").strip().capitalize()
        return status

    def pilih_laporan(self):
        id_laporan = self.input_wajib("ID laporan: ").upper()
        laporan = self.manajemen.cari_by_id(id_laporan)
        if laporan == None:
            print("Laporan tidak ditemukan.")
        return laporan

    def buat_laporan(self):
        id_laporan = self.input_wajib("ID laporan: ").upper()
        if self.manajemen.cari_by_id(id_laporan) != None:
            print("ID sudah digunakan.")
            return

        nama = self.input_wajib("Nama pelapor: ")
        lokasi = self.input_wajib("Lokasi: ")
        fasilitas = self.input_wajib("Fasilitas: ")
        deskripsi = self.input_wajib("Deskripsi masalah: ")
        laporan = Laporan(id_laporan, nama, lokasi, fasilitas, deskripsi)
        self.manajemen.tambah_laporan(laporan)

    def ubah_data(self):
        laporan = self.pilih_laporan()
        if laporan == None:
            return

        laporan.tampilkan()
        print("Tekan Enter untuk mempertahankan data lama.")
        nama = input("Nama pelapor: ").strip()
        lokasi = input("Lokasi: ").strip()
        fasilitas = input("Fasilitas: ").strip()
        deskripsi = input("Deskripsi masalah: ").strip()

        if nama == "" and lokasi == "" and fasilitas == "" and deskripsi == "":
            print("Tidak ada data yang diubah.")
        else:
            laporan.ubah_data(nama, lokasi, fasilitas, deskripsi)
            print("Data berhasil diubah.")

    def hapus_laporan(self):
        laporan = self.pilih_laporan()
        if laporan == None:
            return

        laporan.tampilkan()
        yakin = input("Yakin hapus? (y/n): ").strip().lower()
        if yakin == "y":
            self.manajemen.hapus_laporan(laporan.id_laporan)
        else:
            print("Penghapusan dibatalkan.")
