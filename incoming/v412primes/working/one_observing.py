import importlib.util, os, sys, time
root = sys.argv[1]
p = os.path.join(root, 'incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py')
spec = importlib.util.spec_from_file_location('the_76th_check', p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
def parts(x):
    c, y, q = 0, x, 2
    while q * q <= y:
        while y % q == 0: y //= q; c += 1
        q += 1
    return c + (1 if y > 1 else 0)
t = time.time()
for A in (3, 5, 7):
    row = []
    for B in range(2, 41):
        r, mo = m.the_round(ns, *m.two(A, B, 'one observing'), cap=20000)
        row.append((B, parts(B), r, None if r is None else r / (4 * A), mo))
    print(f"A={A}:")
    for B, k, r, mult, mo in row:
        print(f"   B={B:3} parts={k} round={r} x4A={mult} moment={mo}")
print(round(time.time() - t, 1), 's')
