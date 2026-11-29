"""v410primes, 29 November 2026. Whole numbers alone. python3 -I <the instrument>
Twins of interest: two rows of the prime table as one form with a fold. Seven lines of the twins' co-chainings.
Mathematics' own: Wilson's, Korselt's, Euclid's and Euler's, Fermat's, Chebyshev's. Small numbers alone; a line proves
nothing past the numbers stepped."""
from math import gcd

IS_NOTS = 0


def line(name, is_, saying):
    global IS_NOTS
    IS_NOTS += 0 if is_ else 1
    print(f"{name:>3}  {'is' if is_ else 'is-not':6}  {saying}")


TO = 30_000
least = list(range(TO + 1))
for n in range(2, int(TO ** 0.5) + 1):
    if least[n] == n:
        for k in range(n * n, TO + 1, n):
            if least[k] == k:
                least[k] = n


def newborn(n):
    return n >= 2 and least[n] == n


def crossing(n):
    out = {}
    while n > 1:
        out[least[n]] = out.get(least[n], 0) + 1
        n //= least[n]
    return out


# 1. Rows 7 and 57: a formula of newborns alone, by Wilson's sentence.
one, row = True, 1
for n in range(1, 401):
    row *= n                                    # the row multiplied to n
    f = 2 + (2 * row) % (n + 1)
    one = one and newborn(f) and ((f == n + 1) == newborn(n + 1)) and f in (2, n + 1)
line(1, one, "numbers 1 to 400, rows 7 and 57: 2, with the remainder of the row multiplied doubled round the next number, "
     "is a newborn at all numbers: the next number at a newborn, and 2 at no newborn")

# 2. Rows 11 and 53: a crossing passing as a one, by the numbers below.
passing, by_below = [], []
for n in range(9, 10_001, 2):
    c = crossing(n)
    if len(c) == 1 and c.get(n, 0) == 1:
        continue
    if all(pow(g, n - 1, n) == 1 for g in range(2, n) if gcd(g, n) == 1):
        passing.append(n)
    if all(t == 1 for t in c.values()) and all((n - 1) % (p - 1) == 0 for p in c):
        by_below.append(n)
line(2, passing == by_below == [561, 1105, 1729, 2465, 2821, 6601, 8911],
     "odd numbers of two or more multiplied, 9 to 10,000, rows 11 and 53: all open cells close in the number below's "
     "moments with no me again crossing and a crossing newborn's number below crossing the number's number below, and "
     "with no other number: 561, 1,105, 1,729, 2,465, 2,821, 6,601 and 8,911")

# 3. Rows 15 and 49: a number's dividers added, all +, and with + and -.
added = [0] * 10_001
signed = [0] * 10_001
flip = [1] * 10_001
for n in range(2, 10_001):
    flip[n] = -flip[n // least[n]]
for d in range(1, 10_001):
    for k in range(d, 10_001, d):
        added[k] += d
        signed[k] += flip[d]
perfect = [n for n in range(2, 10_001) if added[n] == 2 * n]
three = perfect == [6, 28, 496, 8128] and all(n == 2 ** (p - 1) * (2 ** p - 1) and newborn(2 ** p - 1)
                                              for n, p in zip(perfect, (2, 3, 5, 7))) \
    and all(signed[n] == (1 if int(n ** 0.5) ** 2 == n else 0) for n in range(1, 10_001))
line(3, three, "numbers 2 to 10,000, rows 15 and 49: the dividers added, all +, are the number doubled at 6, 28, 496 and "
     "8,128, a doubling by a newborn 1 less than the next doubling; added with + and -, an inverting a crossing, 1 at "
     "a me again and 0 at all other numbers")

# 4. Rows 14 and 16: the two beside a doubling; 3's line crosses one of the two at all doublings.
four = all(((2 ** n - 1) % 3 == 0) != ((2 ** n + 1) % 3 == 0) for n in range(1, 2001)) \
    and [n for n in range(1, 15) if newborn(2 ** n - 1) and newborn(2 ** n + 1)] == [2]
line(4, four, "doublings 1 to 2,000 times, rows 14 and 16: of the two beside a doubling, 1 less and 1 more, 3's line "
     "crosses one and not both; the one two living is 3 and 5, beside 4")

# 5. Rows 8 and 23: a newborn as two me agains' between, and as two me agains added.
five = True
for p in range(3, 2001):
    if not newborn(p):
        continue
    between = [(a, b) for a in range(1, p) for b in range(0, a) if a * a - b * b == p] if p < 400 else None
    plus = [(a, b) for a in range(1, int(p ** 0.5) + 1) for b in range(a, int(p ** 0.5) + 1) if a * a + b * b == p]
    five = five and len(plus) == (1 if p % 4 == 1 else 0)
    if between is not None:
        five = five and between == [((p + 1) // 2, (p - 1) // 2)]
line(5, five, "odd newborns to 2,000, rows 8 and 23: a newborn is two me agains' between one way, the two beside the "
     "newborn bi-folded; and two me agains added one way at 1 more than fours, and no way at 3 more")

# 6. Rows 27, 36 and 37: three in a row at one between, and a fold.
six = all((a + c == 2 * b) == (b - a == c - b) for a in range(1, 40) for b in range(a, 40) for c in range(b, 40))
none = [b for b in range(5, 10_001) if newborn(b)
        and not any(newborn(b - d) and newborn(b + d) for d in range(2, b - 1, 2))]
line(6, six and none == [], "rows 27, 36 and 37, a three: three in a row at one between are a two folded about the "
     "third, the two ends added being the middle doubled; newborns 5 to 10,000: a newborn is the middle of three "
     "newborns in a row at all")
# 6b. Row 36 has row 37: an odd number less 3 is even; two added and 3 are three added.
odd_three = all(any(newborn(p) and newborn(n - 3 - p) for p in range(2, (n - 3) // 2 + 1)) for n in range(7, 10_001, 2))
line(7, odd_three, "odd numbers 7 to 10,000, rows 36 and 37: the number less 3 is two newborns added, and the number is "
     "three newborns added: a two with a third")

# 7. Rows 24 and 26: the two sides of the round of 4, a side of squares and a side of none.
ahead, n1, n3, lead = True, 0, 0, 0
for p in range(3, TO + 1, 2):
    if newborn(p):
        n1, n3 = n1 + (p % 4 == 1), n3 + (p % 4 == 3)
        if n1 > n3 and not lead:
            lead = p
squares = all((p % 4 == 1) == any(x * x % p == p - 1 for x in range(1, p)) for p in range(3, 400) if newborn(p))
line(8, squares and lead == 26_861, "rows 24 and 26: the podal of 1 is a square round a newborn 1 more than fours, and "
     "no square round a newborn 3 more; newborns to 30,000: the side of 3 more is ahead or even to 26,860, and the "
     "side of 1 more is ahead at 26,861")
print(f"\nis-nots: {IS_NOTS}")
