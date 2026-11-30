import importlib.util, os, sys, time
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
def at(a, b, way, cap=20000):
    return m.the_round(ns, *m.two(a, b, way), cap=cap)
t0 = time.time()
pairs = [(23, 128), (105, 128), (3, 200), (61, 64), (7, 160)]
for a, b in pairs:
    print("both observing", a, b, at(a, b, "both observing", 6000), "twice the sum less 1:", 2 * (a + b) - 1)
def lines_through(x, primes):
    if x % 2 == 0: return [2]
    return [q for q in primes if q * q <= x and at(q, x, "one observing")[1] == 6 * x + 1]
def truly(x):
    return [q for q in range(2, x) if x % q == 0 and all(q % r for r in range(2, q))][:3]
for a, b in [(23, 128), (3, 200)]:
    for who, other in ((a, b), (b, a)):
        own = [q for q in range(3, who + 1) if all(q % r for r in range(2, q))]
        lo, hi = other - 10, other + 12
        found = {x: lines_through(x, own) for x in range(max(2, lo), hi)}
        living = [x for x, L in found.items() if not L]
        ok = all((not L) == (not truly(x)) for x, L in found.items() if x > 1)
        print(f"{who}'s own primes observing around {other}: living {living}; agrees with the lines: {ok}")
print(round(time.time() - t0), "s")
