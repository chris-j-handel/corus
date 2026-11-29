# A newborn's new crossings are the newborn by the prior universe's own set; the next set is the prior set copied by adding,
# less the prior set copied by multiplying; a universe's newborns are the universe's numbers less the cells carried in by the priors.
# Breaking tests. A test proves nothing past its numbers.
from math import gcd
def isp(n): return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))
P = [p for p in range(2, 400) if isp(p)]
no = {}
def t(k, bad): no[k] = no.get(k, 0) + (1 if bad else 0)
seam = 1
for i, q in enumerate(P[:6]):          # the seam of the priors ahead of q, and the newborn q
    if i == 0: seam = 1
    prior = [a for a in range(seam)] if seam == 1 else [a for a in range(1, seam) if gcd(a, seam) == 1]
    if seam > 1:
        nxt = seam * q
        added = {a + seam * k for a in prior for k in range(q)}
        multiplied = {(q * a) % nxt for a in prior}
        now = {a for a in range(1, nxt) if gcd(a, nxt) == 1}
        t("the next set: the prior set copied by adding, less the prior set copied by multiplying", now != added - multiplied or not multiplied <= added or len(multiplied) != len(prior))
        print("newborn", q, ": prior set", len(prior), "; by adding", len(added), "; by multiplying", len(multiplied), "; next set", len(now))
    seam *= q
# a newborn's new crossings: the newborn by the numbers on no line of the smaller priors, from the newborn on
def lpf(n): return next(d for d in range(2, n + 1) if n % d == 0)
for q in (5, 7, 11, 13):
    new = [n for n in range(2, 3000) if lpf(n) == q and n != q]
    cells = [m for m in range(q, 3000 // q + 1) if all(m % r for r in P if r < q)]
    t("a newborn's new crossings: the newborn by the prior cells from the newborn on", new != [q * m for m in cells])
    if q == 7: print("the new crossings of 7:", new[:8], "; 7 by", cells[:8])
# a universe's newborns: the universe's numbers less the cells carried in by the priors, from the earlier regions
for i in range(len(P) - 1):
    p, q = P[i], P[i + 1]
    if q * q > 100000: break
    U = range(p * p, q * q); carried = 0; parts = []
    for r in P[:i + 1]:
        ms = [m for m in range(-(-p * p // r), (q * q - 1) // r + 1) if m >= r and all(m % s for s in P if s < r)]
        t("a carried cell is a crossed number of the universe, with the prior the least crosser", any(lpf(r * m) != r or r * m not in U for m in ms))
        carried += len(ms); parts.append((r, len(ms), ms[:6]))
    born = [n for n in U if isp(n)]
    t("the universe's newborns: the numbers less the carried cells", len(born) != len(U) - carried)
    if p == 7: print("the universe of 7:", len(U), "numbers; carried in:", [(r, k) for r, k, _ in parts], "; newborns", len(born)); print("  by 5:", parts[2][2], "; by 7:", parts[3][2])
print("universes:", i, "; is-nots:", {k: v for k, v in no.items() if v}, "; lines:", len(no), "; all:", sum(no.values()))
