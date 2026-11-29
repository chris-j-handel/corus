# The earlier regions a universe inherits from: a universe over a prior is a region of an earlier universe.
# Which earlier universes, how many cells carried in, and how many of the carried cells are earlier newborns. Numbers alone.
import numpy as np, bisect
N = 110_000_000
s = np.ones(N + 1, dtype=bool); s[:2] = False
for i in range(2, int(N**0.5) + 1):
    if s[i]: s[i*i::i] = False
P = np.flatnonzero(s).tolist()
lp = None
def universe_of(n):            # the opener of the universe a number is in
    k = bisect.bisect_right(P, int(n**0.5 + 1e-9)) - 1
    while P[k] * P[k] > n: k -= 1
    while P[k + 1] * P[k + 1] <= n: k += 1
    return P[k]
def phi_region(lo, hi, r_index):   # numbers m in [lo, hi) on no line of the priors P[0..r_index-1], m >= P[r_index]
    r = P[r_index]; lo = max(lo, r)
    if hi <= lo: return 0, 0
    a = np.ones(hi - lo, dtype=bool)
    for t in P[:r_index]:
        st = (-lo) % t; a[st::t] = False
    cells = int(a.sum()); born = int((a & s[lo:hi]).sum())
    return cells, born
print(f"{'opener':>6} {'numbers':>8} {'priors':>6} {'by the round':>12} {'by the journey':>14} | {'carried by the round':>20} {'carried by the journey':>22} {'of which earlier newborns':>25} {'newborns':>8} | earlier universes: openers")
for p in (7, 23, 97, 499, 997, 4999, 10007):
    k = P.index(p); q = P[k + 1]; lo, hi = p * p, q * q; U = hi - lo
    seam = 1; byround = byjourney = 0; cr = cj = cjborn = 0; ops = set()
    for i in range(k + 1):
        r = P[i]; seam *= r
        cells, born = phi_region(-(-lo // r), (hi - 1) // r + 1, i)
        if seam <= U: byround += 1; cr += cells
        else:
            byjourney += 1; cj += cells; cjborn += born
            a, b = max(-(-lo // r), r), (hi - 1) // r
            if b >= a: ops.add(universe_of(a)); ops.add(universe_of(b))
    newborn = int(s[lo:hi].sum())
    assert U - cr - cj == newborn
    print(f"{p:6} {U:8} {k+1:6} {byround:12} {byjourney:14} | {cr:20} {cj:22} {cjborn:25} {newborn:8} | {min(ops) if ops else '-'} to {max(ops) if ops else '-'}, {len([x for x in P if ops and min(ops) <= x <= max(ops)])} universes")
# the last priors: how many cells a prior carries in, at the universe of 997
p = 997; k = P.index(p); q = P[k + 1]; lo, hi = p * p, q * q
row = [(P[i], phi_region(-(-lo // P[i]), (hi - 1) // P[i] + 1, i)[0], (hi - lo) // P[i]) for i in range(k + 1)]
print("the universe of 997: a prior, the cells carried in, the region's numbers:", row[:6], "...", row[60:63], "...", row[-3:])
print("  priors carrying in no cell:", sum(1 for r, c, n in row if c == 0), "; one or two:", sum(1 for r, c, n in row if c in (1, 2)), "; of", len(row))
