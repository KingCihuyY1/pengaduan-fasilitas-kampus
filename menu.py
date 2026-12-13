"""menu.py - Class Menu / antarmuka console (Developer 4).

Menghubungkan pilihan pengguna dengan fungsi ManajemenLaporan.
"""

from model import Laporan, STATUS_VALID


class Menu:
    """Menu berbasis terminal."""

    def __init__(self, manajemen):
        self.manajemen = manajemen

    # ---------- tampilan menu ----------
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
        aksi = {
            "1": self.buat_laporan,
            "2": self.tampilkan_laporan,
            "3": self.cari_laporan,
            "4": self.ubah_status,
            "5": self.ubah_data,
            "6": self.hapus_laporan,
            "7": self.filter_status,
        }
        while True:
            self.tampilkan_menu()
            pilihan = input("Pilih menu: ").strip()
            if pilihan == "0":
                print("Terima kasih. Program selesai.")
                break
            if pilihan in aksi:
                aksi[pilihan]()
            else:
                print("Pilihan tidak valid. Masukkan angka 0-7.")

    # ---------- helper ----------
    @staticmethod
    def _cetak_daftar(daftar):
        if not daftar:
            print("Data tidak ditemukan / belum ada.")
            return
        for i, laporan in enumerate(daftar, start=1):
            print(f"\n[{i}]")
            print(laporan)

    @staticmethod
    def _input_id(pesan="ID laporan: "):
        return input(pesan).strip().upper()

    # ---------- aksi menu ----------
    def buat_laporan(self):
        print("\n--- Buat Laporan ---")
        try:
            laporan = Laporan(
                self._input_id(),
                input("Nama pelapor: "),
                input("Lokasi: "),
                input("Fasilitas (Wi-Fi/Proyektor/AC/Meja-Kursi/dll): "),
                input("Deskripsi masalah: "),
            )
            self.manajemen.tambah_laporan(laporan)
            print("Laporan berhasil ditambahkan (status: Menunggu).")
        except ValueError as e:
            print(f"Gagal: {e}")

    def tampilkan_laporan(self):
        print("\n--- Semua Laporan ---")
        self._cetak_daftar(self.manajemen.semua_laporan())

    def cari_laporan(self):
        print("\n--- Cari Laporan ---")
        kata = input("Masukkan ID atau lokasi: ")
        self._cetak_daftar(self.manajemen.cari(kata))

    def ubah_status(self):
        print("\n--- Ubah Status ---")
        id_laporan = self._input_id()
        print("Pilihan status:", ", ".join(STATUS_VALID))
        status = input("Status baru: ")
        try:
            laporan = self.manajemen.ubah_status(id_laporan, status)
            print(f"Status laporan {laporan.id_laporan} diubah menjadi "
                  f"{laporan.status}.")
        except (KeyError, ValueError) as e:
            print(f"Gagal: {e.args[0]}")

    def ubah_data(self):
        print("\n--- Ubah Data Laporan ---")
        id_laporan = self._input_id()
        laporan = self.manajemen.cari_by_id(id_laporan)
        if laporan is None:
            print(f"Gagal: Laporan dengan ID '{id_laporan}' tidak ditemukan.")
            return
        print("Kosongkan (Enter) bila tidak ingin mengubah.")
        isian = {
            "nama_pelapor": input(f"Nama pelapor [{laporan.nama_pelapor}]: "),
            "lokasi": input(f"Lokasi [{laporan.lokasi}]: "),
            "fasilitas": input(f"Fasilitas [{laporan.fasilitas}]: "),
            "deskripsi": input(f"Deskripsi [{laporan.deskripsi}]: "),
        }
        perubahan = {k: v for k, v in isian.items() if v.strip()}
        if not perubahan:
            print("Tidak ada data yang diubah.")
            return
        try:
            self.manajemen.ubah_data(id_laporan, **perubahan)
            print("Data laporan berhasil diubah.")
        except ValueError as e:
            print(f"Gagal: {e}")

    def hapus_laporan(self):
        print("\n--- Hapus Laporan ---")
        id_laporan = self._input_id()
        if self.manajemen.cari_by_id(id_laporan) is None:
            print(f"Gagal: Laporan dengan ID '{id_laporan}' tidak ditemukan.")
            return
        yakin = input("Yakin hapus? (y/n): ").strip().lower()
        if yakin == "y":
            self.manajemen.hapus_laporan(id_laporan)
            print("Laporan berhasil dihapus.")
        else:
            print("Penghapusan dibatalkan.")

    def filter_status(self):
        print("\n--- Filter Berdasarkan Status ---")
        print("Pilihan status:", ", ".join(STATUS_VALID))
        status = input("Status: ")
        try:
            self._cetak_daftar(self.manajemen.filter_status(status))
        except ValueError as e:
            print(f"Gagal: {e}")
