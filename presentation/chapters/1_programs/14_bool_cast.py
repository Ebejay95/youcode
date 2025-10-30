# bool()
print(bool(0), bool(1), bool(2))          # False True True
print(bool(""), bool(" "))                # False True   (Achtung!)
print(bool([]), bool([0]))                # False True
print(bool(None))                         # False
print(bool("False"))                      # True (!) nicht leerer String
