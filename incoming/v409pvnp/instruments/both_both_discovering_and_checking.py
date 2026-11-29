"""Discovering and checking taking turns: a solver that alternates them, on two kinds of question.

The solver (CaDiCaL, through python-sat) takes turns: it discovers (sets a binary), checks (follows what the conditions
force, and finds a conflict), and each failed check is laid as a new condition that cuts away discovering it need not
redo. Counted: its conflicts, the failed checks.

Kind 1: drawn 3-place conditions with a planted marked opening, 4.2 conditions a binary.
Kind 2: n + 1 pigeons into n holes, a pigeon a hole, no hole two pigeons. It has no marked opening, and the reason is
        one line of counting. For this kind, a proof (Haken, 1985) shows that this turn-taking, at its best, needs
        a count of steps compounding with n.

    python3 -I incoming/v409pvnp/instruments/both_both_discovering_and_checking.py .

It needs one package outside the standard library, python-sat, laid with:  pip install python-sat
"""
import random, time
from pysat.solvers import Cadical153

def planted(n, rng):
    p = [rng.random() < 0.5 for _ in range(n)]
    cls = []
    while len(cls) < int(4.2 * n):
        vs = rng.sample(range(1, n + 1), 3); c = [v if rng.random() < 0.5 else -v for v in vs]
        if any((l > 0) == p[abs(l) - 1] for l in c): cls.append(c)
    return cls

def pigeons(n):
    var = lambda i, j: i * n + j + 1                       # pigeon i in hole j
    cls = [[var(i, j) for j in range(n)] for i in range(n + 1)]
    for j in range(n):
        for a in range(n + 1):
            for b in range(a + 1, n + 1): cls.append([-var(a, j), -var(b, j)])
    return cls

def run(cls):
    t = time.time()
    with Cadical153(bootstrap_with=cls) as s:
        ok = s.solve(); st = s.accum_stats()
    return ok, st.get("conflicts", 0), time.time() - t

rng = random.Random(17)
print("Kind 1, drawn conditions with a marked opening")
print(f"{'binaries':>9} {'openings':>12} {'conflicts':>10} {'seconds':>8}")
for n in (50, 200, 1000, 5000):
    ok, c, s = run(planted(n, rng))
    print(f"{n:>9,} {'2^' + str(n):>12} {c:>10,} {s:>8.2f}   found: {ok}", flush=True)
print()
print("Kind 2, n + 1 pigeons into n holes")
print(f"{'holes':>6} {'binaries':>9} {'conflicts':>12} {'seconds':>8} {'conflicts, one hole more':>26}")
prev = None
for n in range(6, 10):
    ok, c, s = run(pigeons(n))
    print(f"{n:>6} {n * (n + 1):>9} {c:>12,} {s:>8.2f} {'' if prev is None else f'x {c / prev:.1f}':>26}   found: {ok}", flush=True)
    prev = c
    if s > 150: break
