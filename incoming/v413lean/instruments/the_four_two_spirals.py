"""The four, by Exhibit ONE's table "Two spirals beside each other, and bi-coupling across", its wiring, at all openings.

Exhibit ONE's resolver as it is. Two spirals of m and n selves, along with 9.
Beside each other: no coupling between them.
Bi-coupling across: self 1 of each spiral shares across with 10 to self 1 of the other.
Moments to the society again, all openings of + and - priors; and Exhibit ONE's own opening, each spiral opening as a spiral of selves.

    python3 -I incoming/v413lean/instruments/the_four_two_spirals.py .
"""
import re, sys, itertools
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

def wiring(m, n, across):
    c = {(("a", i), 9): ("a", (i + 1) % m) for i in range(m)}
    c.update({(("b", j), 9): ("b", (j + 1) % n) for j in range(n)})
    if across:
        c[(("a", 0), 10)] = ("b", 0); c[(("b", 0), 10)] = ("a", 0)
    return c

def selves(m, n): return [("a", i) for i in range(m)] + [("b", j) for j in range(n)]

def exhibit_opening(m, n):
    return {s: ([(S, -1 if s[1] % 2 == 0 else 1)], []) for s in selves(m, n)}

rows = [("two odd", 3, 5), ("two odd", 3, 7), ("two odd", 5, 7), ("two odd", 3, 3),
        ("two even", 2, 4), ("two even", 4, 6), ("two even", 2, 2), ("two even", 4, 4),
        ("odd even", 2, 3), ("odd even", 2, 5), ("odd even", 4, 3), ("odd even", 6, 5)]
for kind, m, n in rows:
    sel = selves(m, n); out = {}
    for across in (False, True):
        got = set()
        for bits in itertools.product((1, -1), repeat=m + n):
            got.add(again({s: ([(S, v)], []) for s, v in zip(sel, bits)}, wiring(m, n, across))[1])
        out[across] = (sorted(got), again(exhibit_opening(m, n), wiring(m, n, across))[1])
    print(f"{kind:>8} {m}·{n}: beside each other, all {2**(m+n)} openings again with {out[False][0]}, Exhibit ONE's opening {out[False][1]}"
          f" | bi-coupling across, all openings again with {out[True][0]}, Exhibit ONE's opening {out[True][1]}", flush=True)
