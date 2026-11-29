# Row 30's own stretch, from an opener by the opener to the double, in universes. Exact. A test proves nothing past its numbers.
from math import isqrt, comb
import numpy as np
from math import log
N = 60_000_000
S = np.ones(N + 1, dtype=bool); S[:2] = False
for i in range(2, isqrt(N) + 1):
    if S[i]: S[i*i::i] = False
P = [int(i) for i in np.flatnonzero(S[:16000])]
cum = np.cumsum(S, dtype=np.int32)
no = {}
def chk(k, bad): no[k] = no.get(k, 0) + (1 if bad else 0)
# the universes as long as the opening: the next newborn by the next past the double of the opener by the opener
long_ = [p for p, q in zip(P, P[1:]) if q * q >= 2 * p * p]
print("the universes with the next newborn by the next at the double of the opening, or past:", long_)
print("the universe of 5: 25 to 48; row 30's stretch 26 to 50; 49 and 50 are crossings:", not S[49] and not S[50])
for p, q in zip(P, P[1:]):
    if 2 * p * p > N: break
    chk("a newborn from the opener by the opener to the double (row 30)", cum[2 * p * p] - cum[p * p] < 1)
    if p >= 11: chk("from 11 on, the next newborn by the next is under the double of the opener by the opener", q * q >= 2 * p * p)
print("openers tested to", p)
# the universes in row 30's stretch, and the newborns the 13 sentences carry, at the least
def carried_at_least(n):       # the built number over the earlier making, in whole numbers: the least number of newborns from n to the double
    M_low = 4 ** n // (2 * n + 1)
    r = isqrt(2 * n)
    earlier = (2 * n) ** r * 4 ** (2 * n // 3 + 1)
    if M_low <= earlier: return 0
    return int((log(M_low) - log(earlier)) / log(2 * n))
for p in (11, 97, 997, 4999):
    n = p * p; ops = [s for s in P if p <= s and s * s <= 2 * n]
    print(f"the opener {p}: row 30's stretch {n} to {2*n}; universes in the stretch: {len(ops)}, the newborns {ops[0]} to {ops[-1]}; newborns in the stretch: {int(cum[2*n] - cum[n])}; carried by the 13 sentences, at the least: {carried_at_least(n) if n < 1_100_000 else '-'}")
print("is-nots:", {k: v for k, v in no.items() if v}, "; lines:", len(no), "; all:", sum(no.values()))
