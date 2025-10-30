class Car:
    wheels = 4                           # Klassenattribut (geteilt)
    def __init__(self, brand, owner):
        self.brand = brand
        self.owner = owner

a = Car("BMW", "Mia")
b = Car("Audi", "Noah")
print(Car.wheels)
print(a.wheels, b.wheels)
Car.wheels = 3
print(Car.wheels)
print(a.wheels, b.wheels)
a.wheels = 6                             # überschreibt nur a (Instanzschatten)
print(a.wheels, b.wheels, Car.wheels)
