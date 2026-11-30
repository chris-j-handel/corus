import importlib.util, os, time, itertools
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p76 = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p76)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
step = ns["_17_next_existing"]
n = 6
routes = {(("A", i), 9): ("A", i % n + 1) for i in range(1, n + 1)}
per = [(o, v) for o in (1, -1) for v in (-1, 0, 1)]
t0 = time.time(); c = 0
for st in itertools.product(per, repeat=n):
    soc = {("A", i + 1): ([("s", st[i][0])], [("s", st[i][1])]) for i in range(n)}
    for _ in range(5):
        soc = step(soc, routes)
    c += 1
    if c == 3000: break
print("per state", (time.time() - t0) / c * 1e3, "ms; all 46656 states:", (time.time() - t0) / c * 46656, "s")
