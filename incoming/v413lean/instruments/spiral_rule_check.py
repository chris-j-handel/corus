"""Exhibit ONE's resolver on a spiral, beside a three-case reading of it.

The reading, from the code's own lines, one sharing, one coupling along:
  a self receiving its own parity holds and lays 0;
  a self receiving the other parity, a 0, or none, inverts and lays its new parity.
Checked: the reading and the resolver as it is give the same society at every moment,
for spirals of 1 to 64 selves, 400 moments; and each spiral's first moment again and its moments to again.

    python3 -I incoming/v413lean/instruments/spiral_rule_check.py .
"""
import re, sys, time
from pathlib import Path

root = Path(sys.argv[1])
page = next(root.glob("Exhibit_ONE_Natural_Resolver_*.md"))
code = re.search(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S).group(1)
names = {}
exec(compile(code, str(page), "exec"), names)
step = names["_17_next_existing"]
S = "one sharing"

def opening(n):
    return {i: ([(S, -1 if i % 2 == 0 else 1)], []) for i in range(n)}

def couplings(n):
    return {(i, 9): (i + 1) % n for i in range(n)}

def as_reading(society, n):
    """priors, and received: None for nothing received, else the parity."""
    P = [society[i][0][0][1] for i in range(n)]
    R = [society[i][1][0][1] if society[i][1] else None for i in range(n)]
    return P, R

def reading_step(P, R):
    n = len(P)
    newP, laid = [], []
    for i in range(n):
        if R[i] is not None and R[i] != 0 and R[i] == P[i]:
            newP.append(P[i]); laid.append(0)
        else:
            newP.append(-P[i]); laid.append(-P[i])
    newR = [laid[(i - 1) % n] for i in range(n)]
    return newP, newR

def first_again(P, R, most=100000):
    seen, t = {}, 0
    while t <= most:
        k = (tuple(P), tuple(R))
        if k in seen:
            return seen[k], t - seen[k]
        seen[k] = t
        P, R = reading_step(P, R)
        t += 1

all_same = True
for n in range(1, 65):
    soc = opening(n); c = couplings(n)
    P, R = as_reading(soc, n)
    for t in range(400):
        soc = step(soc, c)
        P, R = reading_step(P, R)
        if as_reading(soc, n) != (P, R):
            all_same = False; print("other at", n, t); break
print("the reading and the resolver, 1 to 64 selves, 400 moments:", "same" if all_same else "OTHER")

rows = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 17, 59]
print("selves, first moment again, moments to again")
for n in rows + [61, 101, 257, 1001]:
    P, R = as_reading(opening(n), n)
    t0 = time.perf_counter()
    mu, lam = first_again(P, R)
    dt = time.perf_counter() - t0
    print(f"  {n:>5}  {mu}  {lam:>5}  {dt*1e3:9.3f} ms")
