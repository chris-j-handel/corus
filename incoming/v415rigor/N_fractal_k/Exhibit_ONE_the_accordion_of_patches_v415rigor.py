"""v415 rigor, at the partner's word of 19:07:
*The patches never stop being practical as they can bifold like an accordion and this way cross scales each moment*

In Exhibit ONE, from N alone, on N's spiral, the universe of N selves:
(a) the accordion: a bifold is the walk times g from 1 for two turns, to g x g, the patch of side g. Bifold
    after bifold from 2: 4, 16, 256 and on, 2 to the 2 to the j, a scale a bifold. Joined at the 1-places of
    N + 1, a turn of times 2 to the 2 to the j apiece, the bifolds come to the self of 2 to the N + 1.
(b) the accordion patch of side 2 to the m is 4 to the m; at the middle m it is on the self of 2 to the N + 1
    (v415 fresh's link 21). The walk of 4 from the lowest middle at or above the root of N; the comparing
    self compares its self with the self of 2 to the N + 1; at a together, is m x m - N a patch r x r, and
    are m - r and m + r p and q?
(c) the speaker's arithmetic at N of 16 to 64 places, legs of 8 to 32 places, 40 N a size (seed 1907):
    (i) the walks of the accordion to the self of 2 to the N + 1; (ii) the middles the walk of 4 crosses,
    from the lowest middle to m; (iii) bi-folding the patches: on 2's, 4's, 8's and on to 2 to the 18's
    spiral, the pairs (m, r) whose patches fit N on that spiral, and the part of the middles that stay.

python3 -I the_accordion_of_patches.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import math, random, re, statistics, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e1, e17 = ex1["_1_now_existing"], ex1["_17_next_existing"]
moments = walks = 0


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


def together(n, a, b):
    """The comparing self: a laid into 1, b arriving into 2; together if its 10 is 0 at all its keys."""
    global moments
    ten, _ = e1([(a, 1)], [(b, 1)])
    moments += 1
    return all(v == 0 for _, v in ten)


def bifolds(n, top):
    """2 to the 2 to the j, j = 0 to top: a bifold is the walk times g from 1 for two turns, to g x g."""
    global walks
    g = [2 % n]
    for _ in range(top):
        w = Walk(n, g[-1], False, 1)
        w.turn()
        g.append(w.turn())
        walks += 1
    return g


def joined(n, g, e):
    """2 to the e: from 1, a turn of times 2 to the 2 to the j at the 1-places j of e."""
    global walks
    at = 1
    for j in range(e.bit_length()):
        if e >> j & 1:
            at = Walk(n, g[j], False, at).turn()
            walks += 1
    return at


# (a) and (b) in the resolver, at the N = p x q, two odd primes apart, below 400
PAIRS = [tuple(two_primes(n)) for n in range(9, 400, 2)
         if len(two_primes(n)) == 2 and two_primes(n)[0] != two_primes(n)[1]]
reached = named = earlier = turns4 = 0
walks_a = []
show = []
for p, q in PAIRS:
    n = p * q
    walks = 0
    e = n + 1
    g = bifolds(n, e.bit_length() - 1)
    target = joined(n, g, e)
    walks_a.append(walks)
    reached += target == pow(2, e, n)          # the speaker's check
    k = math.isqrt(n) + 1                      # the lowest middle: k x k is N or more
    start = joined(n, g, 2 * k)
    w4 = Walk(n, 4, False, start)
    at, crossed, wrong = start, 0, 0
    while True:
        if together(n, at, target):
            r = math.isqrt(k * k - n)
            if r * r == k * k - n and (k - r, k + r) == (p, q):
                break
            wrong += 1
        at, k, crossed = w4.turn(), k + 1, crossed + 1
    named += 1
    earlier += wrong
    turns4 += crossed
    if n in (15, 77, 91, 129, 143, 393):
        show.append(f"   {n} = {p} x {q}: {e.bit_length() - 1} bifolds and {e.bit_count()} joinings, "
                    f"{walks_a[-1]} walks, to 2 to the {e}'s self {target}; the walk of 4 from the lowest middle "
                    f"{math.isqrt(n) + 1} crosses {crossed} middles to m = {k}, with {wrong} together before m")
print("(a), (b) The accordion in the resolver, at N below 400:")
print("\n".join(show))
print(f"\n{len(PAIRS)} N = p x q, two odd primes apart below 400:")
print(f"   (a) bifolds and joinings come to the self of 2 to the N + 1 at {reached} of {len(PAIRS)}; "
      f"walks: {min(walks_a)} to {max(walks_a)}, {sum(walks_a)} in all")
print(f"   (b) the walk of 4 from the lowest middle names p and q at {named} of {len(PAIRS)}; middles crossed, "
      f"all N: {turns4}; togethers before m, at a middle whose patch less N is no square patch: {earlier}")
print(f"   moments, all walks and comparings: {moments}")


# (c) the speaker's arithmetic at growing places
def is_prime(n):
    if n < 2:
        return False
    for s in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % s == 0:
            return n == s
    d, t = n - 1, 0
    while d % 2 == 0:
        d, t = d // 2, t + 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(t - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def leg(rng, places):
    while True:
        x = rng.randrange(2 ** (places - 1), 2 ** places) | 1
        if is_prime(x):
            return x


def bi_folding(n, top):
    """On 2 to the k's spiral, k = 1 to top: the pairs (m, r) with m x m - r x r = N on that spiral, and the part of the
    middles m with an r."""
    pairs, parts = [], []
    for k in range(1, top + 1):
        size = 1 << k
        mask = size - 1
        squares = [0] * size
        for r in range(size):
            squares[r * r & mask] += 1
        fit = stay = 0
        for m in range(size):
            c = squares[(m * m - n) & mask]
            fit += c
            stay += c > 0
        pairs.append(fit)
        parts.append(stay / size)
    return pairs, parts


rng = random.Random(1907)
print("\n(c) The speaker's arithmetic, 40 N a size, legs of 8 to 32 places:")
print("   legs' places (N of twice as many, or 1 fewer) | walks of the accordion to 2 to the N + 1, median | "
      "middles the walk of 4 crosses, median | its growth for 8 more places of N")
grow = []
for places in (8, 12, 16, 20, 24, 28, 32):
    ws, cross = [], []
    for _ in range(40):
        p = leg(rng, places)
        q = leg(rng, places)
        while q == p:
            q = leg(rng, places)
        p, q = min(p, q), max(p, q)
        n = p * q
        e = n + 1
        ws.append(e.bit_length() - 1 + e.bit_count())
        cross.append((p + q) // 2 - (math.isqrt(n) + 1))
    grow.append((places, statistics.median(ws), statistics.median(cross)))
for i, (b, w, c) in enumerate(grow):
    ratio = f"x {c / grow[i - 1][2]:.1f}" if i and grow[i - 1][2] else ""
    print(f"   {b} | {w:.0f} | {c:.0f} | {ratio}")
print("   (iii) bi-folding the patches, on 2 to the k's spiral, k = 1 to 18:")
all_double = True
for n in (77, 91, 161, 393, n):
    pairs, parts = bi_folding(n, 18)
    all_double &= all(pairs[k - 1] == 2 ** k for k in range(1, 19))
    print(f"   N = {n} ({n.bit_length()} places, on 8's spiral at {n % 8}): pairs (m, r) at k = 1 to 18: "
          f"{' '.join(map(str, pairs[:6]))} ... {pairs[-1]}; the part of the middles that stay: "
          f"{' '.join(f'{s:.4f}' for s in parts[:6])} ... {' '.join(f'{s:.4f}' for s in parts[-5:])}")
print(f"   pairs = 2 to the k at all k and all five N: {all_double}")
