import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fast import *
SY = {1: "+", -1: "-", 0: "."}
def show(a, b, nows):
    S, O, P = spirals([a, b], [1, -1], [((0, 0), (1, 0)), ((1, 0), (0, 0))])
    for t in range(nows + 1):
        ra = "".join(SY[S[(0, i)]] + ("*" if O[(0, i)] else " ") for i in range(a))
        rb = "".join(SY[S[(1, i)]] + ("*" if O[(1, i)] else " ") for i in range(b))
        print(f"{t:3} A {ra} | B {rb}")
        S, O = step(S, O, P)
show(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
