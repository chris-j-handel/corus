import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fast import *
SY = {1: "+", -1: "-", 0: "."}
def bi(a, b, nows, part=None):
    S, O, P = spirals([a, b], [1, -1], [((0, 0), (1, 0)), ((1, 0), (0, 0))])
    rows = []
    for t in range(nows + 1):
        if part is not None and t == part:
            P = {me: [p for p in ps if p[0] == me[0]] for me, ps in P.items()}
        # the possibling reaching each me now: combine of its priors' outs
        c = {me: combine(O[p] for p in P[me]) for me in S}
        rows.append((dict(S), dict(O), c))
        S, O = step(S, O, P)
    return rows
for a, b in [(1, 3), (1, 4), (2, 3), (2, 5), (3, 4), (1, 1), (2, 2)]:
    print("pair", a, b)
    for t, (S, O, c) in enumerate(bi(a, b, 2 * max(a, b) + 6)):
        ra = "".join(SY[S[(0, i)]] + ("*" if O[(0, i)] else " ") for i in range(a))
        rb = "".join(SY[S[(1, i)]] + ("*" if O[(1, i)] else " ") for i in range(b))
        print(f"  {t:3} A {ra} reaching A1: {SY[c[(0,0)]]} | B {rb} reaching B1: {SY[c[(1,0)]]}  sum {sum(S.values()):+d}")
