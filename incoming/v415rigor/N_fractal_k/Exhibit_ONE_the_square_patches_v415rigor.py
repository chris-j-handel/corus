"""v415 rigor, at the partner's words of 18:30 and 18:32:
*7 × 7 1 2 3 2 1 co-bi-tri-bi-co this is in 1-8 as 7. the 7x7 is squaring the 7 into a 7 x 7 patch on surface*
*along. then an 8x8 patch of surface across then a 9x9 patch and so on inside the universe. the odds are the*
*changing 1s and 0s along. evens across*
*fresh and rigor v415s explore each others progress and look for patterns to merge things.*

In Exhibit ONE, from N alone, on N's spiral, the universe of N selves:
(a) co-bi-tri-bi-co: 7's patch seen along its diagonals, in 0s and 1s (111 by 111) and in ones (7 by 7).
(b) the square patches: the walk of patches from 0, a turn a patch, a self joined to the self plus the
    patch's odd border 2k - 1, the k x k patch at turn k. The comparing self has the k x k patch's self laid
    into 1 and an earlier patch's self arriving into 2; 0 at that key is the two patches on one self.
    At the opening together, k x k and j x j: p = k - j and q = k + j? (v415 fresh's link 17, outward)
(c) the fold and the naming are one point (v415 fresh's link 15): h from the resolver's walk of 2 at
    *half the moment*, u or -u; the walk times h from j's self comes at one turn to k's self or -k's?
(d) odds along, evens across: the together is an odd patch with an even patch; the along patch k is odd and
    the across patch j even at N's place 1 on 4's spiral, the other way at 3; j at 2 on 4's spiral at N's
    place 5 on 8's spiral, at 0 at N's place 1 (v415 fresh's N-fractal-2048 tab).

python3 -I the_square_patches.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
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
    """N's spiral's selves joined to the self times g (times) or plus g (plus); one mark; a turn is two moments."""
    def __init__(self, n, g, plus, at):
        self.n, self.t = n, 0
        self.routes = {(x, 9): ((x + g) if plus else (x * g)) % n for x in range(n)}
        self.society = {x: ([(0, 1 if x == at else -1)], []) for x in range(n)}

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


def h_from_n_alone(n):
    """The walk of 2 (or 3, 5, 7, 11, 13) in the resolver to the moment; its place at *half the moment*."""
    for base in (2, 3, 5, 7, 11, 13):
        if n % base == 0:
            continue
        w = Walk(n, base, False, 1)
        places = [1]
        while True:
            places.append(w.turn())
            if places[-1] == 1:
                break
        t = len(places) - 1
        if t % 2 == 0 and places[t // 2] != n - 1:
            return places[t // 2]
    return None


def together(n, a, b):
    """The comparing self: a laid into 1, b arriving into 2; together if its 10 is 0 at all its keys."""
    global moments
    ten, _ = e1([(a, 1)], [(b, 1)])
    moments += 1
    return all(v == 0 for _, v in ten)


def patch_walk(n):
    """The walk of square patches on N's spiral from 0: at turn k a self joined to the self plus 2k - 1, the
    k x k patch's border. The mark is laid again, with nothing in flight, at the self the last turn came to."""
    at, selves, k = 0, [0], 0
    while True:
        k += 1
        at = Walk(n, 2 * k - 1, True, at).turn()
        selves.append(at)
        for j in range(1, k):
            if together(n, at, selves[j]):
                return k, j, selves


# (a) co-bi-tri-bi-co
places7 = [i for i in range(3) if 7 >> i & 1]
by_place = [0] * 5
for i in places7:
    for j in places7:
        by_place[i + j] += 1
by_diagonal = [sum(1 for i in range(7) if 0 <= d - i < 7) for d in range(13)]
print("(a) 7 x 7 in 0s and 1s, the 3 x 3 patch of 111 by 111, 1s at its 5 diagonals, highest diagonal "
      f"down: {' '.join(map(str, reversed(by_place)))}, {sum(by_place)} in all; with carrying "
      f"{sum(c << d for d, c in enumerate(by_place)):b} = {sum(c << d for d, c in enumerate(by_place))}")
print(f"    7 x 7 in ones, the 7 x 7 patch, 1s at its 13 diagonals: {' '.join(map(str, by_diagonal))}, "
      f"{sum(by_diagonal)} in all")
print(f"    the walk of patches lays 7 x 7 at turn 7, by the borders {' '.join(str(2 * k - 1) for k in range(1, 8))}")

# (b), (c), (d) at the N = p x q, two odd primes apart, below 400
PAIRS = [tuple(two_primes(n)) for n in range(9, 400, 2)
         if len(two_primes(n)) == 2 and two_primes(n)[0] != two_primes(n)[1]]
named = fold = turns = beyond_root = at_m = at_minus_m = 0
odd_even = by_four = by_eight = eights = 0
show = []
for p, q in PAIRS:
    n = p * q
    m, r = (q + p) // 2, (q - p) // 2
    k, j, selves = patch_walk(n)
    turns += k
    beyond_root = beyond_root + k - math.isqrt(n - 1)
    named += (k - j) * (k + j) == n and (k - j, k + j) == (p, q)
    fold += (k, j) == (m, r)
    h = h_from_n_alone(n)
    came = Walk(n, h, False, j).turn()
    on_m, on_minus_m = together(n, came, k), together(n, came, n - k)
    at_m += on_m
    at_minus_m += on_minus_m
    odd_even += (k + j) % 2 == 1
    by_four += (k % 2 == 1 and j % 2 == 0) == (n % 4 == 1)
    if n % 4 == 1:
        eights += 1
        by_eight += (j % 4 == 2) == (n % 8 == 5)
    if n in (15, 21, 35, 77, 91, 143, 161, 393):
        show.append(f"   {n} = {p} x {q}, N's place on 4's spiral {n % 4}, on 8's {n % 8}: the {k} x {k} patch comes "
                    f"to {selves[k]}, the self of the {j} x {j} patch, at turn {k}; {k} - {j} = {k - j}, "
                    f"{k} + {j} = {k + j}; h = {h}, times h from {j} comes to {came}, "
                    f"{'k' if on_m else '-k' if on_minus_m else 'neither'}")
print(f"\nThe walk of square patches from N alone, at N below 400:")
print("\n".join(show))
print(f"\n{len(PAIRS)} N = p x q, two odd primes apart below 400:")
print(f"   (b) the opening together, k x k on the self of j x j: k - j = p and k + j = q at {named} of {len(PAIRS)}; "
      f"k = m = (q + p) / 2 and j = r = (q - p) / 2 at {fold} of {len(PAIRS)}")
print(f"       turns of the walk of patches, all N: {turns}; patches at or above N, from the lowest: {beyond_root}")
print(f"   (c) times h from j's self comes to k's self at {at_m}, to -k's at {at_minus_m}, of {len(PAIRS)}")
print(f"   (d) an odd patch with an even patch: {odd_even} of {len(PAIRS)}; k odd and j even at N's place 1 on "
      f"4's spiral, the other way at 3: {by_four} of {len(PAIRS)}; j at 2 on 4's spiral at N's place 5 on 8's "
      f"spiral, at 0 at 1: {by_eight} of {eights}")
print(f"   moments, all walks and comparings: {moments}")
