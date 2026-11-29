"""A resolver following where neither way across is better, beside one following where one way is clearly better.

Both set one binary at a time, follow what the conditions then force, and step back at a broken condition.
They differ only in which binary they set next:
  neither way better: the binary whose two settings meet the most nearly equal count of the conditions still open
  one way better:     the binary most present in the shortest open conditions, its more present setting first
  drawn:              any open binary, drawn
Counted: binaries set, stepping backs included, to resolve the input. Inputs: n + 1 pigeons into n holes, which has no
marked candidate; and drawn 3-place conditions at 4.26 a binary, where marked and none are about equally likely.

    python3 -I incoming/v409pvnp/instruments/neither_way_better.py .
"""
import random, statistics, sys
sys.setrecursionlimit(100000)

def solve(n_vars, clauses, rule, rng, cap):
    count = [0]
    def pick(assign, open_cl):
        free = [v for v in range(1, n_vars + 1) if assign[v] is None]
        if rule == "drawn":
            v = rng.choice(free); return v, rng.random() < 0.5
        pos = {v: 0 for v in free}; neg = {v: 0 for v in free}; short = {v: 0.0 for v in free}
        for c in open_cl:
            lits = [l for l in c if assign[abs(l)] is None]
            w = 2.0 ** -len(lits)
            for l in lits:
                (pos if l > 0 else neg)[abs(l)] += 1; short[abs(l)] += w
        if rule == "neither":
            v = min(free, key=lambda v: (abs(pos[v] - neg[v]), -(pos[v] + neg[v]), v)); return v, True
        v = max(free, key=lambda v: (short[v], v)); return v, pos[v] >= neg[v]
    def propagate(assign):
        changed = True
        while changed:
            changed = False; open_cl = []
            for c in clauses:
                sat = False; free = []
                for l in c:
                    a = assign[abs(l)]
                    if a is None: free.append(l)
                    elif a == (l > 0): sat = True; break
                if sat: continue
                if not free: return None
                if len(free) == 1: assign[abs(free[0])] = free[0] > 0; changed = True
                open_cl.append(c)
        return open_cl
    def go(assign):
        open_cl = propagate(assign)
        if open_cl is None: return False
        if not open_cl: return True
        v, first = pick(assign, open_cl)
        for val in (first, not first):
            count[0] += 1
            if count[0] > cap: raise TimeoutError
            a2 = list(assign); a2[v] = val
            if go(a2): return True
        return False
    try:
        found = go([None] * (n_vars + 1))
    except TimeoutError:
        return None, cap
    return found, count[0]

def pigeons(n):
    var = lambda i, j: i * n + j + 1
    cls = [[var(i, j) for j in range(n)] for i in range(n + 1)]
    for j in range(n):
        for a in range(n + 1):
            for b in range(a + 1, n + 1): cls.append([-var(a, j), -var(b, j)])
    return n * (n + 1), cls

def drawn(n, rng):
    cls = []
    for _ in range(round(4.26 * n)):
        vs = rng.sample(range(1, n + 1), 3); cls.append([v if rng.random() < 0.5 else -v for v in vs])
    return n, cls

rng = random.Random(17)
CAP = 2_000_000
rules = ("one way better", "neither way better", "drawn")
key = {"one way better": "one", "neither way better": "neither", "drawn": "drawn"}
print("n + 1 pigeons into n holes: binaries set, stepping backs included")
print(f"{'holes':>6}" + "".join(f"{r:>22}" for r in rules))
for n in range(3, 8):
    nv, cls = pigeons(n)
    row = []
    for r in rules:
        got = [solve(nv, cls, key[r], rng, CAP)[1] for _ in range(1 if r != "drawn" else 3)]
        m = statistics.median(got); row.append(f"{m:>21,.0f}{'+' if m >= CAP else ' '}")
    print(f"{n:>6}" + "".join(row), flush=True)
print()
print("drawn 3-place conditions at 4.26 a binary: binaries set, median of 12 inputs")
print(f"{'binaries':>9}" + "".join(f"{r:>22}" for r in rules))
for n in (20, 30, 40, 50):
    inputs = [drawn(n, rng) for _ in range(12)]
    row = []
    for r in rules:
        got = [solve(nv, cls, key[r], rng, CAP)[1] for nv, cls in inputs]
        m = statistics.median(got); row.append(f"{m:>21,.0f}{'+' if m >= CAP else ' '}")
    print(f"{n:>9}" + "".join(row), flush=True)
