import importlib.util, os, time
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
at = lambda a, b, way, cap=20000: m.the_round(ns, *m.two(a, b, way), cap=cap)
isp = lambda x: x > 1 and all(x % r for r in range(2, int(x ** 0.5) + 1))
def decide(n, held):
    """is or is not a prime, by the lines of the held primes alone: a line through n of a prime other than n itself"""
    if n % 2 == 0: return n == 2
    return not any(at(q, n, "one observing")[1] == 6 * n + 1 for q in held if q != n and q * q <= n)
t0 = time.time()
for p_, q_ in [(5, 7), (3, 13)]:
    held = [r for r in range(3, q_ + 1) if isp(r)]          # the odd primes among the two's mes
    wrong = [n for n in range(2, 200) if decide(n, held) != isp(n)]
    print(f"{p_} and {q_}: decided wrong at {wrong[:6]}; right at all numbers 2 to {wrong[0]-1 if wrong else 199}")
print(round(time.time() - t0), "s")
