import random
import math
import msvcrt
import os
import sys

# Enable ANSI colors in Windows CMD
os.system("")

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"


def menu_belepes():
    print(f"\n\n{YELLOW}Kilépés a menübe...{RESET}")
    if os.path.exists("menu.py"):
        os.system("python menu.py")
    else:
        print(f"{RED}A 'menu.py' fájl nem található, a program bezáródik.{RESET}")
    sys.exit()


def q_input(prompt=""):
    """Custom input that immediately exits to menu.py if 'q' or 'Q' is pressed."""
    print(prompt, end="", flush=True)
    chars = []
    while True:
        ch = msvcrt.getwch()

        # If 'q' or 'Q' is pressed at ANY time, exit to menu immediately
        if ch.lower() == "q":
            menu_belepes()

        # Enter key (finishes input)
        elif ch in ("\r", "\n"):
            print()
            return "".join(chars)

        # Backspace key (deletes last typed character)
        elif ch == "\x08":
            if chars:
                chars.pop()
                print("\b \b", end="", flush=True)

        # Ctrl+C (allows normal keyboard interrupt)
        elif ch == "\x03":
            raise KeyboardInterrupt

        # Ignore special keys (like arrow keys)
        elif ch in ("\x00", "\xe0"):
            msvcrt.getwch()

        # Normal character
        else:
            chars.append(ch)
            print(ch, end="", flush=True)


def kez_erteke(lapok):  # a kez ertekenek kiszamolasa
    ertekek = {
        '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, '10': 10,
        'J': 10, 'Q': 10, 'K': 10, 'A': 11
    }

    osszeg = 0
    aszok = 0

    for lap in lapok:
        jel = lap[:-1]
        osszeg += ertekek[jel]
        if jel == 'A':
            aszok += 1

    while osszeg > 21 and aszok > 0:
        osszeg -= 10
        aszok -= 1

    return osszeg


ascii_art = """░               ████████   ░██            ░███      ░██████  ░██     ░██        ░█████    ░███      ░██████  ░██     ░██ 
░               ██    ░██  ░██           ░██░██    ░██   ░██ ░██    ░██           ░██    ░██░██    ░██   ░██ ░██    ░██  
░               ██    ░██  ░██          ░██  ░██  ░██        ░██   ░██            ░██   ░██  ░██  ░██        ░██   ░██   
░               ████████   ░██         ░█████████ ░██        ░███████             ░██  ░█████████ ░██        ░███████    
░               ██     ░██ ░██         ░██    ░██ ░██        ░██   ░██      ░██   ░██  ░██    ░██ ░██        ░██   ░██   
                ██     ░██ ░██         ░██    ░██  ░██   ░██ ░██    ░██     ░██   ░██  ░██    ░██  ░██   ░██ ░██    ░██  
░               █████████  ░██████████ ░██    ░██   ░██████  ░██     ░██     ░██████   ░██    ░██   ░██████  ░██     ░██ """

kassza = 100000  # a jatekos penze
uj_kor = "igen"

print(f"{CYAN}{BOLD}{ascii_art}{RESET}")
print(f"{MAGENTA}(Nyomj meg bármikor egy '{BOLD}q{RESET}{MAGENTA}' betűt a menübe való visszalépéshez!){RESET}")

