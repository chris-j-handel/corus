"""v410primes, 29 November 2026. Whole numbers alone. python3 -I <the instrument>
The universal two: cells in one relation, and a newborn's line joining. A relation by adding is a society of places;
a fold is a cell and an even number less the cell; a relation by a loop is a newborn and a doubling's loop.
Mathematics' own: Dickson's and Hardy and Littlewood's of societies, Euler's of a doubling's loop.
Small numbers alone; a line proves nothing past the numbers stepped."""
import numpy as np

IS_NOTS = 0


def line(name, is_, saying):
    global IS_NOTS
    IS_NOTS += 0 if is_ else 1
    print(f"{name:>3}  {'is' if is_ else 'is-not':6}  {saying}")


TO = 100_000_000
on_line = np.zeros(TO + 1, dtype=np.bool_)
on_line[:2] = True
for c in range(2, int(TO ** 0.5) + 1):
    if not on_line[c]:
        on_line[c * c::c] = True
newborn = ~on_line
small = [int(p) for p in np.nonzero(newborn[:10_100])[0]]

societies = {"two 2 apart": (0, 2), "two 4 apart": (0, 4), "two 6 apart": (0, 6), "two 30 apart": (0, 30),
             "three, 0, 2 and 6": (0, 2, 6), "four about the fold of 30": (0, 2, 6, 8),
             "two 1 apart": (0, 1), "three, 0, 2 and 4": (0, 2, 4)}
folds = (100, 210, 1000, 2310, 30030)

# 1. A joining line: of a newborn's cells in a row, the line crosses as many cells as the places are apart round the newborn.
one = True
for name, places in societies.items():
    for r in [p for p in small if p < 200]:
        crossed = sum(1 for n in range(r) if any((n + a) % r == 0 for a in places))
        one = one and crossed == len({a % r for a in places})
for big in folds:
    for r in [p for p in small if p < 200]:
        crossed = sum(1 for n in range(r) if n % r == 0 or (big - n) % r == 0)
        one = one and crossed == (1 if big % r == 0 else 2)
for r in [p for p in small if p < 200]:
    crossed = sum(1 for n in range(r) if n % r == 0 or (2 * n + 1) % r == 0)
    one = one and crossed == (1 if r == 2 else 2)
line(1, one, "eight societies by adding, five folds, and a cell with the cell doubled and 1; newborns 2 to 199: of the "
     "newborn's cells in a row the line crosses as many cells as the relation's places are apart round the newborn: "
     "two, and one at a newborn crossing the between or the fold's even number")

# 2. The is-not: a line crossing all the places; one society, at the opener.
n = np.arange(2, 1_000_001)
two_1 = n[newborn[n] & newborn[n + 1]]
three = n[newborn[n] & newborn[n + 2] & newborn[n + 4]]
line(2, two_1.tolist() == [2] and three.tolist() == [3],
     "cells 2 to 1,000,000: 2's line crosses a place of two 1 apart at all cells, and the one two is 2 and 3, row 4; "
     "3's line crosses a place of 0, 2 and 4 at all cells, and the one three is 3, 5 and 7, row 34")

# 3. The round's societies: the newborns less the cells crossed, multiplied; never none with no line crossing all.
three_ = True
shown = []
for name, places in list(societies.items())[:6]:
    seam, stays = 1, 1
    for p in (2, 3, 5, 7, 11, 13):
        seam, stays = seam * p, stays * (p - len({a % p for a in places}))
    cells = np.arange(seam, dtype=np.int64)
    ok = np.ones(seam, dtype=np.bool_)
    for p in (2, 3, 5, 7, 11, 13):
        for a in places:
            ok &= (cells + a) % p != 0
    three_ = three_ and int(ok.sum()) == stays and stays > 0
    shown.append(f"{name}, {stays:,}")
for big in (210, 30030):
    cells = np.arange(big, dtype=np.int64)
    ok = np.ones(big, dtype=np.bool_)
    stays = 1
    for p in [q for q in (2, 3, 5, 7, 11, 13) if big % q == 0]:
        ok &= (cells % p != 0) & ((big - cells) % p != 0)
        stays *= p - 1
    three_ = three_ and int(ok.sum()) == stays
    shown.append(f"the fold of {big:,}, {stays:,}")
line(3, three_, "the round of the openers 2 to 13, the whole seam of 30,030 cells: the societies on no line are the "
     "newborns less the cells crossed, multiplied: " + "; ".join(shown))

# 4. Found: a two of a relation between now and next, the universes stepped.
openers = [int(p) for p in np.nonzero(newborn[: int(TO ** 0.5) + 1])[0]]
found = []
for apart in (2, 4, 6):
    first = np.nonzero(newborn[: TO - apart] & newborn[apart: TO])[0]
    none, universes = [], 0
    for p, q in zip(openers, openers[1:]):
        if p < 3 or q * q > TO:
            continue
        universes += 1
        lo, hi = np.searchsorted(first, p * p + 1), np.searchsorted(first, q * q - apart)
        if hi - lo == 0:
            none.append(p)
    found.append(f"two {apart} apart, " + ("in all" if not none else "none at the openers " + ", ".join(map(str, none[:8]))))
print(f"  4  found   the {universes:,} universes of the openers 3 to 9,967, between now and next: " + "; ".join(found))

# 5. A two by a loop: a newborn and a doubling's loop.
five = True
for p in [q for q in small if 3 <= q < 200]:
    for q in [x for x in small if x > 2] + [int(x) for x in np.nonzero(newborn[10_100:300_000])[0] + 10_100]:
        if pow(2, p, q) == 1:
            five = five and q % (2 * p) == 1 and q % 8 in (1, 7)
germain = [p for p in small if p % 4 == 3 and p > 3 and newborn[2 * p + 1]]
five = five and all(pow(2, p, 2 * p + 1) == 1 for p in germain)
line(5, five, "newborns 3 to 199, rows 14 and 53: a newborn crossing 1 less than a doubling of the newborn's times, to "
     "300,000, is 1 past a number of the newborn doubled, and 1 or 7 round 8; and with a newborn 3 more than fours "
     f"and the newborn doubled and 1 a two, the {len(germain)} twos to 10,099, the second crosses: 23 at 11, 47 at 23")


def loop(g, p):
    x, k = g % p, 1
    while x != 1:
        x, k = x * g % p, k + 1
    return k


def parts(m):
    out, d = set(), 2
    while d * d <= m:
        while m % d == 0:
            out.add(d)
            m //= d
        d += 1
    return out | ({m} if m > 1 else set())


six = all((loop(2, p) == p - 1) == all(pow(2, (p - 1) // r, p) != 1 for r in parts(p - 1)) for p in small if 3 <= p < 5000)
whole = [p for p in small if 3 <= p < 100 and loop(2, p) == p - 1]
line(6, six, "newborns 3 to 4,999, row 13: a doubling passes all places round a newborn with no newborn crossing the "
     "number below snapping the loop, and with no other newborn; to 100: " + ", ".join(map(str, whole)))
print(f"\nis-nots: {IS_NOTS}")
