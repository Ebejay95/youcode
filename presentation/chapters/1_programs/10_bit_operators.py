# Bitweise Operatoren (&, |) und Zuweisungsoperatoren (*=, /=, %=)

# a = 13  -> binär: 0b1101
# b = 10  -> binär: 0b1010
a = 13
b = 10

print("a =", a, "binär:", bin(a))
print("b =", b, "binär:", bin(b))

# Bitweises UND: 1 nur, wenn beide Bits 1 sind
c_and = a & b      # 0b1101 & 0b1010 = 0b1000 (8)
print("a & b =", c_and, "binär:", bin(c_and))

# Bitweises ODER: 1, wenn mindestens ein Bit 1 ist
c_or = a | b       # 0b1101 | 0b1010 = 0b1111 (15)
print("a | b =", c_or, "binär:", bin(c_or))

print("------------------------------")

# Zuweisungsoperatoren: direktes Zurückschreiben in dieselbe Variable
x = 5
print("Start x =", x)

x *= 2      # x = x * 2
print("Nach *= 2:", x)

x /= 4      # x = x / 4  -> Achtung: ergibt immer float!
print("Nach /= 4:", x)

x %= 3      # x = x % 3  -> Rest der Division
print("Nach %= 3:", x)

print("------------------------------")

# Bonus: *= funktioniert auch mit Strings (Wiederholung)
s = "ha"
s *= 3      # "ha" * 3 -> "hahaha"
print("String *= 3:", s)

# Hinweis:
# & und | sind BITWEISE Operatoren auf Integers (Masken/Flags).
# Für logische Ausdrücke nimm and / or (Short-Circuit), nicht & / |.
