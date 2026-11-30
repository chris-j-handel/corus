import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fast import *
def parted_rounds(a, b, tp):
    S, O, P = spirals([a, b], [1, -1], [((0, 0), (1, 0)), ((1, 0), (0, 0))])
    for _ in range(tp):
        S, O = step(S, O, P)
    P = {me: [p for p in ps if p[0] == me[0]] for me, ps in P.items()}
    for _ in range(3):
        S, O = step(S, O, P)
    rounds = []
    for t, n in ((0, a), (1, b)):
        st0 = tuple((S[(t, i)], O[(t, i)]) for i in range(n))
        S2, O2, r = dict(S), dict(O), 0
        while True:
            S2, O2 = step(S2, O2, P); r += 1
            if tuple((S2[(t, i)], O2[(t, i)]) for i in range(n)) == st0:
                break
        rounds.append(r)
    return rounds
full = lambda n: 4 * n if n % 2 else 2 * n
for a in range(2, 13):
    row = []
    for tp in range(1, 2 * a + 3):
        r = parted_rounds(a, 3 if a != 3 else 4, tp)[0]
        row.append("F" if r == full(a) else str(r))
    print(f"a={a:2} rounds after parting at now 1..{2*a+2}:", " ".join(row))
