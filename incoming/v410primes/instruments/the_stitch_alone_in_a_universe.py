"""v410primes, 29 November 2026. Whole numbers alone. python3 -I <the instrument>
The stitch alone in a universe: a cell with other-than at the lines of the priors. A line of a prior is marked by
stepping, a copy of the prior on and on; no dividing. Small numbers alone; a line proves nothing past the numbers stepped."""
IS_NOTS = 0


def line(name, is_, saying):
    global IS_NOTS
    IS_NOTS += 0 if is_ else 1
    print(f"{name:>3}  {'is' if is_ else 'is-not':6}  {saying}")


TOP_OPENER = 1000
TO = 1_030_000
# the newborns by the journey alone: a cell on no line of a newborn before
on_a_line = bytearray(TO + 1)
newborns = []
for c in range(2, TO + 1):
    if not on_a_line[c]:
        newborns.append(c)
        for k in range(c * c, TO + 1, c):
            on_a_line[k] = 1
is_newborn = bytearray(TO + 1)
for p in newborns:
    is_newborn[p] = 1

# 1. In a universe, now to next, the stitch alone: other-than at the lines of the priors to the opener.
openers = [p for p in newborns if p <= TOP_OPENER]
marked = bytearray(TO + 1)            # on a line of a prior to the opener, by stepping
one = two = True
cells = 0
for i, p in enumerate(openers):
    q = newborns[i + 1]
    for k in range(p, TO + 1, p):     # the opener's own line joins the priors' lines
        marked[k] = 1
    now, nxt = p * p, q * q
    for c in range(now + 1, nxt):
        cells += 1
        one = one and ((not marked[c]) == bool(is_newborn[c]))
    # 2. One or two is of next: the least cell past now on no line and no newborn is next
    c = now + 1
    while marked[c] or is_newborn[c]:
        c += 1
    two = two and c == nxt and not marked[nxt]
line(1, one, f"the {len(openers)} universes of the openers 2 to 997, {cells:,} cells between now and next: a cell is a newborn "
     "with other-than at all lines of the priors to the opener, and with no other cell: no one or two in a universe")
line(2, two, "the same universes: past now, the least cell on no line of the priors and no newborn is next, the next "
     "newborn by the next newborn: one or two is of a round gone on past the round's own universe")


def parts(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1 if d == 2 else 2
    return out + ([n] if n > 1 else [])


# 3. A next newborn is: the cell 1's copy, 1 past the seam, is on no line of the round.
three, seam, found = True, 1, []
for i, p in enumerate(newborns[:9]):
    seam *= p
    q = newborns[i + 1]
    before, past = parts(seam - 1) if seam > 2 else [], parts(seam + 1)
    three = three and all(r > p for r in past) and all(r > p for r in before) and min(past) >= q
    if p >= 3:
        found.append(f"{seam:,}: {'one' if len(before) == 1 else 'by '.join(str(r) + ' ' for r in before).strip()} and "
                     f"{'one' if len(past) == 1 else ' by '.join(str(r) for r in past)}")
    three = three and ((seam < q * q) == (p <= 5))
line(3, three, "the rounds of the openers 2 to 23: the cell 1 past the seam and the cell 1 before are on no line of the "
     "round, and a newborn past the opener crosses the cell 1 past: a next newborn is; the seam is before next at the "
     "openers 2, 3 and 5, and past next from 7")
print("     found   the seam's cell 1 before and cell 1 past, one or multiplied: " + "; ".join(found))

# 4. A next newborn is before the newborn doubled.
four = all(newborns[i + 1] < 2 * newborns[i] for i in range(len(newborns) - 1))
line(4, four, f"newborns 2 to {newborns[-2]:,}: a next newborn is before the newborn doubled, row 30")
print(f"\nis-nots: {IS_NOTS}")
