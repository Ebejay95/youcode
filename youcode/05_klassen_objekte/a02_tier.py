# Schreibe die Basisklasse Animal(name, age) mit sound() -> "..."
# sowie die abgeleiteten Klassen Dog und Cat, die sound() überschreiben.
# Implementiere außerdem eine Funktion, die je nach species ("hund"/"katze", case-insensitiv)
# ein Objekt erstellt und "Name(Alter): <geraeusch>" zurückgibt; sonst ValueError.
class Animal:
    # TODO: Konstruktor speichern name, age; sound() gibt "..." zurück
    pass

class Dog(Animal):
    # TODO: sound() -> "wuff"
    pass

class Cat(Animal):
    # TODO: sound() -> "miau"
    pass

def animal_speaks(species: str, name: str, age: int) -> str:
    # TODO: species auswerten, Objekt erstellen, formatierten String zurückgeben
    raise NotImplementedError
