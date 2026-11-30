"""A fast resolver of spirals by the per-me rule read off Exhibit ONE's code: a me rests (shares 0, keeps its parity) iff the
shares reaching it, zeros dropped and conflicts cancelling, come to its own parity; else it inverts and shares its new parity."""
def combine(vals):
    c = None
    for v in vals:
        if v == 0: continue
        if c is None: c = v
        elif c != v: return 0
    return c or 0

def step(S, O, priors):
    # S, O: dict me -> parity, out; priors: dict me -> list of priors
    NS, NO = {}, {}
    for me in S:
        c = combine(O[p] for p in priors[me])
        if c == S[me]:
            NS[me], NO[me] = S[me], 0
        else:
            NS[me], NO[me] = -S[me], -S[me]
    return NS, NO

def spirals(sizes, openings, couples):
    S, O, P = {}, {}, {}
    for t, (n, op) in enumerate(zip(sizes, openings)):
        for i in range(n):
            S[(t, i)] = op[i] if isinstance(op, (list, tuple)) else op
            O[(t, i)] = 0
            P[(t, i)] = [(t, (i - 1) % n)]
    for (x, y) in couples:          # x reaches y across
        P[y].append(x)
    return S, O, P
