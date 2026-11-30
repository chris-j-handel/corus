import importlib.util, os
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
at = lambda a, b, way, cap=20000: m.the_round(ns, *m.two(a, b, way), cap=cap)
isp = lambda x: x > 1 and all(x % r for r in range(2, int(x ** 0.5) + 1))
for odd, even in [(23, 128), (105, 128), (61, 64), (7, 160)]:
    two = at(odd, even, "both observing", 6000)[1]
    held_odd = [q for q in range(3, odd + 1) if isp(q)]
    held_even = [q for q in range(3, even + 1) if isp(q)]
    lines_in_even = [q for q in held_odd if q < even and at(q, even, "one observing")[1] == 6 * even + 1]
    lines_in_odd = [q for q in held_even if q * q <= odd and at(q, odd, "one observing")[1] == 6 * odd + 1]
    print(odd, even, "two at", two, "=", 2 * (odd + even) - 1, "| odd primes' lines through the even:", lines_in_even, "| lines through the odd:", lines_in_odd)
