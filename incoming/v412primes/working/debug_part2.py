import sys
sys.argv = ["x", "."]
src = open("incoming/v412primes/instruments/the_chain_fortified_at_the_ten_the_code_s_own_steps_at_all_numbers.py").read()
cut = src.index("ok_place, ok_lattice = True, True")
g = {"__name__": "dbg"}
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src[:cut], "inst", "exec"), g)
build, step, states = g["build"], g["step"], g["states"]
a, b, tp = 4, 5, 5
soc, routes = build(a, b)
for t in range(14):
    if t == tp:
        routes = {k: v for k, v in routes.items() if k[1] != 10}
        print("parted")
    print(t, [o for o, _ in states(soc, "A", a)], [i for _, i in states(soc, "A", a)])
    soc = step(soc, routes)
print(g["parted_places"](a, b, tp, 14)["A"])
