import os
import subprocess
import sys

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def start_game(filename):
    if not os.path.exists(filename):
        print(f"\nHiba: A(z) '{filename}' fájl nem található ebben a mappában!")
        input("Nyomj Entert a folytatáshoz...")
        return
    
    clear_screen()
    subprocess.run([sys.executable, filename])
    input("\nA játék véget ért. Nyomj Entert a menübe való visszatéréshez...")

def main():
    valasztas = ""

    while valasztas != "0":
        clear_screen()
        print("=============================================================\n")
        print('   ██ ██▀██ ▀██▀ ██▀██ ██ ██      ██▀██▀██ ██▀██ ███▄██ ██ ██')
        print('   ██ ██▄██  ██  ██▄   ██▄█▀      ██ ██ ██ ██▄   ██ ▀██ ██ ██')
        print('▄▄░▓█ █▓░█▓  █▓░ █▓░▄▄ █▓░█▓      █▓░█▓░█▓ █▓░▄▄ █▓░ █▓ █▓░█▓')
        print('▀▀▀▀▀ ▀▀ ▀▀  ▀▀  ▀▀▀▀▀ ▀▀ ▀▀      ▀▀    ▀▀ ▀▀▀▀▀ ▀▀  ▀▀ ▀▀▀▀▀\n')
        print("=============================================================")
        print("                         1. Blackjack"                        )
        print("                         2. Lóverseny"                        )
        print("                 3. Aknakereső (Minesweeper)"                 )
        print("                 4.Mastermind(Számkitalálós)                 ")
        print("                        0. Kilépés"                           )
        print("=============================================================")

        valasztas = input("Válassz egy játékot (0-4): ").strip()

        if valasztas == "1":
            start_game("black_jack.py")
        elif valasztas == "2":
            start_game("lo_verseny.py")
        elif valasztas == "3":
            start_game("minesweeper.py")
        elif valasztas == "4":
            start_game("mastermind.py")
        elif valasztas == "0":
            print("Viszlát!")
        else:
            print("\nÉrvénytelen választás! Kérlek 0 és 3 között válassz.")
            input("Nyomj Entert a folytatáshoz...")

if __name__ == "__main__":
    main()


