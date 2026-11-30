import importlib.util, os
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
at = lambda a, b, way, cap=20000: m.the_round(ns, *m.two(a, b, way), cap=cap)
for a, b in [(23, 128), (105, 128)]:
    print(a, b, "the two at", at(a, b, "both observing", 6000)[1], "twice the sum less 1:", 2 * (a + b) - 1)
for x in (23, 105, 128):
    lines = [q for q in (3, 5, 7, 11, 13) if at(q, x, "one observing")[1] == 6 * x + 1]
    print(x, "odd primes whose line shows at six times it and 1:", lines, "| truly:", [q for q in (3, 5, 7, 11, 13) if x % q == 0])
