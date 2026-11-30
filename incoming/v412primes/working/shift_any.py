import sys, random, itertools
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fast import *
# a lone spiral from ANY state (parities and outs): does S(t+2) = - shift S(t) hold, and from which now?
def lone(n, s, o):
    S = {(0, i): s[i] for i in range(n)}; O = {(0, i): o[i] for i in range(n)}
    P = {(0, i): [(0, (i - 1) % n)] for i in range(n)}
    return S, O, P
def run(n, s, o, nows):
    S, O, P = lone(n, s, o)
    hist = []
    for t in range(nows):
        hist.append(([S[(0, i)] for i in range(n)], [O[(0, i)] for i in range(n)]))
        S, O = step(S, O, P)
    return hist
def shifted_inverted(st):
    s, o = st
    return ([-s[i - 1] for i in range(len(s))], [-o[i - 1] for i in range(len(o))])
worst = {}
for n in range(2, 11):
    first = 0
    # all states where outs are 0 or equal to the me's parity (reachable kind), and also arbitrary outs
    for s in itertools.product((1, -1), repeat=n):
        for o in itertools.product((0, 1, -1), repeat=n):
            h = run(n, list(s), list(o), 12)
            ok_from = None
            for t0 in range(0, 8):
                if all(h[t + 2] == shifted_inverted(h[t]) for t in range(t0, 10)):
                    ok_from = t0; break
            first = max(first, ok_from if ok_from is not None else 99)
    worst[n] = first
    print(n, "shift identity from now", first, "at the latest, over all states", flush=True)
