# The between of now and next: now, the living bi-coupling, next; the rounds of the prior and of the next;
# the opener's new crossings; and a newborn on both sides of the bi-coupling. Exact tests. A test proves nothing past its numbers.
import numpy as np
from math import isqrt
N = 101_000_000
S = np.ones(N + 1, dtype=bool); S[:2] = False
for i in range(2, isqrt(N) + 1):
    if S[i]: S[i*i::i] = False
P = [int(x) for x in np.flatnonzero(S[:11000])]
cum = np.cumsum(S, dtype=np.int32)
no = {}
def chk(k, bad): no[k] = no.get(k, 0) + (1 if bad else 0)
def lpf(n):
    for r in P:
        if r * r > n: return n
        if n % r == 0: return r
    return n
one_side = []
for p, q in zip(P, P[1:]):
    if q * q > N: break
    g = q - p; now, bi, nxt = p * p, p * q, q * q
    chk("now, the bi-coupling, next: one after an other", not (now < bi < nxt))
    chk("the between: the two newborns' between in rounds of the prior, then of the next", (bi - now, nxt - bi) != (g * p, g * q))
    if p <= 499:
        # the opener's new crossings: now; the bi-coupling; then the opener by the newborns past the next newborn
        new = [n for n in range(now, nxt, p) if lpf(n) == p]
        want = [p * m for m in [p] + [t for t in P if q <= t and p * t < nxt]]
        chk("the opener's new crossings in the between: the opener by the opener, by the next, and by the newborns past the next", new != want)
        chk("from now to the bi-coupling the opener's one new crossing is now", [n for n in new if n < bi] != [now])
        # the next newborn crosses the between's number of numbers, all on a prior's line
        chk("the next newborn's crossings in the between: all on a prior's line", any(lpf(q * m) >= q for m in range(p, q)))
    a = int(cum[bi] - cum[now]); b = int(cum[nxt] - cum[bi])
    if a == 0 or b == 0: one_side.append((p, q, a, b))
    chk("a newborn from now to the bi-coupling", a == 0); chk("a newborn from the bi-coupling to next", b == 0)
print("universes:", sum(1 for p, q in zip(P, P[1:]) if q * q <= N), "; a side of the bi-coupling with no newborn:", one_side[:5])
p, q = 7, 11; print("7 and 11: now", p*p, "; the bi-coupling", p*q, "; next", q*q, "; newborns:", [n for n in range(49, 77) if S[n]], "and", [n for n in range(78, 121) if S[n]])
# the fewest newborns in a side, in spans
rows = [(p, int(cum[p*q] - cum[p*p]), int(cum[q*q] - cum[p*q])) for p, q in zip(P, P[1:]) if q * q <= N]
for lo in (2, 11, 100, 1000, 5000): print("from the newborn", lo, "on: the fewest newborns on a side:", min(min(a, b) for p, a, b in rows if p >= lo))
print("is-nots:", {k: v for k, v in no.items() if v}, "; lines:", len(no), "; all:", sum(no.values()))
