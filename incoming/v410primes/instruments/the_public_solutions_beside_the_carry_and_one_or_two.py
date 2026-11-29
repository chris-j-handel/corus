"""v410primes, 28 November 2026. Whole numbers alone but line 7, of a public theorem's reach. python3 -I <the instrument>
Lines of small numbers beside the methods of public solutions. A line proves nothing past the numbers stepped."""
from math import comb, log, sqrt

IS_NOTS = 0


def line(name, is_, saying):
    global IS_NOTS
    IS_NOTS += 0 if is_ else 1
    print(f"{name:>3}  {'is' if is_ else 'is-not':6}  {saying}")


TO = 400_000
least = list(range(TO + 1))
for n in range(2, int(TO ** 0.5) + 1):
    if least[n] == n:
        for k in range(n * n, TO + 1, n):
            if least[k] == k:
                least[k] = n
crossings = [0] * (TO + 1)          # the times me-parities cross a number, all times
for n in range(2, TO + 1):
    crossings[n] = crossings[n // least[n]] + 1
newborn = [n >= 2 and least[n] == n for n in range(TO + 1)]


def places(a, p):
    out = []
    while a:
        out.append(a % p)
        a //= p
    return out


def times(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


# 1. Chebyshev's built number: a crossing is an is-or-is-not at a power of the newborn, a carry.
one = True
for n in range(2, 1201):
    built = comb(2 * n, n)
    for p in range(2, 2 * n + 1):
        if not newborn[p]:
            continue
        steps, q = [], p
        while q <= 2 * n:
            steps.append(2 * n // q - 2 * (n // q))
            q *= p
        one = one and all(s in (0, 1) for s in steps) and sum(steps) == times(built, p)
line(1, one, "numbers 2 to 1,200, row 30's built number: at a power of a newborn the crossing is 0 or 1, an is-or-is-not, "
     "and the 1s added are the times the newborn crosses")

# 2. The factorial: the crossing is the number less the number's places added, over the newborn less 1.
two = True
f = 1
for a in range(1, 1501):
    f *= a
    for p in (2, 3, 5, 7, 11, 13, 31, 97):
        two = two and (p - 1) * times(f, p) == a - sum(places(a, p))
line(2, two, "numbers 1 to 1,500 multiplied in a row, newborns 2 to 97: the newborn less 1, by the times of crossing, is "
     "the number less the number's places in the newborn's round, added; at 2, the number less the lit places")

# 3. The ramp of the odd powers: a over the newborn, the newborn cubed, the fifth: the newborn by a over now less 1.
three = all((p * p - 1) * sum(p ** (2 * k - 1 - h) for h in range(1, 2 * k, 2)) == p * (p ** (2 * k) - 1) // p
            for p in (3, 7, 11, 19, 23, 31) for k in range(1, 12))
line(3, three, "newborns 3 more than fours, 3 to 31: the odd powers added are the same as one over the newborn less "
     "one over the newborn: the whole-number form, now less 1 by the odd powers below a power, is the power less 1")

# 4. Odd and odd at all even numbers: the public theorem of September 2026, in small numbers.
odd = [crossings[n] % 2 == 1 for n in range(TO + 1)]
four, far, far_at = True, 0, 0
for n in range(4, TO + 1, 2):
    a = next((a for a in range(2, n // 2 + 1) if odd[a] and odd[n - a]), None)
    four = four and a is not None
    if a and a > far:
        far, far_at = a, n
line(4, four, f"even numbers 4 to {TO:,}: two numbers of an odd times of crossing add to the number; the least of the "
     f"two is 2 to {far}, the farthest at {far_at:,}")

# 5. One and one, and one and one-or-two, at the same even numbers.
five_a = five_b = True
for n in range(4, TO + 1, 2):
    five_a = five_a and any(newborn[p] and newborn[n - p] for p in range(2, n // 2 + 1))
for n in range(4, 20_001, 2):
    five_b = five_b and any(newborn[p] and 1 <= crossings[n - p] <= 2 for p in range(2, n - 1))
line(5, five_a and five_b, f"even numbers 4 to {TO:,}: two newborns add to the number; and 4 to 20,000, a newborn and "
     "a number of one or two crossings: small numbers alone, rows 36 and 61")

# 6. A square alters no odd or even: the scaling of the public proof's naming.
six = all(odd[a * m * m] == odd[a] for a in range(1, 400) for m in range(1, 31))
line(6, six, "numbers 1 to 399 by squares to 30 by 30: a number by a square is of the same odd or even times of crossing")

# 7. The public theorem with the hypothesis, 22 in 25 of the root by the root's log: the universes reached, both sides.
ps = [p for p in range(3, 100_004) if p < TO and newborn[p]]
ps = [p for p in ps if p <= 100_003]
reached = both = 0
for p, q in zip(ps, ps[1:]):
    now, bi, nxt = p * p, p * q, q * q
    x1, x2 = bi - 1, nxt - 1
    r1 = 22 * sqrt(x1) * log(x1) / 25 <= x1 - now
    r2 = 22 * sqrt(x2) * log(x2) / 25 <= x2 - bi
    both += 1
    reached += 1 if (r1 and r2) else 0
print(f"  7  found   a newborn and the next, 3 to 100,003, {both:,} universes: the public theorem with the hypothesis "
      f"reaches both sides of the living bi-coupling at {reached:,}, {100 * reached // both} in 100; at two newborns "
      "2 apart, at none")
two_apart = sum(1 for p, q in zip(ps, ps[1:]) if q - p == 2)
r_two = sum(1 for p, q in zip(ps, ps[1:]) if q - p == 2 and 22 * sqrt(p * q - 1) * log(p * q - 1) / 25 <= p * q - 1 - p * p)
print(f"     found   two newborns 2 apart: {two_apart:,} universes, reached {r_two}")
print(f"\nis-nots: {IS_NOTS}")