while uj_kor == "igen":

    pakli = [
        '2♠', '3♠', '4♠', '5♠', '6♠', '7♠', '8♠', '9♠', '10♠', 'J♠', 'Q♠', 'K♠', 'A♠',
        '2♥', '3♥', '4♥', '5♥', '6♥', '7♥', '8♥', '9♥', '10♥', 'J♥', 'Q♥', 'K♥', 'A♥',
        '2♦', '3♦', '4♦', '5♦', '6♦', '7♦', '8♦', '9♦', '10♦', 'J♦', 'Q♦', 'K♦', 'A♦',
        '2♣', '3♣', '4♣', '5♣', '6♣', '7♣', '8♣', '9♣', '10♣', 'J♣', 'Q♣', 'K♣', 'A♣'
    ]

    random.shuffle(pakli)

    ember_kez = [pakli.pop(), pakli.pop()]
    ai_kez = [pakli.pop(), pakli.pop()]

    print(f"{BOLD}{GREEN}\n--- ÚJ KÖR ---{RESET}")
    print(f"{CYAN}{'_' * 14}{RESET}")
    print(f"{GREEN}Jelenlegi pénze:{RESET} {BOLD}{YELLOW}{kassza}{RESET}")

    while kassza < 1000:  # lehessen folytatni hogyha nincs pénz
        valasz = q_input(f"{YELLOW}Nincs elég pénzed! Újra akarja kezdeni új pénzzel? (igen/nem): {RESET}").strip().lower()
        if valasz == "igen":
            kassza += 100000
            print("Jelenlegi pénze:",kassza)
        elif valasz == "nem":
            menu_belepes()

    tet = 0
    ervenyes_tet = False
    while not ervenyes_tet:
        try:
            tet = int(q_input(f"{CYAN}Kérem a tét értékét: {RESET}"))
            if tet <= 0:
                print(f"{YELLOW}Pozitív számot adj meg!{RESET}")
            elif tet > kassza:
                print(f"{RED}Nincs elég pénze a tét feltételére!{RESET}")
            else:
                ervenyes_tet = True
        except ValueError:
            print(f"{RED}Kérlek számot adj meg!{RESET}")

    print(f"{RED}Az osztó lapja:{RESET} {BOLD}{ai_kez[0]}{RESET}")
    print(f"{GREEN}A lapjaid:{RESET} {BOLD}{ember_kez[0]} {ember_kez[1]}{RESET}")
    print(f"{GREEN}A lapjaid értéke:{RESET} {BOLD}{YELLOW}{kez_erteke(ember_kez)}{RESET}")

    valasztas = ""
    huzas = math.inf

    while valasztas != "Stand" and huzas > 0:
        valasztas = q_input(f"{YELLOW}Hit{RESET} vagy {GREEN}Stand{RESET} vagy {BLUE}Double{RESET}? ").strip().capitalize()

        if valasztas == "Hit":
            ember_kez += [pakli.pop()]
            osszeg = kez_erteke(ember_kez)
            huzas -= 1
            print(f"{GREEN}Lapjaid:{RESET} {ember_kez} {YELLOW}(Összeg: {osszeg}){RESET}")

            if osszeg > 21:
                print(f"{BOLD}{RED}Bust! Túllépted a 21-et.{RESET}")
                valasztas = "Stand"

        elif valasztas == "Double":
            if len(ember_kez) != 2:
                print(f"{RED}Csak az első két lapnál duplázhatsz!{RESET}")
            elif tet * 2 <= kassza:
                tet *= 2
                ember_kez += [pakli.pop()]
                osszeg = kez_erteke(ember_kez)
                print(f"{BLUE}Dupláztál! Új tét: {BOLD}{YELLOW}{tet}{RESET}")
                print(f"{GREEN}Lapjaid:{RESET} {ember_kez} {YELLOW}(Összeg: {osszeg}){RESET}")
                huzas = 0
                if osszeg > 21:
                    valasztas = "Stand"
            else:
                print(f"{RED}Nincs elég pénzed a duplázáshoz! Válassz mást (Hit vagy Stand).{RESET}")

        elif valasztas == "Stand":
            print(f"{CYAN}Megálltál.{RESET}")

        else:
            print(f"{RED}Érvénytelen válasz! Kérlek, hogy a 'Hit', 'Stand' vagy 'Double' szavak egyikét írd be.{RESET}")

    while kez_erteke(ai_kez) <= 16:  # ai huzasa
        ai_kez += [pakli.pop()]

    ai_pont = kez_erteke(ai_kez)
    ember_pont = kez_erteke(ember_kez)

    print(f"{RED}Az osztó lapjai:{RESET} {ai_kez} {YELLOW}Értékük: {ai_pont}{RESET}")

    if ember_pont > 21:  # nyertes szamitasa
        print(f"{BOLD}{RED}Vesztettél! Túllépted a 21-et.{RESET}")
        kassza -= tet
        print(f"{YELLOW}Jelenlegi pénzed:{RESET} {BOLD}{kassza}{RESET}")
    elif ai_pont > 21:
        print(f"{BOLD}{GREEN}Nyertél! Az osztó túllépte a 21-et.{RESET}")
        kassza += tet
        print(f"{YELLOW}Jelenlegi pénzed:{RESET} {BOLD}{kassza}{RESET}")
    elif ai_pont > ember_pont:
        print(f"{BOLD}{RED}Vesztettél!{RESET}")
        kassza -= tet
        print(f"{YELLOW}Jelenlegi pénzed:{RESET} {BOLD}{kassza}{RESET}")
    elif ai_pont < ember_pont:
        print(f"{BOLD}{GREEN}Nyertél!{RESET}")
        kassza += tet
        print(f"{YELLOW}Jelenlegi pénzed:{RESET} {BOLD}{kassza}{RESET}")
    else:
        print(f"{BOLD}{MAGENTA}Döntetlen!{RESET}")
        print(f"{YELLOW}Jelenlegi pénzed:{RESET} {BOLD}{kassza}{RESET}")

    uj_kor = q_input(f"\n{CYAN}Szeretnél új kört játszani? ({GREEN}igen{CYAN}/{RED}nem{CYAN}): {RESET}").strip().lower()
