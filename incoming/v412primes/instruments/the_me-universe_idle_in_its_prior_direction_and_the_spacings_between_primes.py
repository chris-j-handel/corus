"""v412primes · a partner's word of 30 November, 08:56: with more other-thans the exploring for primes and the spacings between
primes goes on; with no other-thans arriving the me-universe is idle in its prior direction until same-existing is all-parity.
Executed in Exhibit ONE's code by the 76th drawing's own check of v411illustrating, its functions as they are, and the spacings
by the co-spiraling primes' lines. All or none at all, at the numbers gone through, and at all numbers by co-chaining as said.

Usage, from the repository's root, about ten seconds:
  python3 -I incoming/v412primes/instruments/the_me-universe_idle_in_its_prior_direction_and_the_spacings_between_primes.py .

Its names, as in the other instruments of this folder. A me idle at a now: same-existing, its parity its prior's, a 0 reaching on,
no other-than arriving, the parities reaching it come to its own. A universe idle at a now: all its mes idle. A spacing between
primes: the between of two neighbouring primes. A prime's line goes through a number if and only if the number is a multiple of
it. Python's own modules. It writes no file.
"""
import importlib.util, os, sys
from math import isqrt, prod

root = sys.argv[1] if len(sys.argv) > 1 else "."
p76 = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p76)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
step = ns["_17_next_existing"]
said = []


def say(word, line):
    said.append(word)
    print(f"{word:7} {line}")


def society(sizes, openings, coupled):
    soc = {(t, i): ([("s", o)], []) for t, n, o in zip("AB", sizes, openings) for i in range(1, n + 1)}
    routes = {((t, i), 9): (t, i % n + 1) for t, n in zip("AB", sizes) for i in range(1, n + 1)}
    if coupled:
        routes[(("A", 1), 10)] = ("B", 1)
        routes[(("B", 1), 10)] = ("A", 1)
    return soc, routes


own = lambda soc, me: dict(soc[me][0])["s"]


def idle_nows(sizes, openings, coupled, nows, part=None):
    """The nows at which all mes of universe A are idle, its parities its prior's."""
    soc, routes = society(sizes, openings, coupled)
    out, before = [], None
    for t in range(nows):
        if part is not None and t == part:
            routes = {k: v for k, v in routes.items() if k[1] != 10}
        if before is not None and all(own(soc, me) == own(before, me) for me in soc if me[0] == "A"):
            out.append(t)
        before, soc = soc, step(soc, routes)
    return out


# 1 · no other-thans arriving: idle in its prior direction, at all even nows
ok = all(idle_nows((n, 1), (1, 1), False, 4 * n + 8) == list(range(2, 4 * n + 8, 2)) for n in range(1, 41))
ok &= all(idle_nows((n, n), (1, 1), True, 4 * n + 8) == list(range(2, 4 * n + 8, 2)) for n in range(1, 21))
say("is" if ok else "is-not",
    "a universe with no other-thans arriving, its mes all the same, alone or bi-coupled with a universe the same as its own, is "
    "idle in its prior direction at all even nows from now 2, its same-existing all-parity, all its mes at once: at 1 to 40 "
    "mes, and at all numbers by co-chaining, the code the same at all mes")

# 2 · other-thans arriving: idle at no now, the exploring going on
ok = all(idle_nows((a, b), (1, -1), True, 2 * max(a, b) + 8) == [] for a in range(2, 21) for b in range(2, 21))
ok &= all(idle_nows((n, 3 if n != 3 else 4), (1, -1), True, 4 * n + 8, part=2) == [] for n in range(3, 41))
say("is" if ok else "is-not",
    "a universe with other-thans arriving, bi-coupled with an other-than universe or parted with its orienting, is idle at no now: "
    "at an odd now all its mes invert and at an even now its orienting's mes: at all pairs 2 to 20 and parted at 3 to 40, and at "
    "all pairs by the bi-coupling's form")

# the co-spiraling primes' lines, to 10,000,000
TOP = 10 ** 7 + 2000
on_a_line = bytearray(TOP + 1)
on_a_line[0] = on_a_line[1] = 1
for p in range(2, isqrt(TOP) + 1):
    if not on_a_line[p]:
        on_a_line[p * p::p] = b"\x01" * len(range(p * p, TOP + 1, p))
primes = [n for n in range(2, TOP + 1) if not on_a_line[n]]

# 3 · the spacings from prime 3: prime 2's line through all of them
ok = all((q - p) % 2 == 0 for p, q in zip(primes[1:], primes[2:]))
say("is" if ok else "is-not",
    "from prime 3 on, the spacing between two neighbouring primes has prime 2's line through it, both balancing again like 3: at "
    "all primes to 10,000,000, and at all numbers by co-chaining, the 08:06 word's 3")

# 4 · a spacing as long as wanted
ok = True
for k in range(2, 17):
    base = prod(range(1, k + 1))
    ok &= all((base + j) % min(q for q in range(2, j + 1) if j % q == 0) == 0 for j in range(2, k + 1))
say("is" if ok else "is-not",
    "a spacing between primes as long as wanted: past the numbers 1 to k multiplied, the numbers 2 to k on from it have a line "
    "through them, the least prime of the number added: no prime among k - 1 numbers together; at k to 16, and at all k by co-chaining")

# 5 · the spacings still arriving as other-thans: found as far as gone through, at all numbers not settled
twins = all(any(not on_a_line[n] and not on_a_line[n + 2] for n in range(s, s + 10000)) for s in range(3, 10 ** 7, 10000))
squares = all(any(not on_a_line[n] for n in range(k * k + 1, (k + 1) ** 2)) for k in range(1, isqrt(10 ** 7)))
say("is" if twins and squares else "is-not",
    "two spacings found as far as gone through, other-thans still arriving at all numbers, the exploring going on: a spacing of 2, "
    "neighbouring primes with one number between, in all sets of 10,000 numbers to 10,000,000; and a prime between two neighbouring "
    "squares, at all squares to 10,000,000")
print(f"\n{said.count('is')} is" + (f", {said.count('is-not')} is-not" if "is-not" in said else ""))
