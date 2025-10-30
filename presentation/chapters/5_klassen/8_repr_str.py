class Car:
    def __init__(self, brand, owner, odometer=0):
        self.brand = brand
        self.owner = owner
        self._odometer = odometer

    def __repr__(self):
        return f"Car(brand={self.brand!r}, owner={self.owner!r}, km={self._odometer})"

    def __str__(self):
        return f"{self.brand} of {self.owner} ({self._odometer} km)"

    @property
    def odometer(self):
        return self._odometer

    @odometer.setter
    def odometer(self, value):
        if value < self._odometer:
            raise ValueError("no rollback")
        self._odometer = value

c = Car("Toyota", "Lukas", 10_000)
print(repr(c))
print(str(c))
c.odometer = 12_345
print(c.odometer)
