class Fleet:
    def __init__(self):
        self.cars = []
    def add(self, car):
        self.cars.append(car)
    def start_all(self):
        for c in self.cars:
            c.start_engine()

class Car:
    def __init__(self, brand, owner):
        self.brand = brand
        self.owner = owner
    def start_engine(self):
        print(f"{self.brand} of {self.owner}: WROOOOOMMM!")

fl = Fleet()
fl.add(Car("Toyota", "Lukas"))
fl.add(Car("VW", "Kim"))
fl.start_all()
