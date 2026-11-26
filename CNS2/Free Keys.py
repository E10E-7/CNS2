import json

with open("challenge (keys).json", "r") as f:
    data = json.load(f)

n, e1, e2, c1, c2 = data["n"], data["e1"], data["e2"], data["c1"], data["c2"]

def egcd(a, b):
    if a == 0:
        return b, 0, 1
    g, x, y = egcd(b % a, a)
    return g, y - (b // a) * x, x

g, a, b = egcd(e1, e2)
assert g == 1

# Python 3.8+ handles negative exponents in pow() automatically via modular inverse
m = (pow(c1, a, n) * pow(c2, b, n)) % n
flag = m.to_bytes((m.bit_length() + 7) // 8, "big")
print(flag.decode())