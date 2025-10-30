from dataclasses import dataclass

@dataclass
class Car:
    brand: str
    owner: str
    km: int = 0

c = Car("Skoda", "Tom")
print(c)
