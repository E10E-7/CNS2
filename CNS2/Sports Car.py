import json

with open("challenge (car).json", "r") as f:
    data = json.load(f)

n, e, c = data["n"], data["e"], data["c"]

def continued_fraction(num, den):
    cf = []
    while den:
        q = num // den
        cf.append(q)
        num, den = den, num - q * den
    return cf

def convergents(cf):
    p_prev, p_curr = 0, 1
    q_prev, q_curr = 1, 0
    for a in cf:
        p_next = a * p_curr + p_prev
        q_next = a * q_curr + q_prev
        yield p_next, q_next
        p_prev, p_curr = p_curr, p_next
        q_prev, q_curr = q_curr, q_next

test_c = pow(2, e, n)
for k, d in convergents(continued_fraction(e, n)):
    if k != 0 and d != 0 and pow(test_c, d, n) == 2:
        m = pow(c, d, n)
        flag = m.to_bytes((m.bit_length() + 7) // 8, "big")
        print(f"d = {d}")
        print(f"Flag: {flag.decode()}")
        break