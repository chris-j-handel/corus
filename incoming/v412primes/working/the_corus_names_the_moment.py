# Two spirals of mes both observing, by Exhibit ONE's living code, as the 76th drawing's check builds them; executed apart. Writes no file.
import glob, os, re, sys, time
root = sys.argv[1]
f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
ns = {}; exec(compile(re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1), "ex1", "exec"), ns)
def spiral(n, tag):
    o = [-1] + [1] * (n - 1)
    return ({(tag, i): ([("s", o[i - 1])], []) for i in range(1, n + 1)}, {((tag, i), 9): (tag, i % n + 1) for i in range(1, n + 1)})
def both(a, b):
    sa, ra = spiral(a, "A"); sb, rb = spiral(b, "B"); r = {**ra, **rb}
    r[(("A", 1), 10)] = ("B", 1); r[(("B", 1), 10)] = ("A", 1)
    return {**sa, **sb}, r
def key(soc): return tuple((str(k), tuple(sorted(a)), tuple(sorted(b))) for k, (a, b) in sorted(soc.items(), key=lambda kv: str(kv[0])))
def the_round(soc, routes, cap=3000):
    seen, m = {}, 0
    while m < cap:
        k = key(soc)
        if k in seen: return m - seen[k], seen[k] + 1
        seen[k] = m; soc = ns["_17_next_existing"](soc, routes); m += 1
    return None, None
pairs = [(103, 107), (101, 109), (97, 113), (73, 137), (89, 121), (41, 169), (9, 15), (15, 21), (25, 35), (21, 27)]
for p, q in pairs:
    t = time.time(); r, m = the_round(*both(p, q))
    print(f"{p} and {q}, the sum {p+q}: the round {r} from moment {m}; twice the sum less 1 is {2*(p+q)-1}: {'is' if (r == 2 and m == 2*(p+q)-1) else 'is-not'}  ({time.time()-t:.0f}s)", flush=True)
