import math

x = -3.7
y = 8

print("math.fabs(-3.7):", math.fabs(x))        # absoluter Betrag (float)
print("math.ceil(-3.7):", math.ceil(x))        # aufrunden zur nächstgrößeren ganzen Zahl
print("math.floor(-3.7):", math.floor(x))      # abrunden zur nächstkleineren ganzen Zahl
print("math.trunc(-3.7):", math.trunc(x))      # ganzzahlig abschneiden (Richtung 0)

print("math.log2(8):", math.log2(y))           # Logarithmus zur Basis 2
print("math.log(8):", math.log(y))             # natürlicher Logarithmus (Basis e)
print("math.log(8, 10):", math.log(y, 10))     # Logarithmus zu frei wählbarer Basis

print("math.sqrt(9):", math.sqrt(9))           # Quadratwurzel
print("2 ** 3:", 2 ** 3, " | math.pow(2, 3):", math.pow(2, 3))
