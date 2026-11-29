"""v410primes, 28 November 2026. Whole numbers alone. python3 -I <the instrument>
Two lines for the sessions. A multiplying across a newborn's round is a +1 along the round of the number below; and
the plane's theta places, the ways a number is two squares added. Mathematics' own: Gauss's and Jacobi's.
Small numbers alone; a line proves nothing past the numbers stepped."""
IS_NOTS = 0


def line(name, is_, saying):
    global IS_NOTS
    IS_NOTS += 0 if is_ else 1
    print(f"{name:>3}  {'is' if is_ else 'is-not':6}  {saying}")


def newborn(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


# 1. On a newborn's round the loop's maker's multiplying is a +1 on the round of the number below.
one, makers_all = True, 0
for p in range(3, 501):
    if not newborn(p):
        continue
    for g in range(2, p):
        cells = [pow(g, k, p) for k in range(p - 1)]
        if len(set(cells)) != p - 1:
            continue
        makers_all += 1
        place = {c: k for k, c in enumerate(cells)}
        one = one and all(place[c * g % p] == (place[c] + 1) % (p - 1) for c in cells)
        if p <= 61:
            one = one and all(place[a * b % p] == (place[a] + place[b]) % (p - 1) for a in cells for b in cells)
line(1, one, f"newborns 3 to 500, all {makers_all:,} cells making the loop: a cell by the maker is the cell's place on the "
     "loop and 1, round the number below; to 61, two cells multiplied are the two places added: a multiplying across "
     "the newborn's round is an adding along the round of the number below")

# 2. The plane's theta places: the ways a number is two squares added.
TO = 20_000
ways = [0] * (TO + 1)
r = int(TO ** 0.5) + 1
for a in range(-r, r + 1):
    for b in range(-r, r + 1):
        n = a * a + b * b
        if n <= TO:
            ways[n] += 1
added = [0] * (TO + 1)
for d in range(1, TO + 1, 2):
    s = 1 if d % 4 == 1 else -1
    for k in range(d, TO + 1, d):
        added[k] += s


def odd_inert(n):
    while n % 2 == 0:
        n //= 2
    p = 3
    while p * p <= n:
        t = 0
        while n % p == 0:
            n, t = n // p, t + 1
        if p % 4 == 3 and t % 2:
            return True
        p += 2
    return n % 4 == 3


two = all(ways[n] == 4 * added[n] for n in range(1, TO + 1)) \
    and all((ways[n] == 0) == odd_inert(n) for n in range(1, TO + 1)) \
    and all(added[m * m] >= 1 for m in range(1, int(TO ** 0.5) + 1)) and min(added[1:]) == 0
line(2, two, f"numbers 1 to {TO:,}: the ways a number is two squares added are 4 by the number's odd dividers added, + "
     "at 1 more than fours and - at 3 more; no way with a newborn 3 more than fours crossing an odd times, and with "
     "no other number; the dividers added are 0 or more at all numbers, and 1 or more at a square")
print(f"\nis-nots: {IS_NOTS}")
