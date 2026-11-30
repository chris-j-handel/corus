"""The odd and the even, bi-coupling across: the other-thans at 7 and 15, and the same alone.

A self's moment is Exhibit ONE's _1_now_existing, as it is. The passing between selves is this instrument's own,
checked the same as Exhibit ONE's _17_next_existing at all openings before any control:
  along with 9 to the next self of its spiral; across with 10, self 1 of the odd spiral and self 1 of the even.
Controls, across only:
  the same alone:      an arriving + or - crosses only when it is the same as the receiving self's prior, its 7
  the other-than alone: an arriving + or - crosses only when it is other-than the receiving self's prior
Moments to the society again, all openings.

    python3 -I incoming/v413lean/instruments/other_thans_at_7_and_15.py .
"""
import re, sys, itertools
from pathlib import Path
root = Path(sys.argv[1])
page = next(root.glob("Exhibit_ONE_Natural_Resolver_*.md"))
code = re.search(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S).group(1)
names = {}; exec(compile(code, str(page), "exec"), names)
moment, living_step = names["_1_now_existing"], names["_17_next_existing"]
S = "one sharing"

def wiring(m, n, across=True):
    c = {(("a", i), 9): ("a", (i + 1) % m) for i in range(m)}
    c.update({(("b", j), 9): ("b", (j + 1) % n) for j in range(n)})
    if across: c[(("a", 0), 10)] = ("b", 0); c[(("b", 0), 10)] = ("a", 0)
    return c

def step(soc, c, keep=None):
    laid, nxt = {}, {}
    for s, (pri, rec) in soc.items():
        laid[s], nxt[s] = moment(pri, rec)
    recv = {s: [] for s in soc}
    for s in soc:
        for k in (10, 9):
            t = c.get((s, k))
            if t is None: continue
            pairs = laid[s]
            if k == 10 and keep is not None:
                prior_t = dict(nxt[t]).get(S, 0)
                pairs = [(key, v) for key, v in pairs if v == 0 or keep(v, prior_t)]
            recv[t].extend(pairs)
    return {s: (nxt[s], recv[s]) for s in soc}

def frozen(soc):
    return tuple((str(s), tuple(sorted(p)), tuple(sorted(r))) for s, (p, r) in sorted(soc.items(), key=lambda kv: str(kv[0])))

def again(soc, f, most=5000):
    seen, t = {}, 0
    while t <= most:
        k = frozen(soc)
        if k in seen: return t - seen[k]
        seen[k] = t; soc = f(soc); t += 1

same = lambda v, p: (v > 0) == (p > 0) and p != 0
other = lambda v, p: not ((v > 0) == (p > 0) and p != 0)

for kind, m, n in (("odd even", 2, 3), ("odd even", 2, 5), ("two odd", 3, 5), ("two even", 2, 4)):
    sel = [("a", i) for i in range(m)] + [("b", j) for j in range(n)]
    C, B = wiring(m, n), wiring(m, n, False)
    res = {k: set() for k in ("beside", "living", "same alone", "other-than alone")}; checked = True
    for bits in itertools.product((1, -1), repeat=m + n):
        soc = {s: ([(S, v)], []) for s, v in zip(sel, bits)}
        x, y = soc, soc
        for _ in range(3 * (m + n)):                       # this instrument's passing, the same as the living code
            x, y = step(x, C), living_step(y, C)
            if frozen(x) != frozen(y): checked = False
        res["beside"].add(again(soc, lambda s: living_step(s, B)))
        res["living"].add(again(soc, lambda s: living_step(s, C)))
        res["same alone"].add(again(soc, lambda s: step(s, C, same)))
        res["other-than alone"].add(again(soc, lambda s: step(s, C, other)))
    print(f"{kind} {m}·{n}, all {2**(m+n)} openings · passing checked the same as the living code: {'is' if checked else 'is-not'}")
    for k, v in res.items(): print(f"    {k:>17}: again with {sorted(v)}")
