# The cells the round leaves in a universe, by the number of me-parities multiplied: a newborn (one), a prior by an earlier newborn (two),
# and three or more; and the fold about the opener: a prior under the opener by a newborn past the opener. Numbers alone.
def primes_to(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]
P = primes_to(11000)
def parts(n):
    f = []
    for r in P:
        if r * r > n: break
        while n % r == 0: f.append(r); n //= r
    if n > 1: f.append(n)
    return f
no = 0
for p in (7, 23, 97, 499, 997, 4999, 10007):
    k = P.index(p); q = P[k + 1]; lo, hi = p * p, q * q; U = hi - lo
    seam = 1; rnd = []
    for r in P:
        if seam * r > U: break
        seam *= r; rnd.append(r)
    cells = [n for n in range(lo, hi) if all(n % r for r in rnd)]
    by = {}
    two = []
    for n in cells:
        f = parts(n); by[len(f)] = by.get(len(f), 0) + 1
        if len(f) == 2: two.append(f)
        if len(f) >= 2 and not (f[0] <= p): no += 1          # the least crosser is a prior
    under = sum(1 for a, b in two if a <= p <= b); same = sum(1 for a, b in two if a == b)
    print(f"opener {p}: numbers {U}; the round's priors {rnd[-1] if rnd else '-'} and under; the round leaves {len(cells)}: of one {by.get(1,0)}, of two {by.get(2,0)}, of three {by.get(3,0)}, of four or more {sum(v for c, v in by.items() if c >= 4)}; of two, a prior under the opener by a newborn past the opener: {under} of {len(two)}")
    if p in (7, 97): print("   of two:", [f"{a} by {b}" for a, b in two][:14])
print("is-nots:", no)
