def factorial(n: int):
    if n < 0:
        print("Error: n muss >= 0 sein")
    else:
        f = 1
        for i in range(n):          # i = 0..n-1  -> Faktoren 1..n
            f = f * (i + 1)
        print(f)
