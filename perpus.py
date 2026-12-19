<<<<<<< HEAD
from databuku import tambah_buku, tampilkan_buku, load_buku

# ANSI Colors
RESET = "\033[0m"
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
BOLD = "\033[1m"

def tampil_buku():
    tampilkan_buku()
    input("Tekan Enter untuk kembali ke menu perpustakaan...")
    menu_perpustakaan()

def pinjam_buku():
    datas = load_buku()
        
    if not datas:
        print("Belum ada data buku.")
        return
    
    
    tampilkan_buku()

    id_buku = input("Masukkan ID buku yang ingin dipinjam: ")

    for data in datas:
        if data[0] == id_buku:
            if data[4] == "Tersedia":
                data[4] = "Dipinjam"
                print(f"{GREEN}Buku '{data[1]}' berhasil dipinjam.{RESET}")
            else:
                print(f"{RED}Buku '{data[1]}' sedang dipinjam.{RESET}")
            break
    else:
        print(f"{RED}ID buku tidak ditemukan.{RESET}")
    input("Tekan Enter untuk kembali ke menu perpustakaan...")
    menu_perpustakaan()

def kembali_buku():
    datas = load_buku()
        
    if not datas:
        print("Belum ada data buku.")
        return
    

    tampilkan_buku()

    id_buku = input("Masukkan ID buku yang ingin dikembalikan: ")

    for data in datas:
        if data[0] == id_buku:
            if data[4] == "Dipinjam":
                data[4] = "Tersedia"
                print(f"{GREEN}Buku '{data[1]}' berhasil dikembalikan.{RESET}")
            else:
                print(f"{RED}Buku '{data[1]}' tidak sedang dipinjam.{RESET}")
            break
    else:
        print(f"{RED}ID buku tidak ditemukan.{RESET}")

    input("Tekan Enter untuk kembali ke menu perpustakaan...")
    menu_perpustakaan()

def tambah():
    global buku

    judul_buku = input("Masukkan judul buku: ")
    penulis = input("Masukkan nama penulis: ")
    tahun = input("Masukkan tahun terbit: ")

    tambah_buku(judul_buku, penulis, tahun)
    print(f"{GREEN}Buku '{judul_buku}' berhasil ditambahkan ke perpustakaan.{RESET}")

    input("Tekan Enter untuk kembali ke menu perpustakaan...")
    menu_perpustakaan()

def menu_perpustakaan():
    print(CYAN + "\n    [ MENU PERPUSTAKAAN ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)
    print(f"    {YELLOW}[1]{RESET} {WHITE}Tampilkan Data Buku{RESET}")
    print(f"    {YELLOW}[2]{RESET} {WHITE}Pinjam Buku{RESET}")
    print(f"    {YELLOW}[3]{RESET} {WHITE}Kembalikan Buku{RESET}")
    print(f"    {YELLOW}[4]{RESET} {WHITE}Tambah Buku{RESET}")
    print(f"    {YELLOW}[5]{RESET} {WHITE}Kembali ke Menu Utama{RESET}")
    print(CYAN + "    --------------------------------------" + RESET)

    pilihan = input("    Pilih menu (1-4): ")

    if pilihan == "1":
        tampil_buku()
    elif pilihan == "2":
        pinjam_buku()
    elif pilihan == "3":
        kembali_buku()
    elif pilihan == "4":
        tambah()
    elif pilihan == "5":
        print(CYAN + "    Kembali ke menu utama." + RESET)
    else:
        print(RED + "    Pilihan tidak valid. Silakan pilih menu yang tersedia." + RESET)
        input("Tekan Enter untuk kembali ke menu perpustakaan...")
        menu_perpustakaan()

if __name__ == "__main__":
=======
from databuku import tambah_buku, tampilkan_buku, load_buku

# ANSI Colors
RESET = "\033[0m"
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
BOLD = "\033[1m"

def tampil_buku():
    tampilkan_buku()
    input("Tekan Enter untuk kembali ke menu perpustakaan...")
    menu_perpustakaan()

def pinjam_buku():
    datas = load_buku()
        
    if not datas:
        print("Belum ada data buku.")
        return
    
    
    tampilkan_buku()

    id_buku = input("Masukkan ID buku yang ingin dipinjam: ")

    for data in datas:
        if data[0] == id_buku:
            if data[4] == "Tersedia":
                data[4] = "Dipinjam"
                print(f"{GREEN}Buku '{data[1]}' berhasil dipinjam.{RESET}")
            else:
                print(f"{RED}Buku '{data[1]}' sedang dipinjam.{RESET}")
            break
    else:
        print(f"{RED}ID buku tidak ditemukan.{RESET}")
    input("Tekan Enter untuk kembali ke menu perpustakaan...")
    menu_perpustakaan()

def kembali_buku():
    datas = load_buku()
        
    if not datas:
        print("Belum ada data buku.")
        return
    

    tampilkan_buku()

    id_buku = input("Masukkan ID buku yang ingin dikembalikan: ")

    for data in datas:
        if data[0] == id_buku:
            if data[4] == "Dipinjam":
                data[4] = "Tersedia"
                print(f"{GREEN}Buku '{data[1]}' berhasil dikembalikan.{RESET}")
            else:
                print(f"{RED}Buku '{data[1]}' tidak sedang dipinjam.{RESET}")
            break
    else:
        print(f"{RED}ID buku tidak ditemukan.{RESET}")

    input("Tekan Enter untuk kembali ke menu perpustakaan...")
    menu_perpustakaan()

def tambah():
    global buku

    judul_buku = input("Masukkan judul buku: ")
    penulis = input("Masukkan nama penulis: ")
    tahun = input("Masukkan tahun terbit: ")

    tambah_buku(judul_buku, penulis, tahun)
    print(f"{GREEN}Buku '{judul_buku}' berhasil ditambahkan ke perpustakaan.{RESET}")

    input("Tekan Enter untuk kembali ke menu perpustakaan...")
    menu_perpustakaan()

def menu_perpustakaan():
    print(CYAN + "\n    [ MENU PERPUSTAKAAN ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)
    print(f"    {YELLOW}[1]{RESET} {WHITE}Tampilkan Data Buku{RESET}")
    print(f"    {YELLOW}[2]{RESET} {WHITE}Pinjam Buku{RESET}")
    print(f"    {YELLOW}[3]{RESET} {WHITE}Kembalikan Buku{RESET}")
    print(f"    {YELLOW}[4]{RESET} {WHITE}Tambah Buku{RESET}")
    print(f"    {YELLOW}[5]{RESET} {WHITE}Kembali ke Menu Utama{RESET}")
    print(CYAN + "    --------------------------------------" + RESET)

    pilihan = input("    Pilih menu (1-4): ")

    if pilihan == "1":
        tampil_buku()
    elif pilihan == "2":
        pinjam_buku()
    elif pilihan == "3":
        kembali_buku()
    elif pilihan == "4":
        tambah()
    elif pilihan == "5":
        print(CYAN + "    Kembali ke menu utama." + RESET)
    else:
        print(RED + "    Pilihan tidak valid. Silakan pilih menu yang tersedia." + RESET)
        input("Tekan Enter untuk kembali ke menu perpustakaan...")
        menu_perpustakaan()

if __name__ == "__main__":
>>>>>>> 1993a8c4c31ec9c1238a828566a9425e6d1c0e11
    menu_perpustakaan()