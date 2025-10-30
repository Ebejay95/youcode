import utils
print(utils.shout("hi"))


# import utils
# Python legt ein Paketobjekt utils an und führt utils/__init__.py aus.
# In utils/__init__.py steht from .string_tools import shout
# Dadurch wird utils/string_tools.py importiert.
# shout wird im Paket-Namespace gebunden: utils.shout = string_tools.shout.
# print(utils.shout("hi"))
# Aufruf der Funktion aus dem Paket-Namespace → Ausgabe: HI.
