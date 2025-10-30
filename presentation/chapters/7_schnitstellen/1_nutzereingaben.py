def greetmany():
    print("Gib Namen ein (eine leere Zeile beendet die Eingabe):")
    namen = []

    while True:
        name = input()
        if name == "":
            break
        namen.append(name)

    for vorname in namen:
        print("Hello " + vorname + "!")

def main():
    greetmany()

if __name__ == "__main__":
    main()
