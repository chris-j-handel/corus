import runpy
g = runpy.run_path("new_me_17b.py", run_name="lib3")
setup, step, m, kinds = g["setup"], g["step"], g["m"], g["kinds"]
ok_all = True
for a in range(2, 13):
    for b in range(2, 13):
        if a == b: continue
        soc, routes = setup(a, b, 1, 1)
        seen, hist, t = {}, [], 0
        while True:
            k = m.key(soc)
            if k in seen: break
            seen[k] = t; hist.append(kinds(soc)); soc = step(soc, routes); t += 1
        loop = hist[seen[k]:]
        for tag, n in (("A", a), ("B", b)):
            every = all(h[(tag, 1)] == "none" for h in loop)
            ok_all &= (every == (n % 2 == 1))
print("in the round, at every now, the odd number's bi-coupled me has nothing shared, and the even's never:", ok_all)
