"""v415 rigor, at the partner's word of 04:55, at v415 rigor's row
*It names the step that is still open: a fold of the window of middles.*:
*5 15 25 this is the window of middles.*

As v415 rigor sees it: the window of middles is an accordion of odd steps, a base times the odds 1, 3, 5
(the patches' borders), and a bifold squares a tooth, 5 to 25, crossing a scale at a moment.

The window of middles (v415 fresh's From N alone): the m from the surface ceil(root N) up to (N + 1) / 2 that
the seventeen spirals 2..59 let through, m with m x m - N a square on all the spirals.
(a) what the window is: on 2's and 3's spiral, is it one accordion, a walk of a steady step? For 77 it is the
    multiples of 3 from the surface: 9, 12, 15, 18, 21. 5 15 25 is the odd multiples of 5, step 10.
(b) 5 15 25 as a patch walk: are 5 and 25 = 5 x 5 one bifold apart, with 15 the linear middle? A tooth
    squared crosses from the base scale to the base-squared scale: the accordion crosses a scale at a moment.
(c) the fold: does squaring the window's teeth come to the true middle m in a fold of moments? Squaring from
    the surface comes to a square; it reaches m only if m x m - N, at a square m, is itself a square (a leap
    comes to m), and the leaps step over most middles.
(d) the window in places over the ladder: the seventeen spirals save a steady number of places, not a growing
    one (v415 fresh's Ladder: window places less p and q places about -4.5, at all scales).

python3 -I folding_the_window_of_middles.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import math, random, re, statistics, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e1, e17 = ex1["_1_now_existing"], ex1["_17_next_existing"]
moments = 0
SPIRALS = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]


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


def squares_mod(p):
    return {x * x % p for x in range(p)}


def through(n, m, primes):
    return all((m * m - n) % p in squares_mod(p) for p in primes)


def window(n, primes):
    lo, hi = math.isqrt(n - 1) + 1, (n + 1) // 2
    return [m for m in range(lo, hi + 1) if through(n, m, primes)]


def one_step(ms):
    """Is the window one accordion: a walk of a steady step? The step, or None for a weave of steps."""
    if len(ms) < 2:
        return 0
    steps = {b - a for a, b in zip(ms, ms[1:])}
    return steps.pop() if len(steps) == 1 else None


class Walk:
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
    global moments
    ten, _ = e1([(a, 1)], [(b, 1)])
    moments += 1
    return all(v == 0 for _, v in ten)


PAIRS = [tuple(two_primes(n)) for n in range(9, 400, 2)
         if len(two_primes(n)) == 2 and two_primes(n)[0] != two_primes(n)[1]]

# (a) what the window is on 2's and 3's spiral
one = 0
show_form = []
for p, q in PAIRS:
    n = p * q
    ms = window(n, [2, 3])
    step = one_step(ms)
    one += step is not None
    if n in (15, 35, 77, 91, 143, 161, 221, 391):
        show_form.append(f"   {n} = {p} x {q}: window on 2's and 3's spiral {ms[:5]}..., step "
                         f"{step if step is not None else 'a weave'}; m = {(p + q) // 2} is in it")
print("(a) The window of middles on 2's and 3's spiral:")
print("\n".join(show_form))
print(f"   one accordion (a steady step) at {one} of {len(PAIRS)} N below 400; a weave of two steps at the rest")

# (b) 5 15 25 as a patch walk: a bifold squares a tooth
print("\n(b) 5 15 25, as a patch walk: 5 and 25 = 5 x 5 one bifold apart, 15 the linear middle")
leaps, lin = [5], [5]
while leaps[-1] < 25:
    leaps.append(leaps[-1] ** 2)
while lin[-1] < 25:
    lin.append(lin[-1] + 10)
print(f"   5, 15, 25 are 5 x 1, 5 x 3, 5 x 5 (the base 5 times the borders 1, 3, 5)")
print(f"   from 5 to 25 by squaring: {leaps} ({len(leaps) - 1} bifold); by the linear step 10: {lin} "
      f"({len(lin) - 1} steps). A bifold crosses the scale, the linear step crawls it.")

# (c) the fold: does squaring the surface come to the middle m?
hit = 0
crawl_total = leap_total = 0
show_reach = []
for p, q in PAIRS:
    n = p * q
    m = (p + q) // 2
    foot = math.isqrt(n - 1) + 1
    # the leaps: square from the foot, staying below (N + 1) / 2
    at, leaps_here = foot, 0
    seen = set()
    while at <= (n + 1) // 2 and at not in seen:
        seen.add(at)
        if at == m:
            break
        at, leaps_here = at * at, leaps_here + 1
    reached = m in seen
    hit += reached
    crawl_total += m - foot
    leap_total += leaps_here
    if n in (77, 91, 143, 161):
        show_reach.append(f"   {n}: foot {foot}, m = {m}; squaring from the foot: {sorted(seen)} "
                         f"(reaches m: {reached})")
print("\n(c) The fold: squaring from the surface, does a leap come to the middle m?")
print("\n".join(show_reach))
print(f"   a leap comes to m at {hit} of {len(PAIRS)} N; the leaps step over the middles between")

# (d) the window in places over the ladder: the spirals save a steady number of places
def is_prime(x):
    if x < 2:
        return False
    for s in SPIRALS:
        if x % s == 0:
            return x == s
    d, t = x - 1, 0
    while d % 2 == 0:
        d, t = d // 2, t + 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        y = pow(a, d, x)
        if y in (1, x - 1):
            continue
        for _ in range(t - 1):
            y = y * y % x
            if y == x - 1:
                break
        else:
            return False
    return True


def saved_places(n):
    places = 0.0
    for p in SPIRALS:
        if n % p == 0:
            continue
        sq = squares_mod(p)
        cnt = sum(1 for m in range(p) if (m * m - n) % p in sq)
        places += math.log2(p / cnt)
    return places


rng = random.Random(2048)
print("\n(d) The window in places over the ladder (40 N a size), the seventeen spirals 2..59:")
print("   legs' places | places saved by the spirals (mean) | its growth for 8 more places")
grow = []
for pl in (8, 16, 24, 32, 40):
    saved = []
    for _ in range(40):
        a = rng.randrange(2 ** (pl - 1), 2 ** pl) | 1
        while not is_prime(a):
            a = rng.randrange(2 ** (pl - 1), 2 ** pl) | 1
        b = rng.randrange(2 ** (pl - 1), 2 ** pl) | 1
        while b == a or not is_prime(b):
            b = rng.randrange(2 ** (pl - 1), 2 ** pl) | 1
        saved.append(saved_places(a * b))
    grow.append((pl, statistics.mean(saved)))
for i, (pl, s) in enumerate(grow):
    d = f"+ {s - grow[i - 1][1]:.2f} places" if i else ""
    print(f"   {pl} | {s:.2f} | {d}")

# resolver grounding at 77: a window tooth squared (a bifold) is the self of its square
n = 77
w = window(n, [2, 3])
tooth = w[0]
wk = Walk(n, tooth, False, 1)
wk.turn()
squared = wk.turn()
print(f"\nIn Exhibit ONE at 77: the window on 2's and 3's spiral is {w[:5]}... (the multiples of 3)")
print(f"   the {tooth} self squared by a bifold (walk times {tooth} from 1, two turns) comes to {squared}; "
      f"{tooth} x {tooth} mod 77 = {tooth * tooth % n}: together {together(n, squared, tooth * tooth % n)}")
print(f"\nmoments, all the resolver's walks and comparings: {moments}")
