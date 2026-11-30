import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fast import *
def form(i, t, sigma):
    if t == 0: return sigma, None
    k, alt = t // 2, (-1) ** (i - 1)
    if t % 2:
        p = -alt if i <= k else -(-1) ** k
        return sigma * p, sigma * p
    return (sigma * alt, sigma * alt) if i <= k else (sigma * (-1) ** k, 0)
def lone_from(st, nows):
    # st: list of (own, out_prior) — me i's own parity and the share reaching it (code semantics: its inbox)
    n = len(st)
    # fast resolver needs outs of priors: me i's inbox = combine of shares; for A_1 two shares
    par = [[o for o, _ in st]]
    own = [o for o, _ in st]
    inbox = [sh for _, sh in st]
    for _ in range(nows):
        new_own, outs = [], []
        for i in range(n):
            c = combine(inbox[i])
            if c == own[i]:
                new_own.append(own[i]); outs.append(0)
            else:
                new_own.append(-own[i]); outs.append(-own[i])
        own = new_own
        inbox = [(outs[i - 1],) for i in range(n)]
        par.append(list(own))
    return par
def cases(big):
    sigs, ok = set(), True
    for a in range(3, big + 1):
        for tp in range(1, 2 * a - 3):
            st = []
            for i in range(1, a + 1):
                sh = (form(i - 1, tp, 1)[1],) if i > 1 else tuple(sorted((form(a, tp, 1)[1], form(1, tp, -1)[1])))
                st.append((form(i, tp, 1)[0], sh))
            par = lone_from(st, 6)
            for i in range(a):
                win = tuple(st[(i - d) % a] for d in range(7))
                for dt in range(1, 6):
                    t = tp + dt
                    if t % 2: continue
                    inv = [par[dt][x] != par[dt - 1][x] for x in range(a)]
                    is_place = inv[i - 1] and not inv[i]
                    d = ((i + 1) - (t // 2 % a + 1)) % a
                    d = d - a if d > a // 2 else d
                    d = max(-8, min(8, d))
                    ok &= is_place == (d == 0)
                    sigs.add((dt, win, d))
    return sigs, ok
for big in (14, 20, 30, 40, 60):
    s, ok = cases(big)
    print(big, len(s), ok)
