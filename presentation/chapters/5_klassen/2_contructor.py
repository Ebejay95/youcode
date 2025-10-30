class Car: # beipeil EmailClient
    def start_engine(self):
        print("WROOOOOMMM!")
    def honk(self):
        print("TROOOOT!")

toyota = Car()
toyota.start_engine()
toyota.honk()
toyota.owner ="Lukas"
print(toyota.owner)
bmw = Car()
print(bmw.owner)


class Car:
    def __init__(self, brand, owner):   # constructor
        self.brand = brand               # Instanzattribut
        self.owner = owner               # Instanzattribut

    def start_engine(self):              # Instanzmethode
        print(f"{self.brand} of {self.owner}: WROOOOOMMM!")

p = Car("Toyota", "Lukas")
p.start_engine()
print(p.owner)
