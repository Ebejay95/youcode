def factorial(n):
    if n < 0:
        raise ValueError("n muss ≥ 0 sein")
    res = 1
    for k in range(2, n + 1):
        res *= k
    return res

print(factorial(2))
