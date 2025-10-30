class Car:
    def __init__(self, brand, owner):
        self.brand = brand
        self.owner = owner

    def start_engine(self):            # Instanzmethode (braucht self)
        print(f"{self.brand} of {self.owner}: WROOOOOMMM!")

p = Car("Toyota", "Lukas")
p.start_engine()


class Car:
    def __init__(self, brand, owner):
        self.brand = brand
        self.owner = owner

    @classmethod
    def from_string(cls, s):           # alternativer Konstruktor
        brand, owner = s.split(":")
        return cls(brand.strip(), owner.strip())

# nutzt Car
c = Car.from_string("BMW : Mia")
print(type(c).__name__, c.brand, c.owner)

class Car:
    def __init__(self, brand, owner):
        self.brand = brand
        self.owner = owner

    @staticmethod
    def normalize_brand(name):
        return name.strip().title()

print(Car.normalize_brand("  tesla  "))


class Car:
    def __init__(self, brand, owner):
        self.brand = brand
        self.owner = owner

    def start_engine(self):
        print(f"{self.brand} of {self.owner}: WROOOOOMMM!")

    @classmethod
    def from_string(cls, s):
        brand, owner = s.split(":")
        return cls(brand.strip(), owner.strip())

    @staticmethod
    def normalize_brand(name):
        return name.strip().title()

class Taxi(Car):
    def __init__(self, brand, owner, license_no):
        super().__init__(brand, owner)
        self.license_no = license_no

    @classmethod
    def from_string(cls, s, license_no):
        brand, owner = s.split(":")
        return cls(brand.strip(), owner.strip(), license_no)

    @classmethod
    def from_plate(cls, plate):
        return cls("Toyota", "Taxi AG", license_no=plate)

    @staticmethod
    def fare(distance_km, base=3.5, per_km=2.2):
        return base + distance_km * per_km

# Demo
t1 = Taxi.from_plate("M-AB 1234")
print(type(t1).__name__, t1.brand, t1.owner, t1.license_no)
t1.start_engine()

t2 = Taxi.from_string("VW : Max Mustermann", "B-XY 9999")
print(type(t2).__name__, t2.brand, t2.owner, t2.license_no)
print(Taxi.fare(10))
print(Car.normalize_brand("  volkswagen  "))
