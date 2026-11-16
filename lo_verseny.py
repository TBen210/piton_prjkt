import random

tipp = int(input("Melyik lóra fogadsz? (1-5): "))

lo1 = 0
lo2 = 0
lo3 = 0
lo4 = 0
lo5 = 0

while lo1 < 20 and lo2 < 20 and lo3 < 20 and lo4 < 20 and lo5 < 20:
    lo1 = lo1 + random.randint(1, 4)
    lo2 = lo2 + random.randint(1, 4)
    lo3 = lo3 + random.randint(1, 4)
    lo4 = lo4 + random.randint(1, 4)
    lo5 = lo5 + random.randint(1, 4)

    print("\n1. ló:", lo1)
    print("2. ló:", lo2)
    print("3. ló:", lo3)
    print("4. ló:", lo4)
    print("5. ló:", lo5)

if lo1 >= 20:
    gyoztes = 1
elif lo2 >= 20:
    gyoztes = 2
elif lo3 >= 20:
    gyoztes = 3
elif lo4 >= 20:
    gyoztes = 4
else:
    gyoztes = 5

print("1. ló:", "*" * lo1)
print("2. ló:", "*" * lo2)
print("3. ló:", "*" * lo3)
print("4. ló:", "*" * lo4)
print("5. ló:", "*" * lo5)

print("\nA győztes ló:", gyoztes)

if tipp == gyoztes:
    print("Gratulálok, eltaláltad!")
else:
    print("Sajnos nem nyertél.")