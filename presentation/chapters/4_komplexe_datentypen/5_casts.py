# Casts: list ↔ set (Entduplizieren, sortieren)
nums = [3,1,2,2,5,3]
print(nums)
unique = set(nums)
print(unique)
unique_sorted = sorted(unique)
print(unique_sorted)

# Casts: list ↔ tuple (Snapshot, Schutz vor Mutation)
vals = [1,2,3]
print(vals)
t = tuple(vals)
print(t)
vals[0] = 9
print(vals)
print(t)

# list von Paaren ↔ dict
pairs = [("x",1), ("y",2)]
print(pairs)
d = dict(pairs)
print(d)
pairs2 = list(d.items())
print(pairs2)

# Schnittmenge zweier Listen (via set)
a = [1,2,3,4]
b = [3,4,5]
inter = list(set(a) & set(b))
print(a)
print(b)
print(inter)

# split/join (Strings ↔ Listen)
s = "a,b,c"
parts = s.split(",")
print(parts)
out = "-".join(parts)
print(out)

# kleine Comprehensions
nums = [1,2,3,4,5]
evens = [x for x in nums if x % 2 == 0]
print(evens)
squares = {x: x*x for x in nums}
print(squares)
lengths = {len(w) for w in ["hi","hello","hey"]}
print(lengths)
