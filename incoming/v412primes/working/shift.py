import importlib.util, os
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
step = ns["_17_next_existing"]
def state(soc, n):
    own = [dict(soc[("A", i)][0])["s"] for i in range(1, n + 1)]
    got = []
    for i in range(1, n + 1):
        g = [v for _, v in soc[("A", i)][1] if v != 0]
        got.append(g[0] if g else 0)
    return own, got
res = {}
for n in range(3, 30):
    soc, routes = m.spiral(n, "A")
    sts = []
    for t in range(6 * n):
        sts.append(state(soc, n)); soc = step(soc, routes)
    # is the state two nows on the state now moved one me along, inverted?
    def moved(s, k, sign):
        own, got = s
        return ([sign * own[(i - k) % n] for i in range(n)], [sign * got[(i - k) % n] for i in range(n)])
    fits = {}
    for sign in (1, -1):
        fits[sign] = [t for t in range(len(sts) - 2) if sts[t + 2] == moved(sts[t], 1, sign)]
    best = max(fits, key=lambda s: len(fits[s]))
    first = min(fits[best]) if fits[best] else None
    res[n] = (best, first, all(t in fits[best] for t in range(first, len(sts) - 2)) if first is not None else False)
print(res)
