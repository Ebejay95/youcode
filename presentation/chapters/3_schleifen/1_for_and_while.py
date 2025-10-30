print("Zählschleife von 0 bis 4:")
for i in range(5):
    print(i)


# while-Schleife: läuft solange eine Bedingung wahr ist
x = 0
print("While-Schleife mit Zählung:")

while x < 5:
    print("x =", x)
    x += 1  # sonst Endlosschleife!
    

# for mit range und Bedingung
print("Nur gerade Zahlen zwischen 0 und 10:")

for i in range(11):     # 0–10
    if i % 2 == 0:
        print(i)


print(list(range(2, 10, 2)))   # [2, 4, 6, 8]
