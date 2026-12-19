<<<<<<< HEAD
def grade():
    cek = input("       Masukkan Nilai (0-100): ")
    nilai = int(cek)
    if nilai >= 90:
        print("Grade: A")
    elif nilai >= 80:
        print("Grade: B")
    elif nilai >= 70:
        print("Grade: C")
    else:
        print("Grade: D")
    konfirmasi = input("Apakah Anda ingin memeriksa nilai lain? (y/n): ")
    if konfirmasi.lower() == "y":
        grade()
    elif konfirmasi.lower() == "n":
        print("Terima kasih telah menggunakan program ini.")

if __name__ == "__main__":
=======
def grade():
    cek = input("       Masukkan Nilai (0-100): ")
    nilai = int(cek)
    if nilai >= 90:
        print("Grade: A")
    elif nilai >= 80:
        print("Grade: B")
    elif nilai >= 70:
        print("Grade: C")
    else:
        print("Grade: D")
    konfirmasi = input("Apakah Anda ingin memeriksa nilai lain? (y/n): ")
    if konfirmasi.lower() == "y":
        grade()
    elif konfirmasi.lower() == "n":
        print("Terima kasih telah menggunakan program ini.")

if __name__ == "__main__":
>>>>>>> 1993a8c4c31ec9c1238a828566a9425e6d1c0e11
    grade()