# type()
x = 42
message = "test"
print(type(x))   # <class ‚int'>
print(type(message))

# int()
print(int(3.9))          # 3 (Abrunden Richtung 0)
print(int(True))         # 1
print(int(False))        # 0
print(int("17"))         # 17
# print(int("3.14"))     # ValueError! (nur ganze Ziffern erlaubt)
print(int(3.14))         # 3

# float()
print(float(5))          # 5.0
print(float("3.14"))     # 3.14
# Vorsicht bei Komma-Strings:
# float("3,14") -> ValueError (Punkt statt Komma nötig)

# str()
print(str(123))          # '123'
print(str(3.14))         # '3.14'
print(str(True))         # 'True'
print(str(None))         # 'None'

# bool()
print(bool(0), bool(1), bool(2))          # False True True
print(bool(""), bool(" "))                # False True   (Achtung!)
print(bool([]), bool([0]))                # False True
print(bool(None))                         # False
print(bool("False"))                      # True (!) nicht leerer String

# Zuweisung (Cast ≠ In-place-Änderung)
s = "42"
n = int(s)             # neuer int-Wert
print(s, type(s))      # '42' <class 'str'>
print(n, type(n))      # 42 <class 'int'>

# Praktische Mini-Beispiele
user_input = "10"
zahl = int(user_input)            # Eingabe als Zahl weiterverwenden
betrag = float("19.99")           # Kommazahl aus String
ok = bool(user_input.strip())     # True, wenn nicht-leer nach Trimmen
info = "Anzahl: " + str(zahl)     # Typ-Mix fürs Drucken
