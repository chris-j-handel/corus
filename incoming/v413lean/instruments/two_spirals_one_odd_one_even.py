"""Two spirals of prime selves, one odd and one even: apart, and bi-coupling across.

Exhibit ONE's resolver as it is, from its living file. The even prime spiral is 2 selves; the odd is p selves.
Apart: one society, the two spirals with no coupling between them.
Bi-coupling across: Exhibit ONE's torus of selves, along with 9 and across with 10, 2 along and p across, and p along and 2 across.
All openings of + and - priors, a self a place.

    python3 -I incoming/v413lean/instruments/two_spirals_one_odd_one_even.py .
"""
import re, sys, itertools
from math import lcm
from pathlib import Path
root = Path(sys.argv[1])
page = next(root.glob("Exhibit_ONE_Natural_Resolver_*.md"))
code = re.search(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S).group(1)
names = {}; exec(compile(code, str(page), "exec"), names)
step = names["_17_next_existing"]
S = "one sharing"

def frozen(soc):
    return tuple((str(s), tuple(sorted(p)), tuple(sorted(r))) for s, (p, r) in sorted(soc.items(), key=lambda kv: str(kv[0])))

def again(soc, c, most=5000):
    seen, t = {}, 0
    while t <= most:
        k = frozen(soc)
        if k in seen: return seen[k], t - seen[k]
        seen[k] = t; soc = step(soc, c); t += 1
    return None, None

def spiral_c(tag, n): return {((tag, i), 9): (tag, (i + 1) % n) for i in range(n)}
def torus_c(p, q):
    c = {}
    for a in range(p):
        for b in range(q):
            c[((a, b), 9)] = ((a + 1) % p, b); c[((a, b), 10)] = (a, (b + 1) % q)
    return c

def trace(soc, c, selves, moments):
    out = []
    for _ in range(moments):
        soc = step(soc, c)
        out.append(tuple(soc[s][0][0][1] for s in selves))   # a self's prior, moment by moment
    return out

for p in (3, 5, 7):
    two = [("two", i) for i in range(2)]; odd = [("odd", i) for i in range(p)]
    c_apart = {**spiral_c("two", 2), **spiral_c("odd", p)}
    alone_two, alone_odd, apart_all, same_as_alone = set(), set(), set(), True
    for bits in itertools.product((1, -1), repeat=2 + p):
        pri = dict(zip(two + odd, bits))
        soc_two = {s: ([(S, pri[s])], []) for s in two}
        soc_odd = {s: ([(S, pri[s])], []) for s in odd}
        soc_both = {**soc_two, **soc_odd}
        alone_two.add(again(soc_two, spiral_c("two", 2))[1]); alone_odd.add(again(soc_odd, spiral_c("odd", p))[1])
        apart_all.add(again(soc_both, c_apart)[1])
        M = 8 * p
        if trace(soc_both, c_apart, two, M) != trace(soc_two, spiral_c("two", 2), two, M) or \
           trace(soc_both, c_apart, odd, M) != trace(soc_odd, spiral_c("odd", p), odd, M):
            same_as_alone = False
    print(f"p = {p}: spiral of 2 alone, again with {sorted(alone_two)}; spiral of {p} alone, again with {sorted(alone_odd)}")
    print(f"        apart in one society: again with {sorted(apart_all)}; every self's priors the same as alone, {8*p} moments, all openings: {'is' if same_as_alone else 'is-not'}")
    for (P, Q) in ((2, p), (p, 2)):
        sel = [(a, b) for a in range(P) for b in range(Q)]
        got = set()
        for bits in itertools.product((1, -1), repeat=P * Q):
            got.add(again({s: ([(S, v)], []) for s, v in zip(sel, bits)}, torus_c(P, Q))[1])
        ex = {s: ([(S, -1 if (s[0] + s[1]) % 2 == 0 else 1)], []) for s in sel}
        print(f"        bi-coupling across, {P} along and {Q} across: all {2**(P*Q)} openings again with {sorted(got)}; Exhibit ONE's opening again with {again(ex, torus_c(P, Q))[1]}")
