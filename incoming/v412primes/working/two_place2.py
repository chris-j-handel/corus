import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fast import *
SY = {1: "+", -1: "-", 0: "."}
bad = []
for m in range(1, 13):
    for k in range(1, 12):
        S, O, P = spirals([2, m], [1, -1], [((0, 0), (1, 0)), ((1, 0), (0, 0))])
        rows = []
        for t in range(k + 30):
            if t == k:
                P = {me: [p for p in ps if p[0] == me[0]] for me, ps in P.items()}
            rows.append((S[(0, 0)], S[(0, 1)], O[(0, 0)], O[(0, 1)]))
            S, O = step(S, O, P)
        tail = rows[k + 3:]
        if not all(s1 != s2 and o1 == -o2 for s1, s2, o1, o2 in tail):
            bad.append((m, k, [f"{SY[a]}{SY[b]}|{SY[c]}{SY[d]}" for a, b, c, d in rows[k:k + 8]]))
print(len(bad))
for b in bad[:12]: print(b)
