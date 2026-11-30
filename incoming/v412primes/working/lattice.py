import importlib.util, os
from math import gcd
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
at = lambda a, b, way, cap=30000: m.the_round(ns, *m.two(a, b, way), cap=cap)
for a, b in [(3, 6), (4, 6), (3, 8), (23, 128), (5, 12), (9, 12)]:
    r = at(a, b, "side by side")[0]
    print(a, b, "side by side, the same again after", r, "| four times the two multiplied:", 4 * a * b, "| shared prime:", gcd(a, b) > 1)
alone = {}
for n in range(2, 13):
    soc, routes = m.spiral(n, "A")
    alone[n] = m.the_round(ns, soc, routes)[0]
print("a spiral alone comes back after:", alone, "| four times at odd, twice at even:", all(alone[n] == (4 * n if n % 2 else 2 * n) for n in alone))
