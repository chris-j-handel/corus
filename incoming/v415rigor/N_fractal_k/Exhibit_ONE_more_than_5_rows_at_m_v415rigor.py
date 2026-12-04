"""v415 rigor, at the partner's word of 06:32, looking at the bi-tri table:
*5 m rows like 24 and 27. when are the more than 5 m rows*

As v415 rigor sees it: the rows at a center m are the pairs p < q with p + q = 2m, both ends aiming at m.
In the Sheet the rows a center carried were capped by the top prime 47, and m = 24 and 27 showed 5 and none
showed more. With no cap (all primes 5 up), c(m) is the true rows a center carries. The question: at which
center do the rows pass 5?

c(m) climbs with m, and a center rich in small primes carries more (the +1 over -1 factor). The opening
center past 5 is the small m richest in small primes.

python3 -I more_than_5_rows_at_m.py   (writes the rows-at-a-center table for a sheet)"""
from fractions import Fraction
import json


def primes_to(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return s


TOP = 80
sieve = primes_to(2 * TOP)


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


rows = {m: c(m) for m in range(6, TOP + 1)}

# (a) the opening center past 5, 6, 7, ...
print("(a) the opening center past 5, 6, 7, 8, 9 rows (all primes 5 up):")
for h in (5, 6, 7, 8, 9, 10, 11):
    opening = next((m for m in range(6, TOP + 1) if rows[m] > h), None)
    if opening:
        print(f"   past {h} rows: opening at m = {opening} (c = {rows[opening]}); "
              f"odd primes {odd_primes(opening)}, f = {fac(opening)}")

# (b) the climb along the centers 6..60
print("\n(b) the climb along the centers 6..60, the rows a center carries:")
line = [f"{m}:{rows[m]}" + ("*" if rows[m] > 5 else "") for m in range(6, 61)]
print("   " + "  ".join(line))
print("   (* marks past 5). The centers that stack highest are rich in small primes:")

# (c) the centers that carry the most
best = sorted(range(6, TOP + 1), key=lambda m: -rows[m])[:12]
for m in sorted(best, key=lambda m: rows[m], reverse=True):
    print(f"   m = {m}: {rows[m]} rows; odd primes {odd_primes(m)}; f = {fac(m)}; 2m = {2 * m}")

# write a sheet of rows at a center
table = [["m the center", "rows at m", "past 5", "m's odd primes", "f(m) = product (p-1)/(p-2)", "2m"]]
for m in range(6, 61):
    table.append([m, rows[m], "yes" if rows[m] > 5 else "no",
                  " x ".join(map(str, odd_primes(m))) or "none", str(fac(m)), 2 * m])
json.dump(table, open("/tmp/rows_at_m.json", "w"))
print(f"\nthe rows-at-a-center table is written: {len(table) - 1} centers, m = 6..60")
print("past 5 opens at m = 30 = 2 x 3 x 5, the opening center that carries all of 2, 3 and 5")
