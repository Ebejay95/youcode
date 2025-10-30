def simple_greet():
    print("hi")

def greet(greet : str, name : str):
    print(greet + " " + name)

def add_numers(first : int, second : int ) -> int:
    res = first + second
    return res

def divide_with_remain(first : int, second : int) -> tuple[int, int]:
    real = first // second# teile first durch second
    remain = first % second# ermittle den rest von first durch second
    return real, remain

print(add_numers(10,45))
print(divide_with_remain(100,45))
