import runpy, sys
sys.argv = ["x", "."]
src = open("incoming/v412primes/instruments/the_chain_fortified_at_the_ten_the_code_s_own_steps_at_all_numbers.py").read()
cut = src.index("ok_place, ok_lattice = True, True")
g = {"__name__": "dbg"}
exec(compile(src[:cut], "inst", "exec"), g)
pp = g["parted_places"]
from math import gcd
bad = []
for a in range(3, 15):
    for b in range(3, 15):
        if a == b: continue
        for tp in range(2, 2 * min(a, b) - 2):
            pl = pp(a, b, tp, tp + 2 * a * b + 3)
            for tag, n in (("A", a), ("B", b)):
                wrong = [(t, p, t // 2 % n + 1) for t, p in pl[tag] if t >= tp and p != t // 2 % n + 1]
                if wrong:
                    bad.append((a, b, tp, tag, wrong[:3]))
print(len(bad)); print(bad[:10])
