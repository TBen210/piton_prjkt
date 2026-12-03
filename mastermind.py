import random

titok = str(random.randint(1000, 9999))
proba = 1

print("Mastermind")
print("Találd ki a 4 jegyű számot!")

while proba <= 10:
    tipp = input("\nTipp: ")

    jo_helyen = 0
    jo_szam = 0

    i = 0
    while i < 4:
        if tipp[i] == titok[i]:
            jo_helyen = jo_helyen + 1
        elif tipp[i] in titok:
            jo_szam = jo_szam + 1

        i = i + 1

    if jo_helyen == 4:
        print("Gratulálok! Kitaláltad!")
        proba = 11
    else:
        print("Jó helyen:", jo_helyen)
        print("Jó szám, rossz helyen:", jo_szam)

    proba = proba + 1

print("\nA keresett szám:", titok)