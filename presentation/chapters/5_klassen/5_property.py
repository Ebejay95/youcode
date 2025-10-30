class Car:
    def __init__(self, brand, owner):
        self.brand = brand            # „öffentlich“ (Konvention)
        self.__owner = None           # „privat“ via Name-Mangling
        self.owner = owner            # geht durch Setter-Validierung

    # Property: Getter
    @property
    def owner(self):
        return self.__owner

    # Property: Setter (Validierung)
    @owner.setter
    def owner(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("owner must be a non-empty string")
        self.__owner = value.strip()

    def start_engine(self):
        print(f"{self.brand} of {self.owner}: WROOOOOMMM!")

# Demo
p = Car("Toyota", "Lukas")
print(p.owner)
p.start_engine()

p.owner = "Mira"          # Setter wird genutzt
print(p.owner)
p.start_engine()

# Zugriff auf das „private“ Feld ist möglich, aber unschön:
print(hasattr(p, "_Car__owner"))

# Ungültiger Wert -> Setter wirft Fehler
try:
    p.owner = "   "
except ValueError as e:
    print("ERR:", e)
