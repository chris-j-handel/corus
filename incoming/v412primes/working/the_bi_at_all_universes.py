# Executed apart in this session's workspace; writes no file.
import numpy as np, itertools
PMAX = 10_007
N = 10_009 ** 2 + 10
s = np.ones(N, dtype=bool); s[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i*i::i] = False
primes = np.flatnonzero(s[:PMAX + 200]).tolist()
# 3 · coruses whole in the - direction: n less a doubling a newborn at all doublings under n
M = 100_000_000
n = np.arange(M, dtype=np.int64)
mask = np.zeros(M, dtype=bool); mask[3:] = True
k = 1
while 2 ** k < M:
    d = 2 ** k
    sel = n > d
    mask[sel] &= s[(n[sel] - d)]
    k += 1
whole = np.flatnonzero(mask).tolist()
print("3 · coruses to 100,000,000 with a newborn at all doublings under them, the - direction whole:", whole)
del n, mask
# 4 · the method's bi at all universes: a corus of three odd priors, two newborns at a now, now to next
odd = [p for p in primes if p > 2]
threes = sorted(a * b * c for a, b, c in itertools.combinations([p for p in odd if p < 2000], 3) if a * b * c < 2_000_000)
none_at, gone, first_k = [], 0, {}
for i, p in enumerate(primes):
    if p < 7 or p > PMAX: continue
    q = primes[i + 1]; lo, hi = p * p, q * q; gone += 1; found = None
    for t in threes:
        if t >= hi: break
        a_ok = True
        # its three all priors of the universe: the largest part of t at most p
        f, x, d = [], t, 3
        while d * d <= x:
            if x % d == 0: f.append(d); x //= d
            d += 2
        f.append(x)
        if max(f) > p: continue
        m0 = -(-lo // t)
        for m in range(m0, (hi - 1) // t + 1):
            O = t * m
            if O % 2 == 0: continue
            kk = 1
            while O - 2 ** kk >= lo and O + 2 ** kk < hi:
                if s[O - 2 ** kk] and s[O + 2 ** kk]: found = (O, 2 ** kk); break
                kk += 1
            if found: break
        if found: break
    if found is None: none_at.append(p)
    elif p <= 23: first_k[p] = found
print(f"4 · universes of the openers 7 to {PMAX}: {gone} gone through; with no corus of three odd priors bringing two newborns at a now, now to next: {none_at}")
print("   the smallest universes:", first_k)
