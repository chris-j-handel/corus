"""Geodesic triangulation: from two numbers with a difference between them, the primes around both and around a third
number off the line between them, however far, by a co-sequential approach, one me-parity, prior, now, next. By a
partner's saying of 30 November, 08:16, at v412pvnp.

Usage, from the set's root:
  python3 -I incoming/v412pvnp/instruments/geodesic_triangulation_from_two_numbers_to_a_third.py .

v412pvnp's own program. It opens Exhibit ONE's living file and executes its code as it is in the file, for the
me-parity, + and its other-than; it writes no file, and it ends in about half a minute.

A prime's circle: its places 0 to p - 1. A number's places on the prime circles are its geolocation; a circle's 0 is a
wall. A number's own circle: the circle of n places, raising on it. Two ways of finding the primes are beside each
other as other-thans: the circles up to a number's root, and raising on the number's own circle.
"""
import glob, math, os, random, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
f = max(glob.glob(os.path.join(ROOT, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
code = re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1)
ns = {}
exec(compile(code, "exhibit_one", "exec"), ns)
cell = ns["_1_now_existing"]
random.seed(816)

lines = []
def say(kind, text):
    lines.append(kind)
    print(f"{kind:8}{text}")


def places(n, cs):
    return [n % p for p in cs]


def discover(cs, upto):
    """Prime-priming: from 2 to upto, the numbers off all walls of the circles, a circle's walls laid from its square."""
    wall = bytearray(upto + 1)
    for p in cs:
        if p * p <= upto:
            wall[p * p::p] = b"\x01" * len(range(p * p, upto + 1, p))
    return [n for n in range(2, upto + 1) if not wall[n]]


def along_foreseen(lo, hi, cs):
    """The primes from lo to hi, the walls foreseen from lo's places: on p's circle, p less its place on, then p apart."""
    lo = max(lo, 0)
    on = bytearray(hi - lo + 1)
    for p in cs:
        if p * p > hi:
            break
        first = (p - lo % p) % p
        if lo + first < p * p:
            first = p * p - lo
        if first <= hi - lo:
            on[first::p] = b"\x01" * len(range(first, hi - lo + 1, p))
    return [lo + i for i in range(hi - lo + 1) if not on[i] and lo + i >= 2]


levels, upto, CAP = [[2]], 2, 1_100_000
while upto < CAP:
    upto = min(levels[-1][-1] ** 2, CAP)
    levels.append(discover(levels[-1], upto))
circles = levels[-1]
c1000 = [p for p in circles if p <= 1000]
c19 = [p for p in circles if p <= 19]
PLUS = 1
MINUS = cell([("s", PLUS)], [])[1][0][1]                    # Exhibit ONE: a self with a prior and none reaching it is its other-than
BASES = tuple(circles[:13])                                 # the thirteen primes 2 to 41


# 1 · the connector's three, one co-sequential path
def doubling_path(op, unit, n, start):
    now = start
    for digit in bin(n)[2:]:                                # prior, now, next: the now doubled, and the unit once more at a 1
        now = op(now, now)
        if digit == "1":
            now = op(now, unit)
    return now

ok = MINUS == -PLUS
for n in range(2001):
    for unit in (1, 3, 8, 59):
        ok &= doubling_path(lambda x, y: x + y, unit, n, 0) == n * unit
    for unit, m in ((2, 1009), (7, 440), (3, 1_000_003)):
        ok &= doubling_path(lambda x, y: x * y % m, unit, n, 1) == pow(unit, n, m)
say("is" if ok else "is-not",
    "The connector's three are one co-sequential path: at all steps the now doubled, and with a me-parity's 1 the unit "
    "once more, prior, now, next. With adding the path reaches n times the unit, multiplying; with multiplying on a "
    "circle, the unit raised to n, raising; at all n to 2,000. Adding repeated by doublings is multiplying, and "
    "multiplying repeated by doublings is raising, in two steps or fewer a binary digit of n.")


# 2 · geodesic triangulation: the approach to a third number, however far
def approach(a, d, c, cs):
    """From a, spans of d doubled out and a me-parity's 1 or 0 at all prior spans back, to x with x <= c < x + d."""
    q = (c - a) // d
    n, sign = abs(q), (1 if q >= 0 else -1)
    spans, sp = [d], [places(d, cs)]
    while spans[-1] * 2 <= n * d:                            # out: the span doubled, prior, now, next
        spans.append(spans[-1] * 2)
        sp.append([(2 * v) % p for v, p in zip(sp[-1], cs)])
    x, xp = a, places(a, cs)
    for s, spl in zip(reversed(spans), reversed(sp)):        # back: at all prior spans, a me-parity's 1 or 0
        if abs(x - a) + s <= n * d:
            x += sign * s
            xp = [(v + sign * w) % p for v, w, p in zip(xp, spl, cs)]
    return x, xp, 2 * len(spans) - 1


def triangulate(a, b, c, cs):
    d = b - a
    x, xp, steps = approach(a, d, c, cs)
    xb, xbp, _ = approach(b, d, c, cs)
    r = c - x
    cp = [(v + r) % p for v, p in zip(xp, cs)]               # c's places, r places on from the pair's
    q = (c - a) // d
    fine = x <= c < x + d and xb == x and xbp == xp and xp == places(x, cs) and cp == places(c, cs)
    fine &= steps <= 2 * abs(q).bit_length() - 1
    return fine, steps

ok, n_small = True, 0
for a in range(21):
    for b in range(a + 1, 21):
        for c in range(201):
            if a <= c <= b:
                continue
            fine, _ = triangulate(a, b, c, c19)
            ok &= fine
            n_small += 1
far12 = []
for _ in range(300):
    a = random.randrange(10 ** 12)
    b = a + random.randrange(1, 10 ** 6)
    c = random.choice((random.randrange(b + 1, 10 ** 12 + 10 ** 7), random.randrange(0, a))) if a > 0 else b + 1 + random.randrange(10 ** 12)
    far12.append((a, b, c))
ok &= all(triangulate(a, b, c, c1000)[0] for a, b, c in far12)
far100 = []
for _ in range(50):
    a = random.randrange(10 ** 6)
    b = a + random.randrange(1, 10 ** 3)
    far100.append((a, b, random.randrange(10 ** 99, 10 ** 100)))
ok &= all(triangulate(a, b, c, c1000)[0] for a, b, c in far100)
G = 10 ** 100
fine, steps_g = triangulate(7, 15, G, c1000)
ok &= fine
say("is" if ok else "is-not",
    f"Geodesic triangulation, the approach: from two numbers a and b, their difference d the span, to a third number c "
    f"off the line between them, the pair goes on as one me-parity: out, its span doubled at all steps, prior, now, next; "
    f"back, at all prior spans, a me-parity's 1 to step across it or 0 to stay; it arrives at the pair x and x + d with c "
    f"between them, in two steps or fewer a binary digit of (c - a)/d. Its places go on carry-free at all circles; the "
    f"approach from a and from b arrive at one pair, their places the same at all circles, the triangle closing; and c's "
    f"places, from the pair's, are its own. At all {n_small:,} triples of a and b to 20 and c to 200, at 300 to 10^12 and "
    f"at 50 to 10^100, on the circles to 1,000. From 7 and 15 to 10^100: {steps_g} steps.")


# 3 · the me-parity on a number's own circle
def prime_parts(n):
    parts, p = set(), 2
    while p * p <= n:
        while n % p == 0:
            parts.add(p)
            n //= p
        p += 1
    if n > 1:
        parts.add(n)
    return parts

ok = True
for n in range(3, 2002, 2):
    roots = [x for x in range(n) if x * x % n == 1]
    k = len(prime_parts(n))
    ok &= len(roots) == 2 ** k and ((len(roots) == 2) == (k == 1))
    ok &= PLUS in roots and n + MINUS in roots
r15 = [x for x in range(15) if x * x % 15 == 1]
ok &= r15 == [1, 4, 11, 14] and (4 % 3, 4 % 5) == (1, 4) and (11 % 3, 11 % 5) == (2, 1)
say("found" if ok else "is-not",
    "The me-parity on a number's own circle: on the circle of an odd number past 1, the square roots of 1 are two, +1 "
    "and -1, Exhibit ONE's + and its other-than, if and only if the number is a prime or a prime's power, at all odd "
    "numbers 3 to 2,001. A number with k odd prime parts other-than one another has 2^k: its parity separated across its "
    "prime parts' circles. On the circle of 15, 1, 4, 11 and 14: 4 is +1 on the circle of 3 and -1 on the circle of 5, "
    "and 11 is -1 on 3's and +1 on 5's, a parity separated and found again by geolocating.")


# 4 · raising on a number's own circle: the me-parity surviving
def path_on_own_circle(n, base):
    t, s = n - 1, 0
    while t % 2 == 0:
        t, s = t // 2, s + 1
    x = pow(base, t, n)                                      # the odd part of n - 1, by doublings and a me-parity's 0 or 1
    if x in (1, n - 1):
        return "survives"
    for _ in range(s - 1):
        y = x * x % n
        if y == n - 1:
            return "survives"
        if y == 1:
            return "separated"                               # 1 reached from a square root other-than +1 and -1
        x = y
    return "separated" if x * x % n == 1 else "closes"       # closes other-than 1


def survives(n, bases=BASES):
    if n < 2:
        return False
    for q in bases:
        if n % q == 0:
            return n == q
    return all(path_on_own_circle(n, q) == "survives" for q in bases)

N4 = 1_000_000
primes_to = set(circles)
ok = all(survives(n) == (n in primes_to) for n in range(N4 + 1))
kinds = {"separated": 0, "closes": 0}
for n in range(43, N4 + 1, 2):
    if n not in primes_to and all(n % q for q in BASES):
        kinds[path_on_own_circle(n, 2)] = kinds.get(path_on_own_circle(n, 2), 0) + 1
psi12, psi13 = 318665857834031151167461, 3317044064679887385961981
ok &= psi12 == 399165290221 * 798330580441 and all(path_on_own_circle(psi12, q) == "survives" for q in BASES[:12])
ok &= path_on_own_circle(psi12, 41) != "survives"
ok &= psi13 == 1287836182261 * 2575672364521 and all(path_on_own_circle(psi13, q) == "survives" for q in BASES)
ok &= path_on_own_circle(psi13, 43) != "survives"
say("is" if ok else "is-not",
    f"Raising on a number's own circle, the me-parity surviving: a prime base raised to n - 1 on n's circle, by "
    f"doublings with a me-parity's 0 or 1 at all steps, reaches 1 on a prime's circle only through -1, or begins at 1: "
    f"+1 and -1 go on together. At the thirteen prime bases 2 to 41, the parity survives at all numbers to {N4:,} if and "
    f"only if the number is a prime, the same as prime-priming's circles; of the odd composites with no part among the "
    f"bases, the path at base 2 closes other-than 1 at {kinds['closes']:,} and separates at {kinds['separated']:,}. A "
    f"survival is no proof at all sizes: at {psi12:,}, 399,165,290,221 by 798,330,580,441, the parity survives at the "
    f"twelve bases 2 to 37 and closes other-than 1 at 41; at {psi13:,}, a composite, it survives at all thirteen and "
    f"closes at 43. Below 3.3 * 10^24, the thirteen bases are exact.")


# 5 · the primes around all three places, two ways
def around_by_circles(x):
    w = 64
    while True:
        ps = along_foreseen(x - w, x + w, circles)
        before = [p for p in ps if p < x]
        after = [p for p in ps if p > x]
        if (before or x - w <= 2) and after:
            return ([before[-1]] if before else []) + ([x] if x in ps else []) + [after[0]]
        w *= 2


def around_by_raising(x):
    y = x - 1
    while y >= 2 and not survives(y):
        y -= 1
    z = x + 1
    while not survives(z):
        z += 1
    return ([y] if y >= 2 else []) + ([x] if survives(x) else []) + [z]

ok, n5 = True, 0
for top, many in ((10 ** 10, 100), (10 ** 12, 20)):
    for _ in range(many):
        a = random.randrange(top)
        b = a + random.randrange(1, 10 ** 5)
        c = random.randrange(b + 1, top + 10 ** 6)
        for x in (a, b, c):
            ok &= around_by_circles(x) == around_by_raising(x)
        n5 += 1
say("is" if ok else "is-not",
    f"The primes around all three places, two ways: at {n5} triples of two numbers and a third, to 10^10 and to 10^12, "
    f"the primes around a, around b and around c by the circles up to the root, the walls foreseen from a place, and by "
    f"raising on the numbers' own circles, are the same.")


# 6 · however far: from 7 and 15 to 10^100
around_g = around_by_raising(G)
before_g, after_g = around_g[0], around_g[-1]
more = [random.randrange(2, before_g - 1) for _ in range(50)]
ok = before_g == G - 797 and after_g == G + 267
ok &= all(path_on_own_circle(before_g, q) == "survives" and path_on_own_circle(after_g, q) == "survives" for q in more)
between = [n for n in range(before_g + 1, after_g) if n != G]
ok &= all(not survives(n) for n in between) and not survives(G)
ok &= around_by_circles(7) == [5, 7, 11] and around_by_circles(15) == [13, 17]
say("is" if ok else "is-not",
    f"However far: from 7 and 15 to 10^100, the approach is {steps_g} steps, and raising on the numbers' own circles finds "
    f"the primes around 10^100, 10^100 - 797 and 10^100 + 267, the parity surviving at the thirteen prime bases and at 50 "
    f"more, a strong sign and no proof; at all {len(between) + 1:,} numbers between them, at a base the parity separates or "
    f"the path closes other-than 1, a proof of a composite. Around 7 and 15: 5, 7, 11, 13 and 17.")

print()
print(f"{lines.count('is')} lines is, {lines.count('found')} found, {lines.count('is-not')} is-not.")
