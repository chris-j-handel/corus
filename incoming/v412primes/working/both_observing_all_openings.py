# Two spirals both observing, over all openings, by Exhibit ONE's living code: newborn pairs beside crossed pairs of one sum. Writes no file.
import glob, os, re, sys, itertools, time
root = sys.argv[1]
f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
ns = {}; exec(compile(re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1), "ex1", "exec"), ns)
def both(a, b, oa, ob):
    soc = {("A", i): ([("s", oa[i-1])], []) for i in range(1, a+1)}
    soc.update({("B", i): ([("s", ob[i-1])], []) for i in range(1, b+1)})
    r = {(("A", i), 9): ("A", i % a + 1) for i in range(1, a+1)}
    r.update({(("B", i), 9): ("B", i % b + 1) for i in range(1, b+1)})
    r[(("A", 1), 10)] = ("B", 1); r[(("B", 1), 10)] = ("A", 1)
    return soc, r
def key(soc): return tuple((k, tuple(sorted(a)), tuple(sorted(b))) for k, (a, b) in sorted(soc.items()))
def rnd(soc, routes, cap=5000):
    seen, m = {}, 0
    while m < cap:
        k = key(soc)
        if k in seen: return m - seen[k]
        seen[k] = m; soc = ns["_17_next_existing"](soc, routes); m += 1
    return None
for group in (((5, 7), (3, 9)), ((3, 11), (5, 9)), ((3, 13), (5, 11), (7, 9))):
    for a, b in group:
        t = time.time(); rounds = {}
        for o in itertools.product((1, -1), repeat=a + b):
            r = rnd(*both(a, b, o[:a], o[a:]))
            rounds[r] = rounds.get(r, 0) + 1
        print(f"{a} and {b}, the sum {a+b}, all {2**(a+b)} openings: rounds " + ", ".join(f"{r} at {k}" for r, k in sorted(rounds.items(), key=lambda x: (x[0] is None, x[0]))) + f"  ({time.time()-t:.0f}s)", flush=True)
