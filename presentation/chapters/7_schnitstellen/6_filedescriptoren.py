import os

# Schreiben
fd = os.open("datei.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
try:
    print(f"{fd} der fd der datei")
    text = "Hallo, das ist ein Low-Level-Write-Beispiel!\n"
    n = os.write(fd, text.encode("utf-8"))
    print(f"{n} Bytes geschrieben")
finally:
    os.close(fd)

# Lesen
fd = os.open("datei.txt", os.O_RDONLY)
try:
    content = os.read(fd, 1024)
    print("Gelesen:", content.decode("utf-8"))
finally:
    os.close(fd)
