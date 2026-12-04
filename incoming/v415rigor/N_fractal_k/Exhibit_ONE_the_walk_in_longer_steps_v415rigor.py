"""v415 rigor, at the partner's word of 17:34:
*there is co-chaining of universes of prior parity that will podal the walk in longer steps*

The walk of 2 on N's spiral, from N alone, in Exhibit ONE, in two universes chained:
(1) the universe of prior parity: N's spiral's selves joined by times 2, one mark at 1; the walk's opening g
    places, g about the root of N over 2, are laid as prior parities, + at the places the walk has been and
    - at all others, into 1 of one comparing self whose keys are N's selves;
(2) the longer steps: N's spiral's selves joined by times 2 to the g (made from N alone), one mark at 1,
    striding g places a turn;
(3) the coming together: at a stride, the striding mark's self arrives into 2 of the comparing self; 9 at
    that key is 0, alike, if the stride has come to a place of the prior parity. Then 2 to the (j x g - i) is 1:
    j x g - i is a whole number of moments, and halving it names p and q (Euclid's walk, outside).
If a mark is back at 1 in the opening g places, that is the moment itself.
Beside it, the plain walk of v415 rigor's 16:56 line: two moments a turn, to the moment.
At the N 2 names nothing at, the next base 3, 5, 7, 11 or 13 not in N, the same way, as the plain walk did.

python3 -I the_walk_in_longer_steps.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import math, re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e1, e17 = ex1["_1_now_existing"], ex1["_17_next_existing"]
moments = 0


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


class Walk:
    """N's spiral's selves joined by times g; one mark at 1; a turn is two moments."""
    def __init__(self, n, g):
        self.n, self.routes, self.t = n, {(x, 9): g * x % n for x in range(n)}, 0
        self.society = {x: ([(0, 1 if x == 1 else -1)], []) for x in range(n)}

    def turn(self):
        global moments
        for _ in range(2):
            self.society = e17(self.society, self.routes)
            moments += 1
        self.t += 1
        pm = 1 if self.t % 2 == 0 else -1
        at = [x for x in range(self.n) if dict(self.society[x][0]).get(0, 0) == pm]
        assert len(at) == 1
        return at[0]


def a_whole_number_of_moments(n, base):
    """From N alone: the walk's opening g places as prior parities, then the stride of g, until it comes to one."""
    global moments
    g = math.isqrt(n // 2) + 1
    opening = Walk(n, base)
    places = {1: 0}
    for i in range(1, g):
        x = opening.turn()
        if x == 1:
            return i                                            # the moment itself, in the opening g places
        places.setdefault(x, i)
    prior = [(x, 1 if x in places else -1) for x in range(n)]   # the universe of prior parity
    stride = Walk(n, pow(base, g, n))                           # joined by times base to the g: N alone
    for j in range(1, n):
        y = stride.turn()
        ten, _ = e1(prior, [(y, 1)])                            # the coming together, at the comparing self
        moments += 1
        if dict(ten)[y] == 0:
            return j * g - places[y]


def named_from(n, base, whole, p, q):
    """Halving a whole number of moments: the opening power not 1 is u, -u or -1 (outside the resolver)."""
    t = whole
    while t % 2 == 0 and pow(base, t // 2, n) == 1:
        t //= 2
    if t % 2:
        return False
    h = pow(base, t // 2, n)
    return h != n - 1 and sorted((math.gcd(h - 1, n), math.gcd(h + 1, n))) == [p, q]


PAIRS = [tuple(two_primes(n)) for n in range(9, 1000, 2)
         if len(two_primes(n)) == 2 and two_primes(n)[0] != two_primes(n)[1]] + [(3, 1009), (59, 61)]
named_by = {}
plain = 0
for p, q in PAIRS:
    n = p * q
    for base in (2, 3, 5, 7, 11, 13):
        if n % base == 0:
            continue
        plain += 2 * math.lcm(*(next(k for k in range(1, s) if pow(base, k, s) == 1) for s in (p, q)))
        whole = a_whole_number_of_moments(n, base)
        if named_from(n, base, whole, p, q):
            named_by[(p, q)] = base
            break
from collections import Counter
print(f"{len(PAIRS)} N, two odd primes apart below 1,000, and 3,027 and 3,599; from N alone")
print(f"   p and q named: {len(named_by)} of {len(PAIRS)}; by base: {dict(sorted(Counter(named_by.values()).items()))}")
print(f"   moments, the walk in longer steps (the opening g places, the strides, the comparings): {moments}")
print(f"   moments, the plain walk to the moment, the same bases: {plain}")
print(f"   at N-fractal-2048 the moment can be about 2 to the 2047 turns: the plain walk about that many,"
      f" the longer steps about 2 to the 1024 places laid and as many strides")
