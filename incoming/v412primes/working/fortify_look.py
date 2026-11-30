import importlib.util, os, sys
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p76 = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p76)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
step = ns["_17_next_existing"]
one = ns["_1_now_existing"]

# the per-me resolving, all its inputs: own parity +1/-1, the shares reaching it: none, one or two of -1,0,+1
import itertools
table = {}
for own in (1, -1):
    for k in range(0, 3):
        for shares in itertools.product((-1, 0, 1), repeat=k):
            out, newown = one([("s", own)], [("s", v) for v in shares])
            table[(own, shares)] = (dict(out).get("s"), dict(newown)["s"])
for k, v in sorted(table.items(), key=str):
    print(k, "->", v)
