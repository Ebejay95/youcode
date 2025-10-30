first_name = "Eric"
last_name = "Roby"
age = 24
sentence = "Hi {} {} {}"

print(sentence.format(first_name, last_name, age))

print(f"Hi {first_name} {last_name} {age}, how are you?")

print(f"Hi \"{first_name} {last_name} {age}\", how are you?")
print(f"Hi \'{first_name} {last_name} {age}\', how are you?")
print(f"{{Hi {first_name} {last_name} {age}, how are you}}?")
