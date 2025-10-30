def even_lines(n: int):
    for i in range(n):              # i = 0..n-1
        v = i + 1                   # v = 1..n
        if v % 2 == 0:
            print(v)
