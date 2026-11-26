import json

with open("challenge (Asymmetric Nonsense).json", "r") as f:
    data = json.load(f)

p = data["p"]
m_known = int.from_bytes(data["known_plaintext"].encode(), "big")
c1_known, c2_known = data["cipher_known"]
c1_flag, c2_flag = data["cipher_flag"]

assert c1_known == c1_flag  # Confirm nonce reuse

m_flag = (c2_flag * pow(c2_known, -1, p) * m_known) % p
flag = m_flag.to_bytes((m_flag.bit_length() + 7) // 8, "big")
print(flag.decode())