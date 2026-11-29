"""v410primes, 28 November 2026. Whole numbers and whole numbers over whole numbers alone. python3 -I <the instrument>

The odd powers. The curve of a square and a fourth power added being 1, the model named in a public explaining of the
proof of row 42: the curve's sine, the curve's own adding, the curve's logarithm, and the newborns crossing.
All sentences are mathematics' own: Euler's and Fagnano's of the curve's adding, Kummer's of a carry. Small numbers
alone; a line proves nothing past the numbers stepped."""
from fractions import Fraction as F
from math import comb, factorial

IS_NOTS = 0
TOP = 161


def line(name, is_, saying):
    global IS_NOTS
    IS_NOTS += 0 if is_ else 1
    print(f"{name:>3}  {'is' if is_ else 'is-not':6}  {saying}")


def by(u, v, top=TOP):
    out = [F(0)] * (top + 1)
    for i, a in enumerate(u):
        if a:
            for j, b in enumerate(v[: top + 1 - i]):
                if b:
                    out[i + j] += a * b
    return out


def newborn(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def times(n, p):
    n, t = abs(n), 0
    while n and n % p == 0:
        n, t = n // p, t + 1
    return t


def carries(a, b, p):
    c = k = 0
    while a or b or c:
        c = 1 if a % p + b % p + c >= p else 0
        k += c
        a, b = a // p, b // p
    return k


# the sine: s'' = -2 s s s, s(0) = 0, s'(0) = 1
s = [F(0)] * (TOP + 1)
s[1] = F(1)
for a in range(5, TOP + 1, 4):
    sq = by(s[: a - 1], s[: a - 1], a - 2)
    cube = sum(sq[i] * s[a - 2 - i] for i in range(2, a - 2))
    s[a] = -2 * cube / (a * (a - 1))
whole = {a: s[a] * factorial(a) for a in range(1, TOP + 1, 4)}
line(1, all(w.denominator == 1 for w in whole.values()),
     f"the sine's place at a power, by the power's row multiplied, is a whole number, powers 1, 5, 9 to {TOP}: "
     f"1, {abs(whole[5].numerator)}, {abs(whole[9].numerator):,}, {abs(whole[13].numerator):,}")

# the circle beside: s'' = -s
c = [F(0)] * 42
c[1] = F(1)
for a in range(3, 42, 2):
    c[a] = -c[a - 2] / (a * (a - 1))
line(2, all(abs(c[a] * factorial(a)) == 1 for a in range(1, 42, 2)),
     "the circle's sine beside: the place by the row multiplied is 1, with + and then -: no newborn crosses, and the "
     "circle's built number is the row multiplied, Chebyshev's own")

# the curve's own adding, at a doubling, and the curve
ds = [F(0)] * (TOP + 1)
for a in range(1, TOP + 1):
    ds[a - 1] = a * s[a]
s2 = by(s, s)
s4 = by(s2, s2)
one_plus = s4[:]
one_plus[0] += 1
doubled = [s[a] * 2 ** a for a in range(TOP + 1)]
left, right = by(doubled, one_plus), [2 * x for x in by(s, ds)]
curve = by(ds, ds)
curve_is = curve[0] == 1 and all(curve[a] == -s4[a] for a in range(1, TOP))
line(3, left[:TOP] == right[:TOP] and curve_is,
     f"the curve's own adding, Euler's, at a doubling, to the power {TOP - 1}: the sine of a number doubled, by 1 and the "
     "sine's fourth power, is 2 by the sine by the sine's slope; and the slope by the slope is 1 less the fourth power")

# the curve's logarithm: the places are the triangle's middle cells
log_ = [F(0)] * (TOP + 1)
for k in range(0, TOP // 4 + 1):
    if 4 * k + 1 <= TOP:
        log_[4 * k + 1] = F(comb(2 * k, k), 4 ** k * (4 * k + 1))
power, back = s[:], [F(0)] * (TOP + 1)
for a in range(1, TOP + 1, 4):
    if a > 1:
        power = by(power, s4)
    back = [x + log_[a] * y for x, y in zip(back, power)]
line(4, back[1] == 1 and all(back[a] == 0 for a in range(2, TOP + 1)),
     f"the curve's logarithm, to the power {TOP}: the place at 1 more than 4 by a number is the triangle's middle cell "
     "of the number doubled, over 4 to the number by the power; the logarithm of the sine is the number as it was")

# at a newborn: the logarithm's place at the newborn, or at now, and the carry
three_more = [p for p in range(3, 500) if newborn(p) and p % 4 == 3]
one_more = [p for p in range(5, 500) if newborn(p) and p % 4 == 1]
five = all(times(comb((p * p - 1) // 2, (p * p - 1) // 4), p) == 1 and carries((p * p - 1) // 4, (p * p - 1) // 4, p) == 1
           for p in three_more)
six = all(times(comb((p - 1) // 2, (p - 1) // 4), p) == 0 and carries((p - 1) // 4, (p - 1) // 4, p) == 0 for p in one_more)
line(5, five, f"newborns 3 more than fours, {len(three_more)} to 500: the logarithm has no place at the newborn; at now, the "
     "newborn by the newborn, the place's middle cell is crossed by the newborn one time: one carry")
line(6, six, f"newborns 1 more than fours, {len(one_more)} to 500: the logarithm's place is at the newborn, and the place's "
     "middle cell is not crossed: no carry")

# the crossing of the sine's whole numbers
inert, split = [3, 7, 11, 19, 23, 31, 43, 47], [5, 13, 17, 29, 37, 41, 53]
seven, even_at, of = True, 0, 0
for p in inert:
    for a, w in whole.items():
        floor_ = times(factorial(a), p) - (a - 1) // (p * p - 1)
        t = times(w.numerator, p)
        seven = seven and t >= floor_
        of += 1
        even_at += 1 if t == floor_ else 0
line(7, seven, f"newborns 3 more than fours, 3 to 47, powers to {TOP}: the newborn crosses the sine's whole number no fewer "
     "times than the row multiplied's crossings less the whole of the power less 1 over now less 1: the crossings at "
     f"the powers of now come away, and the odd powers stay; the same number at {even_at} of {of}")
eight = all(times(w.numerator, p) == 0 for p in split for w in whole.values())
line(8, eight, f"newborns 1 more than fours, 5 to 53, powers to {TOP}: no crossing: all of the row multiplied's crossings "
     "come away")
nine = all(a * (p + 1) - a == a * p for p in inert for a in whole)
line(9, nine, "the ramp: a power over the newborn less 1, less the power over now less 1, is the power by the newborn "
     "over now less 1: the newborn, the newborn cubed, the fifth power")
print(f"     found   newborn 3 at the power {TOP}: the times of crossing are {times(whole[TOP].numerator, 3)}; the ramp, "
      f"{TOP} by 3 over 8, is {TOP * 3 // 8} whole; the row multiplied is crossed {times(factorial(TOP), 3)} times")
print(f"\nis-nots: {IS_NOTS}")
