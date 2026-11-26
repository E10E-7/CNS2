import json

with open("ElGamal_challenge.json", "r") as f:
    data = json.load(f)

p = data["p"]
g = data["g"]
y = data["y"]
m_known = int.from_bytes(data["known_plaintext"].encode(), "big")
c1_known, c2_known = data["cipher_known"]
c1_flag, c2_flag = data["cipher_flag"]

# Verify k_flag = k_known + 1
assert c1_flag == (c1_known * g) % p

s_known = (c2_known * pow(m_known, -1, p)) % p
s_flag = (s_known * y) % p
m_flag = (c2_flag * pow(s_flag, -1, p)) % p

flag = m_flag.to_bytes((m_flag.bit_length() + 7) // 8, "big")
print(flag.decode())