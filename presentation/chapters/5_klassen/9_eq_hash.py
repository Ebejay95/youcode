class Car:
    def __init__(self, brand, owner, vin):
        self.brand = brand
        self.owner = owner
        self.vin = vin
    def __eq__(self, other):
        if not isinstance(other, Car): return NotImplemented
        return self.vin == other.vin
    def __hash__(self):
        return hash(self.vin)

c1 = Car("BMW", "Mia", "VIN123")
c2 = Car("BMW", "Noah", "VIN123")
c3 = Car("BMW", "Noah", "VIN999")
s = {c1, c2, c3}
print(len(s))
print(c1 == c2, c1 == c3)
