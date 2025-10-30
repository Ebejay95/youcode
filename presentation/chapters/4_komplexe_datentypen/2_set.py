s = set([3,1,2,2,3,42, 9])
print(s)
s.add(5)
print(s)
print(s)
s.discard(42)
print(s)

t = {2,4,6}
print(s | t)
print(s & t)
print(s - t)
print(s ^ t)

print(5 in s)
print(10 in s)
