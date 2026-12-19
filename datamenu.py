<<<<<<< HEAD
import json
import os

FILE_DATABASE = "data/menu.json"

# ANSI Colors
RESET = "\033[0m"
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
BOLD = "\033[1m"

def load_menu():
    if not os.path.exists(FILE_DATABASE):
        return {}

    with open(FILE_DATABASE, "r", encoding="utf-8") as file:
        return json.load(file)

def save_menu(data):
    with open(FILE_DATABASE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def tambah_menu():
    data = load_menu()

    nama = input(CYAN + "    Masukkan nama menu: " + RESET)
    harga = input(CYAN + "    Masukkan harga menu: " + RESET)

    menu_baru = {
        "nama": nama,
        "harga": harga
    }

    data[nama] = menu_baru
    save_menu(data)

    print("\nMenu berhasil ditambahkan!")

def tampilkan_menu():
    data = load_menu()

    if not data:
        print("Belum ada data menu.")
        return

    print("=" * 40)
    print(f"{'NAMA MENU':<25}{'HARGA'}")
    print("-" * 40)

    for menu in data:
=======
import json
import os

FILE_DATABASE = "data/menu.json"

# ANSI Colors
RESET = "\033[0m"
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
BOLD = "\033[1m"

def load_menu():
    if not os.path.exists(FILE_DATABASE):
        return {}

    with open(FILE_DATABASE, "r", encoding="utf-8") as file:
        return json.load(file)

def save_menu(data):
    with open(FILE_DATABASE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def tambah_menu():
    data = load_menu()

    nama = input(CYAN + "    Masukkan nama menu: " + RESET)
    harga = input(CYAN + "    Masukkan harga menu: " + RESET)

    menu_baru = {
        "nama": nama,
        "harga": harga
    }

    data[nama] = menu_baru
    save_menu(data)

    print("\nMenu berhasil ditambahkan!")

def tampilkan_menu():
    data = load_menu()

    if not data:
        print("Belum ada data menu.")
        return

    print("=" * 40)
    print(f"{'NAMA MENU':<25}{'HARGA'}")
    print("-" * 40)

    for menu in data:
>>>>>>> 1993a8c4c31ec9c1238a828566a9425e6d1c0e11
        print(f"{menu['nama']:<25}{menu['harga']}")