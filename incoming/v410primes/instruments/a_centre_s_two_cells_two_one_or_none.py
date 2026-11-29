"""v410primes, 29 November 2026. Whole numbers alone. python3 -I <the instrument>
A centre of 6s and the two cells beside, 1 before and 1 past: two living, one, or none. A line of a prior joining.
Mathematics' own, in the table's names and a partner's. Small numbers alone; a line proves nothing past the numbers stepped."""
import numpy as np

IS_NOTS = 0


def line(name, is_, saying):
    global IS_NOTS
    IS_NOTS += 0 if is_ else 1
    print(f"{name:>3}  {'is' if is_ else 'is-not':6}  {saying}")


TO = 100_000_000
on_line = np.zeros(TO + 1, dtype=np.bool_)          # on a line of a newborn before, by stepping
on_line[:2] = True
for c in range(2, int(TO ** 0.5) + 1):
    if not on_line[c]:
        on_line[c * c::c] = True
newborn = ~on_line
small = [int(p) for p in np.nonzero(newborn[:10_100])[0]]

# 1. A joining line: of a newborn's centres in a row, one has the cell before on the line, one the cell past, podal.
one = True
for p in [q for q in small if 5 <= q < 500]:
    for start in (1, 7, 1000):
        before = [k for k in range(start, start + p) if (6 * k - 1) % p == 0]
        past = [k for k in range(start, start + p) if (6 * k + 1) % p == 0]
        one = one and len(before) == 1 and len(past) == 1 and before != past and (before[0] + past[0]) % p == 0
line(1, one, "newborns 5 to 499, the newborn's centres in a row: the newborn's line crosses the cell before at one "
     "centre and the cell past at one centre, the two centres podal in the newborn's round, and at no centre both")

# 2. A centre's living, as lines join: two to two or one, one to one or none, none to none.
CENTRES = 400_000
alive_b = np.ones(CENTRES + 1, dtype=np.int8)
alive_p = np.ones(CENTRES + 1, dtype=np.int8)
k = np.arange(CENTRES + 1)
two = True
moves = set()
for p in [q for q in small if 5 <= q <= 97]:
    state_was = alive_b + alive_p
    alive_b[(6 * k - 1) % p == 0] = 0
    alive_p[(6 * k + 1) % p == 0] = 0
    state = alive_b + alive_p
    step = state_was[1:] - state[1:]
    two = two and int(step.min()) >= 0 and int(step.max()) <= 1
    moves |= set(zip(state_was[1:][:5000].tolist(), state[1:][:5000].tolist()))
line(2, two and moves == {(2, 2), (2, 1), (1, 1), (1, 0), (0, 0)},
     "centres 6 to 2,400,000, the lines of 5 to 97 joining, a line and then a next: a centre of two living is two or "
     "one; of one, one or none; of none, none; no two to none at one line, and no living more")

# 3. The round's twos: the newborns less 2 multiplied, from 5; and the seam is a two of the round.
three, seam, twos = True, 6, 1
found = []
for p in (5, 7, 11, 13, 17):
    seam, twos = seam * p, twos * (p - 2)
    kk = np.arange(1, seam // 6 + 1, dtype=np.int64)
    ok = np.ones(len(kk), dtype=np.bool_)
    for r in [q for q in small if 5 <= q <= p]:
        ok &= ((6 * kk - 1) % r != 0) & ((6 * kk + 1) % r != 0)
    three = three and int(ok.sum()) == twos and bool(ok[-1])
    found.append(f"{twos:,} of {seam // 6:,}")
line(3, three, "the rounds of the openers 5 to 17: the centres of the whole seam with two cells on no line of the round "
     "are the newborns less 2 multiplied, from 5: " + ", ".join(found) + "; and the seam is one of them")

# 4. In a universe: a centre with two cells on no line of the priors is two newborns; the universes with no two.
openers = [int(p) for p in np.nonzero(newborn[: int(TO ** 0.5) + 1])[0]]
tw = newborn[5::6][: (TO - 7) // 6] & newborn[7::6][: (TO - 7) // 6]          # centre 6(i+1)
centres_two = (np.nonzero(tw)[0] + 1) * 6
none, least_in, least_at, universes, last = [], 10 ** 9, 0, 0, 0
for p, q in zip(openers, openers[1:]):
    if p < 3 or q * q > TO:
        continue
    universes, last = universes + 1, p
    lo = np.searchsorted(centres_two, p * p + 2)        # the two cells past now
    hi = np.searchsorted(centres_two, q * q - 1)        # and before next
    n = int(hi - lo)
    if n == 0:
        none.append(p)
    if n < least_in:
        least_in, least_at = n, p
print(f"  4  found   the {universes:,} universes of the openers 3 to {last:,}, cells to {TO:,}: the universes with no two "
      "2 apart between now and next: " + (", ".join(str(p) for p in none[:20]) + f"; {len(none)} universes" if none else "none")
      + f"; the fewest twos in a universe, {least_in}, at the opener {least_at}")
print(f"\nis-nots: {IS_NOTS}")
