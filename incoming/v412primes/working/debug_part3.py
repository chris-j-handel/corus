import sys, io, contextlib
sys.argv = ["x", "."]
src = open("incoming/v412primes/instruments/the_chain_fortified_at_the_ten_the_code_s_own_steps_at_all_numbers.py").read()
cut = src.index("ok_place, ok_lattice = True, True")
g = {"__name__": "dbg"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src[:cut], "inst", "exec"), g)
pp = g["parted_places"]
for a in range(3, 11):
    b = 13
    row = []
    for tp in range(0, 2 * a + 2):
        pl = pp(a, b, tp, tp + 4 * a + 4)["A"]
        good = all(p == t // 2 % a + 1 for t, p in pl if t >= tp)
        none = all(p is None for t, p in pl if t > tp + 2)
        row.append("P" if good else "-" if none else "?")
    print(a, "".join(row), " (parting after the shares of now 0,1,2,... have crossed)")
