from model import Laporan
from manajemen_data import ManajemenLaporan
from menu import Menu

def muat_data_contoh(manajemen):
    """Mengisi data dummy/fiktif agar aplikasi bisa langsung didemokan."""

def main():
    manajemen = ManajemenLaporan()
    muat_data_contoh(manajemen)
    menu = Menu(manajemen)
    menu.jalankan()


if __name__ == "__main__":
    main()
