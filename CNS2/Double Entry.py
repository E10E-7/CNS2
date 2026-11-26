import hashlib
import json

with open("dsa1_challenge.json", "r") as f:
    data = json.load(f)

p, q, g, y = data["p"], data["q"], data["g"], data["y"]
sig1, sig2 = data["signatures"]

assert sig1["r"] == sig2["r"]
r = sig1["r"]
s1, s2 = sig1["s"], sig2["s"]

def H(msg):
    return int.from_bytes(hashlib.sha256(msg.encode()).digest(), "big") % q

h1 = H(sig1["message"])
h2 = H(sig2["message"])

# Recover reused nonce k and private key x
k = ((h1 - h2) * pow(s1 - s2, -1, q)) % q
x = ((s1 * k - h1) * pow(r, -1, q)) % q
assert pow(g, x, p) == y

# Decrypt flag
enc_flag = bytes.fromhex(data["encrypted_flag"])
keystream = b""
i = 0
while len(keystream) < len(enc_flag):
    keystream += hashlib.sha256(f"{x}:{i}".encode()).digest()
    i += 1

flag = bytes(a ^ b for a, b in zip(enc_flag, keystream))
print(flag.decode())