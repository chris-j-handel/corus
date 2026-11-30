import sys
from math import gcd
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fast import *
def run_parted(a, b, tp, nows):
    S, O, P = spirals([a, b], [1, -1], [((0, 0), (1, 0)), ((1, 0), (0, 0))])
    hist = []
    for t in range(nows):
        if t == tp:
            P = {me: [p for p in ps if p[0] == me[0]] for me, ps in P.items()}
        hist.append((dict(S), dict(O)))
        S, O = step(S, O, P)
    return hist
def front(h, tag, n):
    S, O = h
    inv = [O[(tag, i)] != 0 for i in range(n)]
    f = [i for i in range(n) if inv[i - 1] and not inv[i]]
    return f[0] if len(f) == 1 else None
ok_front, ok_lattice, cases = True, True, 0
for a in range(3, 21):
    for b in range(3, 21):
        if a == b: continue
        top = 2 * min(a, b) - 3
        for tp in range(2, top + 1):
            nows = tp + 4 + 2 * a * b + 2
            h = run_parted(a, b, tp, nows)
            cells = set()
            for t in range(tp + (tp % 2), nows, 2):   # even nows from the parting
                j = t // 2
                fa, fb = front(h[t], 0, a), front(h[t], 1, b)
                ok_front &= fa == j % a and fb == j % b
                cells.add((fa, fb))
            ok_lattice &= (len(cells) == a * b) == (gcd(a, b) == 1)
            cases += 1
print("front at me j+1 at now 2j whenever parted:", ok_front, "| co-lattice whole iff coprime:", ok_lattice, "| cases", cases)
