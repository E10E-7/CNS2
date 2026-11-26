import math, random

n = 34664911185892166593
e = 65537

def pollard_rho(n):
    if n % 2 == 0:
        return 2
    while True:
        x = y = random.randrange(2, n - 1)
        c = random.randrange(1, n - 1)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d

p = pollard_rho(n)
q = n // p
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)

print(f"p = {p}\nq = {q}\nd = {d}")