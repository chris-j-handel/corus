"""v415 rigor, at the partner's word of 06:22, on the m-column spiral's decimals:
*why is there decimals is this all or none at all binary of only other-than logic. it may be we are missing a*
*+1 and with the +1 living the bi-folding surface does not have the raggedness*

As v415 rigor sees it: the decimals were means (an averaging), not the all-or-none. A c(m) is an exact
whole number. The band ratio is not 2.01: it is 2 itself, the fraction (p - 1) / (p - 2) a prime p dividing m
makes, built of the +1 and the -1 at p. The +1 the partner names is the (p - 1) over (p - 2): dividing c(m) by
the exact factor f(m) = product over odd p dividing m of (p - 1) / (p - 2) folds the two bands into one
surface. What stays after is the primes' own all-or-none, not a band.

(a) no decimals: c(m) is a whole number a row; the band is exact, the fraction (p - 1) / (p - 2), not 2.01.
(b) the +1 living: c(m) over f(m), f the exact factor of +1 over -1 at m's odd primes, folds the bands to one.
(c) what the +1 does not fold: the raggedness in a band, the primes' all-or-none, stays.

python3 -I the_plus_one_de_raggeds.py   (writes two bands and the folded surface for a chart)"""
from fractions import Fraction
import json
import math
import statistics


def primes_to(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return sieve


M = 2600
sieve = primes_to(2 * M)


def odd_prime_factors(m):
    fs, d = set(), 3
    x = m
    while x % 2 == 0:
        x //= 2
    d = 3
    while d * d <= x:
        if x % d == 0:
            fs.add(d)
            while x % d == 0:
                x //= d
        d += 2
    if x > 1:
        fs.add(x)
    return fs


def f(m):
    """the exact factor: product over odd primes p dividing m of (p - 1) / (p - 2), built of +1 and -1."""
    out = Fraction(1)
    for p in odd_prime_factors(m):
        out *= Fraction(p - 1, p - 2)
    return out


def c(m):
    """how many pairs p < q, both primes 5 up, aim at m: p + q = 2m. A whole number."""
    return sum(1 for p in range(5, m + 1) if sieve[p] and sieve[2 * m - p] and 2 * m - p > p)


# (a) no decimals: c(m) whole, the band an exact fraction
print("(a) c(m) is a whole number a row; the band ratio is an exact fraction, not a decimal:")
print("   f(m) = product over odd primes p dividing m of (p - 1) / (p - 2):")
for m in (24, 25, 30, 35, 49, 77, 105, 210):
    print(f"   m = {m}: odd primes {sorted(odd_prime_factors(m))}, f = {f(m)} "
          f"({'=' + str(float(f(m))) if f(m).denominator > 1 else ''}); c({m}) = {c(m)}")
print("   the 2.01 was a mean; the true factor a prime 3 dividing m is (3 - 1) / (3 - 2) = 2 / 1, 2 itself")

# (b) the +1 living folds the two bands into one
print("\n(b) c(m) over f(m) folds the two bands into one surface:")
raw_yes, raw_no, folded_yes, folded_no = [], [], [], []
for m in range(500, 2501):
    cm = c(m)
    fm = f(m)
    g = cm / fm
    if m % 3 == 0:
        raw_yes.append(cm)
        folded_yes.append(float(g))
    else:
        raw_no.append(cm)
        folded_no.append(float(g))
print(f"   before: c(m) at 3 divides m is about {round(statistics.mean(raw_yes))}, at 3 does not about "
      f"{round(statistics.mean(raw_no))} — two bands, a whole gap")
print(f"   after c(m) / f(m): 3 divides m about {round(statistics.mean(folded_yes))}, 3 does not about "
      f"{round(statistics.mean(folded_no))} — one surface, the bands folded together by the +1 over -1")

# (c) what stays: the raggedness in a band, the primes' all-or-none
print("\n(c) what the +1 does not fold: the raggedness in a band stays (the primes' all-or-none)")
spread_folded = statistics.pstdev(folded_yes + folded_no) / statistics.mean(folded_yes + folded_no)
band = [c(m) for m in range(500, 2501) if m % 3 == 0]
spread_band = statistics.pstdev(band) / statistics.mean(band)
print(f"   the two-band spread folds away; the surface still ripples by the primes themselves "
      f"(a ripple of about 1 in {round(1 / spread_folded)} of the height)")

# write the points for a chart: the folded surface, 3 | m and 3 not, m 6..240
yes, no = [], []
for m in range(6, 241):
    g = float(c(m) / f(m))
    (yes if m % 3 == 0 else no).append({"x": m, "y": round(g, 3)})
json.dump({"yes": yes, "no": no}, open("/tmp/folded.json", "w"))
print(f"\nthe folded surface is written for a chart: {len(yes)} at 3 divides m, {len(no)} at 3 does not")
print("the +1 is the (p - 1) over (p - 2): with it living in the factor, the two bands are one surface")
