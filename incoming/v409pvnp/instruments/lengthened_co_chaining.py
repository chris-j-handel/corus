"""Lengthened co-chaining: every link of a chain of joined reasons kept and carried, beside the chain's last link alone.

As learning_from_both_sides.py, one way better. In the lengthened form, explaining a broken condition joins it with the
reasons of its forced binaries one at a time, and every condition along that chain is kept, as well as the joined
condition at a binary whose two sides both failed. Counted: binaries set, and conditions kept.

    python3 -I incoming/v409pvnp/instruments/lengthened_co_chaining.py .
"""
import sys
sys.setrecursionlimit(100000)

def solve(n_vars, base, long_chain, cap):
    learned = []; seen = set(); count = [0]
    def keep(c):
        k = frozenset(c)
        if k not in seen: seen.add(k); learned.append(sorted(c, key=abs))
    def propagate(assign, reason):
        while True:
            unit = None
            for c in base + learned:
                sat = False; free = []
                for l in c:
                    a = assign.get(abs(l))
                    if a is None: free.append(l)
                    elif a == (l > 0): sat = True; break
                if sat: continue
                if not free: return c
                if len(free) == 1 and unit is None: unit = (free[0], c)
            if unit is None: return None
            l, c = unit; assign[abs(l)] = l > 0; reason[abs(l)] = c
    def explain(c, reason):
        c = set(c)
        while True:
            forced = [l for l in c if abs(l) in reason]
            if not forced: return sorted(c, key=abs)
            l = forced[0]; c.discard(l)
            c |= {m for m in reason[abs(l)] if abs(m) != abs(l)}
            if long_chain: keep(c)
    def pick(assign):
        free = [v for v in range(1, n_vars + 1) if v not in assign]
        pos = {v: 0 for v in free}; neg = {v: 0 for v in free}; short = {v: 0.0 for v in free}
        for c in base + learned:
            if any(assign.get(abs(l)) == (l > 0) for l in c): continue
            lits = [l for l in c if abs(l) not in assign]; w = 2.0 ** -max(1, len(lits))
            for l in lits:
                (pos if l > 0 else neg)[abs(l)] += 1; short[abs(l)] += w
        v = max(free, key=lambda v: (short[v], v)); return v, pos[v] >= neg[v]
    def go(assign, reason):
        bad = propagate(assign, reason)
        if bad is not None: return False, explain(bad, reason)
        if len(assign) == n_vars: return True, None
        v, first = pick(assign); reasons = []
        for val in (first, not first):
            count[0] += 1
            if count[0] > cap: raise TimeoutError
            a2 = dict(assign); a2[v] = val
            ok, why = go(a2, dict(reason))
            if ok: return True, None
            if v not in {abs(l) for l in why}: return False, why
            reasons.append(why)
        joined = {l for r in reasons for l in r if abs(l) != v}
        keep(joined)
        return False, sorted(joined, key=abs)
    try:
        found, _ = go({}, {})
    except TimeoutError:
        return None, cap, len(learned)
    return found, count[0], len(learned)

def pigeons(n):
    var = lambda i, j: i * n + j + 1
    cls = [[var(i, j) for j in range(n)] for i in range(n + 1)]
    for j in range(n):
        for a in range(n + 1):
            for b in range(a + 1, n + 1): cls.append([-var(a, j), -var(b, j)])
    return n * (n + 1), cls

print("n + 1 pigeons into n holes, one way better")
print(f"{'holes':>6} {'last link only: set':>21} {'kept':>7} {'every link kept: set':>22} {'kept':>7}")
prev = None
for n in range(3, 6):
    nv, cls = pigeons(n)
    a = solve(nv, cls, False, 3_000_000); b = solve(nv, cls, True, 3_000_000)
    note = "" if prev is None else f"   per hole: x{a[1] / prev[0]:.1f} and x{b[1] / prev[1]:.1f}"
    print(f"{n:>6} {a[1]:>21,} {a[2]:>7,} {b[1]:>22,} {b[2]:>7,}{note}", flush=True)
    prev = (a[1], b[1])
