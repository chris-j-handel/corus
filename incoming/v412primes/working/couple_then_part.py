import runpy
g = runpy.run_path("uniform.py", run_name="libu2")
build, step, m = g["build"], g["step"], g["m"]
def lone(own, n):
    plus = [i for i in range(n) if own[i] > 0]; minus = [i for i in range(n) if own[i] < 0]
    return plus[0] if len(plus) == 1 else minus[0] if len(minus) == 1 else None
def trial(a, b, k, show=False):
    soc, routes = build(a, b, 1, -1, "both observing")
    for _ in range(k):
        soc = step(soc, routes)
    routes = {kk: v for kk, v in routes.items() if kk[1] != 10}      # parted: side by side
    out = {}
    for tag, n in (("A", a), ("B", b)):
        places = []
        s = soc
        for t in range(4 * n + 6):
            own = [dict(s[(tag, i)][0])["s"] for i in range(1, n + 1)]
            places.append(lone(own, n))
            s = step(s, routes)
        out[tag] = places
    return out
for k in (1, 2, 3, 4):
    o = trial(3, 8, k)
    print("bi-coupled for", k, "nows, then parted:", "A lone places", o["A"][:14], "| B", o["B"][:14])
