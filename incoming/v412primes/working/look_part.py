import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fast import *
SY = {1: "+", -1: "-", 0: "."}
a, b, tp, nows = map(int, sys.argv[1:5])
S, O, P = spirals([a, b], [1, -1], [((0, 0), (1, 0)), ((1, 0), (0, 0))])
for t in range(nows + 1):
    if t == tp:
        P = {me: [p for p in ps if p[0] == me[0]] for me, ps in P.items()}
        print("    parted")
    ra = "".join(SY[S[(0, i)]] + ("*" if O[(0, i)] else " ") for i in range(a))
    print(f"{t:3} A {ra}")
    S, O = step(S, O, P)
