import importlib.util, os, itertools, time
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
step = ns["_17_next_existing"]

def setup(a, b, ia, ib):
    soc = {}
    for tag, n, i0 in (("A", a, ia), ("B", b, ib)):
        for i in range(1, n + 1):
            soc[(tag, i)] = ([("s", -1 if i == i0 else 1)], [])
    routes = {((t, i), 9): (t, i % n + 1) for t, n in (("A", a), ("B", b)) for i in range(1, n + 1)}
    routes[(("A", 1), 10)] = ("B", 1); routes[(("B", 1), 10)] = ("A", 1)
    return soc, routes

def sharings(soc):
    """at all mes: the me's own parity (7) beside the parity shared to it (15): other-than, same, or none"""
    out = {"other-than": 0, "same": 0, "none": 0}
    for k, (prior, got) in soc.items():
        own = dict(prior)["s"]
        sh = None
        for kk, v in got:
            if v == 0: continue
            if sh is None: sh = 1 if v > 0 else -1
            elif (sh > 0) != (v > 0): sh = 0
        if not sh: out["none"] += 1
        elif (sh > 0) == (own > 0): out["same"] += 1
        else: out["other-than"] += 1
    return out

def steady(a, b, ia, ib, cap=4000):
    soc, routes = setup(a, b, ia, ib)
    seen, t, hist = {}, 0, []
    while t < cap:
        k = m.key(soc)
        if k in seen: break
        seen[k] = t; hist.append(soc); soc = step(soc, routes); t += 1
    start = seen[k]
    loop = hist[start:]
    same_ever = any(sharings(s)["same"] for s in loop)
    allturn = all(sharings(s)["same"] == 0 for s in loop)
    return t - start, start + 1, allturn

t0 = time.time()
res = {}
for a in range(2, 10):
    for b in range(a + 1, 11):
        kinds = []
        for ia in range(1, a + 1):
            for ib in range(1, b + 1):
                r, s, allturn = steady(a, b, ia, ib)
                kinds.append(allturn)
        res[(a, b)] = (all(kinds), any(kinds))
oe = {k: v for k, v in res.items() if (k[0] + k[1]) % 2 == 1}
same = {k: v for k, v in res.items() if (k[0] + k[1]) % 2 == 0}
print("one odd and one even: a new me at all mes at all nows, from all one-me openings:", all(v[0] for v in oe.values()), "| at some openings:", all(v[1] for v in oe.values()))
print("both odd or both even:", all(v[0] for v in same.values()), "| at some openings:", all(v[1] for v in same.values()))
print("pairs where not at all openings:", [k for k, v in res.items() if not v[0]][:20])
print(round(time.time() - t0), "s")

# a number with itself, and one observing
same_self = {a: [steady(a, a, ia, ib)[2] for ia in range(1, a + 1) for ib in range(1, a + 1)] for a in range(2, 11)}
print("a number with itself, a new me at all mes at all nows:", {a: (all(v), any(v)) for a, v in same_self.items()})
