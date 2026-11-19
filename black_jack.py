import random

def kez_erteke(lapok):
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

kassza = 1000000 # a jatekos penze
uj_kor = "igen"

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
    
    print("\n--- ÚJ KÖR ---")
    print("Az osztó lapja:", ai_kez[0])
    print("A lapjaid:", ember_kez[0], ember_kez[1])
    print("A lapjaid értéke:", kez_erteke(ember_kez))

    valasztas = ""

    while valasztas != "Stand":
        valasztas = input("Hit vagy Stand? ").strip().capitalize()
        if valasztas == "Hit":
            ember_kez += [pakli.pop()]
            osszeg = kez_erteke(ember_kez)
            print(f"Lapjaid: {ember_kez} (Összeg: {osszeg})")
            
            if osszeg > 21:
                print("Bust! Túllépted a 21-et.")
                valasztas = "Stand"
                
        elif valasztas == "Stand":
            print("Megálltál.")
            
        else:
            print("Érvénytelen válasz! Kérlek, hogy a 'Hit' vagy 'Stand' szavak egyikét írd be.")
            
    while kez_erteke(ai_kez) <= 16:
        ai_kez += [pakli.pop()]
        
    ai_pont = kez_erteke(ai_kez)
    ember_pont = kez_erteke(ember_kez)

    print("Az osztó lapjai:", ai_kez, "Értékük:", ai_pont)

    if ember_pont > 21:
        print("Vesztettél! Túllépted a 21-et.")
    elif ai_pont > 21:
        print("Nyertél! Az osztó túllépte a 21-et.")
    elif ai_pont > ember_pont:
        print("Vesztettél!")
    elif ai_pont < ember_pont:
        print("Nyertél!")
    else:
        print("Döntetlen!")

    uj_kor = input("\nSzeretnél új kört játszani? (igen/nem): ").strip().lower()