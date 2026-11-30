"""Exhibit ONE's resolver as it is, its spiral table's rows timed, and two rows past the table.

    python3 -I incoming/v413lean/instruments/resolver_rows_timed.py .
"""
import re, sys, time
from pathlib import Path
root = Path(sys.argv[1])
page = next(root.glob("Exhibit_ONE_Natural_Resolver_*.md"))
code = re.search(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S).group(1)
names = {}; exec(compile(code, str(page), "exec"), names)
step = names["_17_next_existing"]
S = "one sharing"
def opening(n): return {i: ([(S, -1 if i % 2 == 0 else 1)], []) for i in range(n)}
def couplings(n): return {(i, 9): (i + 1) % n for i in range(n)}
def frozen(soc): return tuple((s, tuple(sorted(p)), tuple(sorted(r))) for s, (p, r) in sorted(soc.items()))
def again(n):
    soc, c, seen, t = opening(n), couplings(n), {}, 0
    while True:
        k = frozen(soc)
        if k in seen: return seen[k], t - seen[k]
        seen[k] = t; soc = step(soc, c); t += 1
said = {1: 4, 2: 2, 3: 12, 4: 2, 5: 20, 6: 2, 7: 28, 8: 2, 9: 36, 10: 2, 11: 44, 17: 68, 59: 236, 101: 404}
total = 0.0
for n, b in said.items():
    t0 = time.perf_counter(); mu, lam = again(n); dt = time.perf_counter() - t0
    if n != 101: total += dt
    print(f"{n:>4} selves  again with {lam:>4}  {'is' if lam == b and mu == 1 else 'is-not'}  {dt*1000:8.2f} ms")
print(f"the table's 13 rows together: {total*1000:.1f} ms")
