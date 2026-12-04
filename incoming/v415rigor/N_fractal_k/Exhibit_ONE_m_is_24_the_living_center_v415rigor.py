"""v415 rigor, at the partner's words of 05:47 and 05:48, correcting v415 rigor's *breaks*:
*the ladder is not breaking we are extending m from 24. m=24=0 living me-parity +1=25 co-linear. there are*
*eight primes above in 36=60-24. m will be 24 for every prime including very large prime pairs and Ns.*
*N-24 will also be the same aiming to 0*

As v415 rigor sees it now: the ladder did not break at my word; the m walking 6, 9, 12, 15, 18, 21 goes on by
3 to 24. m = 24 is an even center: the between leg (2) is 0, the self living, and +1 is 25, co-linear along.
24 is the wheel of 2 and 3: all primes above 3 sit at one of its eight places 1, 5, 7, 11, 13, 17, 19, 23.
From 24 up to 60 are eight primes (a span of 36 = 60 - 24), one for the eight places. For all prime
pairs p + q = 48, m is 24: the center stays for pairs however large. N - 24 aims to 0, toward the along's origin.

(a) the ladder extends: m = 6, 9, 12, 15, 18, 21, 24 by 3; at 24 the between is 0, +1 = 25 co-linear.
(b) the 24-wheel: all primes above 3 at the eight places; eight primes from 24 to 60 (36 = 60 - 24).
(c) m = 24 for all pairs p + q = 48: the Goldbach pairs, N = 24 x 24 - r x r = 576 - r x r.
(d) N - 24 aiming to 0: for the m = 24 pairs, N - 24, and the along from 24 to 0.

python3 -I m_is_24_the_living_center.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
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


# (a) the ladder extends to 24; 24 is the even living center, +1 = 25
print("(a) The ladder of m extends by 3 to 24; 24 is the even center, +1 = 25 co-linear along:")
m = 24
w = Walk(2 * m + 2, 1, True, 0)
at = None
for _ in range(25):
    at = w.turn()
    if w.t in (24, 25):
        print(f"   the +1 along comes to {at} at moment {w.t}" +
              (f": m = 24, the between 2 is {24 % 2} (0, even, living), the self living" if w.t == 24
               else ": 25, co-linear, +1 past the center"))
print("   the m ladder: 6, 9, 12, 15, 18, 21, 24 — a step of 3, 24 the next even rung")

# (b) the 24-wheel: eight places, all primes above 3 on them; eight primes from 24 to 60
places = [a for a in range(24) if is_prime(a) or a == 1]
units = [a for a in range(1, 24) if __import__("math").gcd(a, 24) == 1]
primes_24_60 = [x for x in range(25, 60) if is_prime(x)]
print("\n(b) The wheel of 24 (the surface of 2 and 3):")
print(f"   the eight places (units on 24's spiral): {units}")
over3 = [p for p in range(5, 2000) if is_prime(p)]
on_wheel = all(p % 24 in units for p in over3)
print(f"   all primes above 3 sit at one of the eight places: {on_wheel} (checked to 2000)")
print(f"   primes from 24 to 60: {primes_24_60} — {len(primes_24_60)} of them, a span of {60 - 24} = 60 - 24")
print(f"   their places on 24's spiral: {[p % 24 for p in primes_24_60]}")

# (c) m = 24 for all pairs p + q = 48: N = 576 - r x r
print("\n(c) m = 24 for all prime pairs p + q = 48: N = 24 x 24 - r x r = 576 - r x r")
fam = [(p, 48 - p) for p in range(5, 25) if is_prime(p) and is_prime(48 - p)]
for p, q in fam:
    r = (q - p) // 2
    n = p * q
    assert 24 * 24 - r * r == n and (p + q) // 2 == 24
    print(f"   {p} x {q} = {n}: m = 24, r = {r}, 576 - {r * r} = {n}; p, q at places {p % 24}, {q % 24} on 24")
print(f"   {len(fam)} pairs, all with m = 24; the center is one, the reaches r many")

# (d) N - 24 aiming to 0
print("\n(d) N - 24, for the m = 24 pairs, and the along from 24 to 0:")
for p, q in fam:
    n = p * q
    print(f"   N = {n}: N - 24 = {n - 24}; m - 24 = 0 (the center at the origin); the +1 along from 24 "
          f"back to 0 is 24 moments")
print("   centered at 24: the middle is 0, the self living; N - 24 is N drawn toward 0 along")

print(f"\nmoments, all the resolver's along walks: {moments}")
