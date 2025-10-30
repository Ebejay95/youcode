# file: args_demo.py
import sys

args = sys.argv[1:]

if not args:
    print("Keine Argumente übergeben.")
    sys.exit(0)

cmd = args[0]

if cmd == "hi":
    print("Hallo, Benutzer.")
elif cmd == "bye":
    print("Tschüss.")
elif cmd == "add":
    if len(args) < 3:
        print("Fehlende Argumente: add <a> <b>")
    else:
        try:
            print(int(args[1]) + int(args[2]))
        except ValueError:
            print("Ungültige Zahlen.")
else:
    print(f"Unbekanntes Argument: {cmd}")

