import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fast import *
ok_other, ok_noplace, ok_sym = True, True, True
for m in range(1, 13):
    for k in range(0, 12):
        S, O, P = spirals([2, m], [1, -1], [((0, 0), (1, 0)), ((1, 0), (0, 0))])
        for t in range(k + 30):
            if t == k:
                P = {me: [p for p in ps if p[0] == me[0]] for me, ps in P.items()}
            if t >= k + 3:
                s1, s2 = S[(0, 0)], S[(0, 1)]
                ok_other &= s1 != s2
                # inbox of me1 = out of me2 (after parting), inbox of me2 = out of me1
                # state (own, inbox): me1 (s1, O2), me2 (s2, O1); -sigma S = S means me2 = -me1: s2 = -s1 and O1 = -O2
                ok_sym &= s2 == -s1 and O[(0, 0)] == -O[(0, 1)]
            S, O = step(S, O, P)
        if k == 0:
            pass
print("two mes other-than one another from three nows after the parting:", ok_other, "| state one me along inverted its own:", ok_sym)
