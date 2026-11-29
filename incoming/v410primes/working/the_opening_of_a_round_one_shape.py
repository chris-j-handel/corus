# The opening of a round: the cells on no line of the priors to a newest prior, over the round's own rate, by the place:
# from the newest prior to the newest prior by itself, and past. And a late prior's carrying in over the prior's rate.
# Numbers over numbers, in a span. A test proves nothing past its numbers.
import numpy as np
def primes_to(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.flatnonzero(s)
PR = primes_to(12000)
def cells_to(limit, r):                  # True at the numbers on no line of the priors to r
    a = np.ones(limit + 1, dtype=bool); a[:2] = False
    for p in PR[PR <= r]: a[p::p] = False
    return a
bands = [(1.0, 1.25), (1.25, 1.5), (1.5, 1.75), (1.75, 2.0), (2.0, 2.25), (2.25, 2.5), (2.5, 3.0)]
print("the cells over the round's rate, by the place: the newest prior by itself 1 to 1.25 times, and on")
print("   newest prior | " + " | ".join(f"{a:.2f}-{b:.2f}" for a, b in bands))
for r, top in ((97, 3.0), (499, 2.9), (997, 2.66), (9973, 2.0)):
    lim = int(min(r ** top, 1.0e8)); a = cells_to(lim, r); cum = np.concatenate(([0], np.cumsum(a)))
    rate = float(np.prod(1 - 1 / PR[PR <= r].astype(float)))
    out = []
    for lo, hi in bands:
        A, B = int(r ** lo) + 1, int(min(r ** hi, lim))
        out.append(f"{(cum[B + 1] - cum[A]) / ((B - A + 1) * rate):9.3f}" if B > A and r ** hi <= lim * 1.0001 else "        -")
    print(f"   {r:12} | " + " | ".join(out))
# a prior's carrying in over the prior's rate, at the universe of 997, by the prior
p = 997; k = int(np.searchsorted(PR, p)); q = int(PR[k + 1]); lo, hi = p * p, q * q
res = {}
for i in range(k + 1):
    r = int(PR[i]); A, B = max(-(-lo // r), r), (hi - 1) // r
    if B < A: continue
    a = np.ones(B - A + 1, dtype=bool)
    for t in PR[:i]:
        st = (-A) % int(t); a[st::int(t)] = False
    rate = float(np.prod(1 - 1 / PR[:i].astype(float))) if i else 1.0
    band = "2 to 11" if r <= 11 else "13 to 31" if r <= 31 else "37 to 97" if r <= 97 else "101 to 313" if r <= 313 else "317 to 997"
    c, e = res.get(band, (0, 0.0)); res[band] = (c + int(a.sum()), e + (B - A + 1) * rate)
print("the universe of 997: the cells carried in over the priors' rate, by the prior:", {b: (c, round(c / e, 3)) for b, (c, e) in res.items()})
tot_c = sum(c for c, e in res.values()); tot_e = sum(e for c, e in res.values()); U = hi - lo
print("   carried in:", tot_c, "; by the rate:", round(tot_e), "; the universe's numbers:", U, "; newborns:", U - tot_c, "; by the rate:", round(U - tot_e), "; newborns over the rate:", round((U - tot_c) / (U - tot_e), 3))
