"""v415 rigor, at the partner's word of 05:32:
*1 N is 35. p is 5. q is 7        6x6=36*
*4 N is 77. p is 7. q is 11       9x9=81*
*1 N is 143. p is 11, q is 13     12x12=144*
*4 N is 221. p is 13 q is 17      15x15=225*
*1 N is 323. p is 17 q is 19      18x18=324*
*4 N is 437. p is 19. q is 23.    21x21=441*
*the difference in the first column of 1 4 1 4 is the bounding surface of 2 3*

As v415 rigor sees it: the opening column is r x r = m x m - N, the across patch squared. It alternates 1, 4, 1,
4 (the bi, period 2), and its two values are 2 apart with the squares 3 apart (the tri): the 2 x 3 = 6 wall
that bounds the primes. p and q are consecutive primes on the 6-wheel, and m = (p + q) / 2 is a multiple of 3
and steps by 3: 6, 9, 12, 15, 18, 21. The along patch 2m and across patch 2r are the diamond.

(a) the ladder: N = p x q consecutive primes; m x m = N + r x r; m steps by 3; r x r is 1, 4, 1, 4.
(b) the 2 x 3 bounding: p and q sit at 5 and 1 on 6's spiral, p + q then 0 on 6's spiral and m a multiple
    of 3; the gap is 2 or 4, r = gap / 2 then 1 or 2 and r x r 1 or 4. The bi is 2, the tri is 3.
(c) the bound stays while the gaps alternate 2, 4 (the primes 5..23); it breaks at 23 to 29, a gap of 6, at which
    r is 3, r x r is 9, and m is 26, off the step of 3. v415 rigor walks the ladder on to show the break.
(d) the diamond in the resolver: along patch 2m, across patch 2r; along x along - across x across is 4N; the
    +1 along walk comes to m.

python3 -I the_bi_tri_ladder.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e1, e17 = ex1["_1_now_existing"], ex1["_17_next_existing"]
moments = 0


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


def is_prime(x):
    if x < 2:
        return False
    d = 2
    while d * d <= x:
        if x % d == 0:
            return False
        d += 1
    return True


# the consecutive odd primes from 5 up
primes = [x for x in range(5, 120) if is_prime(x)]
pairs = list(zip(primes, primes[1:]))

print("(a), (b), (c) The ladder of consecutive primes from 5: the opening column r x r, m, the 6-wheel")
print("   N | p x q | p, q on 6's spiral | gap | m = (p+q)/2 | m on 3's spiral | r | r x r | m x m | m x m - N")
last_m = None
alt = True
for p, q in pairs[:12]:
    n = p * q
    m, r = (p + q) // 2, (q - p) // 2
    step3 = m % 3 == 0
    on6 = f"{p % 6} and {q % 6}"
    step = "" if last_m is None else f"step {m - last_m}"
    brk = "" if (r * r in (1, 4) and step3 and (last_m is None or m - last_m == 3)) else "  <- off the 1 4 bound"
    print(f"   {n} | {p} x {q} | {on6} | {q - p} | {m} {step} | {'yes' if step3 else 'no'} | {r} | {r * r} | "
          f"{m * m} | {m * m - n}{brk}")
    last_m = m
print("\n   the opening six, primes 5..23: r x r is 1 4 1 4 1 4, m steps by 3 (the 2 x 3 = 6 wall);")
print("   the bound breaks at 23 x 29: the gap is 6, r is 3, r x r is 9, m is 26, off the step of 3")

# (b) why m is a multiple of 3: p + q on 6's spiral for all two primes above 3 on opposite 6-places
opp = sum(1 for p, q in pairs[:40] if (p % 6 + q % 6) % 6 == 0 and (p + q) // 2 % 3 == 0)
print(f"\n   p + q is 0 on 6's spiral and m a multiple of 3 at {opp} of 40 consecutive pairs (all pairs of 1 "
      f"and 5 on 6's spiral)")

# (d) the diamond in the resolver for the partner's six N
print("\n(d) The diamond in the resolver, the partner's six N:")
for p, q in pairs[:6]:
    n = p * q
    m, r = (p + q) // 2, (q - p) // 2
    along, across = q + p, q - p
    diamond = along * along - across * across == 4 * n
    w = Walk(n, 1, True, 0)
    came = None
    for _ in range(m):
        if w.turn() == m:
            came = w.t
            break
    print(f"   N = {n}: along patch 2m = {along}, across patch 2r = {across}; along x along - across x across "
          f"= {along * along - across * across} = 4N: {diamond}; +1 along comes to m = {m} at moment {came}")
print(f"\nmoments, all the resolver's along walks: {moments}")
