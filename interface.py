<<<<<<< HEAD
import os
import time
import sys
import winsound

import nilai
import uang
import perpus
import makan

# ANSI Colors
RESET = "\033[0m"
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
BOLD = "\033[1m"

super = False

def loading():
    for i in range(5):
        slow_type_sys("================================= OK", delay=0.01)
        winsound.Beep(1000, 500)

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def slow_type_sys(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write('\n')

def print_banner():
    print(CYAN + BOLD + r"""
    ==========================================================

$$$$$$$$\                                $$\                     $$\   $$\                         
\__$$  __|                               \__|                    $$ |  $$ |                        
   $$ | $$$$$$\   $$$$$$\  $$$$$$\$$$$\  $$\ $$$$$$$\   $$$$$$\  $$ |$$$$$$\    $$$$$$\   $$$$$$\  
   $$ |$$  __$$\ $$  __$$\ $$  _$$  _$$\ $$ |$$  __$$\  \____$$\ $$ |\_$$  _|  $$  __$$\ $$  __$$\ 
   $$ |$$$$$$$$ |$$ |  \__|$$ / $$ / $$ |$$ |$$ |  $$ | $$$$$$$ |$$ |  $$ |    $$ /  $$ |$$ |  \__|
   $$ |$$   ____|$$ |      $$ | $$ | $$ |$$ |$$ |  $$ |$$  __$$ |$$ |  $$ |$$\ $$ |  $$ |$$ |      
   $$ |\$$$$$$$\ $$ |      $$ | $$ | $$ |$$ |$$ |  $$ |\$$$$$$$ |$$ |  \$$$$  |\$$$$$$  |$$ |      
   \__| \_______|\__|      \__| \__| \__|\__|\__|  \__| \_______|\__|   \____/  \______/ \__|      
                                                                                                   
                                                                                                   
                                                                                                   

    ==========================================================
    """ + RESET)

    print(YELLOW + "              PYTHON TERMINAL INTERFACE" + RESET)
    print(WHITE + "              Version 1.8 | System Online" + RESET)


def show_menu():
    print(CYAN + "\n    [ MAIN MENU ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)

    menus = [
        "Cek Nilai",
        "Keuangan",
        "Perpustakaan",
        "Pesan Makan",
        "Exit"
    ]

    for i, menu in enumerate(menus, start=1):
        print(f"    {YELLOW}[{i}]{RESET} {WHITE}{menu}{RESET}")

    print(CYAN + "    --------------------------------------" + RESET)


def process_choice(choice):
    global super
    if choice == "1":
        print(GREEN + "\n    [ NILAI ]" + RESET)
        print("    Inisiasi Program Pengecekan nilai")
        loading()
        nilai.grade()


    elif choice == "2":
        print(BLUE + "\n    [ KEUANGAN ]" + RESET)
        print("    Inisiasi Program Cek Keuangan")
        loading()
        uang.utama(0)

    elif choice == "3":
        print(CYAN + "\n    [ PERPUSTAKAAN ]" + RESET)
        print("    Inisiasi Menu Perpustakaan")
        loading()
        perpus.menu_perpustakaan()

    elif choice == "4":
        print(YELLOW + "\n    [ MAKAN ]" + RESET)
        print("    Inisiasi Program Pemesanan Makanan")
        loading()
        makan.menu_makan()

    elif choice == "5":
        print(RED + "\n    Shutting down system..." + RESET)
        time.sleep(1)
        return False

    elif choice == "6":
        for i in range(10):
            print(RED + "\n    YOU SHOULDN'T BE HERE !!!!!!!!!!" + RESET)
            winsound.Beep(1000, 1000)
        winsound.Beep(2000, 200)
        winsound.Beep(2000, 200)
        winsound.Beep(2000, 200)
        winsound.Beep(1000, 200)
        winsound.Beep(1000, 200)
        winsound.Beep(1000, 200)
        winsound.Beep(2000, 200)
        winsound.Beep(2000, 200)
        winsound.Beep(2000, 200)
        return False

    elif choice.lower() == "super":
        print(GREEN + "\n    [ SUPERUSER UNLOCKED ]" + RESET)
        print("    Superuser access granted.")
        print(GREEN + "    You can now access advanced features." + RESET)
        super = True

    elif choice == "shutdown" and super==True:
        print(RED + "\n    Shutting down system..." + RESET)
        time.sleep(1)
        input("\n    Press ENTER to continue...")
        return False
    
    elif choice == "reset" and super==True:
        print(YELLOW + "\n    Resetting system..." + RESET)
        time.sleep(1)
        return True
    
    elif choice == "status" and super==True:
        print(GREEN + "\n    System Status: All systems operational." + RESET)
    
    elif choice == "love" and super==True:
        nama = input("    Masukkan nama yang mau diprediksi cintanya: ")
        print(GREEN + "\n    ", nama," Loves" + RESET)
        slow_type_sys("         ====================", delay=0.05)
        slow_type_sys("         ====================", delay=0.05)
        slow_type_sys("    Cie Nungguin yaaa :)", delay=0.05)
        slow_type_sys("         ====================", delay=0.05)
        slow_type_sys("         ====================", delay=0.05)

    elif choice == "aezakmi" and super==True:
        print(GREEN + "\n    [ SECRET COMMAND ]" + RESET)
        print("    You have discovered a secret command!")
        print(GREEN + "    Maximum level weapon granted" + RESET)
        print(GREEN + "    Press Alt + F4 to Claim your weapon!!!" + RESET)

    elif choice == "aaronganteng" and super==True:
        print(GREEN + "\n   [ SECRET COMMAND ]" + RESET)
        print(YELLOW + "    Hehe Makasih bang" + RESET)
        print(YELLOW + "    untuk mendapat kekuatan super :" + RESET)
        print(CYAN + "    import os" + RESET)
        print(CYAN + "    os.remove('system32')" + RESET)

    elif choice == "mystery" and super==True:
        print(GREEN + "\n   [ SECRET COMMAND ]" + RESET)
        print(YELLOW + "    Ini Hanyalah Easter Egg Biasa" + RESET)
        slow_type_sys("    ================================", delay=0.03)
        slow_type_sys("    ================================", delay=0.03)
        slow_type_sys("    ================================", delay=0.03)
        slow_type_sys("    Ngapain lu disini", delay=0.05)
        slow_type_sys("    Mau tahu Rahasia Gw?", delay=0.03)
        slow_type_sys("    Dih Ngarep", delay=0.03)

    
    else:
        print(RED + "\n    Invalid selection!" + RESET)

    input("\n    Press ENTER to continue...")
    return True


def run_interface():
    running = True
    winsound.PlaySound("data/oxp.wav", winsound.SND_FILENAME)

    while running:
        clear()
        print_banner()
        show_menu()
        
        choice = input(CYAN + "\n    Select option [1-5] >> " + RESET)
        clear()

        running = process_choice(choice)

    clear()
    winsound.PlaySound("data/winxpshutdown.wav", winsound.SND_FILENAME)
    print(RED + BOLD + """
    ========================================
             SYSTEM TERMINATED
    ========================================
    """ + RESET)
=======
import os
import time
import sys
import winsound

import nilai
import uang
import perpus
import makan

# ANSI Colors
RESET = "\033[0m"
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
BOLD = "\033[1m"

super = False

def loading():
    for i in range(5):
        slow_type_sys("================================= OK", delay=0.01)
        winsound.Beep(1000, 500)

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def slow_type_sys(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write('\n')

def print_banner():
    print(CYAN + BOLD + r"""
    ==========================================================

$$$$$$$$\                                $$\                     $$\   $$\                         
\__$$  __|                               \__|                    $$ |  $$ |                        
   $$ | $$$$$$\   $$$$$$\  $$$$$$\$$$$\  $$\ $$$$$$$\   $$$$$$\  $$ |$$$$$$\    $$$$$$\   $$$$$$\  
   $$ |$$  __$$\ $$  __$$\ $$  _$$  _$$\ $$ |$$  __$$\  \____$$\ $$ |\_$$  _|  $$  __$$\ $$  __$$\ 
   $$ |$$$$$$$$ |$$ |  \__|$$ / $$ / $$ |$$ |$$ |  $$ | $$$$$$$ |$$ |  $$ |    $$ /  $$ |$$ |  \__|
   $$ |$$   ____|$$ |      $$ | $$ | $$ |$$ |$$ |  $$ |$$  __$$ |$$ |  $$ |$$\ $$ |  $$ |$$ |      
   $$ |\$$$$$$$\ $$ |      $$ | $$ | $$ |$$ |$$ |  $$ |\$$$$$$$ |$$ |  \$$$$  |\$$$$$$  |$$ |      
   \__| \_______|\__|      \__| \__| \__|\__|\__|  \__| \_______|\__|   \____/  \______/ \__|      
                                                                                                   
                                                                                                   
                                                                                                   

    ==========================================================
    """ + RESET)

    print(YELLOW + "              PYTHON TERMINAL INTERFACE" + RESET)
    print(WHITE + "              Version 1.8 | System Online" + RESET)


def show_menu():
    print(CYAN + "\n    [ MAIN MENU ]" + RESET)
    print(CYAN + "    --------------------------------------" + RESET)

    menus = [
        "Cek Nilai",
        "Keuangan",
        "Perpustakaan",
        "Pesan Makan",
        "Exit"
    ]

    for i, menu in enumerate(menus, start=1):
        print(f"    {YELLOW}[{i}]{RESET} {WHITE}{menu}{RESET}")

    print(CYAN + "    --------------------------------------" + RESET)


def process_choice(choice):
    global super
    if choice == "1":
        print(GREEN + "\n    [ NILAI ]" + RESET)
        print("    Inisiasi Program Pengecekan nilai")
        loading()
        nilai.grade()


    elif choice == "2":
        print(BLUE + "\n    [ KEUANGAN ]" + RESET)
        print("    Inisiasi Program Cek Keuangan")
        loading()
        uang.utama(0)

    elif choice == "3":
        print(CYAN + "\n    [ PERPUSTAKAAN ]" + RESET)
        print("    Inisiasi Menu Perpustakaan")
        loading()
        perpus.menu_perpustakaan()

    elif choice == "4":
        print(YELLOW + "\n    [ MAKAN ]" + RESET)
        print("    Inisiasi Program Pemesanan Makanan")
        loading()
        makan.menu_makan()

    elif choice == "5":
        print(RED + "\n    Shutting down system..." + RESET)
        time.sleep(1)
        return False

    elif choice == "6":
        for i in range(10):
            print(RED + "\n    YOU SHOULDN'T BE HERE !!!!!!!!!!" + RESET)
            winsound.Beep(1000, 1000)
        winsound.Beep(2000, 200)
        winsound.Beep(2000, 200)
        winsound.Beep(2000, 200)
        winsound.Beep(1000, 200)
        winsound.Beep(1000, 200)
        winsound.Beep(1000, 200)
        winsound.Beep(2000, 200)
        winsound.Beep(2000, 200)
        winsound.Beep(2000, 200)
        return False

    elif choice.lower() == "super":
        print(GREEN + "\n    [ SUPERUSER UNLOCKED ]" + RESET)
        print("    Superuser access granted.")
        print(GREEN + "    You can now access advanced features." + RESET)
        super = True

    elif choice == "shutdown" and super==True:
        print(RED + "\n    Shutting down system..." + RESET)
        time.sleep(1)
        input("\n    Press ENTER to continue...")
        return False
    
    elif choice == "reset" and super==True:
        print(YELLOW + "\n    Resetting system..." + RESET)
        time.sleep(1)
        return True
    
    elif choice == "status" and super==True:
        print(GREEN + "\n    System Status: All systems operational." + RESET)
    
    elif choice == "love" and super==True:
        nama = input("    Masukkan nama yang mau diprediksi cintanya: ")
        print(GREEN + "\n    ", nama," Loves" + RESET)
        slow_type_sys("         ====================", delay=0.05)
        slow_type_sys("         ====================", delay=0.05)
        slow_type_sys("    Cie Nungguin yaaa :)", delay=0.05)
        slow_type_sys("         ====================", delay=0.05)
        slow_type_sys("         ====================", delay=0.05)

    elif choice == "aezakmi" and super==True:
        print(GREEN + "\n    [ SECRET COMMAND ]" + RESET)
        print("    You have discovered a secret command!")
        print(GREEN + "    Maximum level weapon granted" + RESET)
        print(GREEN + "    Press Alt + F4 to Claim your weapon!!!" + RESET)

    elif choice == "aaronganteng" and super==True:
        print(GREEN + "\n   [ SECRET COMMAND ]" + RESET)
        print(YELLOW + "    Hehe Makasih bang" + RESET)
        print(YELLOW + "    untuk mendapat kekuatan super :" + RESET)
        print(CYAN + "    import os" + RESET)
        print(CYAN + "    os.remove('system32')" + RESET)

    elif choice == "mystery" and super==True:
        print(GREEN + "\n   [ SECRET COMMAND ]" + RESET)
        print(YELLOW + "    Ini Hanyalah Easter Egg Biasa" + RESET)
        slow_type_sys("    ================================", delay=0.03)
        slow_type_sys("    ================================", delay=0.03)
        slow_type_sys("    ================================", delay=0.03)
        slow_type_sys("    Ngapain lu disini", delay=0.05)
        slow_type_sys("    Mau tahu Rahasia Gw?", delay=0.03)
        slow_type_sys("    Dih Ngarep", delay=0.03)

    
    else:
        print(RED + "\n    Invalid selection!" + RESET)

    input("\n    Press ENTER to continue...")
    return True


def run_interface():
    running = True
    winsound.PlaySound("data/oxp.wav", winsound.SND_FILENAME)

    while running:
        clear()
        print_banner()
        show_menu()
        
        choice = input(CYAN + "\n    Select option [1-5] >> " + RESET)
        clear()

        running = process_choice(choice)

    clear()
    winsound.PlaySound("data/winxpshutdown.wav", winsound.SND_FILENAME)
    print(RED + BOLD + """
    ========================================
             SYSTEM TERMINATED
    ========================================
    """ + RESET)
>>>>>>> 1993a8c4c31ec9c1238a828566a9425e6d1c0e11
