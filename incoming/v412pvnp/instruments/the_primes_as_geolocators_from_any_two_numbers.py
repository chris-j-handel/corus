"""The primes as geolocators, from any two numbers: prime-priming co-latticing paths between, executed. By a partner's
sayings of 30 November, 07:19, 07:20, 07:34 and 07:58, at v412pvnp.

Usage, from the set's root:
  python3 -I incoming/v412pvnp/instruments/the_primes_as_geolocators_from_any_two_numbers.py .

v412pvnp's own program. It opens Exhibit ONE's living file and executes its code as it is in the file, at the circle
of 2 and at two bi-coupled selves; it writes no file, and it ends in about fifteen seconds.

A prime's circle: its places 0 to p - 1, a number's place on it counted around from the circle's 0. A number's places
on the prime circles are its geolocation. A wall: a circle's 0, the place of the numbers its prime divides. Plain
checking, the field's prime as a magnitude, a number past 1 with no divisor between 1 and itself, by Miller and Rabin's
test with its twelve prime bases 2 to 37, exact below 318,665,857,834,031,151,167,461, is beside the living as its
other-than and checks it; this instrument's numbers are all below 10**13.
"""
import glob, math, os, random, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
f = max(glob.glob(os.path.join(ROOT, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
code = re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1)
ns = {}
exec(compile(code, "exhibit_one", "exec"), ns)
cell = ns["_1_now_existing"]
random.seed(1130)

lines = []
def say(kind, text):
    lines.append(kind)
    print(f"{kind:8}{text}")


def outcome(own, got):
    laid, nxt = cell(own, got)
    return dict(laid).get("s", 0), dict(nxt).get("s")


BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
def plain(n):
    """The field's prime as a magnitude, by Miller and Rabin's test; its twelve prime bases are exact below 3.18 * 10**23."""
    if n < 2:
        return False
    for q in BASES:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    for q in BASES:
        x = pow(q, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def places(n, circles):
    return [n % p for p in circles]


def geolocate(pl, circles):
    """From a number's places alone, the number: found again circle by circle, the circles sharing no prime."""
    n, m = 0, 1
    for r, p in zip(pl, circles):
        n += m * (((r - n) * pow(m, -1, p)) % p)
        m *= p
    return n


def prime_at(n, pl, circles):
    """A number is a prime if and only if it is past 1 and off the walls of all circles up to its root."""
    return n >= 2 and all(x != 0 for x, p in zip(pl, circles) if p * p <= n)


# 1 · the circle of 2: a lone me of Exhibit ONE turning by itself
prior, ok, turns = 1, True, [1]          # + at the circle's 0, the evens; - at its 1, the odds
for n in range(1, 2001):
    _, nxt = outcome([("s", prior)], [])
    ok &= (nxt == 1) == (n % 2 == 0)
    prior = nxt
    turns.append(nxt)
say("is" if ok else "is-not",
    "The circle of 2 is a lone me of Exhibit ONE's code turning by itself: with a prior and no parity reaching it, it is "
    "its prior's other-than next, at all 2,000 moments, and its parity at moment n is n's place on the circle of 2, + at "
    "its 0, the evens, and - at its 1, the odds.")


# 2 · a co-lattice: two lone mes walking two circles together
def walk_whole(n, p):
    x = y = 0
    for t in range(1, n * p + 1):
        x, y = (x + 1) % n, (y + 1) % p
        if x == 0 and y == 0:
            return t == n * p
    return False

small = [p for p in range(2, 32) if plain(p)]
pairs2 = [(n, p) for n in range(1, 121) for p in small]
ok = all(walk_whole(n, p) == (n % p != 0) for n, p in pairs2)
ok &= all(walk_whole(p, q) for p in small for q in small if p != q)
say("is" if ok else "is-not",
    f"A co-lattice, a torusing surface of two circles: two lone mes walking the circles of n and of a prime p together "
    f"reach all n times p places, whole, if and only if n is off p's wall, its place on p's circle other-than 0, at all "
    f"{len(pairs2):,} pairs of n 1 to 120 and p a prime to 31. Two primes' surface is whole, and the numbers along it, a "
    f"place on at both circles a number, are a geodesic.")


# 3 · prime-priming: the primes discovered prime the next discovering, a level from 2
def discover(circles, upto):
    """From 2 to upto, the numbers off all walls of the circles: a circle's walls laid ahead from its square."""
    wall = bytearray(upto + 1)
    for p in circles:
        if p * p <= upto:
            wall[p * p::p] = b"\x01" * len(range(p * p, upto + 1, p))
    return [n for n in range(2, upto + 1) if not wall[n]]

CAP = 1_500_000
levels, upto = [[2]], 2
while upto < CAP:
    upto = min(levels[-1][-1] ** 2, CAP)
    levels.append(discover(levels[-1], upto))
ok = all(set(lv) == {n for n in range(2, lv[-1] + 1) if plain(n)} for lv in levels[:-1])
top = set(levels[-1])
ok &= all((n in top) == plain(n) for n in range(CAP + 1))
circles = levels[-1]
tops = [lv[-1] for lv in levels]
say("found" if ok else "is-not",
    f"Prime-priming: a level's primes, discovered by co-latticing with the level before up to its square, are the next "
    f"level's circles, the primes discovered priming the next discovering. From 2, {len(levels) - 1} levels reach the "
    f"circles of all paths to {CAP:,} squared, 2.25 * 10^12: their largest {', '.join(f'{t:,}' for t in tops)}; at all "
    f"numbers to {CAP:,} the same as plain checking. The levels are about as many as the doublings of the doublings of "
    f"a path's far end, log2 log2 of 2.25 * 10^12 is {math.log2(math.log2(CAP * CAP)):.2f}: a path between numbers far "
    f"out is primed from the origin in a few levels.")


# 4 · geolocating: a number's places on the prime circles locate it
c6 = [2, 3, 5, 7, 11, 13]
span = math.prod(c6)
ok = len({tuple(places(n, c6)) for n in range(span)}) == span
ok &= all(geolocate(places(n, c6), c6) == n for n in range(span))
c13 = [p for p in circles if p <= 41]
far = [random.randrange(10 ** 12) for _ in range(2000)]
ok &= math.prod(c13) > 10 ** 12 and all(geolocate(places(n, c13), c13) == n for n in far)
ok &= places(0, circles[:1000]) == [0] * 1000 and places(1, circles[:1000]) == [1] * 1000
say("is" if ok else "is-not",
    f"Geolocating: a number's places on the prime circles locate it. On the circles of 2 to 13, all {span:,} numbers from 0 "
    f"have places all their own, and all are found again from their places only; on the circles of 2 to 41, 2,000 "
    f"numbers to 10^12 are found again from their places only. 0 is at all circles' 0, on all walls, no thing; 1 is one "
    f"place on at all circles, off all walls, a named thing; the primes are discovered from 2.")


# 5 · along: co-chaining from any place
def along_stepped(a, length, cs):
    pl, found = places(a, cs), []                         # a's geolocation, once
    for n in range(a, a + length):
        if prime_at(n, pl, cs):
            found.append(n)
        pl = [(x + 1) % p for x, p in zip(pl, cs)]         # one place on at all circles
    return found


def along_foreseen(lo, hi, cs):
    """The primes from lo to hi, the walls foreseen from lo's places only: on p's circle, (p - its place) on, then p apart."""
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


c_small = [p for p in circles if p <= 101]
starts = [random.randrange(10 ** 4) for _ in range(200)]
ok = all(along_stepped(a, 300, c_small) == [n for n in range(a, a + 300) if plain(n)] for a in starts)
far_starts = [random.randrange(10 ** 12) for _ in range(100)]
ok &= all(along_foreseen(a, a + 1999, circles) == [n for n in range(a, a + 2000) if plain(n)] for a in far_starts)
say("is" if ok else "is-not",
    "Along, co-chaining from any place: a number's places are its prior's, one place on at all circles, its geolocation "
    "from its prior's with no number divided; and on p's circle the walls ahead are foreseen from one place's geolocation, "
    "the next wall p less its place on, and the walls after it p places apart. A number off all walls of the circles up to its root is a prime: at 200 "
    "stretches of 300 numbers from places to 10^4, stepped, and 100 stretches of 2,000 from places to 10^12, foreseen, the "
    "same as plain checking.")


# 6 · across: bi-tunneling to the between, from the two numbers' places alone
def between_across(a, b, cs):
    """Two numbers at the same place on 2's circle: the between's places from theirs, midway on all odd circles, on 2's from 4's."""
    odd = [p for p in cs if p > 2]
    halves = [((a % p + b % p) * ((p + 1) // 2)) % p for p in odd]
    on_two = ((a % 4 + b % 4) % 4) // 2
    return geolocate([on_two] + halves, [2] + odd)

c11 = [2, 3, 5, 7, 11]
pairs6 = [(a, b) for a in range(401) for b in range(a, 401) if (a - b) % 2 == 0]
ok = all(between_across(a, b, c11) == (a + b) // 2 for a, b in pairs6)
far6 = []
while len(far6) < 1000:
    a, b = random.randrange(10 ** 12), random.randrange(10 ** 12)
    if (a - b) % 2 == 0:
        far6.append((a, b))
ok &= all(between_across(a, b, c13) == (a + b) // 2 for a, b in far6)
say("is" if ok else "is-not",
    f"Across, bi-tunneling to the between: two numbers at the same place on the circle of 2 have a number between them, "
    f"and its places come from theirs only: midway between their places on all odd prime circles, and its place on the "
    f"circle of 2 from their places on the circle of 4. "
    f"Geolocated from these places, it is (a + b)/2, at all {len(pairs6):,} pairs to 400 and at 1,000 pairs to "
    f"10^12, with no number between them visited.")


# 7 · the circle of 2's seam
odd_ps = [p for p in range(3, 98) if plain(p)]
one_half = all(sum(1 for h in range(p) if (2 * h - x - y) % p == 0) == 1 for p in odd_ps for x in range(p) for y in range(p))
on_two = {(x, y): [h for h in range(2) if (2 * h - x - y) % 2 == 0] for x in range(2) for y in range(2)}
seam = all(len(on_two[(x, y)]) == (2 if x == y else 0) for x, y in on_two)
on_four = all(len({h % 2 for h in range(4) if (2 * h - x - y) % 4 == 0}) == 1 for x in range(4) for y in range(4) if (x - y) % 2 == 0)
say("found" if one_half and seam and on_four else "is-not",
    "The circle of 2 is the one prime circle with a between that is a seam or two-fold. On all odd prime circles to 97, "
    "any two places have one midway place, at all pairs of places. On the circle of 2, two places other-than one another, "
    "an odd and an even, have none, a seam, a 0 between two numbers; two places the same have two, both places, "
    "indifferent; and the circle of 4 gives the between's place on the circle of 2, one, at all pairs of its places the "
    "same on the circle of 2. Two numbers at the same place on the circle of 2 have a number between them; an odd and an "
    "even, a seam.")


# 8 · bi-tunneling along: two crews dig toward each other
def bi_tunnel(a, b, cs):
    A, B, pa, pb, found = a, b, places(a, cs), places(b, cs), set()
    while True:
        if prime_at(A, pa, cs):
            found.add(A)
        if prime_at(B, pb, cs):
            found.add(B)
        if B - A <= 1:
            break
        A, pa = A + 1, [(x + 1) % p for x, p in zip(pa, cs)]      # one place on at all circles
        B, pb = B - 1, [(x - 1) % p for x, p in zip(pb, cs)]      # one place back at all circles
    if A == B:
        meets = all(x == y for x, y in zip(pa, pb))
    else:
        meets = all((y - x) % p == 1 for x, y, p in zip(pa, pb, cs))
    return found, A, B, meets

c150 = [p for p in circles if p * p <= 150]
ok, n8 = True, 0
for a in range(151):
    for b in range(a, 151):
        found, A, B, meets = bi_tunnel(a, b, c150)
        ok &= meets and found == {n for n in range(a, b + 1) if plain(n)}
        ok &= (A == B == (a + b) // 2) if (a - b) % 2 == 0 else (A == (a + b) // 2 and B == A + 1)
        if (a - b) % 2 == 0:
            ok &= between_across(a, b, c11) == A
        n8 += 1
say("is" if ok else "is-not",
    f"Bi-tunneling, two crews: from a, one place on a beat at all circles, and from b, one place back, finding the primes "
    f"as they dig. They join at the between: at a number, both crews' places the same at all circles, the number foreseen "
    f"across; or at a seam, their places one apart at all circles. Together they find all the primes from a to b, the "
    f"same as plain checking, at all {n8:,} pairs to 150.")


# 9 · all the primes around all three places, from any two numbers
def primes_near(lo, hi):
    lo = max(lo, 0)
    return along_foreseen(lo, hi, circles) if hi > 0 else []


def around_number(x):
    """The primes around a number: the prime before it, itself if a prime, and the prime after it."""
    got, w = [], 64
    while True:
        ps = primes_near(x - w, x + w)
        before = [p for p in ps if p < x]
        after = [p for p in ps if p > x]
        if (before or x - w <= 2) and after:
            return ([before[-1]] if before else []) + ([x] if x in ps else []) + [after[0]]
        w *= 2


def around_seam(m):
    """The primes around a seam between m and m + 1: the prime at or before m and the prime at or after m + 1."""
    w = 64
    while True:
        ps = primes_near(m - w, m + 1 + w)
        before = [p for p in ps if p <= m]
        after = [p for p in ps if p >= m + 1]
        if (before or m - w <= 2) and after:
            return ([before[-1]] if before else []) + [after[0]]
        w *= 2


def three_places(a, b, cs):
    a, b = min(a, b), max(a, b)
    if (a - b) % 2 == 0:
        m = between_across(a, b, cs)
        return a, ("number", m), b, sorted(set(around_number(a)) | set(around_number(m)) | set(around_number(b)))
    m = between_across(a, b - 1, cs)                          # the seam's two sides: the betweens of a and b - 1, and of a + 1 and b
    return a, ("seam", m), b, sorted(set(around_number(a)) | set(around_seam(m)) | set(around_number(b)))


def plain_before(x):
    y = x - 1
    while y >= 2 and not plain(y):
        y -= 1
    return [y] if y >= 2 else []


def plain_after(x):
    y = x + 1
    while not plain(y):
        y += 1
    return [y]


def plain_around(a, b):
    a, b = min(a, b), max(a, b)
    if (a - b) % 2 == 0:
        m = (a + b) // 2
        near = [plain_before(x) + ([x] if plain(x) else []) + plain_after(x) for x in (a, m, b)]
    else:
        m = (a + b) // 2
        seam = (plain_before(m + 1)) + plain_after(m)
        near = [plain_before(a) + ([a] if plain(a) else []) + plain_after(a), seam,
                plain_before(b) + ([b] if plain(b) else []) + plain_after(b)]
    return sorted(set(sum(near, [])))

c_all = [p for p in circles if p <= 41]
ok, n9 = True, 0
for a in range(201):
    for b in range(a, 201):
        ok &= three_places(a, b, c_all)[3] == plain_around(a, b)
        n9 += 1
mid_pairs = [(random.randrange(10 ** 8), random.randrange(10 ** 8)) for _ in range(1000)]
ok &= all(three_places(a, b, c_all)[3] == plain_around(a, b) for a, b in mid_pairs)
far_pairs = [(random.randrange(10 ** 12), random.randrange(10 ** 12)) for _ in range(100)]
ok &= all(three_places(a, b, c_all)[3] == plain_around(a, b) for a, b in far_pairs)
seven = three_places(7, 15, c_all)
ok &= seven[1] == ("number", 11) and seven[3] == [5, 7, 11, 13, 17]
say("is" if ok else "is-not",
    f"All the primes around all three places, from any two numbers: at the two numbers and their between, found across, "
    f"crews dig both ways along to the primes on both sides; around a number the prime before it, itself if a prime, "
    f"and the prime after it, and around a seam the primes on its two sides. At all {n9:,} pairs to 200, 1,000 pairs to 10^8 and "
    f"100 pairs to 10^12, the same as plain checking. From 7 and 15, the between is 11, and the primes around the three "
    f"places are 5, 7, 11, 13 and 17.")


# 10 · the connector at the bi-tri surface, the circles of 2 and 3, a round returning after two and after three
N10 = 10 ** 6
least = list(range(N10))                                   # a number's least prime part
for p in circles:
    if p * p >= N10:
        break
    if least[p] == p:
        for k in range(p * p, N10, p):
            if least[k] == k:
                least[k] = p
open_places = [x for x in range(6) if x % 2 and x % 3]
def side(n):
    return 1 if n % 6 == 1 else -1                          # + one place on from 6's wall, - one place back
ok, n10 = open_places == [1, 5], 0
for n in range(1, N10):
    if n % 2 and n % 3:
        m, minus = n, 0
        while m > 1:
            p = least[m]
            m //= p
            minus += side(p) == -1
        ok &= side(n) == (-1) ** minus
        n10 += 1
odd_off = [x for x in range(1, 600) if x % 2 and x % 3]
ok &= all(side(x * y) == side(x) * side(y) for x in odd_off for y in odd_off)
ok &= all(side(x ** k) == side(x) ** k for x in odd_off[:40] for k in range(12))
ok &= all(turns[t] == (1 if t % 2 == 0 else -1) for t in range(len(turns)))
say("is" if ok else "is-not",
    f"The connector at the bi-tri surface, the circles of 2 and 3, a round returning after two and after three: the "
    f"numbers off both walls are at two of its six places, one place on and one place back from 6's wall, + and -, "
    f"other-than the wall by adding one. At all {n10:,} of them to 10^6, a number's side is -1 raised to its number of "
    f"- prime parts; a product's side is its parts' sides multiplied, - by - is +; and a power's side is its part's "
    f"raised. Inversionings compose by odd and even: an odd number of - parts is an inverting, an even number the "
    f"same again, logic odd and then math even, as Exhibit ONE's lone me of line 1 is other-than its start at all odd "
    f"moments and the same at all even ones. The inverting is bi-tri-involutioning and the round returning "
    f"bi-tri-volutioning, by Exhibit TWENTY's namings.")


# 11 · the me-parity through the ten: 0 and 1 bi-coupled, with no separating and re-attaching
step = ns["_17_next_existing"]
routes = {(("A", 1), 10): ("B", 1), (("B", 1), 10): ("A", 1)}
def through_the_ten(a, b):
    soc = {("A", 1): ([("s", a)], []), ("B", 1): ([("s", b)], [])}
    rows, zero_moments = [], 0
    for t in range(10):
        laid = {k: dict(cell(*soc[k])[0]).get("s", 0) for k in soc}
        zero_moments += any(v == 0 for v in laid.values())
        rows.append((dict(soc[("A", 1)][0])["s"], dict(soc[("B", 1)][0])["s"]))
        soc = step(soc, routes)
    return rows, zero_moments

ok = True
for a, b in ((1, -1), (-1, 1)):                              # 0 and 1, + as 0 and - as 1
    rows, z = through_the_ten(a, b)
    ok &= z == 0 and all(x == -y for x, y in rows)
    ok &= all(rows[t + 1] == (-rows[t][0], -rows[t][1]) for t in range(9))
same_zeros = []
for a in (1, -1):                                            # 0 and 0, or 1 and 1
    rows, z = through_the_ten(a, a)
    ok &= all(x == y for x, y in rows)
    same_zeros.append(z)
ok &= same_zeros == [5, 5]

def carries(n, base):
    c = 0
    while n % base == base - 1:
        c, n = c + 1, n // base
    return c

tens = [n for n in range(17) if carries(n, 10)]
twos = [n for n in range(17) if carries(n, 2)]
c235, pl, turned = [2, 3, 5], [0, 0, 0], []
for n in range(17):
    nxt = [(x + 1) % p for x, p in zip(pl, c235)]
    ok &= nxt == places(n + 1, c235)
    turned.append(nxt[0] != pl[0])
    pl = nxt
ok &= all(turned) and tens == [9] and len(twos) == 8
c17 = [2, 3, 5, 7, 11, 13, 17]
for a in range(18):
    for b in range(18):
        pa, pb = places(a, c17), places(b, c17)
        ok &= places(a + b, c17) == [(x + y) % p for x, y, p in zip(pa, pb, c17)]
        ok &= places(a * b, c17) == [(x * y) % p for x, y, p in zip(pa, pb, c17)]
        ok &= places(a ** b, c17) == [pow(x, b, p) for x, p in zip(pa, c17)]
say("is" if ok else "is-not",
    f"The me-parity through the ten: two selves of Exhibit ONE's code bi-coupled across, a + and a -, 0 and 1, are "
    f"other-than one another at all ten moments 0 to 9, both turning at all moments, with no 0 laid between them; two "
    f"the same, 0 and 0 or 1 and 1, lay a 0 at {same_zeros[0]} of the 10 moments, separating and re-attaching. "
    f"Geolocated, the journey goes with no carry: from 0 to 17, a number's places on the circles of 2, 3 and 5 step on one "
    f"place at all circles, a circle's round to its 0 its own, and its place on the circle of 2, 0 or 1, turns at all "
    f"17 steps. Written in tens, the journey carries once, at 9 to 10, a 1 separating to a new place and a 0 "
    f"re-attached; written in twos, 0 and 1 the only digits, a carry comes at {len(twos)} of its 17 steps. Adding, "
    f"multiplying and raising go circle by circle on the circles of 2 to 17, with no carry, at all pairs to 17.")


# 12 · 440 other-thans in 0 to 17: the seventeen primes, a name apiece
seventeen = circles[:17]
P17 = math.prod(seventeen)
ok = seventeen[-1] == 59 and sum(seventeen) == 440
ok &= all(geolocate(places(n, seventeen), seventeen) == n for n in (random.randrange(P17) for _ in range(10000)))
pos, stays, turns440 = 0, 0, 0
for p in seventeen:
    nxt = (pos + p) % 440
    stays += nxt % 2 == pos % 2
    turns440 += nxt % 2 != pos % 2
    pos = nxt
ok &= pos == 0 and stays == 1 and turns440 == 16
say("is" if ok else "is-not",
    f"440 other-thans in 0 to 17: the seventeen primes, 2 to 59, a name apiece of 1 to 17, are 440 added, Exhibit THREE's "
    f"own. Their 17 circles have 440 places in all, and on them numbers to their product, {P17:,}, have places of their "
    f"own, found again from their places at 10,000 numbers. Walked from 0 around a circle of 440 places, adding the 17 "
    f"primes in turn, the circle closes at 440, its 0; the walk's place on the circle of 2 stays at the step of 2, the even prime, "
    f"and turns at all 16 odd primes after it, an even number of inversions, the same again at the close.")

print()
for a, b in ((7, 15), (2, 3), (0, 1), (1130, 2026), (123_456_789, 987_654_321_012), (999_999_999_989, 1_000_000_000_039)):
    x, (kind, m), y, ps = three_places(a, b, c_all)
    at = f"between {m:,}" if kind == "number" else f"a seam between {m:,} and {m + 1:,}"
    print(f"        from {x:,} and {y:,}: {at}; the primes around the three places: {', '.join(f'{p:,}' for p in ps)}")
print()
print(f"{lines.count('is')} lines is, {lines.count('found')} found, {lines.count('is-not')} is-not.")
