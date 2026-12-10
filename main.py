from model import Laporan
from manajemen_data import ManajemenLaporan
from menu import Menu

def muat_data_contoh(manajemen):
    """Mengisi data dummy/fiktif agar aplikasi bisa langsung didemokan."""
    contoh = [
        Laporan("L001", "Budi Fiktif", "Gedung A Ruang 101", "Proyektor",
                "Proyektor tidak menyala."),
        Laporan("L002", "Siti Fiktif", "Gedung B Lantai 2", "Wi-Fi",
                "Sinyal Wi-Fi sering terputus.", "Diproses"),
        Laporan("L003", "Andi Fiktif", "Gedung A Ruang 203", "AC",
                "AC tidak dingin.", "Selesai"),
    ]
    for laporan in contoh:
        manajemen.tambah_laporan(laporan)

def main():
    manajemen = ManajemenLaporan()
    muat_data_contoh(manajemen)
    menu = Menu(manajemen)
    menu.jalankan()


if __name__ == "__main__":
    main()
