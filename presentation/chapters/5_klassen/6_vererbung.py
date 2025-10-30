class Car():
    def start_engine(self):
        print("WROOOOOMMM!")
    def honk(self):
        print("TROOOOT!")

class Taxi(Car):
    def honk(self):
        print("La Cucaracha!")

opel = Taxi()
audi = Car()
opel.start_engine()
opel.honk()
audi.start_engine()
audi.honk()


class Car:
    def __init__(self, brand):
        self.brand = brand
        print("Car init:", brand)

class Taxi(Car):
    def __init__(self, brand, license_no):
        super().__init__(brand) # auskommentieren zum test
        self.license_no = license_no
        print("Taxi init:", license_no)

t = Taxi("Opel", "M-AB 1234")
print(t.brand, t.license_no)
