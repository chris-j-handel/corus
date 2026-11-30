import glob, os, re, sys, time
root = sys.argv[1]
f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
ns = {}
exec(compile(re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1), "exhibit_one_living", "exec"), ns)
def spiral(n, tag):
    o = [-1] + [1] * (n - 1)
    return ({(tag, i): ([("s", o[i - 1])], []) for i in range(1, n + 1)}, {((tag, i), 9): (tag, i % n + 1) for i in range(1, n + 1)})
def observing(a, b):
    sa, ra = spiral(a, "A"); sb, rb = spiral(b, "B"); r = {**ra, **rb}
    r[(("A", 1), 10)] = ("B", 1); r[(("B", 1), 10)] = ("A", 1)
    return {**sa, **sb}, r
def key(soc):
    return tuple((k, tuple(sorted(a)), tuple(sorted(b))) for k, (a, b) in sorted(soc.items()))
def moment_of_the_two(soc, routes):
    seen, m = {}, 0
    while m < 5000:
        k = key(soc)
        if k in seen:
            return m - seen[k], seen[k] + 1
        seen[k] = m; soc = ns["_17_next_existing"](soc, routes); m += 1
def parts(x):
    c, y, p = 0, x, 2
    while p * p <= y:
        while y % p == 0: y //= p; c += 1
        p += 1
    return c + (1 if y > 1 else 0)
t = time.time()
out = {}
for x in range(2, 59):
    out[x] = moment_of_the_two(*observing(x, 60 - x))
kinds = {}
for x, v in out.items():
    k = (parts(x), parts(60 - x))
    kinds.setdefault(v, set()).add(k)
for v, ks in sorted(kinds.items()):
    print(v, sorted(ks))
print(round(time.time() - t, 1), "s")
print("one and two:", [(x, 60 - x, out[x]) for x in range(2, 59) if parts(x) == 1 and parts(60 - x) == 2])
