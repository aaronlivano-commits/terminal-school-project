<<<<<<< HEAD
import datamenu

# ANSI Colors
RESET = "\033[0m"
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
BOLD = "\033[1m"

total = 0
list_pesanan = []

def pesan_makanan():
    print(CYAN + "\n    [ PESAN MAKAN ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)

    global total
    global list_pesanan

    datamenu.tampilkan_menu()
    input_nama = input(CYAN + "    Masukkan nama menu yang ingin dipesan: " + RESET)
    data_menu = datamenu.load_menu()
    pesanan = next((item for item in data_menu if item["nama"].lower() == input_nama.lower()),None)
    input_jumlah = input(CYAN + "    Masukkan jumlah pesanan: " + RESET)
    subtotal = pesanan['harga'] * int(input_jumlah)
    total += subtotal
    list_pesanan.append((pesanan['nama'], int(input_jumlah), subtotal))

    print(CYAN + "\n    [ RINGKASAN PESANAN ]" + RESET)
    print("=" * 40)
    print(f"{'NAMA MENU':<25}{'JUMLAH':<10}{'SUBTOTAL'}")
    print("-" * 40)
    for item in list_pesanan:
        print(f"{item[0]:<25}{item[1]:<10}{item[2]}")

    input_lanjut = input(CYAN + "    Apakah ingin memesan lagi? (y/n): " + RESET)

    if input_lanjut.lower() == 'y':
        pesan_makanan()
    else:
        print(CYAN + "\n    [ TOTAL PEMBAYARAN ]" + RESET)
        print("=" * 40)
        print(f"{'TOTAL':<25}{total}")
        print("=" * 40)
        print(GREEN + "    Terima kasih telah memesan!" + RESET)


def menu_makan():
    print(CYAN + "\n    [ PESAN MAKAN ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)

    menus = [
        "Lihat Menu Makanan",
        "Pesan Makanan",
        "Tambah Menu Makanan",
        "Kembali ke Menu Utama"
    ]
    for i, menu in enumerate(menus, start=1):
        print(f"    {YELLOW}[{i}]{RESET} {WHITE}{menu}{RESET}")
    input_choice = input(CYAN + "    Pilih menu (1-4): " + RESET)
    if input_choice == "1":
        print(YELLOW + "\n    [ DAFTAR MENU MAKANAN ]" + RESET)
        datamenu.tampilkan_menu()
        input("    Tekan Enter untuk kembali ke menu makan...")
        menu_makan()
    elif input_choice == "2":
        pesan_makanan()
        input("    Tekan Enter untuk kembali ke menu makan...")
        menu_makan()
    elif input_choice == "3":
        datamenu.tambah_menu()
        input("    Tekan Enter untuk kembali ke menu makan...")
        menu_makan()
    elif input_choice == "4":
        print(CYAN + "\n    Kembali ke Menu Utama..." + RESET)
        return
    else:
        print(RED + "\n    Invalid selection!" + RESET)

if __name__ == "__main__":
=======
import datamenu

# ANSI Colors
RESET = "\033[0m"
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
BOLD = "\033[1m"

total = 0
list_pesanan = []

def pesan_makanan():
    print(CYAN + "\n    [ PESAN MAKAN ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)

    global total
    global list_pesanan

    datamenu.tampilkan_menu()
    input_nama = input(CYAN + "    Masukkan nama menu yang ingin dipesan: " + RESET)
    data_menu = datamenu.load_menu()
    pesanan = next((item for item in data_menu if item["nama"].lower() == input_nama.lower()),None)
    input_jumlah = input(CYAN + "    Masukkan jumlah pesanan: " + RESET)
    subtotal = pesanan['harga'] * int(input_jumlah)
    total += subtotal
    list_pesanan.append((pesanan['nama'], int(input_jumlah), subtotal))

    print(CYAN + "\n    [ RINGKASAN PESANAN ]" + RESET)
    print("=" * 40)
    print(f"{'NAMA MENU':<25}{'JUMLAH':<10}{'SUBTOTAL'}")
    print("-" * 40)
    for item in list_pesanan:
        print(f"{item[0]:<25}{item[1]:<10}{item[2]}")

    input_lanjut = input(CYAN + "    Apakah ingin memesan lagi? (y/n): " + RESET)

    if input_lanjut.lower() == 'y':
        pesan_makanan()
    else:
        print(CYAN + "\n    [ TOTAL PEMBAYARAN ]" + RESET)
        print("=" * 40)
        print(f"{'TOTAL':<25}{total}")
        print("=" * 40)
        print(GREEN + "    Terima kasih telah memesan!" + RESET)


def menu_makan():
    print(CYAN + "\n    [ PESAN MAKAN ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)

    menus = [
        "Lihat Menu Makanan",
        "Pesan Makanan",
        "Tambah Menu Makanan",
        "Kembali ke Menu Utama"
    ]
    for i, menu in enumerate(menus, start=1):
        print(f"    {YELLOW}[{i}]{RESET} {WHITE}{menu}{RESET}")
    input_choice = input(CYAN + "    Pilih menu (1-4): " + RESET)
    if input_choice == "1":
        print(YELLOW + "\n    [ DAFTAR MENU MAKANAN ]" + RESET)
        datamenu.tampilkan_menu()
        input("    Tekan Enter untuk kembali ke menu makan...")
        menu_makan()
    elif input_choice == "2":
        pesan_makanan()
        input("    Tekan Enter untuk kembali ke menu makan...")
        menu_makan()
    elif input_choice == "3":
        datamenu.tambah_menu()
        input("    Tekan Enter untuk kembali ke menu makan...")
        menu_makan()
    elif input_choice == "4":
        print(CYAN + "\n    Kembali ke Menu Utama..." + RESET)
        return
    else:
        print(RED + "\n    Invalid selection!" + RESET)

if __name__ == "__main__":
>>>>>>> 1993a8c4c31ec9c1238a828566a9425e6d1c0e11
    menu_makan()