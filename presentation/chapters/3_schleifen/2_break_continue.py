# Durchläuft Zahlen von 0 bis 9
# stoppt aber, sobald 5 erreicht ist

print("Beispiel mit break:")

for i in range(10):
    if i == 5:
        print("Abbruch bei:", i)
        break
    print("i =", i)


# überspringt die Zahl 5
print("Beispiel mit continue:")

for i in range(10):
    if i == 5:
        print("Überspringe:", i)
        continue
    print("i =", i)


# Endlosschleife mit Abbruch durch break
# simuliert do/while-Verhalten

print("Eingabe-Schleife (Abbruch mit 'stop'):")

while True:
    eingabe = input("Text eingeben: ")
    if eingabe == "stop":
        print("Schleife beendet.")
        break
    print("Du hast eingegeben:", eingabe)




# else läuft nur, wenn Schleife NICHT mit break endet

print("Beispiel mit else in Schleifen:")

for i in range(5):
    print("i =", i)
else:
    print("Schleife normal beendet (kein break)")

print("------")

for i in range(5):
    if i == 3:
        print("Abbruch bei:", i)
        break
    print("i =", i)
else:
    print("Dieser else-Block wird nicht ausgeführt")


print("Multiplikationstabelle:")

for i in range(1, 4):          # äußere Schleife
    for j in range(1, 4):      # innere Schleife
        print(i, "*", j, "=", i * j)
    print("---")



print("Multiplikationstabelle:")

for i in range(1, 4):          # äußere Schleife
    for j in range(1, 4):      # innere Schleife
        print(i, "*", j, "=", i * j)
    print("---")
