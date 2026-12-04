"""v415 rigor, at the partner's words of 16:34 and 13:20: the three items p, q and N, as 7, 11 and 77, in
binary code primes language on the seventeen spirals; knowing two of them, does the turning bring the third?
*if you know p or q and 0 and N you could find the other of p or q from this in the same method* (13:20)

The 440 other-thans as selves of Exhibit ONE, one living society opened once; a laying is with nothing in
flight. A joining is a self joined along 9 to the self times x (x's times) or to the self over x (x's over,
the self times x's other-than turned back to 1). Laid: + at the item's selves, - at all others; after two
moments of waiting, the item turned is at the selves alone in their - .
(A) p's selves, joined by q's times: N's selves? walked back, N's string?
(B) N's selves, joined by q's over: p's selves? walked back, p's string?
(C) N's selves, joined by p's over: q's selves? walked back, q's string?
A spiral at which the joining's prime is at 0 has no turning; walked back from the other spirals.
(D) N alone: x's over tried for x = 3, 5, 7, 9 and on, two moments an x, until the turned selves walked
back come to y with x times y N and x short of y: how many moments, beside trying x as a divisor of N?

python3 -I turning_the_three_items.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import math, re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e17 = ex1["_17_next_existing"]
SEVENTEEN = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59)
SELVES = [(s, r) for s in SEVENTEEN for r in range(s)]
society = {x: ([], []) for x in SELVES}                         # opened once, and never again
moments = 0


def lay(item):
    global society
    society = {(s, r): ([(0, 1 if item % s == r else -1)], []) for s, r in SELVES}


def joining(x, over):
    routes, turning = {}, []
    for s in SEVENTEEN:
        if x % s == 0:
            continue                                            # x at 0 on this spiral: no turning
        y = pow(x, -1, s) if over else x % s
        routes.update({((s, r), 9): (s, r * y % s) for r in range(s)})
        turning.append(s)
    return routes, turning


def turned(routes, turning):
    """Two moments of waiting; on a turning spiral, the self alone in its - ."""
    global society, moments
    for _ in range(2):
        society = e17(society, routes)
        moments += 1
    selves = {}
    for s in turning:
        at = [r for r in range(s) if dict(society[(s, r)][0]).get(0, 0) == -1]
        if len(at) == 1:
            selves[s] = at[0]
    return selves


def walk_back(selves):
    x, m = 0, 1
    for s, r in selves.items():
        t = ((r - x) * pow(m, -1, s)) % s
        x, m = x + m * t, m * s
    return x, m


def two_primes(n):
    fs, m, d = [], n, 2
    while d * d <= m:
        while m % d == 0:
            fs.append(d)
            m //= d
        d += 1
    if m > 1:
        fs.append(m)
    return fs


PAIRS = [tuple(two_primes(n)) for n in range(9, 4096, 2)
         if len(two_primes(n)) == 2 and two_primes(n)[0] != two_primes(n)[1]]

print("The three items 7, 11 and 77, their strings and their selves on the seventeen spirals:")
for name, x in (("p", 7), ("q", 11), ("N", 77)):
    print(f"   {name} = {x:>2} = {format(x, 'b'):>7} | selves: {[x % s for s in SEVENTEEN]}")
for label, laid, by, over, want in (("(A) 7's selves joined by 11's times", 7, 11, False, 77),
                                    ("(B) 77's selves joined by 11's over", 77, 11, True, 7),
                                    ("(C) 77's selves joined by 7's over", 77, 7, True, 11)):
    lay(laid)
    selves = turned(*joining(by, over))
    x, m = walk_back(selves)
    print(f"   {label}: turned selves {[selves.get(s, '·') for s in SEVENTEEN]}; walked back {x} = {format(x, 'b')}"
          f" ({'is' if x == want else 'is not'} {want})")

come_to = {"A": 0, "B": 0, "C": 0}
for p, q in PAIRS:
    n = p * q
    for key, laid, by, over, want in (("A", p, q, False, n), ("B", n, q, True, p), ("C", n, p, True, q)):
        lay(laid)
        routes, turning = joining(by, over)
        selves = turned(routes, turning)
        x, m = walk_back(selves)
        come_to[key] += len(selves) == len(turning) and m > want and x == want
print(f"\n{len(PAIRS)} pairs of two primes apart, N odd and below 4,096:")
print(f"   (A) p's selves by q's times, walked back to N's string: {come_to['A']} of {len(PAIRS)}")
print(f"   (B) N's selves by q's over, walked back to p's string: {come_to['B']} of {len(PAIRS)}")
print(f"   (C) N's selves by p's over, walked back to q's string: {come_to['C']} of {len(PAIRS)}")

found = tried_moments = divisor_tries = 0
for p, q in PAIRS:
    n = p * q
    x = 3
    while True:
        lay(n)
        routes, turning = joining(x, True)
        before = moments
        selves = turned(routes, turning)
        tried_moments += moments - before
        y, m = walk_back(selves)
        if len(selves) == len(turning) and x * y == n and 1 < x < y:
            found += (x, y) == (p, q)
            break
        x += 2
    divisor_tries += (p - 1) // 2
print(f"   (D) N alone, x's over tried for x = 3, 5, 7 and on: p and q found at {found} of {len(PAIRS)}, in "
      f"{tried_moments} moments; trying x = 3, 5, 7 and on as a divisor of N is {divisor_tries} tries, "
      f"two moments a try")
