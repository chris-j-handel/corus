"""v412primes · geodesic co-latticing is the method of discovering primes, a partner's saying of 30 November, 06:18, executed in
Exhibit ONE's code by the 76th drawing's own check of v411illustrating, its functions as they are. All or none at all, at the numbers
gone through, and at all numbers by co-chaining where said.

Usage, from the repository's root, under a minute:
  python3 -I incoming/v412primes/instruments/geodesic_co-latticing_the_method_of_discovering_primes.py .

Its names: a spiral of n mes alone, me 1 opening other-than the rest, each me reaching the next me along. A lone me: the me whose
parity is other than all the others'. Side by side: two spirals, no me across. The co-lattice of two spirals: the places of their
two lone mes together, n by m. Its walk: the two lone mes' places now by now, a straight walk through the co-lattice, a geodesic.
Whole: through all n times m places. Python's own modules. It writes no file.
"""
import importlib.util, os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
p76 = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p76)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
step = ns["_17_next_existing"]
isp = lambda x: x > 1 and all(x % r for r in range(2, int(x ** 0.5) + 1))
said = []


def say(word, line):
    said.append(word)
    print(f"{word:7} {line}")


def lone_walk(n, nows):
    """the lone me's place at the nows from the second, read from Exhibit ONE's code"""
    soc, routes = m.spiral(n, "A")
    soc = step(soc, routes)
    places = []
    for _ in range(nows):
        own = [dict(soc[("A", i)][0])["s"] for i in range(1, n + 1)]
        plus = [i for i in range(n) if own[i] > 0]
        minus = [i for i in range(n) if own[i] < 0]
        lone = plus if len(plus) == 1 else minus if len(minus) == 1 else None
        places.append(lone[0] if lone else None)
        soc = step(soc, routes)
    return places


N = 168
walks = {n: lone_walk(n, 4 * n + 2) for n in range(3, N + 1)}
spirals = all(None not in w and all(w[t] == (t + 1) // 2 % n for t in range(len(w))) for n, w in walks.items())
say("is" if spirals else "is-not",
    "a spiral alone has a lone me from its second now, spiralling one me along every two nows: read from the code at 3 to 168, and at all "
    "numbers from 3 by co-chaining, two nows bringing the whole state one me along inverted")


def colattice(a, b):
    """the two lone mes' walk through their co-lattice, a step every two nows, read from the code's own walks, until it comes back"""
    seen, k = set(), 0
    while True:
        cell = (walks[a][(2 * k) % (2 * a)], walks[b][(2 * k) % (2 * b)])
        if cell in seen:
            return len(seen)
        seen.add(cell)
        k += 1


def common(a, b):
    return next((q for q in range(2, min(a, b) + 1) if a % q == 0 and b % q == 0), None)


whole = all((colattice(a, b) == a * b) == (common(a, b) is None) for a in range(3, 31) for b in range(3, 31) if a != b)
say("is" if whole else "is-not",
    "side by side, the two lone mes walk the co-lattice of their places one diagonal step every two nows, a geodesic, through all their "
    "places if and only if the two numbers have no prime in common: read from the code at all pairs 3 to 30, and at all pairs by "
    "co-chaining, the walk at k steps at k along the one and k along the other")

found, ok = [2], True
for n in range(3, N + 1):
    new = n % 2 == 1 and all(colattice(n, q) == n * q for q in found if q != 2 and q * q <= n)
    if new:
        found.append(n)
    ok &= new == isp(n)
say("is" if ok else "is-not",
    "walking the numbers up from 2, a number is a prime discovered if and only if its co-lattices with the primes discovered before it, "
    "up to its root, are all whole, the 2's line going through all even numbers past 2: at 2 to 168, and at all numbers by co-chaining, "
    "a number with a prime part having its least one up to its root among those discovered")
print("        the primes discovered: " + ", ".join(map(str, found)))
print(f"\n{said.count('is')} is" + (f", {said.count('is-not')} is-not" if "is-not" in said else ""))
