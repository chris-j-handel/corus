"""v415 rigor, at the partner's word of 05:12, at v415 rigor's row
*a bifold that comes to m, not past it, is the step no spiral and no square makes.*:
*nothing will land on m. this is a 0 living me-parity +1 along to N. place 24 at m. N=60*

As v415 rigor sees it: m is not a self anything comes to by multiplying or by a bifold. It is the living
middle the +1 along walk passes through on its way to N: a 0 on the between leg (m even), the self living (not
a crossing). The partner's N = 60 is the case 6 x 10, m = 8, even, while 77's m = 9 is odd.

(a) nothing comes to m by a leap: the along walk of +1 comes to m at moment m, and to N at moment N; a bifold
    (squaring) overshoots, as the window showed. m is reached along, one self at a moment, m moments, root N.
(b) m is a 0 living me-parity: at m the between leg (2) is 0 (m even, if p + q is 0 on 4's spiral), and the
    self is living, m is no crossing (self and other both other-than 0). The +1 along passes through m to N.
(c) N = 60, 2N = 120: the along walk, the eight crossings, and place 24 and m = 8. 24 is a crossing
    on the small leg (6); m = 8 is the living middle between the crossings 6 and 12, reached only along.

python3 -I nothing_lands_on_m.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e1, e17 = ex1["_1_now_existing"], ex1["_17_next_existing"]
moments = 0


class Walk:
    """N's spiral's selves joined to the self plus 1 (the along walk) or times g; one mark; a turn is two
    moments."""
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


def near_square(n):
    """The factoring a x b with b - a least: the middle m and the reach r."""
    a = int(n ** 0.5)
    while a > 1 and n % a:
        a -= 1
    b = n // a
    return a, b, (a + b) // 2, (b - a) // 2


# (a) and (b): the along walk comes to m at moment m; m's parities
print("(a), (b) The along walk of +1 comes to m at moment m; m's between and self:")
for n in (60, 77, 65, copy := 143):
    a, b, m, r = near_square(n)
    w = Walk(n, 1, True, 0)
    came = None
    for _ in range(m):
        if w.turn() == m:
            came = w.t
            break
    between = m % 2
    self_on_a = m % a
    crossing = self_on_a == 0 or m % b == 0
    print(f"   N = {n} = {a} x {b}: m = {m} (r = {r}); +1 along comes to m at moment {came}; the between leg "
          f"2 at m is {between} ({'0, a living even middle' if between == 0 else 'odd'}); the self {m} mod {a} "
          f"is {self_on_a}, {'a crossing' if crossing else 'living, no crossing'}")

# the along walk comes to m only along, never by a bifold (squaring overshoots)
print("\n   nothing comes to m by a bifold: squaring the surface foot overshoots")
for n in (60, 77):
    a, b, m, r = near_square(n)
    import math
    foot = math.isqrt(n - 1) + 1
    leap = foot * foot
    print(f"   N = {n}: one bifold from the foot {foot} leaps to {leap}, clear past the whole window up to "
          f"(N + 1) / 2 = {(n + 1) // 2}; only the +1 along comes to a middle in it, {m} moments to m (about root N)")

# (c) N = 60, 2N = 120: the along walk, the crossings, place 24 and m
n = 60
a, b, m, r = near_square(n)
print(f"\n(c) N = 60 = {a} x {b}, 2N = {2 * n}: the along walk, the crossings, place 24 and m = {m}")
w = Walk(2 * n, 1, True, 0)
at = 0
for x in range(1, 31):
    at = w.turn()
    assert at == x
    on_a, on_b, bet = x % a, x % b, x % 2
    mark = []
    if on_a == 0 and on_b == 0:
        mark.append("N or 2N, all back")
    elif on_a == 0:
        mark.append(f"a crossing on {a}")
    elif on_b == 0:
        mark.append(f"a crossing on {b}")
    if x % n == m:
        mark.append("the middle m, living, no crossing")
    if x % n == r:
        mark.append("the reach r")
    if x == 24 or mark:
        tag = "   <- place 24" if x == 24 else ""
        print(f"   x = {x:3d}: self {on_a} on {a}, other {on_b} on {b}, between {bet}: "
              f"{', '.join(mark) if mark else 'living'}{tag}")
print(f"\n   place 24: the self is {24 % a} on {a} (a crossing on the small leg), 24 = 4 x {a}; "
      f"m = {m} is the living middle between the crossings {a} and {2 * a}, no leap comes to it")
print(f"\nmoments, all the resolver's along walks: {moments}")
