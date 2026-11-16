import random

pakli = [
    '2♠', '3♠', '4♠', '5♠', '6♠', '7♠', '8♠', '9♠', '10♠', 'J♠', 'Q♠', 'K♠', 'A♠',
    '2♥', '3♥', '4♥', '5♥', '6♥', '7♥', '8♥', '9♥', '10♥', 'J♥', 'Q♥', 'K♥', 'A♥',
    '2♦', '3♦', '4♦', '5♦', '6♦', '7♦', '8♦', '9♦', '10♦', 'J♦', 'Q♦', 'K♦', 'A♦',
    '2♣', '3♣', '4♣', '5♣', '6♣', '7♣', '8♣', '9♣', '10♣', 'J♣', 'Q♣', 'K♣', 'A♣'
]

kassza = 1000000 # a jatekos penze
feltett_tet = 0
ai_kez = []
ember_kez = []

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

random.shuffle(pakli)

ember_kez = [pakli.pop(), pakli.pop()]
ai_kez = [pakli.pop(), pakli.pop()]

print(ember_kez)
print(ai_kez)
