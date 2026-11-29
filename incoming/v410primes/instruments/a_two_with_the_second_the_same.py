"""v410primes, 29 November 2026. Whole numbers alone. python3 -I <the instrument>
A two with the second the same: the same cell, a me again; a cell's own undoing; a point's own mirror; the cell 1.
Mathematics' own: Wilson's, Bezout's, Euler's, Gauss's. Small numbers alone; a line proves nothing past the numbers stepped."""
from math import gcd

IS_NOTS = 0


def line(name, is_, saying):
    global IS_NOTS
    IS_NOTS += 0 if is_ else 1
    print(f"{name:>3}  {'is' if is_ else 'is-not':6}  {saying}")


def newborn(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


ps = [p for p in range(3, 2000) if newborn(p)]

# 1. Row 7: a newborn's cells are twos, a cell and the cell's undoing; the second the same at 1 and the podal of 1 alone.
one = True
for p in ps[:150]:
    undo = {x: pow(x, p - 2, p) for x in range(1, p)}
    same = [x for x in undo if undo[x] == x]
    all_by = 1
    for x in range(1, p):
        all_by = all_by * x % p
    one = one and same == [1, p - 1] and all(undo[undo[x]] == x for x in undo) and all_by == p - 1
line(1, one, "newborns 3 to 863, row 7: a cell and the cell's undoing are a two, multiplied 1; the second is the same "
     "cell at 1 and at the podal of 1 alone; and all the cells multiplied are the podal of 1")

# 2. Row 18: the rounds with all open cells a cell's own undoing.
all_same = [n for n in range(1, 10_001) if all(x * x % n == 1 % n for x in range(1, n) if gcd(x, n) == 1)]
line(2, all_same == [1, 2, 3, 4, 6, 8, 12, 24],
     "rounds 1 to 10,000, row 18: the rounds with all open cells a cell's own undoing are 1, 2, 3, 4, 6, 8, 12 and 24; "
     "24 is the last")

# 3. Row 2: two numbers on no one line have copies 1 apart; with a line of both, none.
three = True
for a in range(2, 201):
    for b in range(2, 201):
        apart_1 = any((a * x) % b == 1 for x in range(1, b + 1))
        three = three and apart_1 == (gcd(a, b) == 1)
line(3, three, "two numbers of 2 to 200, row 2: with no line of both, a copy of the one is 1 past a copy of the other; "
     "with a line of both, no copy is")

# 4. Rows 6 and 62: a newborn's line newly crosses at the newborn by the same newborn.
four = True
for p in ps[:160]:
    c = 2 * p
    while any(c % r == 0 for r in range(2, p)):
        c += p
    four = four and c == p * p
line(4, four, "newborns 3 to 941, rows 6 and 62: past the newborn, the least cell on the newborn's line and on no line of "
     "a prior is the newborn by the same newborn, now")


# 5. Rows 31 and 28: the two beside a centre along, and across a right spiral step.
def by(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


five = all((m - 1) * (m + 1) == m * m - 1 and by((m, 1), (m, -1)) == (m * m + 1, 0) for m in range(1, 5001))
plane = True
for n in range(1, 301):
    big = n * n + 1
    crossed = False                     # a whole point of the plane crossing the point n and 1 across
    for a in range(1, n + 1):
        for b in range(0, a + 1):
            norm = a * a + b * b
            if 1 < norm < big and ((n * a + b) % norm == 0 and (a - n * b) % norm == 0
                                   or (n * a - b) % norm == 0 and (a + n * b) % norm == 0):
                crossed = True
    plane = plane and (not crossed) == newborn(big)
line(5, five and plane, "centres 1 to 5,000: the two beside a centre along, multiplied, are 1 before the centre's me again; "
     "the two beside a centre across a right spiral step, a point and the point's mirror, multiplied, are 1 past; and "
     "to 300, 1 past a me again is a newborn with the point one on the plane, and with no other centre: rows 31 and 28")

# 6. Row 21: Euler's row of newborns, and the me again.
six = all(newborn(n * n + n + 41) for n in range(40)) and 40 * 40 + 40 + 41 == 41 * 41 \
    and all(4 * (n * n + n + 41) == (2 * n + 1) ** 2 + 163 for n in range(200))
line(6, six, "row 21: a cell by the cell, with the cell and 41 added, is a newborn at the cells 0 to 39; at 40 the number "
     "is 41 by 41, a me again; and 4 of the number is an odd me again with 163 added")

# 7. Row 59: 13 and 17 at one cell, the living bi-coupling.
def meet(a, b):
    return a * b // gcd(a, b)


seven = meet(13, 17) == 13 * 17 == 221 and all(meet(13, c) == 13 * c and meet(17, c) == 17 * c for c in range(2, 13))
line(7, seven, "row 59: 13 and 17 are at one cell at 221, the living bi-coupling of the two; and with a round of 2 to "
     "12, the one cell is at the round by 13, and by 17")

# 8. Row 25: one fixed cell of a round; a joining line crosses one cell.
eight = True
for q, a in ((4, 1), (4, 3), (30, 7), (24, 5)):
    for r in [p for p in ps if p < 100 and q % p]:
        eight = eight and sum(1 for n in range(r) if (q * n + a) % r == 0) == 1
line(8, eight, "row 25, four lines of rounds: of a newborn's cells in a row the newborn's line crosses the line's cells "
     "at one cell: a two with the second the round's fixed cell")
print(f"\nis-nots: {IS_NOTS}")
