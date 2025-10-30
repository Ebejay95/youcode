# -*- coding: utf-8 -*-
import time

SEARCH_DELAY = 1

# A->Z sortiert
students = [
    ("Albers", "Mara"), ("Bauer", "Jonas"), ("Becker", "Lena"),
    ("Fischer", "Noah"), ("Hartmann", "Mila"), ("Keller", "Elias"),
    ("Meyer", "Emma"), ("Müller", "Luca"), ("Schmidt", "Lea"),
    ("Schneider", "Paul"), ("Wagner", "Ida"), ("Weber", "Finn"),
    ("Zimmermann", "Sofia"),
]

approvals = {k: None for k in students}

def print_table():
    print("\nAKTUELLE LISTE")
    print("-" * 56)
    print(f"{'#':>2}  {'Nachname':<15} {'Vorname':<12} {'Zustimmung':<12}")
    print("-" * 56)
    for i, (n, v) in enumerate(students, 1):
        status = approvals[(n, v)] or "-"
        print(f"{i:>2}  {n:<15} {v:<12} {status:<12}")
    print("-" * 56)

def normalize(s: str) -> str:
    return " ".join(s.strip().lower().replace(",", " ").split())

def matches(query: str, n: str, v: str) -> bool:
    full = f"{n} {v}".lower()
    q = normalize(query)
    return q == full or q == n.lower() or q in full

def yes_no(msg: str) -> bool:
    while True:
        a = input(f"{msg} [j/n]: ").strip().lower()
        if a in ("j", "n"):
            return a == "j"
        print("Bitte 'j' oder 'n' eingeben.")

def main():
    while True:
        print_table()
        q = input("Name eingeben (Nachname, Vorname | Enter=Ende): ").strip()
        if not q:
            print("Ende.")
            break

        # lineare Suche A->Z
        # print("Suche gestartet")
        # found = None
        # for n, v in students:
        #    print(f"Prüfe: {n}, {v}")
        #    time.sleep(SEARCH_DELAY)
        #    if matches(q, n, v):
        #        found = (n, v)
        #        print(f"Treffer: {n}, {v}")
        #        break

        print("Suche gestartet")
        _q = normalize(q)
        parts = [p for p in _q.replace(",", " ").split() if p]
        last = parts[0] if parts else ""
        if not last:
            print("Kein Eintrag gefunden.")
            continue

        target = last.lower()
        lo, hi = 0, len(students)
        found = None
        while lo < hi:
            mid = (lo + hi) // 2
            n_mid, v_mid = students[mid]
            print(f"Prüfe: {n_mid}, {v_mid}")
            time.sleep(SEARCH_DELAY)

            # Sofort beenden, wenn die Eingabe exakt passt
            if matches(q, n_mid, v_mid):
                found = (n_mid, v_mid)
                print(f"Treffer: {n_mid}, {v_mid}")
                break

            # Sonst normal nach Nachname binär weiter
            if n_mid.lower() < target:
                lo = mid + 1
            elif n_mid.lower() > target:
                hi = mid
            else:
                # gleicher Nachname, aber anderer Vorname -> suche links weiter
                hi = mid

        # Falls im Loop nichts Exaktes gefunden wurde: Block linear prüfen
        if not found:
            i = lo
            while i < len(students) and students[i][0].lower() == target:
                n_i, v_i = students[i]
                if matches(q, n_i, v_i):
                    found = (n_i, v_i)
                    print(f"Treffer: {n_i}, {v_i}")
                    break
                i += 1

        if not found:
            print("Kein Eintrag gefunden.")
            continue

        n, v = found
        cur = approvals[(n, v)] or "-"
        print(f"Gefunden: {n}, {v} (aktuell: {cur})")

        if not yes_no("Ist das die richtige Person?"):
            print("Abgebrochen. Nächste Eingabe.")
            continue

        approvals[(n, v)] = "ja"
        print(f"Gesetzt: {n}, {v} -> ja")

if __name__ == "__main__":
    main()
