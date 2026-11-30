"""A spiral of n selves, its beats at all openings: the moments to again of all its openings, by Exhibit ONE's code as it is.

A spiral as Exhibit ONE has it: one sharing, a self going along with 9 to the next self, the last to the first.
All openings of + and - priors, a self a place, nothing received.

    python3 -I incoming/v413lean/instruments/a_spiral_s_beats_at_all_openings.py .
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
    return tuple((s, tuple(sorted(p)), tuple(sorted(r))) for s, (p, r) in sorted(soc.items()))

def again(soc, c):
    seen, t = {}, 0
    while True:
        k = frozen(soc)
        if k in seen: return t - seen[k]
        seen[k] = t; soc = step(soc, c); t += 1

def parts(n): return [d for d in range(1, n + 1) if n % d == 0]

for n in range(1, 16):
    c = {(i, 9): (i + 1) % n for i in range(n)}
    beats = sorted({again({i: ([(S, v)], []) for i, v in enumerate(bits)}, c) for bits in itertools.product((1, -1), repeat=n)})
    me = n > 1 and parts(n) == [1, n]
    print(f"{n:>2} selves: beats {beats}; its parts {parts(n)}{'  a me-parity' if me else ''}", flush=True)
