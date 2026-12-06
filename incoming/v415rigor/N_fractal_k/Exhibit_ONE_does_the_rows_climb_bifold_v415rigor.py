"""v415 rigor, at the partner's word of 06:39, on the Rows-at-a-center sheet:
*does this count of rows at m bi-fold its climbing*

As v415 rigor sees it: a bi-fold doubles the scale, m to 2m. 2m carries m's own odd primes and no other, and the
factor f(2m) = f(m): the band rides along unchanged. What stays is the envelope, the rows at a center
without the band. The question: does c(m), the rows a center carries, double at a bi-fold, m to 2m?

(a) the bi-fold ratio c(2m) / c(m), by range of m: does it come to 2?
(b) a bi-fold ladder m, 2m, 4m, 8m from a base rich in 3 and 5: the rows a fold, and the ratio.
(c) the shortfall: the ratio is 2 less a log sag, 2 x (log 2m / log 4m) squared; the primes thin by the log,
    not by the band. f(2m) = f(m) at a bi-fold, the band unchanged.

python3 -I does_the_rows_climb_bifold.py"""
from fractions import Fraction
import math
import statistics


def primes_to(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return s


TOP = 16000
sieve = primes_to(70000)  # covers c(2m) for m up to the ladder's top


def odd_primes(m):
    fs, x = [], m
    while x % 2 == 0:
        x //= 2
    d = 3
    while d * d <= x:
        if x % d == 0:
            fs.append(d)
            while x % d == 0:
                x //= d
        d += 2
    if x > 1:
        fs.append(x)
    return fs


def fac(m):
    out = Fraction(1)
    for p in odd_primes(m):
        out *= Fraction(p - 1, p - 2)
    return out


def c(m):
    return sum(1 for p in range(5, m + 1) if sieve[p] and sieve[2 * m - p] and 2 * m - p > p)


# (a) the bi-fold ratio c(2m)/c(m) by range
print("(a) the bi-fold ratio c(2m) / c(m), the mean over a range of m — does it come to 2?")
print("   m range | mean c(m) | mean c(2m) | mean ratio c(2m)/c(m)")
for lo, hi in ((100, 199), (500, 599), (1000, 1099), (2000, 2099), (4000, 4099), (8000, 8099)):
    cm = [c(m) for m in range(lo, hi + 1)]
    c2 = [c(2 * m) for m in range(lo, hi + 1)]
    ratios = [c(2 * m) / c(m) for m in range(lo, hi + 1) if c(m)]
    print(f"   {lo}..{hi} | {statistics.mean(cm):.1f} | {statistics.mean(c2):.1f} | {statistics.mean(ratios):.3f}")
print("   the rows about double at a bi-fold: the ratio sits a little under 2, rising toward 2")

# (b) a bi-fold ladder from a base rich in 3 and 5
print("\n(b) a bi-fold ladder m, 2m, 4m, 8m from 15 = 3 x 5 (the odd primes, and f, ride along unchanged):")
print("   m | odd primes | f(m) | c(m) rows | ratio to the fold below")
prev = None
m = 15
while m <= TOP:
    cm = c(m)
    ratio = "" if prev is None else f"{cm / prev:.3f}"
    print(f"   {m} | {odd_primes(m)} | {fac(m)} | {cm} | {ratio}")
    prev = cm
    m *= 2

# (c) the shortfall: 2 less a log sag
print("\n(c) the shortfall from 2 is the log, not the band:")
for m in (1000, 4000, 8000):
    predicted = 2 * (math.log(2 * m) / math.log(4 * m)) ** 2
    seen = c(2 * m) / c(m)
    print(f"   m = {m}: 2 x (log 2m / log 4m)^2 = {predicted:.3f}; c(2m)/c(m) = {seen:.3f}; "
          f"f(2m) = f(m) = {fac(2 * m)} = {fac(m)}: the band rides along")
print("\nthe rows' climb bi-folds: m to 2m about doubles the rows, short of 2 by the log, the band unchanged")
