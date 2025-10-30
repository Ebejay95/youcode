def sum_to_n(n: int):
    if n < 1:
        print("Error: n muss >= 1 sein")
    else:
        s = 0
        for i in range(n):          # i = 0..n-1
            s = s + (i + 1)         # addiere 1..n
        print(s)
