"""v415 rigor, at the partner's word of 17:46:
*we know two prime legs podaling p and q as natural torusing surface around a floating neutralling 0 1 where 1*
*other-than zero is direction along to N from origin 0. the 0 inside p and q co sequencing is co-competency the*
*two p and q , a width across of q less p, and a length along of q plus p. and this is the co-competencing*
*diamond of geodesically triangulating surface co-linearizing the geodesic 0-N*

In Exhibit ONE, from N alone. N's spiral's selves, the torus of the two legs, in universes of N selves:
the walk along, a self joined to the self plus 1: the geodesic 0-N, 1 other-than 0;
the walk across, a self joined to the self plus h, and to the self less h, with h the place of the walk of
2 at *half the moment* (v415 fresh's Resolves 53), from the resolver's own walk (or of 3, 5, 7, 11 or 13, at the N 2 names nothing at).
All three from 0, a turn of two moments apiece, in step. At a turn the comparing self has the along mark
laid into 1 and an across mark arriving into 2; 0 at that key is the walks come together.
(a) the diamond: the length along q + p and the width across q - p; along times along less across times
    across is 4 N.
(b) along and across by h come together at one prime, along and across by -h at the other: p and q?
(c) the middle: the walk across by u (h or -h, the one at 1 on p's spiral) at turn r is at m = (q + p) / 2,
    and the walk along at turn m is at m.

python3 -I the_diamond_on_the_geodesic.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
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
    """The comparing self: the along mark laid into 1, the across mark arriving into 2; together if its 10
    is 0 at all its keys (other-than, the laid key turns over and the arriving key comes in)."""
    global moments
    ten, _ = e1([(a, 1)], [(b, 1)])
    moments += 1
    return all(v == 0 for _, v in ten)


PAIRS = [tuple(two_primes(n)) for n in range(9, 400, 2)
         if len(two_primes(n)) == 2 and two_primes(n)[0] != two_primes(n)[1]]
sizes = named = middle = 0
show = []
for p, q in PAIRS:
    n = p * q
    sizes += (q + p) ** 2 - (q - p) ** 2 == 4 * n
    h = h_from_n_alone(n)
    along, across_h, across_minus_h = Walk(n, 1, True, 0), Walk(n, h, True, 0), Walk(n, n - h, True, 0)
    came, at_r = {}, {}
    m, r = (q + p) // 2, (q - p) // 2
    while len(came) < 2:
        x, y, z = along.turn(), across_h.turn(), across_minus_h.turn()
        if along.t == r:
            at_r = {"h": y, "-h": z}
        if "h" not in came and together(n, x, y):
            came["h"] = along.t
        if "-h" not in came and together(n, x, z):
            came["-h"] = along.t
    named += sorted(came.values()) == [p, q]
    u_key = "h" if h % p == 1 else "-h"
    middle += at_r.get(u_key) == m
    if n in (15, 21, 35, 77, 143, 161):
        show.append(f"   {n} = {p} x {q}: h = {h}; along with across by h together at turn {came['h']}, by -h at "
                    f"{came['-h']}; across by u at turn r = {r}: {at_r.get(u_key)}, the middle m = {m}; length along "
                    f"{q + p}, width across {q - p}")
print("The ladder's N below 400:")
print("\n".join(show))
print(f"\n{len(PAIRS)} N = p x q, two odd primes apart below 400, from N alone:")
print(f"   (a) length along q + p and width across q - p: along x along - across x across = 4 N at {sizes} of {len(PAIRS)}")
print(f"   (b) the walk along and the walks across by h and -h, from 0, in step, come together at p and q: "
      f"{named} of {len(PAIRS)}")
print(f"   (c) the walk across by u at turn r is at the middle m: {middle} of {len(PAIRS)}")
print(f"   moments, all walks and comparings: {moments}")
