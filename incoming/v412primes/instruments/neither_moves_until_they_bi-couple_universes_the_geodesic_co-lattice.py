"""v412primes · neither can move inside its own universe until they bi-couple universes, a partner's word of 30 November, 06:24,
executed in Exhibit ONE's code by the 76th drawing's own check of v411illustrating, its functions as they are; and geodesic
co-latticing redone with it. All or none at all, at the numbers gone through, and at all numbers by co-chaining where said.

Usage, from the repository's root, about a minute:
  python3 -I incoming/v412primes/instruments/neither_moves_until_they_bi-couple_universes_the_geodesic_co-lattice.py .

Its names: a universe, a spiral of n mes, each me reaching the next me along. A whole universe: no other-than among its mes, all
of them opening the same as one another; parity is a me's, never a thing of a universe, a partner's word of 06:57. Other-than
universes: the mes of the one opening other-than the mes of the other. Bi-coupled: the two me 1s reaching each other across, both
observing. Parted: no me across, side by side. Oriented: a universe's mes not all the same, a me placed other than the rest; no orienting without an other-than-other-than-named
thing, a partner's word of 07:05.
A lone me: the me whose parity is other than all the others'. The co-lattice: the places of two lone mes together, n by m; its walk,
a geodesic. Python's own modules. It writes no file.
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


def build(a, b, oa, ob, coupled):
    soc = {(t, i): ([("s", o)], []) for t, n, o in (("A", a, oa), ("B", b, ob)) for i in range(1, n + 1)}
    routes = {((t, i), 9): (t, i % n + 1) for t, n in (("A", a), ("B", b)) for i in range(1, n + 1)}
    if coupled:
        routes[(("A", 1), 10)] = ("B", 1)
        routes[(("B", 1), 10)] = ("A", 1)
    return soc, routes


def own(soc, t, n):
    return [dict(soc[(t, i)][0])["s"] for i in range(1, n + 1)]


def still(a, b, oa, ob, coupled, nows):
    soc, routes = build(a, b, oa, ob, coupled)
    for _ in range(nows):
        if any(len(set(own(soc, t, n))) > 1 for t, n in (("A", a), ("B", b))):
            return False
        soc = step(soc, routes)
    return True


pairs = [(a, b) for a in range(2, 21) for b in range(2, 21) if a != b]
say("is" if all(still(a, b, 1, 1, False, 4 * (a + b)) and still(a, b, 1, -1, False, 4 * (a + b)) for a, b in pairs) else "is-not",
    "a named me in a universe whose mes are all the same as it has no orienting in it, no me placed other than the rest, alone or side by "
    "side: at all pairs 2 to 20")
say("is" if all(still(a, b, 1, 1, True, 4 * (a + b)) for a, b in pairs) else "is-not",
    "bi-coupled with a universe the same as its own, it still has no orienting: without an other-than-other-than-named thing, the named "
    "thing has no orienting in its own universe: at all pairs 2 to 20")
say("is" if not any(still(a, b, 1, -1, True, 4 * (a + b)) for a, b in pairs) else "is-not",
    "bi-coupled with a universe other-than its own, both are oriented from their bi-coupling mes, a me placed other than the rest: at all "
    "pairs 2 to 20")


def two_from(a, b):
    soc, routes = build(a, b, 1, -1, True)
    seen, t = {}, 0
    while True:
        k = m.key(soc)
        if k in seen:
            return t - seen[k], seen[k] + 1
        seen[k] = t
        soc, t = step(soc, routes), t + 1


say("is" if all(two_from(a, b) == (2, 2 * max(a, b)) for a, b in pairs) else "is-not",
    "bi-coupled on, the orienting spirals through both universes one me in two nows from their bi-coupling mes, and they come to the two at twice "
    "the larger number: at all pairs 2 to 20")


def parted_walk(a, b, n_tag, n, nows):
    soc, routes = build(a, b, 1, -1, True)
    for _ in range(2):
        soc = step(soc, routes)
    routes = {k: v for k, v in routes.items() if k[1] != 10}
    places = []
    for _ in range(nows):
        o = own(soc, n_tag, n)
        plus = [i for i in range(n) if o[i] > 0]
        minus = [i for i in range(n) if o[i] < 0]
        lone = plus if len(plus) == 1 else minus if len(minus) == 1 else None
        places.append(lone[0] if lone else None)
        soc = step(soc, routes)
    return places


walks, lockstep = {}, True
for n in range(3, 169):
    w = parted_walk(n, 3 if n != 3 else 4, "A", n, 4 * n + 4)
    walks[n] = w
    lockstep &= None not in w and all(w[t] == t // 2 % n for t in range(len(w)))
for a, b in [(3, 8), (5, 4), (7, 9), (11, 6)]:
    lockstep &= parted_walk(a, b, "B", b, 4 * b) == [t // 2 % b for t in range(4 * b)]
say("is" if lockstep else "is-not",
    "bi-coupled two nows and parted, a universe of n mes from 3 has a lone me at its bi-coupling me, spiralling in its own universe one "
    "me along in two nows, and the other universe's lone me spirals with it, from the same place and the same now: at 3 to 168")


def colattice(a, b):
    seen, k = set(), 0
    while True:
        cell = (walks[a][(2 * k) % (2 * a)], walks[b][(2 * k) % (2 * b)])
        if cell in seen:
            return len(seen)
        seen.add(cell)
        k += 1


def common(a, b):
    return next((q for q in range(2, min(a, b) + 1) if a % q == 0 and b % q == 0), None)


say("is" if all((colattice(a, b) == a * b) == (common(a, b) is None) for a in range(3, 31) for b in range(3, 31) if a != b) else "is-not",
    "the two lone mes walk the co-lattice of their places one diagonal step in two nows, a geodesic, through all their places if and "
    "only if the two numbers have no prime in common: at all pairs 3 to 30, and at all pairs by co-chaining")
found, ok = [2], True
for n in range(3, 169):
    new = n % 2 == 1 and all(colattice(n, q) == n * q for q in found if q != 2 and q * q <= n)
    if new:
        found.append(n)
    ok &= new == isp(n)
say("is" if ok else "is-not",
    "walking the numbers up from 2, a number bi-couples with the primes discovered before it, up to its root, and is a prime discovered "
    "if and only if all their co-lattices are whole: at 2 to 168, and at all numbers by co-chaining")
print(f"\n{said.count('is')} is" + (f", {said.count('is-not')} is-not" if "is-not" in said else ""))
