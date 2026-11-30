import importlib.util, os, time
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
at = lambda a, b, way, cap=20000: m.the_round(ns, *m.two(a, b, way), cap=cap)
isp = lambda x: x > 1 and all(x % r for r in range(2, int(x ** 0.5) + 1))
def living(x, primes):          # no line of the held primes goes through x, by the moments alone; 2's line through the evens past 2
    if x % 2 == 0: return x == 2
    return not any(at(q, x, "one observing")[1] == 6 * x + 1 for q in primes if q * q <= x)
def find(held, other):
    cells = range(max(2, other - 10), other + 12)
    got = [x for x in cells if living(x, held)]
    return got, got == [x for x in cells if isp(x)]
t0 = time.time()
for a, b in [(23, 128), (3, 200)]:
    own = {n: [q for q in range(3, n + 1) if isp(q)] for n in (a, b)}
    both = sorted(set(own[a]) | set(own[b]))
    print(f"{a} and {b}: the two at {at(a, b, 'both observing', 6000)[1]}, twice the sum less 1 {2*(a+b)-1}")
    print(f"  {a} alone, around {b}: {find(own[a], b)}")
    print(f"  {b} alone, around {a}: {find(own[b], a)}")
    print(f"  together, around {b}: {find(both, b)}; around {a}: {find(both, a)}")
print(round(time.time() - t0), "s")
