"""v411illustrating · a check: a prime-priming surface explored, a parity across, a carry its own side, and a fold about the opener.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_a_prime_priming_surface_explored.py .

A partner's saying of 28 November, as said: prime-priming surface into transmissioning pixelation into open spaces in
a prime universing from a local 0 me now. The 71st drawing of v410illustrating draws its local 0, its silence to its
square, a cell in its copies with one crossed, and a universe. Its page says transmissioning with Natural
Transmissioning not executed, and v410primes' fold about the opener ahead. This check executes both by their
numbers, with the parts of the 71st it rests on made anew by a second hand, and says a line apiece:
is, is-not, found, judged or a placing. It opens no file of the set and writes no file.

Its names, as the drawings of the set say them: a newborn, a me-parity at its opening; a round, the places of a
number; a seam, the priors multiplied; a cell, a number of a round; on a line, crossed by a prior; on no line, open;
a universe, a newborn's square to the next newborn's square.
"""
import sys
from math import gcd

LIMIT = 1000
SMALL = [2, 3, 5, 7, 11, 13]


def newborns(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(limit + 1) if sieve[i]]


def join(xs, last="and"):
    xs = [f"{x:,}" if isinstance(x, int) else str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {last} " + xs[-1]


def factors(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def least_crossers(top):
    """Each number to top with its least crosser, a newborn its own."""
    lc = list(range(top + 1))
    for i in range(2, int(top ** 0.5) + 1):
        if lc[i] == i:
            for j in range(i * i, top + 1, i):
                if lc[j] == j:
                    lc[j] = i
    return lc


def checks(root="."):
    lines, own = [], {}
    say = lambda kind, text: lines.append((kind, text))
    NB = newborns(LIMIT + 200)
    nb = [p for p in NB if p <= LIMIT]
    TOP = NB[len(nb)] ** 2                     # the square of the newborn next past 1,000
    LC = least_crossers(TOP)
    isnb = lambda n: n > 1 and LC[n] == n

    # 1 · a local 0, a me-now
    ok = all(p % p == 0 and all(p % q for q in NB if q < p) for p in nb)
    say("is" if ok else "is-not", f"a local 0, a me-now: a newborn is at the 0 of its own round, and on no line of its priors; at all {len(nb)} newborns to 1,000")

    # 2 · silent to its square, opening at it
    def on_a_prior(n, p):
        return any(n % q == 0 for q in NB if q < p)
    ok = all(all(on_a_prior(p * k, p) for k in range(2, p)) and not on_a_prior(p * p, p) for p in nb)
    say("is" if ok else "is-not", "silent to its square: the newborn by 2 to the newborn less 1 is on a prior's line, and the newborn by itself is on none, its opening; "
        "7 by 2 to 6 are 14, 21, 28, 35 and 42, and 7 by 7 is 49; at all newborns to 1,000")

    # the five rounds: a seam and its newborn
    rounds, seam = [], 1
    for i, p in enumerate(SMALL[:-1]):
        seam *= p
        rounds.append((seam, SMALL[i + 1]))
    own["rounds"] = rounds

    # 3 · two rounds stay, and one torusing surface is between them
    ok = all(len({(n % P, n % p) for n in range(P * p)}) == P * p for P, p in rounds)
    say("is" if ok else "is-not", f"two rounds stay, and one torusing surface is between them: at the seams {join([P for P, _ in rounds])} with the newborns {join([p for _, p in rounds])}, "
        "a cell of the next round is one cell of the seam's round with one cell of the newborn's round, all their pairs, and no pair twice")

    # 4 · a parity across
    ok = all(all((gcd(c + k * P, P) == 1) == (gcd(c, P) == 1) and gcd(c + k * P, P) == gcd(c, P) for k in range(p)) for P, p in rounds for c in range(P))
    say("is" if ok else "is-not", "a parity across: of a cell's copies one seam on, as many as the newborn, all are on a line or all on no line of the seam's own, on those lines; "
        "at all cells of the five rounds. Its whole reason: a seam is on all its priors' lines, and a copy one seam on is at one cell of all their rounds")

    # 5 · a carry stays its own side
    ok = all(sorted((c + k * P) % p for k in range(p)) == list(range(p)) for P, p in rounds for c in range(P))
    say("is" if ok else "is-not", "a carry stays its own side: a cell's copies are at all the newborn's cells, one apiece, and one alone at its 0, crossed; "
        "at all cells of the five rounds, a cell on a line or on no line. Its whole reason: a seam is on no line of the newborn, the newborn on no line of its priors, "
        "and with the seam the newborn's round is through all its cells")

    # 6 · the crossed copies are the newborn by the seam's open cells
    ok, eg = True, {}
    for P, p in rounds:
        crossed = sorted(x for x in range(P * p) if gcd(x, P) == 1 and x % p == 0)
        by = sorted(p * c for c in range(P) if gcd(c, P) == 1)
        ok &= crossed == by
        eg[(P, p)] = crossed
    own["crossed"] = eg
    say("is" if ok else "is-not", f"the copies the newborn crosses are the newborn by the seam's open cells: 3 by 1 is 3; 5 by 1 and by 5 are 5, its own 0, and 25, its opening; "
        f"7 by the eight of 30 are {join(eg[(30, 7)])}; at the five rounds. Its own 0 and its opening are among them from the round of 30 on")

    # 7 · in small numbers, the torusing surface of 6 by 5
    P, p = 6, 5
    grid = [[next(n for n in range(30) if n % P == c and n % p == r) for c in range(P)] for r in range(p)]
    open_ = sorted(n for n in range(30) if gcd(n, 30) == 1)
    own["grid65"] = grid
    ok = open_ == [1, 7, 11, 13, 17, 19, 23, 29] and sorted(grid[0][c] for c in (1, 5)) == [5, 25]
    say("is" if ok else "is-not", f"in small numbers, the torusing surface of 6 by 5 is the round of 30: a column a cell of 6, a row a cell of 5; the open columns are 1 and 5; "
        f"the row at 5's 0 crosses 25 and 5 in them, its opening and its own 0; the open cells are {join(open_)}, the eight of 30")

    # 8 · pixelation into open spaces
    counts, rows = [1], []
    for P, p in rounds:
        o = sum(1 for c in range(P) if gcd(c, P) == 1)
        o2 = sum(1 for x in range(P * p) if gcd(x, P * p) == 1)
        rows.append((P, p, o, o * p, o, o2))
        counts.append(o2)
    own["cascade"] = rows
    ok = all(o2 == o * (p - 1) for P, p, o, _, _, o2 in rows) and counts == [1, 2, 8, 48, 480, 5760]
    say("is" if ok else "is-not", f"pixelation into open spaces: the rounds of 2, 6, 30, 210, 2,310 and 30,030 are with {join(counts)} open cells; a round's open cells are its seam's "
        "open cells by the newborn less 1, of a cell's copies one crossed and the others open; and a round's cells are the two rounds' cells multiplied, 30 by 7 is 210")

    # 9 · a +1 and a −1 at a seam
    seams, seam = [], 1
    for p in SMALL:
        seam *= p
        seams.append(seam)
    pm, ok = [], True
    for P in seams:
        for n in (P - 1, P + 1):
            ok &= gcd(n, P) == 1
            ok &= all(f > max(q for q in SMALL if P % q == 0) for f in factors(n)) if n > 1 else True
        pm.append((P, P - 1, P + 1, factors(P - 1) if P > 2 else [], factors(P + 1)))
    own["plusminus"] = pm
    two = [f"{n:,} is {join(fs, 'by')}" for P, a, b, fa, fb in pm for n, fs in ((a, fa), (b, fb)) if len(fs) > 1]
    say("is" if ok else "is-not", f"a +1 and a −1 at a seam: at the seams {join(seams)} the seam's +1 and −1 are on no line of the seam's own: "
        f"{'; '.join(f'{a:,} and {b:,}' for _, a, b, _, _ in pm)}. Past the seam's own, all are 1, a newborn, or newborns multiplied: {join(two)}. "
        "The seam's +1 is the cell 1's copy one seam on")

    # 10 · a prime universing, universes side by side
    unis = [(p * p, q * q) for p, q in zip(NB, NB[1:]) if p <= LIMIT]
    ok = unis[0][0] == 4 and all(a[1] == b[0] for a, b in zip(unis, unis[1:]))
    say("is" if ok else "is-not", f"a prime universing: a newborn's universe is from its square to the next newborn's square; the universes lie side by side from 4 on, "
        f"a universe's end the next one's opening, no number in two and none in none; at all {len(unis)} universes of the newborns to 1,000. At its end a universe is next, not ending")

    # 11 · under the next newborn's square, an open cell past 1 is a newborn
    ok = all(LC[n] * LC[n] <= n for n in range(4, TOP + 1) if not isnb(n))
    o210 = [x for x in range(210) if gcd(x, 210) == 1]
    past = [x for x in o210 if x >= 121 and not isnb(x)]
    own["past_window"] = past
    say("is" if ok else "is-not", f"under the next newborn's square an open cell past 1 is a newborn, a next local 0: a crossed cell's least crosser by itself is at most the cell, "
        f"and under the next newborn's square a crossed cell is crossed by the opener or a newborn under it; at all numbers to {TOP:,}, the universes of the newborns to 1,000. In the round of 210, past 121, "
        f"the open cells not newborns are {join(past)}: {join([' by '.join(map(str, factors(x))) for x in past])}, two multiplied apiece")

    # 12 · folded about the opener
    bad, total, middle = 0, 0, True
    for p, q in zip(NB, NB[1:]):
        if p > LIMIT:
            break
        for n in range(p * p, q * q):
            a = LC[n]
            if a != n and isnb(n // a):
                total += 1
                if not (a <= p <= n // a):
                    bad += 1
        middle &= LC[p * p] == p and p * p // p == p
    u5 = [(n, factors(n)) for n in range(25, 49) if len(factors(n)) == 2]
    own["fold5"] = u5
    ok = bad == 0 and middle
    say("is" if ok else "is-not", f"folded about the opener: in a universe a cell of two newborns multiplied is with the smaller at or under the opener and the larger at or past it; "
        f"{total:,} such cells in the universes of the newborns to 1,000, none other. The opener by itself, the universe's opening, is the fold's middle. In small numbers, "
        f"the universe of 5, 25 to 48: {join([f'{n} is {a} by {b}' for n, (a, b) in u5])}. Its whole reason, v410primes': the smaller by itself is at most the cell, "
        "under the next newborn's square; the larger by itself is at least the cell, at or past the opener's")

    # 13 · a universe, a pixel of the surface
    ok = all(q * q - p * p == (q - p) * (q + p) for p, q in zip(NB, NB[1:]) if p <= LIMIT)
    say("is" if ok else "is-not", "a universe is a pixel of the surface: its numbers are the two newborns' between by the two added, 7 to 11 is 4 by 18, 72; at all newborns to 1,000")

    # found, judged and placings
    say("found", "transmissioning, this session's saying with Natural Transmissioning, a candidate: two rounds stay, the seam's and the newborn's, and a cell is across "
        "between them, one cell of both. On a line or on no line of the seam's own is at all its copies, sizeless; a copy's number stays its own, "
        "one copy apiece at the newborn's cells, and one at its 0, crossed. Executed: its cells on the surface. Not executed: a parity and a carry as the living file's own")
    say("found", "the fold's middle is the opening: the 71st's silence to its square, opening at it, and v410primes' two multiplied folded about the opener are one cell, the opener by itself")
    say("found", "Natural Transmissioning says an abundancing, a +1 in neither alone, arising with a coupling. With it on the surface: a seam's +1 is on no line of the seam's own, "
        "and is the cell 1's copy one seam on. One saying with an other, not executed as an abundancing")
    say("found", "the field's own names, with them: two rounds torusing, the remainder theorem; open cells by the newborn less 1, Euler's totient multiplying; a seam, a primorial; "
        "a seam's +1, Euclid's number; a newborn's square, the sieve's opening for it. No sentence here is new to the field's mathematics")
    say("judged", "the partner's seven words in the co-chain's order from the origin: a local 0 me-now, lines 1 and 2; priming, lines 2 and 6; a surface, lines 3 and 7; "
        "transmissioning, lines 4 to 6; pixelation, line 8; open spaces, lines 8 and 11; a prime universing, lines 10 to 13")
    say("placing", "the working view's four parts and its table, a tint a crosser, an accent cell a newborn's crossing, an arc a fold, are the view's own")
    return lines, own


if __name__ == "__main__":
    lines, _ = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for kind, text in lines:
        print(f"{kind:8}{text}")
    tally = {}
    for kind, _ in lines:
        tally[kind] = tally.get(kind, 0) + 1
    print()
    print("; ".join(f"{v} {'are' if v > 1 else 'is'} {k if k != 'found' else 'found, whole'}" for k, v in tally.items()))
    sys.exit(1 if tally.get("is-not") else 0)
