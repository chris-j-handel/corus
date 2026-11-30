import importlib.util, os, random, sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from fast import *
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p76 = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p76)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
cstep = ns["_17_next_existing"]
random.seed(1)
bad = 0
for trial in range(300):
    a, b = random.randint(2, 9), random.randint(2, 9)
    oa = [random.choice((1, -1)) for _ in range(a)]
    ob = [random.choice((1, -1)) for _ in range(b)]
    way = random.choice((0, 1, 2))
    couples = [] if way == 0 else [((0, 0), (1, 0))] if way == 1 else [((0, 0), (1, 0)), ((1, 0), (0, 0))]
    S, O, P = spirals([a, b], [oa, ob], couples)
    soc = {(t, i + 1): ([("s", S[(ti, i)])], []) for ti, t in enumerate("AB") for i in range([a, b][ti])}
    routes = {((t, i + 1), 9): (t, (i + 1) % n + 1) for t, n in (("A", a), ("B", b)) for i in range(n)}
    if way >= 1: routes[(("A", 1), 10)] = ("B", 1)
    if way == 2: routes[(("B", 1), 10)] = ("A", 1)
    for now in range(40):
        soc = cstep(soc, routes)
        S, O = step(S, O, P)
        for ti, t in enumerate("AB"):
            for i in range([a, b][ti]):
                if dict(soc[(t, i + 1)][0])["s"] != S[(ti, i)]:
                    bad += 1
print("mismatches", bad)
