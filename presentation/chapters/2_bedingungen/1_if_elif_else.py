x = 7

if x > 10:
    print("x is greater than 10")
elif x == 10:
    print("x is exactly 10")
else:
    print("x is less than 10")


percentage = 73

if percentage >= 90:
    print("green")
elif percentage >= 75:
    print("yellow")
elif percentage >= 50:
    print("orange")
else:
    print("red")


age = 16
guardian_present = True  # Legal guardian present?

if age >= 18:
    print("Entry allowed")
elif age >= 16 and guardian_present:
    print("Entry allowed with guardian")
else:
    print("Entry not allowed")


# Discount logic with nested if:
# - From 100€ there is a discount
# - Premium members get a higher discount
# - Otherwise no discount

amount = 145.0
is_premium = False

if amount >= 100:
    if is_premium:
        discount_percent = 15
    else:
        discount_percent = 10
    new_price = amount * (1 - discount_percent / 100.0)
    print("Discount:", discount_percent, "%")
    print("New price:", new_price)
else:
    print("No discount")
    print("Price remains:", amount)
