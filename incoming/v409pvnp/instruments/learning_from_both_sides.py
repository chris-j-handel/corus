"""Learning from both sides, carried through the whole search.

At a binary, set it one way; if that fails, the failure gives a reason: a condition broken by the choices so far.
Set it the other way; if that fails too, it gives a second reason. Together they give a new condition, the two
reasons joined with the binary taken out, broken by the choices before this binary. It is kept, and used everywhere
after: the search carries what it has learned from both sides. Choosing the next binary is as before:
neither way better, or one way better. Counted: binaries set, and conditions learned.

    python3 -I incoming/v409pvnp/instruments/learning_from_both_sides.py .
"""
import sys
sys.setrecursionlimit(100000)

def solve(n_vars, base, rule, cap):
    learned = []; count = [0]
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
    def pick(assign):
        free = [v for v in range(1, n_vars + 1) if v not in assign]
        pos = {v: 0 for v in free}; neg = {v: 0 for v in free}; short = {v: 0.0 for v in free}
        for c in base + learned:
            if any(assign.get(abs(l)) == (l > 0) for l in c): continue
            lits = [l for l in c if abs(l) not in assign]; w = 2.0 ** -max(1, len(lits))
            for l in lits:
                (pos if l > 0 else neg)[abs(l)] += 1; short[abs(l)] += w
        if rule == "neither": v = min(free, key=lambda v: (abs(pos[v] - neg[v]), -(pos[v] + neg[v]), v)); return v, True
        v = max(free, key=lambda v: (short[v], v)); return v, pos[v] >= neg[v]
    def go(assign, reason):
        bad = propagate(assign, reason)
        if bad is not None: return False, explain(bad, reason)
        if len(assign) == n_vars: return True, None
        v, first = pick(assign)
        reasons = []
        for val in (first, not first):
            count[0] += 1
            if count[0] > cap: raise TimeoutError
            a2 = dict(assign); a2[v] = val; r2 = dict(reason)
            ok, why = go(a2, r2)
            if ok: return True, None
            if v not in {abs(l) for l in why}: return False, why      # this side's reason is not about v: it holds before v
            reasons.append(why)
        joined = sorted({l for r in reasons for l in r if abs(l) != v}, key=abs)
        learned.append(joined)
        return False, joined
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

CAP = 3_000_000
print("n + 1 pigeons into n holes, learning from both sides, carried through the whole search")
print(f"{'holes':>6} {'neither way better: set':>25} {'learned':>9} {'one way better: set':>21} {'learned':>9}")
prev = None
for n in range(3, 7):
    nv, cls = pigeons(n)
    a = solve(nv, cls, "neither", CAP); b = solve(nv, cls, "one", CAP)
    note = "" if prev is None else f"   per hole: x{a[1] / prev[0]:.1f} and x{b[1] / prev[1]:.1f}"
    print(f"{n:>6} {a[1]:>25,} {a[2]:>9,} {b[1]:>21,} {b[2]:>9,}{note}", flush=True)
    prev = (a[1], b[1])
