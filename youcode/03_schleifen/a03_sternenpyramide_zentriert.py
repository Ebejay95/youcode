# Schreibe eine Funktion, die eine mittig zentrierte Sternenpyramide mit ungerader Höhe n zurückgibt.
# Wenn n gerade ist oder kleiner als 1, soll ein Hinweis ausgelöst werden.
#
# Beispiele:
# n = 5
#   *
#  ***
# *****
#
# n = 3
#  *
# ***

def starpyramid(n: int) -> str:
    if n < 1 or n % 2 == 0:
        raise ValueError("n muss ungerade und größer als 0 sein.")

    lines = []
    max_width = n
    for stars in range(1, n + 1, 2):
        spaces = (max_width - stars) // 2
        lines.append(" " * spaces + "*" * stars)
    return "\n".join(lines)
