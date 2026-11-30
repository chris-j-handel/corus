import runpy
g = runpy.run_path("new_me_17b.py", run_name="lib8")
step, m = g["step"], g["m"]
def joins(a, b):
    soc, routes = m.two(a, b, "both observing")
    seen, own, t = {}, [], 0
    while True:
        key = m.key(soc)
        if key in seen: break
        seen[key] = t; own.append({kk: dict(v[0])["s"] for kk, v in soc.items()}); soc = step(soc, routes); t += 1
    own.append({kk: dict(v[0])["s"] for kk, v in soc.items()})
    T = len(own) - 1
    j = {}
    for k in own[0]:
        # the earliest now from which this me inverts at every now to the end
        first = T
        for i in range(T - 1, -1, -1):
            if own[i + 1][k] == -own[i][k]: first = i
            else: break
        j[k] = first + 1
    return j, seen[key] + 1
for a, b in [(3, 8), (5, 4), (2, 7)]:
    j, two = joins(a, b)
    A = [j[("A", i)] for i in range(1, a + 1)]; B = [j[("B", i)] for i in range(1, b + 1)]
    print(f"{a} and {b}: the two from {two}; A's mes join at {A}; B's at {B}")
pace = two_ok = True
bad = []
for a in range(2, 25):
    for b in range(2, 25):
        if a == b: continue
        j, two = joins(a, b)
        for tag, n in (("A", a), ("B", b)):
            seq = [j[(tag, i)] for i in range(1, n + 1)]
            if n >= 3 and any(seq[i + 1] - seq[i] != 2 for i in range(n - 1)):
                pace = False; bad.append((a, b, tag, seq[:6]))
        two_ok &= two == max(j.values()) + 1
print("one me every two nows along both spirals, from 3 mes:", pace, bad[:4], "| the two the now after the last me joins:", two_ok)
