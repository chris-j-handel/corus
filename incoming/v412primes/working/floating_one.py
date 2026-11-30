import runpy
g = runpy.run_path("new_me_17b.py", run_name="lib7")
step, m = g["step"], g["m"]
def check(a, b):
    soc, routes = m.two(a, b, "both observing")
    seen, hist, t = {}, [], 0
    while True:
        key = m.key(soc)
        if key in seen: break
        seen[key] = t; hist.append(soc); soc = step(soc, routes); t += 1
    start = seen[key]
    odd_mes = [(tag, 1) for tag, n in (("A", a), ("B", b)) if n % 2]
    ok = True
    for s in hist[start:]:
        own = {kk: dict(v[0])["s"] for kk, v in s.items()}
        total = sum(own.values())
        ok &= total == sum(own[k] for k in odd_mes)
    return ok
res = {(a, b): check(a, b) for a in range(2, 25) for b in range(2, 25) if a != b}
oe = [v for (a, b), v in res.items() if (a + b) % 2]
oo = [v for (a, b), v in res.items() if a % 2 and b % 2]
ee = [v for (a, b), v in res.items() if a % 2 == 0 and b % 2 == 0]
print("settled, the sum of all parities is the bubble me's own parity: odd and even", all(oe), "| two odd: the two bubbles' sum", all(oo), "| two even: 0", all(ee))
