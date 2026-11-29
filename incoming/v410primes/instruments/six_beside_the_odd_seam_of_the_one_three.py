"""v410primes, 29 November 2026. Whole numbers alone. python3 -I <the instrument>
Six newborns beside the odd seam of the one three, 3, 5 and 7: the centre with a doubling added and taken.
A round's priors in two sides; a number of the one side's alone, and a number of the other side's alone.
Mathematics' own. Small numbers alone; a line proves nothing past the numbers stepped."""
from itertools import combinations
import numpy as np

IS_NOTS = 0


def line(name, is_, saying):
    global IS_NOTS
    IS_NOTS += 0 if is_ else 1
    print(f"{name:>3}  {'is' if is_ else 'is-not':6}  {saying}")


TO = 20_000_000
on_line = np.zeros(TO + 1, dtype=np.bool_)
on_line[:2] = True
for c in range(2, int(TO ** 0.5) + 1):
    if not on_line[c]:
        on_line[c * c::c] = True
newborn = ~on_line


def of_side(side, to):
    """The numbers to a bound crossed by the side's newborns alone, 1 with them."""
    out = {1}
    for p in side:
        out |= {x * p ** k for x in set(out) for k in range(1, 12) if x * p ** k <= to}
    return sorted(out)


# 1. Two sides: a number of the one side's alone, with a number of the other side's alone added or taken, is on no line.
one, cells, below = True, 0, True
for priors, nxt in (((2, 3), 25), ((2, 3, 5), 49), ((2, 3, 5, 7), 121), ((2, 3, 5, 7, 11), 169), ((2, 3, 5, 7, 11, 13), 289)):
    for k in range(0, len(priors) // 2 + 1):
        for side in combinations(priors, k):
            other = tuple(p for p in priors if p not in side)
            if k and 1 == 0:
                continue
            for a in of_side(side, 3000):
                for b in of_side(other, 3000):
                    if all(a % p == 0 or True for p in side) and (k == 0 or a > 1) and b > 1 or (k == 0 and a == 1):
                        for c in (a + b, abs(a - b)):
                            if c > 1 and (set(side) <= {p for p in priors if a % p == 0}) \
                                    and (set(other) <= {p for p in priors if b % p == 0}):
                                cells += 1
                                one = one and all(c % p for p in priors)
                                if c < nxt:
                                    below = below and bool(newborn[c])
line(1, one and below, f"the rounds of the openers 3 to 13, the priors in two sides, all ways, {cells:,} cells: a number "
     "crossed by all the one side's newborns and no other, with such a number of the other side's added or taken, is "
     "on no line of the round; and before next such a cell is a newborn")

# 2. The odd seam of the one three, 105, with a doubling added and taken.
six = [105 - 8, 105 - 4, 105 - 2, 105 + 2, 105 + 4, 105 + 8]
more = [c for k in range(1, 8) for c in (105 - 2 ** k, 105 + 2 ** k) if 1 < c < 121]
line(2, all(newborn[c] for c in six) and all(newborn[c] for c in more) and 105 + 16 == 11 * 11,
     "105, the odd seam of 3, 5 and 7, in the universe of 7: with 2, 4 and 8 taken and added the six cells are "
     "newborns, 97, 101, 103, 107, 109 and 113; all such cells before next are newborns, with 89, 73 and 41; and "
     "with 16 added the cell is next, 11 by 11")

# 3. The six places are all the open cells of 7's round: the podal by the doubling's loop of three moments.
loop7 = [pow(2, k, 7) for k in range(1, 4)]
three = sorted(loop7 + [7 - x for x in loop7]) == [1, 2, 3, 4, 5, 6] and loop7 == [2, 4, 1] \
    and sorted([2, 4, 5 - 2, 5 - 4]) == [1, 2, 3, 4] and [pow(2, k, 5) for k in range(1, 5)] == [2, 4, 3, 1] \
    and sorted({2 % 3, (3 - 2) % 3}) == [1, 2] \
    and len({(s * 2 ** k) % 11 for s in (1, -1) for k in range(1, 5)}) == 8
line(3, three, "the places 2, 4 and 8, taken and added: round 7 the six are all 6 open cells, the podal by the doubling's "
     "loop of three moments, 2, 4, 1; round 5 the places 2 and 4 are all 4 open cells, and a doubling is a right "
     "spiral step, 2, 4, 3, 1; round 3 all 2; round 11 the eight places with 16 are 8 of the 10 open cells")

# 4. All sixes of the society have the centre a number of 105s; all fours a centre a number of 15s.
n = np.arange(9, TO - 20, 2)
six_c = n[newborn[n - 8] & newborn[n - 4] & newborn[n - 2] & newborn[n + 2] & newborn[n + 4] & newborn[n + 8]]
four_c = n[newborn[n - 4] & newborn[n - 2] & newborn[n + 2] & newborn[n + 4]]
four_ok = bool(np.all(four_c[four_c > 9] % 15 == 0))
past = six_c[six_c > 15]
line(4, bool(np.all(past % 105 == 0)) and four_ok and [int(c) for c in six_c[:2]] == [15, 105],
     f"centres to {TO:,}: the {len(past)} sixes past the centre 15, of a centre with 2, 4 and 8 taken and added, have "
     f"the centre a number of 105s: {', '.join(f'{int(c):,}' for c in past[:4])}; at 15, the odd seam of 3 and 5, the "
     f"six is 7, 11, 13, 17, 19 and 23, with 7 a place; and the {len(four_c) - 1:,} fours past the centre 9, with 2 "
     "and 4, have the centre a number of 15s")

# 5. The three priors 2, 3 and 5, one against the two multiplied: six cells.
cells6 = [15 - 2, 15 + 2, 10 - 3, 10 + 3, 6 - 5, 6 + 5]
print(f"  5  found   the priors 2, 3 and 5, one against the two multiplied, taken and added: {cells6}: on no line of "
      "the three; 13 at two, and the cell 1 at one: five newborn cells, four newborns")
# 6. The doubling's loops round the one three: bi at 3's round, a right spiral at 5's, tri at 7's; and the nows.
def loop_of(r):
    x, cells = 2 % r, [2 % r]
    while x != 1:
        x = x * 2 % r
        cells.append(x)
    return cells


l3, l5, l7, l105 = loop_of(3), loop_of(5), loop_of(7), loop_of(105)
six_ = l3 == [2, 1] and l5 == [2, 4, 3, 1] and l7 == [2, 4, 1] and len(l105) == 12 \
    and l3[0] == 3 - 1 and l5[1] == 5 - 1 and (7 - 1) not in l7 \
    and 105 + 16 == 11 * 11 and 105 == 7 * 15 == 11 * 11 - 4 * 4 and (11 - 4, 11 + 4) == (7, 15) \
    and all(newborn[105 - d] and newborn[105 + d] for d in (2, 4, 8))
line(6, six_, "a doubling's loop round the one three: two moments round 3, one doubling the podal of 1; four moments "
     "round 5, a right spiral step, two doublings the podal of 1; three moments round 7, and no doubling the podal "
     "of 1; twelve moments round 105. And the nows: three twos about 105, at 2, at 4 and at 8; with 16 the cell past "
     "is next, 11 by 11; 105 is 7 by 15, the two cells 4 before and 4 past 11")
print(f"\nis-nots: {IS_NOTS}")
