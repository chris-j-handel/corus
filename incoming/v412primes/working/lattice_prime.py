import importlib.util, os, time
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
isp = lambda x: x > 1 and all(x % r for r in range(2, int(x ** 0.5) + 1))
t0 = time.time()
ok = True
found = []
for n in range(3, 42, 2):
    whole = all(m.the_round(ns, *m.two(n, e, "side by side"), cap=2 * n * e + 2)[0] == 2 * n * e for e in range(2, n, 2))
    found.append((n, whole))
    ok &= whole == isp(n)
print("an odd number from 3 is a prime if and only if, side by side with all even numbers below it, they come back together after twice the two multiplied:", ok)
print([n for n, w in found if w])
print(round(time.time() - t0), "s")
