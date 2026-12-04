"""v415 rigor: can the resolver turn a spiral? Exhibit ONE's own step, the 440 other-thans as selves.

(1) A spiral's other-thans joined along 9 in a round, one of them marked (+ laid, the others -): does the mark move,
    the moments going on with nothing laid and nothing arriving?
(2) A prime spiral's other-thans joined in its turning order, a self to the self times the spiral's least
    turning numbering g: does waiting turn p's self? And can one waiting be times q on all seventeen
    spirals at once?
(3) The other-thans joined by q's times, a self to the self times q, q taught as the joining; p's selves
    laid as the marks: after the waiting, are N's selves marked on all seventeen spirals, and walked back,
    is it N's string?
One living society of the 440 other-thans, opened once; the joining and the laying are new at a pair, the society
lives on, and a laying is with nothing in flight.

python3 -I turning_a_spiral.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import math, re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e17 = ex1["_17_next_existing"]
SEVENTEEN = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59)
SELVES = [(s, r) for s in SEVENTEEN for r in range(s)]
society = {x: ([], []) for x in SELVES}                         # opened once, and never again


def lay(marked):
    """Into 1: + at the marked selves, - at all others, laid with nothing in flight."""
    global society
    society = {x: ([(0, 1 if x in marked else -1)], []) for x in SELVES}


def wait(routes, moments):
    global society
    for _ in range(moments):
        society = e17(society, routes)


def marked_on(s, pm):
    return [r for r in range(s) if dict(society[(s, r)][0]).get(0, 0) == pm]


def least_turning(s):
    for g in range(2, s):
        if all(pow(g, (s - 1) // f, s) != 1 for f in range(2, s) if (s - 1) % f == 0 and all(f % d for d in range(2, f))):
            return g
    return 1


# (1) a round joined along 9
moves = tried = 0
for s in SEVENTEEN:
    round = {((s, r), 9): (s, (r + 1) % s) for r in range(s)}
    for a in range(s):
        lay({(s, a)})
        for t in range(1, 2 * s + 1):
            wait(round, 2)
            pm = 1 if t % 2 == 0 else -1
            at = marked_on(s, pm)
            tried += 1
            moves += at == [(a + t) % s]
print(f"(1) a round of other-thans joined along 9: after 2t moments the mark is t selves along, alone in its + or -, "
      f"at {moves} of {tried}")

# (2) joined in the turning order
turn = {s: least_turning(s) for s in SEVENTEEN}
joined = {((s, r), 9): (s, r * turn[s] % s) for s in SEVENTEEN for r in range(s)}
turned = tries = 0
for p in (3, 5, 7, 11, 13, 101, 997):
    lay({(s, p % s) for s in SEVENTEEN})
    for t in range(1, 12):
        wait(joined, 2)
        pm = 1 if t % 2 == 0 else -1
        tries += 1
        turned += all(marked_on(s, pm) == [p * pow(turn[s], t, s) % s] for s in SEVENTEEN)
print(f"(2) joined in the turning order: after 2t moments p's self has turned t times on all seventeen spirals "
      f"at {turned} of {tries}")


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
qs = sorted({q for _, q in PAIRS})
fits = 0
for q in qs:
    if all(q % s for s in SEVENTEEN):
        logs = {s: next(t for t in range(s - 1) if pow(turn[s], t, s) == q % s) for s in SEVENTEEN}
        fits += all((logs[a] - logs[b]) % math.gcd(a - 1, b - 1) == 0 for a in SEVENTEEN for b in SEVENTEEN)
print(f"    one waiting that is times q on all seventeen spirals at once: {fits} of {len(qs)} q's")

# (3) joined by q's times, q taught as the joining; p's selves laid
named = 0
missed = []
for p, q in PAIRS:
    by_q = {((s, r), 9): (s, r * q % s) for s in SEVENTEEN for r in range(s)}
    lay({(s, p % s) for s in SEVENTEEN})
    wait(by_q, 2)
    selves = {}
    for s in SEVENTEEN:
        at = marked_on(s, -1)
        if len(at) == 1:
            selves[s] = at[0]
    if len(selves) == len(SEVENTEEN):
        x, m = 0, 1
        for s in SEVENTEEN:                                      # walking back
            t = ((selves[s] - x) * pow(m, -1, s)) % s
            x, m = x + m * t, m * s
        named += x == p * q
        if x != p * q:
            missed.append((p, q))
    else:
        missed.append((p, q))
print(f"(3) joined by q's times, p's selves laid, 2 moments: N's selves on all seventeen spirals and, walked back, "
      f"N's string at {named} of {len(PAIRS)} pairs")
q_a_spiral = [(p, q) for p, q in PAIRS if q in SEVENTEEN]
print(f"    the pairs missed: {len(missed)}; the pairs whose q is one of the seventeen spirals: {len(q_a_spiral)}; "
      f"the same pairs: {sorted(missed) == sorted(q_a_spiral)}")
