age = int(input("Age: ")) # test with no int
print(age)

try:
    age = int(input("Age: ")) # test with no int
    print(age)
except ValueError:
	print("Invalid Value")




try:
    value = 10
    divider = int(input("Divider: ")) # test with no int
    print(value / divider)
except ValueError:
	print("Invalid Value - enter numerics")
except ZeroDivisionError:
	print("Cant divide by zero")




try:
    value = int(input("Value: "))
    if value < 0:
        raise ValueError("Value must be positive")
    divider = int(input("Divider: ")) # test with no int
    print(value / divider)
except ValueError as e:
    print("Error:", e)
except ZeroDivisionError:
	print("Cant divide by zero")
