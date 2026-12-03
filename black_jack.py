import random
import math
import msvcrt
import os
import sys

def menu_belepes():
    print("\nKilépés a menübe...")
    if os.path.exists("menu.py"):
        os.system("python menu.py")
    else:
        print("A 'menu.py' fájl nem található, a program bezáródik.")
    sys.exit()


def kez_erteke(lapok):#a kez ertekenek kiszamolasa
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

kassza = 100000 # a jatekos penze
uj_kor = "igen"


while uj_kor == "igen":
    
    pakli = [
        '2♠', '3♠', '4♠', '5♠', '6♠', '7♠', '8♠', '9♠', '10♠', 'J♠', 'Q♠', 'K♠', 'A♠',
        '2♥', '3♥', '4♥', '5♥', '6♥', '7♥', '8♥', '9♥', '10♥', 'J♥', 'Q♥', 'K♥', 'A♥',
        '2♦', '3♦', '4♦', '5♦', '6♦', '7♦', '8♦', '9♦', '10♦', 'J♦', 'Q♦', 'K♦', 'A♦',
        '2♣', '3♣', '4♣', '5♣', '6♣', '7♣', '8♣', '9♣', '10♣', 'J♣', 'Q♣', 'K♣', 'A♣']
    
    random.shuffle(pakli)
    
    ember_kez = [pakli.pop(), pakli.pop()]
    ai_kez = [pakli.pop(), pakli.pop()]
    ujrakezd_penz=False


    print(ascii_art)
                                                                                                        
    print("\n--- ÚJ KÖR ---")
    print("jelenlegi pénze:",kassza)
    
    while kassza < 1000:#lehessen folytatni hogyha nincs pénz
        ujrakezd_penz=int(input("Újra akarja kezdeni?(Új pénzzel kezdés)"))
        if ujrakezd_penz:
            kassza==100000
        
    tet=int(input("Kérem a tét értékét."))
    
    while tet <= 0:#ne lehessen negatív számokat rakni
        tet=int(input("Kérem a tét értékét."))
  
        

        
    while tet > kassza:#ne lehessen téteket tenni amelyekre nincs pénz
        print("nincs elég pénze a tét feltételére!")
        tet=int(input("Kérem az új tét értékét."))

    print("Az osztó lapja:", ai_kez[0])
    print("A lapjaid:", ember_kez[0], ember_kez[1])
    print("A lapjaid értéke:", kez_erteke(ember_kez))

    valasztas = ""
    huzas=math.inf

    while valasztas != "Stand" and huzas > 0:
        valasztas = input("Hit vagy Stand vagy Double? ").strip().capitalize()
    
        if valasztas == "Hit":
            ember_kez += [pakli.pop()]
            osszeg = kez_erteke(ember_kez)
            huzas -=1
            print(f"Lapjaid: {ember_kez} (Összeg: {osszeg})")
            
            if osszeg > 21:
                print("Bust! Túllépted a 21-et.")
                valasztas = "Stand"
        elif valasztas == "Double":
            if tet*2<kassza:
                tet *= 2
                ember_kez += [pakli.pop()]
                osszeg = kez_erteke(ember_kez)
                print(f"Dupláztál! Új tét: {tet}")
                print(f"Lapjaid: {ember_kez} (Összeg: {osszeg})")
                huzas = 0
                if osszeg > 21:
                    valasztas="Stand"
            elif tet*2>kassza:
                print("nincs elég pénze!")
            huzas = 0
            
        elif valasztas == "Stand":
            print("Megálltál.")
            
        else:
            print("Érvénytelen válasz! Kérlek, hogy a 'Hit' vagy 'Stand' szavak egyikét írd be.")
            
    while kez_erteke(ai_kez) <= 16:#ai huzasa
        ai_kez += [pakli.pop()]
        
    ai_pont = kez_erteke(ai_kez)
    ember_pont = kez_erteke(ember_kez)

    print("Az osztó lapjai:", ai_kez, "Értékük:", ai_pont)

    if ember_pont > 21:#nyertes szamitasa
        print("Vesztettél! Túllépted a 21-et.")
        kassza-=tet
        print("jelenlegi pénzed",kassza)
    elif ai_pont > 21:
        print("Nyertél! Az osztó túllépte a 21-et.")
        print("Nyertél!")
        kassza+=2*tet
    elif ai_pont > ember_pont:
        print("Vesztettél!")
        kassza-=tet
        print("jelenlegi pénzed",kassza)
        
    elif ai_pont < ember_pont:
        print("Nyertél!")
        kassza+=2*tet
        print("jelenlegi pénzed",kassza)
    else:
        print("Döntetlen!") 
        print("jelenlegi pénzed",kassza) 
    uj_kor = input("\nSzeretnél új kört játszani? (igen/nem): ").strip().lower()
