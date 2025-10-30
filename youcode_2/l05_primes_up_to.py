def primes_up_to(n: int):
    if n >= 2:
        for k in range(n - 1):
            zahl = k + 2
            ist_prim = True
            for d in range(zahl - 2):
                teiler = d + 2
                if zahl % teiler == 0 and teiler < zahl:
                    ist_prim = False
                    break
            if ist_prim:
                print(zahl)
