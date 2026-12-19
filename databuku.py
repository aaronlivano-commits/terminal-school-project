<<<<<<< HEAD

import json
import os

FILE_DATABASE = "data/buku.json"


# Membaca data buku
def load_buku():
    if not os.path.exists(FILE_DATABASE):
        return []

    with open(FILE_DATABASE, "r", encoding="utf-8") as file:
        return json.load(file)


# Menyimpan data buku
def save_buku(data):
    with open(FILE_DATABASE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


# Menambahkan buku baru
def tambah_buku(judul, penulis, tahun):
    data = load_buku()

    buku_baru = {
        "id": f"B{len(data) + 1:03d}",
        "judul": judul,
        "penulis": penulis,
        "tahun": tahun,
        "status": "Tersedia"
    }

    data.append(buku_baru)
    save_buku(data)

    print("\nBuku berhasil ditambahkan!")


# Menampilkan semua buku
def tampilkan_buku():
    data = load_buku()

    if not data:
        print("Belum ada data buku.")
        return

    print("=" * 85)
    print(f"{'ID':<10}{'JUDUL':<25}{'PENULIS':<25}{'TAHUN':<10}{'STATUS'}")
    print("-" * 85)

    for buku in data:
        print(
            f"{buku['id']:<10}"
            f"{buku['judul']:<25}"
            f"{buku['penulis']:<25}"
            f"{buku['tahun']:<10}"
            f"{buku['status']}"
        )

    print("=" * 85)
=======

import json
import os

FILE_DATABASE = "data/buku.json"


# Membaca data buku
def load_buku():
    if not os.path.exists(FILE_DATABASE):
        return []

    with open(FILE_DATABASE, "r", encoding="utf-8") as file:
        return json.load(file)


# Menyimpan data buku
def save_buku(data):
    with open(FILE_DATABASE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


# Menambahkan buku baru
def tambah_buku(judul, penulis, tahun):
    data = load_buku()

    buku_baru = {
        "id": f"B{len(data) + 1:03d}",
        "judul": judul,
        "penulis": penulis,
        "tahun": tahun,
        "status": "Tersedia"
    }

    data.append(buku_baru)
    save_buku(data)

    print("\nBuku berhasil ditambahkan!")


# Menampilkan semua buku
def tampilkan_buku():
    data = load_buku()

    if not data:
        print("Belum ada data buku.")
        return

    print("=" * 85)
    print(f"{'ID':<10}{'JUDUL':<25}{'PENULIS':<25}{'TAHUN':<10}{'STATUS'}")
    print("-" * 85)

    for buku in data:
        print(
            f"{buku['id']:<10}"
            f"{buku['judul']:<25}"
            f"{buku['penulis']:<25}"
            f"{buku['tahun']:<10}"
            f"{buku['status']}"
        )

    print("=" * 85)
>>>>>>> 1993a8c4c31ec9c1238a828566a9425e6d1c0e11
