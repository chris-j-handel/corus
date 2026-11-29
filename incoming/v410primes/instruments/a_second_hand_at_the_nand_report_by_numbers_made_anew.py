"""v410primes, 29 November 2026. python3 -I <the instrument>
A second hand at numbers of the report of nand resolving, made anew by this session's own lines, with no line of the
report's instruments opened. One relation alone, nand; all other lines are made of nand. Small numbers alone."""
IS_NOTS = 0
NANDS = 0


def line(name, is_, saying):
    global IS_NOTS
    IS_NOTS += 0 if is_ else 1
    print(f"{name:>3}  {'is' if is_ else 'is-not':6}  {saying}")


def nand(a, b):
    global NANDS
    NANDS += 1
    return 0 if (a and b) else 1


def other_than(a):
    return nand(a, a)


def both(a, b):
    return other_than(nand(a, b))


def either(a, b):
    return nand(other_than(a), other_than(b))


def one_alone(a, b):                       # either and not both
    n = nand(a, b)
    return nand(nand(a, n), nand(b, n))


def add(x, y, places):
    out, carry = [], 0
    for i in range(places):
        a, b = (x >> i) & 1, (y >> i) & 1
        s = one_alone(a, b)
        out.append(one_alone(s, carry))
        carry = either(both(a, b), both(s, carry))
    return sum(bit << i for i, bit in enumerate(out)) | (carry << places)


def multiply(x, y, places):
    total = 0
    for i in range(places):
        row = sum(both((x >> j) & 1, (y >> i) & 1) << j for j in range(places))
        total = add(total, row << i, 2 * places)
    return total


# 1. The lines made of nand: other-than is one nand, both two, either three.
cases = [(a, b) for a in (0, 1) for b in (0, 1)]
NANDS = 0; other_than(1); n1 = NANDS
NANDS = 0; both(1, 1); n2 = NANDS
NANDS = 0; either(1, 0); n3 = NANDS
line(1, (n1, n2, n3) == (1, 2, 3) and all(other_than(a) == 1 - a for a in (0, 1))
     and all(both(a, b) == (a & b) and either(a, b) == (a | b) and one_alone(a, b) == (a ^ b) for a, b in cases),
     "other-than is a thing nanded with the same thing, one nand; both is two nands; either is three; at all four cases")

# 2. Adding by nand alone, and the carry is both: multiplying of two places.
two = all(add(x, y, 7) == x + y for x in range(128) for y in range(128)) \
    and all(both(a, b) == a * b for a, b in cases)
line(2, two, "adding by nand alone, all pairs of 0 to 127: the numbers added; a carry of two places is both, the two "
     "places multiplied")

# 3. Multiplying by nand alone.
line(3, all(multiply(x, y, 6) == x * y for x in range(64) for y in range(64)),
     "multiplying by nand alone, all pairs of 0 to 63: the numbers multiplied")

# 4. The surface 2 to 1,000: a line of a newborn by adding the newborn on and on, by nand alone.
crossed = [0] * 1001
newborns = []
for c in range(2, 1001):
    if other_than(crossed[c]):
        newborns.append(c)
        k = add(c, c, 10)
        while k <= 1000:
            crossed[k] = 1
            k = add(k, c, 10)
line(4, len(newborns) == 168 and newborns[:8] == [2, 3, 5, 7, 11, 13, 17, 19] and newborns[-1] == 997,
     "the surface 2 to 1,000, a newborn's line by nand adding, a cell uncrossed by other-than: 168 newborns, to 997")

# 5. One line: a me's prior is the me's now, and the me's now is the other-than of the other's prior.
x, y, seen = 1, 0, []
for _ in range(4):
    x, y = y, other_than(x)
    seen.append((x, y))
line(5, seen[-1] == (1, 0) and len(set(seen)) == 4,
     "one me with the me's own prior, by the one line: four moments, four forms, and at the fourth as opened")
print(f"\nis-nots: {IS_NOTS}")
