import importlib.util, os, time
from math import gcd
root = __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", ".."))
p = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
step = ns["_17_next_existing"]
isp = lambda x: x > 1 and all(x % r for r in range(2, int(x ** 0.5) + 1))
t0 = time.time()
def lone_walk(n, nows):
    """the lone me's place at the nows from the second, by Exhibit ONE's code: the me whose parity is other than all the others'"""
    soc, routes = m.spiral(n, "A")
    soc = step(soc, routes)
    places = []
    for _ in range(nows):
        own = [dict(soc[("A", i)][0])["s"] for i in range(1, n + 1)]
        plus = [i for i in range(n) if own[i] > 0]; minus = [i for i in range(n) if own[i] < 0]
        lone = plus if len(plus) == 1 else minus if len(minus) == 1 else None
        places.append(lone[0] if lone else None)
        soc = step(soc, routes)
    return places
N = 168
walks, moves = {}, True
for n in range(3, N + 1):
    w = lone_walk(n, 4 * n + 2)
    walks[n] = w
    moves &= None not in w and all(w[t] == (t + 1) // 2 % n for t in range(len(w)))
print("a spiral alone has a lone me from its second now, moving one me along every two nows:", moves, round(time.time() - t0), "s")
def colattice(a, b):
    """the two lone mes' walk through the co-lattice of their places, read from the code's own walks, a step every two nows"""
    seen, k = set(), 0
    while True:
        cell = (walks[a][(2 * k) % (2 * a)], walks[b][(2 * k) % (2 * b)])
        if cell in seen: return len(seen)
        seen.add(cell); k += 1
# the walk read from the code's own places, side by side, at pairs 3 to 30
code_ok = True
for a in range(3, 31):
    for b in range(3, 31):
        if a == b: continue
        L = a * b // gcd(a, b)
        code_ok &= colattice(a, b) == (a * b if gcd(a, b) == 1 else L)
print("the co-lattice walk is whole exactly when the two have no prime in common, else the least common of the two:", code_ok)
found, ok = [2], True
for n in range(3, N + 1):
    if n % 2 == 0:
        new = False                    # the 2's line goes through all even numbers past 2
    else:
        new = all(colattice(n, q) == n * q for q in found if q != 2 and q * q <= n)
    if new: found.append(n)
    ok &= new == isp(n)
print("geodesic co-latticing discovers the primes 2 to 168, each by its whole co-lattices with the primes discovered before it, up to its root:", ok)
print(found[:20], "...", found[-5:], round(time.time() - t0), "s")
