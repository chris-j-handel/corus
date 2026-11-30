import importlib.util, os, sys, time
root = sys.argv[1]
p = os.path.join(root, 'incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py')
spec = importlib.util.spec_from_file_location('the_76th_check', p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
t = time.time()
# 1 both observing: the two from 2(a+b)-1 at a != b; a number with itself never the two
bad = []
for a in range(2, 31):
    for b in range(a, 31):
        r, mo = m.the_round(ns, *m.two(a, b, 'both observing'), cap=5000)
        if a != b and (r, mo) != (2, 2 * (a + b) - 1): bad.append((a, b, r, mo))
        if a == b and r == 2: bad.append((a, b, r, mo))
print("both observing, 2..30, off the law:", bad[:10], len(bad), round(time.time() - t, 1), "s")
far = {}
for a, b in ((2, 151), (3, 200), (5, 128), (7, 160), (11, 140)):
    far[(a, b)] = m.the_round(ns, *m.two(a, b, 'both observing'), cap=5000)
print("far:", {k: (v, 2 * sum(k) - 1) for k, v in far.items()}, round(time.time() - t, 1), "s")
# 2 one observing: B observing A, its moment 6B+1 at a line of A through B, and at no other
res = {}
for A in (2, 3, 4, 5, 6, 7, 9, 11, 13):
    hits = []
    for B in range(2, 81):
        r, mo = m.the_round(ns, *m.two(A, B, 'one observing'), cap=20000)
        hits.append((B, mo == 6 * B + 1, B % A == 0, r))
    off = [(B, h, l) for B, h, l, r in hits if h != l]
    res[A] = off
    print(f"A={A}: moment 6B+1 exactly at A's line through B, B 2..80: {not off}; off: {off[:8]}; rounds at the line: {sorted(set(r for B, h, l, r in hits if l))}")
print(round(time.time() - t, 1), "s")
