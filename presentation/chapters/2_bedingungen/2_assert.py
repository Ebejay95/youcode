x = 10
assert x > 0   # alles ok, nichts passiert
assert x < 5   # AssertionError, weil Bedingung falsch ist


x = -3
assert x >= 0, "x darf nicht negativ sein"
print("x ist gültig")


# wir brauchen try catch
# Beispiel 1: Assertion ohne Message abfangen
x = 10
try:
    assert x > 0          # ok
    assert x < 5          # löst AssertionError aus
except AssertionError as e:
    print("AssertionError abgefangen:", e)  # e ist leer, keine Message

# Beispiel 2: Assertion mit Message abfangen
x = -3
try:
    assert x >= 0, "x darf nicht negativ sein"
    print("x ist gültig")
except AssertionError as e:
    print("AssertionError abgefangen:", e)
