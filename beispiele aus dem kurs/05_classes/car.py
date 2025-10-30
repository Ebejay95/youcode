class Car:
    # was macht ein Auto aus? Attribute?
    wheels = 4
    def __init__(self, brand, color):
        self._brand = brand
        self._color = color

    # getters
    @property
    def get_brand(self):
        return self._brand
    @property
    def get_color(self):
        return self._color

    # vergleichbarkeit
    def __str__(self):
        return f"{self._brand} ({self._color}):"
    def __eq__(self, other):
        if not isinstance(other, Car):
            return NotImplementedError
        return self._brand == other._brand and self._color == other._color

    # setters
    def set_brand(self, value):
        self._brand = value
    def set_color(self, value):
        self._color = value

    # was kann es tun? Methonden allgemein
    def drive(self):
        print("BRÖÖÖÖM")

    def start_engine(self):
        print(f"{self._brand} ({self._color}):")
        print("BRRUMMM")

    def honk(self):
        print(f"{self._brand} ({self._color}):")
        print("TRÖÖÖÖT")

class Taxi(Car):
    def __init__(self, brand, color):
        super().__init__(brand, color)
        self._taxometer_value = 0

    @property
    def get_taxo(self):
        return self._taxometer_value

    def __str__(self):
        return f"{self._brand} ({self._color}):"
    # setters
    def set_taxo(self, value):
        self._taxometer_value = value

    def drive(self):
        print("BRÖÖÖÖM")
        self._taxometer_value = self._taxometer_value + 1

class Fleet:
    def __init__(self):
        self._taxis = []

    def add(self, new_car : Taxi):
        self._taxis.append(new_car)
    def show(self):
        print(self._taxis)

# Objekt         # Klasse
# mein_auto       =     Car("Toyota", "silber")

# mein_auto.start_engine()
# # print(type(toyota.start_engine))
# # print(type(toyota))
# mein_auto.honk()
# print(mein_auto.wheels)
# mein_auto.wheels = 3
# print(mein_auto.wheels)
# mein_auto.set_color("beige")
# print(mein_auto.get_brand)
# mein_auto.honk()

# # toyota.color = "rot"
# # print(toyota.color)
# papas_auto = Car("BMW", "schwarz")
# papas_auto.start_engine()
# print(papas_auto.wheels)

jacomos_taxe = Taxi("Benz", "grün")
brunos_taxe = Taxi("Benz", "grün")
print(jacomos_taxe.wheels)
print(jacomos_taxe.get_taxo)
jacomos_taxe.drive()
print(jacomos_taxe.get_taxo)

papas_auto = Car("Benz", "blau")
mamas_auto = Car("Benz", "blau")

if mamas_auto == papas_auto:
    print("Das ist das selbe")
else:
    print("Die sind anders")

fleet = Fleet()
fleet.add(brunos_taxe)
fleet.add(jacomos_taxe)
fleet.show()
