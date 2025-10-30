# "Schlechter" Stil: lange elif-Ketten, schwer wartbar/fehleranfällig

op = "mul"
a, b = 6, 7

if op == "add":
    print("Ergebnis:", a + b)
elif op == "sub":
    print("Ergebnis:", a - b)
elif op == "mul":
    print("Ergebnis:", a * b)
elif op == "div":
    if b == 0:
        print("Fehler: Division durch 0")
    else:
        print("Ergebnis:", a / b)
elif op == "pow":
    print("Ergebnis:", a ** b)
elif op == "mod":
    if b == 0:
        print("Fehler: Modulo durch 0")
    else:
        print("Ergebnis:", a % b)
elif op == "abs_a":
    print("Ergebnis:", abs(a))
elif op == "abs_b":
    print("Ergebnis:", abs(b))
else:
    print("Unbekannter Operator:", op)



op = "mul"
a, b = 6, 7

match op:
    case "add":
        print("Ergebnis:", a + b)
    case "sub":
        print("Ergebnis:", a - b)
    case "mul":
        print("Ergebnis:", a * b)
    case "div":
        if b == 0:
            print("Fehler: Division durch 0")
        else:
            print("Ergebnis:", a / b)
    case "pow":
        print("Ergebnis:", a ** b)
    case "mod":
        if b == 0:
            print("Fehler: Modulo durch 0")
        else:
            print("Ergebnis:", a % b)
    case _:
        print("Unbekannter Operator:", op)




# Kommando ist ein Tupel: (operation, a, b)
cmd = ("div", 10, 0)

match cmd:
    case ("add", a, b):
        print("Ergebnis:", a + b)

    case ("sub", a, b):
        print("Ergebnis:", a - b)

    case ("mul" | "times", a, b):         # mehrere Literale in einem Fall
        print("Ergebnis:", a * b)

    case ("div", a, b) if b != 0:         # Guard-Bedingung (nur wenn b != 0)
        print("Ergebnis:", a / b)

    case ("div", _, 0):                   # spezieller Fehlerfall
        print("Fehler: Division durch 0")

    case ("pow", a, b):
        print("Ergebnis:", a ** b)

    case ("mod", a, b) if b != 0:
        print("Ergebnis:", a % b)

    case ("mod", _, 0):
        print("Fehler: Modulo durch 0")

    case _:
        print("Unbekanntes Kommando:", cmd)
