d = {"a":1, "b":2}
print(d)
d["c"] = 3
print(d)
print(list(d.keys()))
print(list(d.values()))
print(list(d.items()))
d.update({"b": 42})
print(d)
d.pop("a", None)
print(d)
