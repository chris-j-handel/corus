# A cell's own universe of n mes, resolved by Exhibit ONE's own code from its living file, as the 75th drawing's check opens it:
# its rounds over openings, a newborn's beside a two's. Executed apart in this session's workspace; writes no file.
import glob, itertools, os, re, sys, random
root = sys.argv[1]
f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
ns = {}
exec(compile(re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1), "exhibit_one_living", "exec"), ns)
def universe(n, o): return {i: ([("s", o[i-1])], []) for i in range(1, n+1)}, {(i, 9): i % n + 1 for i in range(1, n+1)}
def key(soc): return tuple((i, tuple(sorted(a)), tuple(sorted(b))) for i, (a, b) in sorted(soc.items()))
def its_round(n, o):
    soc, routes = universe(n, o); seen, m = {}, 0
    while key(soc) not in seen:
        seen[key(soc)] = m; soc = ns["_17_next_existing"](soc, routes); m += 1
    return m - seen[key(soc)]
def rot_period(o):
    n = len(o)
    return next(d for d in range(1, n+1) if n % d == 0 and all(o[i] == o[(i+d) % n] for i in range(n)))
random.seed(29)
for n, whole in ((6, True), (10, True), (13, False), (15, False)):
    by = {}
    if whole:
        openings = list(itertools.product((1, -1), repeat=n))
    else:
        openings = []
        for d in [d for d in range(1, n+1) if n % d == 0]:
            blocks = [b for b in itertools.product((1, -1), repeat=d) if rot_period(b * (n // d)) == d]
            pick = blocks if len(blocks) <= 40 else random.sample(blocks, 40)
            openings += [b * (n // d) for b in pick]
    for o in openings:
        d = rot_period(o); r = its_round(n, o)
        by.setdefault(d, {}).setdefault(r, 0); by[d][r] += 1
    rounds = sorted({r for d in by for r in by[d]})
    print(f"{n} mes ({'all' if whole else 'by rotation'} {len(openings)} openings): rounds {rounds}; by an opening's own repeat d: " +
          "; ".join(f"d {d}: " + ", ".join(f"{r} at {k}" for r, k in sorted(by[d].items())) for d in sorted(by)))
