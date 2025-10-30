def say_hello():
    """Gibt eine Begrüßung zurück (keine Ausgabe)."""
    return "Hallo zusammen!"

print(say_hello())


def get_pi():
    """Liefert eine Konstante zurück."""
    return 3.14159

x = get_pi()

def show_sum(a, b):
    """Gibt die Summe als formatierten String zurück (keine Ausgabe)."""
    return f"{a} + {b} = {a + b}"

print(show_sum(3, 4))

def add(a: int, b: int) -> int:
    """Gibt die Summe zurück (keine Ausgabe)."""
    return a + b


def safe_div(a: float, b: float) -> float | None:
    """Teilt a durch b. Bei b==0: None zurück."""
    if b == 0:
        return None
    return a / b

print(safe_div(10, 2))  # 5.0
print(safe_div(3, 0))   # None

def compute(a, b, out: dict):
    """Schreibt sum in out und gibt out zurück."""
    out["sum"] = a + b
    return out

r = {}
r = compute(3, 4, r)
print(r["sum"])


def square_props(w, h):
    """Gibt Fläche und Umfang zurück."""
    area = w * h
    scope = 2 * (w + h)
    return area, scope  # Tuple !!!!

A, U = square_props(3, 5)
print(A, U)



# Flexible parameters + multiple outputs
def stats(*values, round_to=None, **meta):
    """
    *values  : collects any number of positional numeric inputs into a tuple
    round_to : optional int for rounding the mean
    **meta   : collects any number of named keyword options into a dict
    Returns  : (count, total, mean, meta) as a tuple
    """
    if not values:
        return 0, 0.0, None, meta  # no data: count, sum, mean, metadata

    count = len(values)           # number of inputs
    total = sum(values)           # sum of inputs
    mean = total / count          # arithmetic mean

    if round_to is not None:
        mean = round(mean, round_to)

    return count, total, mean, meta  # multiple return values via tuple


# Example usage
n, s, avg, info = stats(10, 20, 30, round_to=2, source="sensor-7", unit="ms")
print(n, s, avg, info)
# 3 60 20.0 {'source': 'sensor-7', 'unit': 'ms'}
