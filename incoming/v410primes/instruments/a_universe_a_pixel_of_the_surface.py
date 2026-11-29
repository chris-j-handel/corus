# A universe as a pixel of the surface: the universe's numbers are the two newborns' between by the two added;
# the universe's newborns over the round's own rate; the least and the most, in spans of the journey. Numbers alone.
import numpy as np
N = 101_000_000
s = np.ones(N + 1, dtype=bool); s[:2] = False
for i in range(2, int(N**0.5) + 1):
    if s[i]: s[i*i::i] = False
P = np.flatnonzero(s); cum = np.concatenate(([0], np.cumsum(s)))
rate = 1.0; rows = []
for k in range(len(P) - 1):
    p, q = int(P[k]), int(P[k + 1])
    if q * q > N: break
    rate *= 1 - 1 / p
    U = q * q - p * p; born = int(cum[q * q] - cum[p * p])
    assert U == (q - p) * (q + p)
    rows.append((p, q - p, U, born, born / (U * rate), U / born))
print("universes:", len(rows), "; the numbers are the between by the two added: all")
print("the opening universes: (newborn, between, numbers, newborns)", [(r[0], r[1], r[2], r[3]) for r in rows[3:10]])
for lo, hi in ((2, 10), (11, 100), (101, 1000), (1001, 5000), (5001, 10100)):
    R = [r for r in rows if lo <= r[0] <= hi]
    a = [r[4] for r in R]; b = [r[5] for r in R]
    print(f"newborns {lo} to {hi}: {len(R)} universes; newborns over the round's rate: least {min(a):.3f}, middle {sorted(a)[len(a)//2]:.3f}, most {max(a):.3f}; numbers over newborns: {min(b):.1f} to {max(b):.1f}")
print("more than the round's rate:", [(r[0], round(r[4], 3)) for r in rows if r[4] > 1][:8], "; universes with more:", sum(1 for r in rows if r[4] > 1))
