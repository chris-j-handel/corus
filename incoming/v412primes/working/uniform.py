import importlib.util, os
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
step = ns["_17_next_existing"]
def build(a, b, oa, ob, way):
    soc = {}
    for tag, n, o in (("A", a, oa), ("B", b, ob)):
        for i in range(1, n + 1):
            soc[(tag, i)] = ([("s", o)], [])
    routes = {((t, i), 9): (t, i % n + 1) for t, n in (("A", a), ("B", b)) for i in range(1, n + 1)}
    if way == "both observing":
        routes[(("A", 1), 10)] = ("B", 1); routes[(("B", 1), 10)] = ("A", 1)
    return soc, routes
def run(a, b, oa, ob, way, nows):
    soc, routes = build(a, b, oa, ob, way)
    hist = []
    for _ in range(nows):
        hist.append({k: dict(v[0])["s"] for k, v in soc.items()})
        soc = step(soc, routes)
    return hist
def uniform_always(hist, tag, n):
    return all(len({h[(tag, i)] for i in range(1, n + 1)}) == 1 for h in hist)
for (a, b) in [(3, 8), (5, 4), (7, 2)]:
    for oa, ob in [(1, 1), (1, -1)]:
        side = run(a, b, oa, ob, "side by side", 60)
        both = run(a, b, oa, ob, "both observing", 200)
        print(f"{a},{b} openings {oa:+d},{ob:+d}: alone/side by side, A uniform at all nows: {uniform_always(side,'A',a)}, B: {uniform_always(side,'B',b)}"
              f" | bi-coupled, A uniform at all nows: {uniform_always(both,'A',a)}, B: {uniform_always(both,'B',b)}")
