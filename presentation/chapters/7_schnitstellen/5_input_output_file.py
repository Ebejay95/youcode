# Berechnet zeilenweise die Mehrwertsteuer aus einer Eingabedatei
# und schreibt "Netto;MwSt;Brutto" in eine Ausgabedatei.
# Nutzung: python mwst.py <eingabe.txt> <ausgabe.txt> [satz]

from decimal import Decimal, ROUND_HALF_UP
import sys

def parse_price(s: str) -> Decimal:
    # Whitespace entfernen und Komma in Punkt wandeln, damit Decimal es versteht
    s = s.strip().replace(",", ".")
    # Leere Zeilen abfangen
    if not s:
        raise ValueError("leer")
    # String als Dezimalzahl interpretieren (exakt, keine Float-Fehler)
    return Decimal(s)

def fmt_eu(d: Decimal) -> str:
    # Auf 2 Nachkommastellen runden, kaufmännisch (0.5 -> aufrunden)
    q = d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    # Mit zwei Nachkommastellen formatieren und Punkt -> Komma für EU-Format
    return f"{q:.2f}".replace(".", ",")

def main():
    # Mindestens Eingabe- und Ausgabedatei erforderlich
    if len(sys.argv) < 3:
        print("Nutzung: python mwst.py <eingabe.txt> <ausgabe.txt> [satz]")
        sys.exit(1)

    # Pfade aus den Argumenten lesen
    inp, outp = sys.argv[1], sys.argv[2]
    # Optionaler Steuersatz in Prozent, Default 19
    rate = Decimal(sys.argv[3]) if len(sys.argv) >= 4 else Decimal("19")
    # Prozent in Faktor umrechnen, z. B. 19 -> 0.19
    rate = rate / Decimal(100)

    lines_out = []  # Gesammelte Ergebniszeilen

    # Eingabedatei zeilenweise lesen
    with open(inp, "r", encoding="utf-8") as f:
        for idx, raw in enumerate(f, 1):
            line = raw.strip()  # Zeilenumbruch entfernen
            try:
                # Netto-Preis parsen
                net = parse_price(line)
                # Steuer und Brutto berechnen
                tax = (net * rate)
                brutto = net + tax
                # Als "Netto;MwSt;Brutto" im EU-Format anfügen
                lines_out.append(f"{fmt_eu(net)};{fmt_eu(tax)};{fmt_eu(brutto)}")
            except Exception as e:
                # Fehlerhafte Zeilen markieren, inklusive Zeilennummer
                lines_out.append(f"ZEILE {idx};FEHLER;{str(e)}")

    # Ausgabedatei schreiben, erste Zeile ist Header
    with open(outp, "w", encoding="utf-8", newline="") as f:
        f.write("Netto;MwSt;Brutto\n")
        f.write("\n".join(lines_out))

if __name__ == "__main__":
    main()
