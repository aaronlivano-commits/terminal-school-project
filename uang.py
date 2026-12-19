<<<<<<< HEAD
import sys

# ANSI Colors
RESET = "\033[0m"
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
BOLD = "\033[1m"

saldo = 0

def cek(saldo):
    print(CYAN + "\n    [ CEK SALDO ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)  
    print(f"    Saldo Anda saat ini: {GREEN}Rp {saldo:,}{RESET}")
    konfirmasi = input("    Tekan Enter untuk kembali: ")
    utama(saldo)

def tambah_pemasukan(saldo):
    while True:
        print(CYAN + "\n    [ TAMBAH PEMASUKAN ]" + RESET)
        print(CYAN + "    --------------------------------------" + RESET)
        
        pemasukan = int(input("    Masukkan jumlah pemasukan: Rp "))
        saldo += pemasukan
        
        print(f"    Pemasukan berhasil ditambahkan. Saldo baru Anda: {GREEN}Rp {saldo:,}{RESET}")
        print(CYAN + "    --------------------------------------" + RESET)
        konfirmasi = input("    Apakah Anda ingin menambahkan pemasukan lagi? (y/n): ")
        if konfirmasi.lower() == "y":
            tambah_pemasukan(saldo)
        elif konfirmasi.lower() == "n":
            print(CYAN + "    Kembali ke menu utama." + RESET)
            utama(saldo)
        else:
            print(RED + "    Pilihan tidak valid. Kembali ke menu utama." + RESET)
            utama(saldo)

def pengeluaran(saldo):
    print(CYAN + "\n    [ PENGELUARAN ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)
    
    pengeluar = int(input("    Masukkan jumlah pengeluaran: Rp "))
    if pengeluar > saldo:
        print(RED + "    Saldo tidak mencukupi untuk pengeluaran ini." + RESET)
    else:
        saldo -= pengeluar
        print(f"    Pengeluaran berhasil dilakukan. Saldo baru Anda: {GREEN}Rp {saldo:,}{RESET}")
    print(CYAN + "    --------------------------------------" + RESET)
    konfirmasi = input("    Apakah Anda ingin menambahkan pengeluaran lagi? (y/n): ")
    if konfirmasi.lower() == "y":
        pengeluaran(saldo)
    elif konfirmasi.lower() == "n":
        print(CYAN + "    Kembali ke menu utama." + RESET)
        utama(saldo)
    else:
        print(RED + "    Pilihan tidak valid. Kembali ke menu utama." + RESET)
        utama(saldo)

def utama(saldo):
    print(CYAN + "\n    [ MENU CEK KEUANGAN ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)
    
    menus = [
        "Cek Saldo",
        "Tambah Pemasukan",
        "Pengeluaran",
        "Exit"
    ]
    
    for i, menu in enumerate(menus, start=1):
        print(f"    {YELLOW}[{i}]{RESET} {WHITE}{menu}{RESET}")
    print(CYAN + "    --------------------------------------" + RESET)
    command = input("    Pilih menu (1-4): ")
    if command == "1":
        print(GREEN + "\n    [ CEK SALDO ]" + RESET)
        print("    Inisiasi Program Cek Saldo")
        cek(saldo)
    elif command == "2":
        print(GREEN + "\n    [ TAMBAH PEMASUKAN ]" + RESET)
        print("    Inisiasi Program Tambah Pemasukan")
        tambah_pemasukan(saldo)
    elif command == "3":
        print(GREEN + "\n    [ PENGELUARAN ]" + RESET)
        print("    Inisiasi Program Pengeluaran")
        pengeluaran(saldo)
    elif command == "4":
        print(GREEN + "\n    [ EXIT ]" + RESET)
        print("    Keluar dari program")
    else:
        print(RED + "    Pilihan tidak valid. Silakan pilih menu yang tersedia." + RESET)


if __name__ == "__main__":
=======
import sys

# ANSI Colors
RESET = "\033[0m"
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
BOLD = "\033[1m"

saldo = 0

def cek(saldo):
    print(CYAN + "\n    [ CEK SALDO ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)  
    print(f"    Saldo Anda saat ini: {GREEN}Rp {saldo:,}{RESET}")
    konfirmasi = input("    Tekan Enter untuk kembali: ")
    utama(saldo)

def tambah_pemasukan(saldo):
    while True:
        print(CYAN + "\n    [ TAMBAH PEMASUKAN ]" + RESET)
        print(CYAN + "    --------------------------------------" + RESET)
        
        pemasukan = int(input("    Masukkan jumlah pemasukan: Rp "))
        saldo += pemasukan
        
        print(f"    Pemasukan berhasil ditambahkan. Saldo baru Anda: {GREEN}Rp {saldo:,}{RESET}")
        print(CYAN + "    --------------------------------------" + RESET)
        konfirmasi = input("    Apakah Anda ingin menambahkan pemasukan lagi? (y/n): ")
        if konfirmasi.lower() == "y":
            tambah_pemasukan(saldo)
        elif konfirmasi.lower() == "n":
            print(CYAN + "    Kembali ke menu utama." + RESET)
            utama(saldo)
        else:
            print(RED + "    Pilihan tidak valid. Kembali ke menu utama." + RESET)
            utama(saldo)

def pengeluaran(saldo):
    print(CYAN + "\n    [ PENGELUARAN ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)
    
    pengeluar = int(input("    Masukkan jumlah pengeluaran: Rp "))
    if pengeluar > saldo:
        print(RED + "    Saldo tidak mencukupi untuk pengeluaran ini." + RESET)
    else:
        saldo -= pengeluar
        print(f"    Pengeluaran berhasil dilakukan. Saldo baru Anda: {GREEN}Rp {saldo:,}{RESET}")
    print(CYAN + "    --------------------------------------" + RESET)
    konfirmasi = input("    Apakah Anda ingin menambahkan pengeluaran lagi? (y/n): ")
    if konfirmasi.lower() == "y":
        pengeluaran(saldo)
    elif konfirmasi.lower() == "n":
        print(CYAN + "    Kembali ke menu utama." + RESET)
        utama(saldo)
    else:
        print(RED + "    Pilihan tidak valid. Kembali ke menu utama." + RESET)
        utama(saldo)

def utama(saldo):
    print(CYAN + "\n    [ MENU CEK KEUANGAN ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)
    
    menus = [
        "Cek Saldo",
        "Tambah Pemasukan",
        "Pengeluaran",
        "Exit"
    ]
    
    for i, menu in enumerate(menus, start=1):
        print(f"    {YELLOW}[{i}]{RESET} {WHITE}{menu}{RESET}")
    print(CYAN + "    --------------------------------------" + RESET)
    command = input("    Pilih menu (1-4): ")
    if command == "1":
        print(GREEN + "\n    [ CEK SALDO ]" + RESET)
        print("    Inisiasi Program Cek Saldo")
        cek(saldo)
    elif command == "2":
        print(GREEN + "\n    [ TAMBAH PEMASUKAN ]" + RESET)
        print("    Inisiasi Program Tambah Pemasukan")
        tambah_pemasukan(saldo)
    elif command == "3":
        print(GREEN + "\n    [ PENGELUARAN ]" + RESET)
        print("    Inisiasi Program Pengeluaran")
        pengeluaran(saldo)
    elif command == "4":
        print(GREEN + "\n    [ EXIT ]" + RESET)
        print("    Keluar dari program")
    else:
        print(RED + "    Pilihan tidak valid. Silakan pilih menu yang tersedia." + RESET)


if __name__ == "__main__":
>>>>>>> 1993a8c4c31ec9c1238a828566a9425e6d1c0e11
    utama(saldo)