# 1) Verschachtelte Listen (Matrix)
grid = [
    [1, 2, 3],
    [4, 5, 6]
]
print(grid)
print(grid[0])
print(grid[1][2])

#  Verschachtelte Dicts (JSON-ähnlich)
user = {
    "name": "Ada",
    "addr": {"city": "London", "zip": "NW1"}
}
print(user)
print(user["addr"])
print(user["addr"]["city"])

# Liste von Dicts (z. B. Datensätze)
rows = [
    {"id": 1, "tags": ["py", "edu"]},
    {"id": 2, "tags": ["ai"]}
]
print(rows)
print(rows[0]["tags"])
print(rows[1]["tags"][0])

#  Dict mit Listen (Indexierungskette)
index = {
    "a": [10, 11],
    "b": [20]
}
print(index)
print(index["a"][1])

#  Verschachtelte Schleifen (Iteration durch Matrix)
grid = [[1,2,3],[4,5,6]]
for row in grid:
    for val in row:
        print(val)

# Verschachtelte Comprehension (Matrix flach machen)
grid = [[1,2,3],[4,5,6]]
flat = [x for row in grid for x in row]
print(flat)

#  Verschachtelte Bedingungen
x = 7
if x > 0:
    if x % 2 == 1:
        print("odd+")
    else:
        print("even+")
else:
    print("neg")

#  Verschachtelte Funktionen / Closure
def outer(factor):
    def inner(x):
        return x * factor
    return inner

times3 = outer(3)
print(times3(10))

#  Verschachtelte Tuple und Unpacking
pt = (1, (2, 3))
print(pt)
print(pt[1][0])
a, (b, c) = pt
print(a)
print(b)
print(c)

#  Vorsicht: Shallow Copy bei verschachtelten Strukturen
import copy
nested = [[1,2],[3,4]]
shallow = nested[:]
deep = copy.deepcopy(nested)

shallow[0][0] = 9
print(nested)
print(shallow)
print(deep)
