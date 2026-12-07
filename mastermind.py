import random

print("""
███╗   ███╗ █████╗ ███████╗████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗██████╗
████╗ ████║██╔══██╗██╔════╝╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗
██╔████╔██║███████║███████╗   ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║██║  ██║
██║╚██╔╝██║██╔══██║╚════██║   ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██║  ██║
██║ ╚═╝ ██║██║  ██║███████║   ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝   ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝
""")

print("Találd ki a titkos 4 jegyű számot!")
print("12 próbálkozásod van.\n")

titok = str(random.randint(1000, 9999))

proba = 1
nyert = False

while proba <= 12 and nyert == False:

    tipp = input(f"{proba}. tipp: ")

    if len(tipp) == 4:

        jo_helyen = 0
        rossz_helyen = 0

        i = 0
        while i < 4:

            if tipp[i] == titok[i]:
                jo_helyen = jo_helyen + 1

            elif tipp[i] in titok:
                rossz_helyen = rossz_helyen + 1

            i = i + 1

        print("Jó helyen:", jo_helyen)
        print("Jó szám, rossz helyen:", rossz_helyen)

        if jo_helyen == 4:
            nyert = True
            print("\nGRATULÁLOK!")
            print("Kitaláltad a számot", proba, "próbálkozásból!")

    else:
        print("Pontosan 4 számjegyet adj meg!")

    proba = proba + 1

if nyert == False:
    print("\nVESZTETTÉL!")
    print("A helyes szám:", titok)