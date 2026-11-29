# The universe's own place on the priors' round: the universe's numbers, the round's longest crossed stretch (anywhere on the round),
# and the longest crossed stretch at the universe's own place, at the openers 2 to 10,007. Numbers alone. A test proves nothing past its numbers.
import numpy as np
N = 101_000_000
s = np.ones(N + 1, dtype=bool); s[:2] = False
for i in range(2, int(N**0.5) + 1):
    if s[i]: s[i*i::i] = False
P = np.flatnonzero(s)
# the round's longest crossed stretch at the openers 2 to 167 (the table of mathematics, less 1)
H = [2, 4, 6, 10, 14, 22, 26, 34, 40, 46, 58, 66, 74, 90, 100, 106, 118, 132, 152, 174, 190, 200, 216, 234, 258, 264, 282, 300, 312, 330, 354, 378, 388, 414, 432, 450, 476, 492, 510]
gaps = np.diff(P) - 1           # the crossed stretch from a me-parity to the next
rows = []
idx = np.searchsorted(P, np.arange(0))  # unused
for k in range(len(P) - 1):
    p, q = int(P[k]), int(P[k + 1])
    if q * q > N: break
    a = np.searchsorted(P, p * p, side="left"); b = np.searchsorted(P, q * q, side="left")   # me-parities of the universe: P[a:b]
    born = b - a
    own = int(gaps[max(a - 1, 0):b].max()) if b > a else q * q - p * p   # the crossed stretches touching the universe
    rows.append((p, q * q - p * p, born, own, H[k] - 1 if k < len(H) else None))
print("openers:", len(rows), "to", rows[-1][0], "; a universe with no newborn:", sum(1 for r in rows if r[2] == 0))
print(f"{'opener':>7} {'universe':>9} {'newborns':>8} {'own longest':>11} {'round longest':>13} | over the universe: own, round")
for p, U, born, own, rnd in rows:
    if p in (7, 11, 23, 43, 97, 167, 499, 997, 4999, 10007):
        print(f"{p:7} {U:9} {born:8} {own:11} {str(rnd) if rnd else '-':>13} | {own/U:.3f} {(rnd/U if rnd else float('nan')):.3f}")
# the largest of own over universe, from an opener on
import itertools
for lo in (2, 11, 100, 1000, 5000):
    best = max((r for r in rows if r[0] >= lo), key=lambda r: r[3] / r[1]); print("from the opener", lo, "on, the largest own over universe:", round(best[3] / best[1], 4), "at the opener", best[0], "(universe", best[1], ", own", best[3], ", newborns", best[2], ")")
print("the fewest newborns in a universe, from the opener on:", [(lo, min(r[2] for r in rows if r[0] >= lo)) for lo in (2, 11, 100, 1000, 5000)])
# the most priors crossing one number of a universe
def most_priors(limit):
    k = 0; m = 1
    for p in P:
        if m * int(p) >= limit: break
        m *= int(p); k += 1
    return k, m
for p in (7, 23, 97, 997, 10007):
    q = int(P[np.searchsorted(P, p) + 1]); k, m = most_priors(q * q); print("opener", p, ": priors", int(np.searchsorted(P, p)) + 1, "; the most priors crossing one number of the universe:", k, "(", m, ")")
