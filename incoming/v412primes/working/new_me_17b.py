import runpy
g = runpy.run_path("sharing_7_15.py", run_name="lib")
setup, step, m = g["setup"], g["step"], g["m"]
def kinds(soc):
    out = {}
    for k, (prior, got) in soc.items():
        own = dict(prior)["s"]; sh = None
        for kk, v in got:
            if v == 0: continue
            if sh is None: sh = 1 if v > 0 else -1
            elif (sh > 0) != (v > 0): sh = 0
        out[k] = "none" if not sh else ("same" if (sh > 0) == (own > 0) else "other-than")
    return out
def run(a, b, cap=3000):
    soc, routes = setup(a, b, 1, 1)
    hist, seen, t = [], {}, 0
    while t < cap:
        k = m.key(soc)
        if k in seen: break
        seen[k] = t; hist.append(kinds(soc)); soc = step(soc, routes); t += 1
    start = seen[k]
    # the earliest now from which no me has the same at 7 and 15, to the round's end
    first = next(i for i in range(len(hist)) if all("same" not in h.values() for h in hist[i:]))
    nones = {kk for h in hist[start:] for kk, v in h.items() if v == "none"}
    return first + 1, sorted(nones)
for a, b in [(23, 128), (105, 128), (61, 64), (7, 160), (3, 5)]:
    f, nones = run(a, b)
    print(a, b, "no same at 7 and 15 from the now", f, "| twice the sum less 1:", 2 * (a + b) - 1, "| nothing shared, in the round, at:", nones)
