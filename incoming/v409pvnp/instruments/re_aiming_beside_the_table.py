"""Re-aiming beside the table of cases: does continual re-aiming always beat going through the openings?

Re-aiming: stand at an opening; at a clause not met, other-than one of its places; after 3n steps begin a next universe
from a fresh opening, with no limit to the universes (Schoening, 1999). Counted: openings stood at until a marked one.
The table: the openings in an order, until a marked one; with one marked opening, (2^n + 1) / 2 in the mean.

Part 1: wirings of k-clauses, one marked opening planted, k = 3 to 6.
Part 2: a wiring of n-clauses, one per unmarked opening, each saying "not this opening". Only p is marked.
        At any unmarked opening exactly one clause is unmet, and all n places are in it.

    python3 -I incoming/v409pvnp/instruments/re_aiming_beside_the_table.py .
"""
import random, statistics, itertools

def re_aim(n, clauses_of_var, clauses, rng, cap):
    occ = clauses_of_var
    stood = 0
    while stood < cap:
        a = [rng.random() < 0.5 for _ in range(n)]
        true = [sum(a[v] == s for v, s in c) for c in clauses]
        unmet = {i for i, t in enumerate(true) if t == 0}
        stood += 1
        for _ in range(3 * n):
            if not unmet: return stood
            c = clauses[rng.choice(tuple(unmet))]
            v = rng.choice(c)[0]
            a[v] = not a[v]
            for ci, s in occ[v]:
                if a[v] == s:
                    true[ci] += 1
                    if true[ci] == 1: unmet.discard(ci)
                else:
                    true[ci] -= 1
                    if true[ci] == 0: unmet.add(ci)
            stood += 1
        if not unmet: return stood
    return cap

def occurrences(n, clauses):
    occ = [[] for _ in range(n)]
    for ci, c in enumerate(clauses):
        for v, s in c: occ[v].append((ci, s))
    return occ

rng = random.Random(17)
print("Part 1: k-clauses, one marked opening planted, n = 16 places; the table's mean is 32,768")
for k in (3, 4, 5, 6):
    got = []
    for w in range(12):
        p = [rng.random() < 0.5 for _ in range(16)]
        clauses = []
        while len(clauses) < int(16 * {3: 4.3, 4: 9.9, 5: 21, 6: 43}[k]):
            vs = rng.sample(range(16), k); c = [(v, rng.random() < 0.5) for v in vs]
            if any(p[v] == s for v, s in c): clauses.append(c)
        occ = occurrences(16, clauses)
        got += [re_aim(16, occ, clauses, rng, 10**7) for _ in range(5)]
    print(f"   k = {k}: re-aiming stood at, median {statistics.median(got):>9,.0f}   Schoening's bound grows as (2 - 2/k)^n = {(2 - 2/k):.3f}^n")

print()
print("Part 2: one clause per unmarked opening, 'not this opening'; only p is marked")
print(f"{'places':>7} {'the table, mean':>16} {'re-aiming, median':>18} {'re-aiming / table':>18}")
for n in (6, 8, 10, 12):
    p = tuple(rng.random() < 0.5 for _ in range(n))
    clauses = [[(v, not q[v]) for v in range(n)] for q in itertools.product((False, True), repeat=n) if q != p]
    occ = occurrences(n, clauses)
    if n <= 10:   # the wiring as said: one unmet clause at each unmarked opening, all n places in it
        for q in itertools.product((False, True), repeat=n):
            unmet = [c for c in clauses if not any(q[v] == s for v, s in c)]
            assert (len(unmet) == 0) == (q == p) and all(len(c) == n for c in unmet) and len(unmet) <= 1
    got = [re_aim(n, occ, clauses, rng, 10**8) for _ in range(31 if n <= 12 else 9)]
    table = ((1 << n) + 1) / 2
    print(f"{n:>7} {table:>16,.1f} {statistics.median(got):>18,.0f} {statistics.median(got) / table:>18.1f}", flush=True)
