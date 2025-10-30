def count_down(n: int):
    if n < 1:
        print("Error: n muss >= 1 sein")
    else:
        for i in range(n):          # i = 0..n-1
            v = n - i               # v = n, n-1, ..., 1, 0
            if v >= 1:
                print(v)
