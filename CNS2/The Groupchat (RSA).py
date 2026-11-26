c = 1148176102467930159856714719821330971449602527964126426770344293712866719611027934580388248910690062744474773139786182084511607713966499366265508001141309234043702051769340910511513570512371901969864293

# Exact integer cube root using binary search (no external libraries needed)
def icbrt(n):
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi) // 2
        if mid**3 < n:
            lo = mid + 1
        else:
            hi = mid
    return lo

m = icbrt(c)

# Verify it's an exact cube root
assert m**3 == c

# Convert integer to ASCII text
flag = m.to_bytes((m.bit_length() + 7) // 8, "big")
print(flag.decode())