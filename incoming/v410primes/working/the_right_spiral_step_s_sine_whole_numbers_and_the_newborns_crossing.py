"""v410primes, 28 November 2026. Whole numbers alone. python3 -I <the instrument>
The sine of the curve y by y = 1 less x by x by x by x, the curve named in a public explaining of the proof of row 42:
the sine's whole numbers, and the newborns crossing. Small numbers alone; a line proves nothing past the numbers stepped."""
from fractions import Fraction
from math import factorial

TOP = 161                                   # powers 1, 5, 9, ... to TOP
# s'' = -2 s^3, s(0) = 0, s'(0) = 1: the series s = sum of k(a) z^a
k = [Fraction(0)] * (TOP + 1)
k[1] = Fraction(1)
cube = [Fraction(0)] * (TOP + 1)


def cube_to(n):
    """The z^n place of s by s by s, from the places below."""
    sq = [Fraction(0)] * (n + 1)
    for i in range(1, n):
        if k[i]:
            for j in range(1, n - i + 1):
                if k[j]:
                    sq[i + j] += k[i] * k[j]
    return sum(sq[i] * k[n - i] for i in range(2, n) if sq[i] and k[n - i])


for a in range(2, TOP + 1):
    if a % 4 == 1:
        k[a] = -2 * cube_to(a - 2) / (a * (a - 1))
whole = {a: k[a] * factorial(a) for a in range(1, TOP + 1, 4)}
all_whole = all(w.denominator == 1 for w in whole.values())
print(f"  1  {'is' if all_whole else 'is-not':6}  powers 1, 5, 9 to {TOP}: the sine's place by the power's row multiplied is a whole number: "
      f"1, {abs(whole[5].numerator)}, {abs(whole[9].numerator):,}, {abs(whole[13].numerator):,}")


def times(n, p):
    n, t = abs(n), 0
    while n and n % p == 0:
        n //= p
        t += 1
    return t


three_more = [3, 7, 11, 19, 23, 31, 43, 47]
one_more = [5, 13, 17, 29, 37, 41, 53]
split_cross = {p: [a for a, w in whole.items() if times(w.numerator, p)] for p in one_more}
none_split = all(not v for v in split_cross.values())
print(f"  2  {'is' if none_split else 'is-not':6}  newborns 1 more than fours, 5 to 53: no one crosses a whole number of the sine, powers 1 to {TOP}"
      + ("" if none_split else f"; crossing: { {p: v[:4] for p, v in split_cross.items() if v} }"))
ramp_is, rows = True, []
for p in three_more:
    worst_low = worst_high = 0
    for a, w in whole.items():
        t = times(w.numerator, p)
        ramp = Fraction(a * p, p * p - 1)
        d = Fraction(t) - ramp
        worst_low, worst_high = min(worst_low, d), max(worst_high, d)
    rows.append((p, worst_low, worst_high))
    fact_last = sum(TOP // p ** h for h in range(1, 12))
    t_last = times(whole[TOP].numerator, p)
    print(f"     found   newborn {p}: at the power {TOP} the times of crossing are {t_last}; the ramp, {TOP} by {p} over "
          f"{p * p - 1}, is {TOP * p // (p * p - 1)} and a little; the row multiplied is crossed {fact_last} times; "
          f"over all powers the times less the ramp are from {float(worst_low):.0f} to {float(worst_high):.0f} whole, about")
print()
for p in (3, 7):
    print(f"     newborn {p}, powers 1 to 41, the times of crossing:", [times(whole[a].numerator, p) for a in range(1, 42, 4)],
          "| the ramp's whole:", [a * p // (p * p - 1) for a in range(1, 42, 4)])
