vorname = "Jonathan"
print("Hello " + vorname + "!")
vorname = "bert"
vorname = vorname.upper()
print("Hello " + vorname + "!")

# String-Basics: +, *, len(), Index [], mehrzeilige Strings

s1 = "Hallo"
s2 = "Welt"

print("Plus-Operator (+) – Konkatenation:")
print("s1 + ' ' + s2 =", s1 + " " + s2)        # "Hallo Welt"

print("\nStern-Operator (*) – Wiederholung:")
print("'ha' * 3 =", "ha" * 3)                  # "hahaha"

print("\nlen() – Länge des Strings:")
print("len('Hallo') =", len("Hallo"))          # 5

print("\nIndex [] – einzelnes Zeichen (0-basiert):")
print("s1[0] =", s1[0])                        # 'H'
print("s1[1] =", s1[1])                        # 'a'
print("s1[-1] =", s1[-1])                      # letztes Zeichen -> 'o'

print("\nMehrzeiliger String mit \"\"\" ... \"\"\":")
text = """Zeile 1
Zeile 2
Zeile 3"""
print("text =")
print(text)

print("len(text) =", len(text))                # inkl. Zeilenumbrüche
print("text[0] =", text[0])                    # erstes Zeichen von text
print("text[7] =", text[7])                    # irgendein Buchstabe in Zeile 2/3 (Demo)

print("\nKonkatenation mit Zahlen: str() benutzen (sonst TypeError):")
n = 42
print("Antwort: " + str(n))                    # "Antwort: 42"

print("\nHinweis: Strings sind unveränderlich (immutable):")
# s1[0] = 'X'  # würde TypeError auslösen
