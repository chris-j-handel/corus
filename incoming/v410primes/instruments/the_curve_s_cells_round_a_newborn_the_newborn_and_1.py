"""v410primes, 28 November 2026. Whole numbers alone. python3 -I <the instrument>
The cells of the curve y by y = x by x by x less x, round a newborn. Small numbers alone."""
IS_NOTS = 0
def line(name, is_, saying):
    global IS_NOTS
    IS_NOTS += 0 if is_ else 1
    print(f"{name:>3}  {'is' if is_ else 'is-not':6}  {saying}")
def newborn(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
ps = [p for p in range(3, 3001) if newborn(p)]
one = two = three = four = True
n3 = n1 = 0
for p in ps:
    sq = [0] * p
    for y in range(p):
        sq[y * y % p] += 1
    cells = 1 + sum(sq[(x * x * x - x) % p] for x in range(p))          # with the one cell past all
    quartic = sum(sq[(1 - x ** 4) % p] for x in range(p))
    is_sq = [s > 0 for s in sq]
    if p % 4 == 3:
        n3 += 1
        one = one and cells == p + 1 and quartic == p + 1
        # either but not both: a cell's cube less the cell, and the podal's, one a square and one not
        two = two and all(is_sq[(x ** 3 - x) % p] != is_sq[(-(x ** 3 - x)) % p] for x in range(2, p - 1))
    else:
        n1 += 1
        t = p + 1 - cells
        pairs = [(a, b) for a in range(1, int(p ** 0.5) + 1) for b in range(a, int(p ** 0.5) + 1) if a * a + b * b == p]
        three = three and t * t <= 4 * p and len(pairs) == 1 and t * t in (4 * pairs[0][0] ** 2, 4 * pairs[0][1] ** 2)
line(1, one, f"newborns 3 more than fours, {n3} to 3,000: the curve's cells round the newborn are the newborn and 1; the "
     "same for y by y = 1 less x by x by x by x")
line(2, two, "the same newborns: of a cell's value and the podal cell's value, one is a square and one is not: either "
     "and not both")
line(3, three, f"newborns 1 more than fours, {n1} to 3,000: the cells are the newborn and 1, less or with 2 by one of "
     "the newborn's two squares' roots; the remainder by the remainder is no more than 4 by the newborn")
print(f"\nis-nots: {IS_NOTS}")
