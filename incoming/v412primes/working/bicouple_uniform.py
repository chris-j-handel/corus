import runpy
g = runpy.run_path("uniform.py", run_name="libu")
build, step, m = g["build"], g["step"], g["m"]
def round_of(a, b, oa=1, ob=-1, cap=20000):
    soc, routes = build(a, b, oa, ob, "both observing")
    seen, t, hist = {}, 0, []
    while t < cap:
        k = m.key(soc)
        if k in seen: return t - seen[k], seen[k] + 1, hist
        seen[k] = t; hist.append({kk: dict(v[0])["s"] for kk, v in soc.items()}); soc = step(soc, routes); t += 1
    return None, None, hist
for a, b in [(3, 8), (5, 4), (7, 2), (3, 5), (4, 6), (3, 6), (5, 7), (2, 3)]:
    per, start, hist = round_of(a, b)
    print(f"{a},{b}: round {per} from now {start}; twice the sum less 1 = {2*(a+b)-1}")
per, start, hist = round_of(3, 8)
for t in range(0, 26):
    h = hist[t]
    print(t + 1, "".join("+" if h[("A", i)] > 0 else "-" for i in range(1, 4)), "|", "".join("+" if h[("B", i)] > 0 else "-" for i in range(1, 9)))
