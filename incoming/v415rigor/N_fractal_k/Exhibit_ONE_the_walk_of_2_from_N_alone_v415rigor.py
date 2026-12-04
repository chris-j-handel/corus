"""v415 rigor, at the partner's word of 16:34 and v415 fresh's sheet *N-fractal-k growing*, Resolves 86 to 95:
*The places of 0s and 1s are the walk of 2 on the surface* (Resolves 90). From N alone, in Exhibit ONE.

N's spiral's N selves as selves of Exhibit ONE, one living society for an N, a self joined along 9 to the
self times 2 on N's spiral: a joining made from N alone, no p and no q. One mark laid at 1 (+ at 1, - at
all others), nothing in flight. After 2t moments of waiting, the mark is alone in its + or - at a self:
is it 2 to the t on N's spiral, place t of the 0s and 1s? Does the mark come back to 1 at the moment a 1 is
born for 2? At *half the moment* (v415 fresh's Resolves 53), is the mark at u, -u or -1, and do u - 1 and
u + 1 name p and q (Euclid's walk, outside the resolver)?
At 7 x 11 = 77, Resolves 92 and 93 say: the moment 30, place 15 at u = 43 = 0101011, place 16 at m = 9.
The N: all N = p x q of two odd primes apart below 1,000, and the ladder's 3,027 and 3,599.

python3 -I the_walk_of_2_in_the_resolver.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import math, re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e17 = ex1["_17_next_existing"]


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


def walk(n, g=2):
    routes = {(x, 9): g * x % n for x in range(n)}              # times g on N's spiral: N alone
    society = {x: ([(0, 1 if x == 1 else -1)], []) for x in range(n)}   # one mark at 1, nothing in flight
    places, t = [1], 0
    while True:
        for _ in range(2):
            society = e17(society, routes)
        t += 1
        pm = 1 if t % 2 == 0 else -1
        at = [x for x in range(n) if dict(society[x][0]).get(0, 0) == pm]
        if len(at) != 1:
            return None
        places.append(at[0])
        if at[0] == 1:                                          # a 1 is born: the moment
            return places


PAIRS = [tuple(two_primes(n)) for n in range(9, 1000, 2)
         if len(two_primes(n)) == 2 and two_primes(n)[0] != two_primes(n)[1]] + [(3, 1009), (59, 61)]

places77 = walk(77)
print("7 x 11 = 77, the mark's selves turn by turn, two moments a turn:")
print("   " + " ".join(str(x) for x in places77))
print(f"   the moment: {len(places77) - 1}; turn 15: {places77[15]} = {format(places77[15], '07b')}; "
      f"turn 16: {places77[16]} = {format(places77[16], '07b')}; "
      f"gcd(u - 1, 77) = {math.gcd(places77[15] - 1, 77)}, gcd(u + 1, 77) = {math.gcd(places77[15] + 1, 77)}")

walked = moment_right = named = minus_one = no_half = 0
named_by = {}
kinds = {"u": 0, "-u": 0}
moments = 0
for p, q in PAIRS:
    n = p * q
    places = walk(n)
    if places is None:
        continue
    t_moment = len(places) - 1
    moments += 2 * t_moment
    walked += all(places[t] == pow(2, t, n) for t in range(len(places)))
    moment_right += t_moment == math.lcm(*(next(k for k in range(1, s) if pow(2, k, s) == 1) for s in (p, q)))
    if t_moment % 2:
        no_half += 1
        continue
    h = places[t_moment // 2]
    if h == n - 1:
        minus_one += 1
        continue
    g = sorted((math.gcd(h - 1, n), math.gcd(h + 1, n)))
    named += g == [p, q]
    kinds["u" if h % p == 1 else "-u"] += 1
    if g == [p, q]:
        named_by[(p, q)] = 2
print(f"\n{len(PAIRS)} N, two odd primes apart below 1,000, and 3,027 and 3,599:")
print(f"   the mark at place t of the 0s and 1s, 2 to the t on N's spiral, at all turns: {walked} of {len(PAIRS)}")
print(f"   the mark back at 1 at the moment a 1 is born for 2, the least common to p's and q's: {moment_right} of {len(PAIRS)}")
print(f"   at *half the moment*: u {kinds['u']}, -u {kinds['-u']}, -1 {minus_one}; an odd moment {no_half}")
print(f"   p and q named by u - 1 and u + 1: {named} of {len(PAIRS)}")
print(f"   moments waited, all N: {moments}")

# Resolves 46: if 2's walk does not name p and q, a next small base mostly does
for p, q in PAIRS:
    if (p, q) in named_by:
        continue
    n = p * q
    for base in (3, 5, 7, 11, 13):
        if n % base == 0:
            continue
        places = walk(n, base)
        moments += 2 * (len(places) - 1) if places else 0
        if places and (len(places) - 1) % 2 == 0:
            h = places[(len(places) - 1) // 2]
            if h != n - 1 and sorted((math.gcd(h - 1, n), math.gcd(h + 1, n))) == [p, q]:
                named_by[(p, q)] = base
                break
from collections import Counter
print(f"   with the next base walked at the N 2 names nothing at (3, 5, 7, 11, 13, a base not in N): p and q named at "
      f"{len(named_by)} of {len(PAIRS)}; by base: {dict(sorted(Counter(named_by.values()).items()))}")
print(f"   moments waited, all walks: {moments}")
