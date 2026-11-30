import runpy
g = runpy.run_path("new_me_17b.py", run_name="lib2")
run = g["run"]
rows = {}
for a in range(2, 13):
    for b in range(2, 13):
        if a == b: continue
        f, nones = run(a, b)
        rows[(a, b)] = (f == 2 * (a + b) - 2, tuple(sorted(t for t, i in nones)))
def pat(a, b):
    exp = tuple(sorted(t for t, n in (("A", a), ("B", b)) if n % 2 == 1))
    return exp
print("no same at 7 and 15 from the now before the two, at all pairs:", all(v[0] for v in rows.values()))
print("nothing shared in the round exactly at the me 1 of each odd number:", all(v[1] == pat(a, b) for (a, b), v in rows.items()))
print("other pairs:", [(k, v[1]) for k, v in rows.items() if v[1] != pat(*k)][:12])
