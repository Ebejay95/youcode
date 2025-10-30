words = ["hi", "hello", "hey"]
for i, w in enumerate(words):          # i: 0,1,2
    print(i, w)

for i, ch in enumerate("abc", start=1): # i: 1,2,3
    print(i, ch)



a = [1, 2, 3]
b = ["x", "y", "z"]
for i, j in zip(a, b):
    print(i, j)

# unterschiedliche Länge -> stoppt bei kürzester
c = [10, 20]
for i, j in zip(a, c):
    print(i, j)   # (1,10), (2,20)

# „Transponieren“ (entpacken)
pairs = [(1,"a"), (2,"b"), (3,"c")]
nums, letters = zip(*pairs)
print(nums)
print(letters)

# Late binding schliefen und Namen problem
funcs = []
for i in range(4):
    funcs.append(lambda: i)   # bindet den Namen i (später aufgelöst)

print([f() for f in funcs])   # [3, 3, 3, 3]
