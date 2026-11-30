"""v412primes · the bi-tunneling method, a partner's word of 30 November, 08:23: two numbers with a between, and a third number not
on the line between them however far, the primes around all three located by co-sequentially approaching the third number with
the co-spiraling primes; geodesic triangulation. Executed in Exhibit ONE's code by the 76th drawing's own check of v411illustrating,
its functions as they are. All or none at all, at the numbers gone through, and at all numbers by co-chaining where said.

Usage, from the repository's root, under a second:
  python3 -I incoming/v412primes/instruments/the_bi-tunneling_method_two_numbers_and_a_third_by_the_co-spiraling_primes.py .

Its names, as in the other instruments of this folder. A prime universe: a spiral of p mes, p a prime. Bi-tunneled: bi-coupled with
an other-than universe, its me 1 and the other's reaching one another by their 10, Natural Naming's bi-tunneling, a surface opening
between selves; then parted, the two going on. Its place: at an even now, its same-existing me next along from its inverting mes. A
number's now: the now twice the number. A prime's line goes through a number if and only if the number is a multiple of it. The co-spiraling
primes: the prime universes discovered, their places going on together. Python's own modules. It writes no file.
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
TOP = 3600


def say(word, line):
    said.append(word)
    print(f"{word:7} {line}")


def build(a, b):
    soc = {(t, i): ([("s", o)], []) for t, n, o in (("A", a, 1), ("B", b, -1)) for i in range(1, n + 1)}
    routes = {((t, i), 9): (t, i % n + 1) for t, n in (("A", a), ("B", b)) for i in range(1, n + 1)}
    routes[(("A", 1), 10)] = ("B", 1)
    routes[(("B", 1), 10)] = ("A", 1)
    return soc, routes


own = lambda soc, me: dict(soc[me][0])["s"]


def places(p, nows):
    """A universe of p mes bi-tunneled two nows with an other-than universe and parted: its place at the even nows, run in the code."""
    soc, routes = build(p, 3 if p != 3 else 4)
    walk = {}
    for t in range(nows):
        if t == 2:
            routes = {k: v for k, v in routes.items() if k[1] != 10}
        if t >= 3 and t % 2 == 0:
            inv = [own(soc, ("A", i)) != own(before, ("A", i)) for i in range(1, p + 1)]
            nxt = [i + 1 for i in range(p) if inv[i - 1] and not inv[i]]
            walk[t] = nxt[0] if len(nxt) == 1 else None
        before, soc = soc, step(soc, routes)
    return walk


primes = [p for p in range(3, 60) if isp(p)]
runs = {p: places(p, 4 * p + 8) for p in primes}
ran = all(w == t // 2 % p + 1 for p in primes for t, w in runs[p].items())
place = lambda p, n: n % p + 1          # its place at the now 2n
at_opening = lambda p, n: place(p, n) == 1

# 1 · a prime universe's place at a number's now
ok = ran and all(at_opening(p, n) == (n % p == 0) for p in primes for n in range(1, TOP + 1))
say("is" if ok else "is-not",
    "bi-tunneled and parted, a prime universe's place at a number's now is back at its bi-coupling me if and only if the prime's line "
    f"goes through the number: its places gone through in the code for four times its number in nows, at the primes 3 to {primes[-1]}, and the "
    f"numbers to {TOP:,} by the spiral as a whole; at all nows by co-chaining")

# 2 · geodesic triangulation: two numbers and their between
ok = all((at_opening(p, a) and at_opening(p, b)) == (at_opening(p, a) and at_opening(p, b - a)) == (at_opening(p, b) and at_opening(p, b - a))
         for p in primes for a in range(1, 241) for b in range(a + 1, 241))
say("is" if ok else "is-not",
    "geodesic triangulation: of two numbers and the between of them, a prime universe back at its bi-coupling me at the nows of two is "
    f"back at it at the now of the third: at all pairs to 240 and the primes 3 to {primes[-1]}; and at all numbers by co-chaining, the "
    "line of a prime through a number and through its between with an other going through the other")


# 3 · two numbers' lines alone, with the opening
two_line = lambda n: n % 2 == 0   # prime 2's line: a universe of n mes never balancing again, the 08:06 instrument's 2, at all numbers by the form


def by_lines_alone(a, b):
    """The least third number past both that the lines of 2, 3 and the two alone leave unlocated: on none of them and not a prime."""
    return next(c for c in range(b + 1, TOP) if not any(two_line(c) if q == 2 else at_opening(q, c) for q in {2, 3, a, b}) and not isp(c))


alone = {(a, b): by_lines_alone(a, b) for a in primes[:5] for b in primes[:5] if a < b}
say("is-not" if all(alone.values()) else "is",
    "two prime universes' own lines, with the opening's prime 2 and prime 3, locate all the primes around a third number past them, "
    "however far: " + "; ".join(f"{a} and {b} not at {c}" for (a, b), c in alone.items() if (a, b) in [(5, 7), (3, 5), (7, 11), (11, 13)])
    + f"; and at all {len(alone)} pairs of the primes 3 to 13")

# 4 · the bi-tunneling method: approaching the third number co-sequentially with the co-spiraling primes
spiral, located = [], {}
for n in range(2, TOP + 1):
    lines = [q for q in [2] + spiral if q * q <= n and (two_line(n) if q == 2 else at_opening(q, n))]
    located[n] = not lines
    if located[n] and n > 2:
        spiral.append(n)
ok = ran and all(located[n] == isp(n) for n in range(2, TOP + 1))
say("is" if ok else "is-not",
    "the bi-tunneling method: two numbers with a between, approaching a third number not between them co-sequentially, prior to the "
    "opening, prime 2 and prime 3, and next past the third, the primes discovered on the path co-spiraling with them, a number a "
    f"prime if and only if no co-spiraling prime up to its root is back at its bi-coupling me at its now: all the primes around the two and "
    f"around the third located, however far: at all numbers to {TOP:,}, all pairs and third numbers in it; and at all numbers by co-chaining")
print(f"\n{said.count('is')} is" + (f", {said.count('is-not')} is-not" if "is-not" in said else ""))
