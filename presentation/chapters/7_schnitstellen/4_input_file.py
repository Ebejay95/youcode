with open("file.txt", "r") as f:
    data = f.read()

f = open("file.txt", "r")
try:
    data = f.read()
finally:
    f.close()





import sys

if len(sys.argv) != 2:
    print("Nutzung: python read_file_arg.py <datei>")
    sys.exit(1)

path = sys.argv[1]
try:
    with open(path, "r", encoding="utf-8") as f:
        print(f.read(), end="")
except FileNotFoundError:
    print(f"Datei nicht gefuanden: {path}")
