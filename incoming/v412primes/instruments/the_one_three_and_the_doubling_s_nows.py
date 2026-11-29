"""v412primes · the one three and the doubling's nows: a partner's saying of 29 November, bi-tri-volutioning, laid as a suggesting.

Usage, from the repository's root:
  python3 -I incoming/v412primes/instruments/the_one_three_and_the_doubling_s_nows.py

Its names: a newborn, a number on no line of the numbers 2 to its side; a universe of a newborn p, from p by p, now, to the next
newborn q by q, next; an opening, odd me-parities multiplied, the corus; a now of the doubling, the corus with 2 by itself k times
taken and added, a + cell and a - cell. It says a line apiece: is, is-not or found. Python's own modules alone. It writes no file.
"""
import itertools


def newborn(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def parts(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d); n //= d
        d += 1
    return out + ([n] if n > 1 else [])


def after(p):
    q = p + 1
    while not newborn(q):
        q += 1
    return q


ODD = [p for p in range(3, 200) if newborn(p)]
said = []


def say(word, line):
    said.append(word); print(f"{word:7} {line}")


# 1 · the openings of odd me-parities in a row, beside their own universes
places, o = [], 1
for k in range(1, 11):
    o *= ODD[k - 1]
    p, q = ODD[k - 1], ODD[k]
    places.append("under its now" if o < p * p else ("between its now and next" if o < q * q else "past its next"))
say("is" if places[:2] == ["under its now"] * 2 and places[2] == "between its now and next" and all(x == "past its next" for x in places[3:]) else "is-not",
    "the openings of the odd me-parities 3, 3 by 5, 3 by 5 by 7 and on, to ten of them: one and two open under their now, 15 under 25; "
    "three, the one three, 105, between its now 49 and its next 121; four and more past their next, 1155 past 169; and with a newborn "
    "between a number and its double, the past-next is at all openings from four, a new opener's square at most four times its prior's")

# 2 · the six at the one three, two at a now in three nows; the fourth now's + cell the next newborn's now
o = 105
six = [(o - 2 ** k, o + 2 ** k) for k in (1, 2, 3)]
say("is" if all(newborn(a) and newborn(b) for a, b in six) and o + 16 == 11 * 11 and newborn(o - 16) else "is-not",
    "105, the corus of 3, 5 and 7, in the universe of 7: at the doubling's nows 2, 4 and 8 two newborns a now, 103 and 107, 101 and 109, "
    "97 and 113, six; at the now 16 the - cell 89 a newborn and the + cell 121, 11 by 11, the next newborn's own now")

# 3 · the me agains the doubling's + cell reaches from an odd opening: the opening's bi-couplings a doubling apart from their centre
def reached(o):
    return sorted(r for j in range(1, 40) for r in [int(round((o + 4 ** j) ** 0.5))] if r * r == o + 4 ** j)


def centres(o):
    out = []
    for a in range(1, int(o ** 0.5) + 1):
        if o % a == 0:
            b = o // a; h = (b - a) // 2
            if (b - a) % 2 == 0 and h >= 2 and h & (h - 1) == 0:
                out.append((a + b) // 2)
    return sorted(out)


ok = all(reached(o) == centres(o) for o in range(3, 20000, 2))
say("is" if ok and reached(105) == [11, 13, 19] else "is-not",
    "odd openings 3 to 19,999: a me again the doubling's + cell reaches at a now is the centre of a bi-coupling of the opening's parts, "
    "the two a doubling from the centre, a me again less a me again; at 105 the nows 16, 64 and 256 reach 121, 169 and 361: "
    "7 by 15, 5 by 21 and 3 by 35, a me-parity of the three by the bi-coupling of the other two")
say("found", "at 105 the three centres, 11, 13 and 19, are newborns: the doubling from the one three opens the next universes of 11, 13 and 19")

# 4 · the next opening, past its own universe: the doubling's cells one or two
o, op = 1155, 31
kinds = []
for k in range(1, 7):
    for c in (o - 2 ** k, o + 2 ** k):
        ps = parts(c)
        kinds.append("one" if len(ps) == 1 else ("two" if len(ps) == 2 and ps[0] <= op < ps[1] else "other"))
say("is" if "other" not in kinds and "one" in kinds and "two" in kinds else "is-not",
    "the next opening, 1155, 3 by 5 by 7 by 11, in the universe of 31: at the nows 2 to 64 a cell is one or two, a newborn, or a newborn "
    "to the opener 31 by a newborn past it: 1153 a newborn, 1157 13 by 89")

# 5 · openings of three odd me-parities in their own universe, and their three all the odd priors
rows = []
for p in [x for x in ODD if x >= 7]:
    q = after(p)
    for a, b in itertools.combinations([x for x in ODD if x < p], 2):
        o = a * b * p
        if p * p <= o < q * q:
            nows, k = [], 1
            while o + 2 ** k < q * q and o - 2 ** k >= p * p:
                nows.append(newborn(o - 2 ** k) and newborn(o + 2 ** k)); k += 1
            rows.append((o, sorted([a, b, p]) == [x for x in ODD if x <= p], nows))
say("is" if [o for o, al, n in rows if al] == [105] else "is-not",
    f"openings of three odd me-parities in their own universe, the opener 7 to 199: {len(rows)}; the three all the odd priors at 105 alone")
say("found", "two newborns at all the nows in the universe: " + " and ".join(str(o) for o, al, n in rows if n and all(n))
    + "; at the other openings a prior other-than the three crosses a cell at a now")

# 6 · four on 4's line through the centre and two off it
ok = all(((c - 2) % 4 != c % 4) and ((c + 2) % 4 != c % 4) and all((c + s * d) % 4 == c % 4 for d in (4, 8) for s in (1, -1)) for c in range(3, 10000, 2))
say("is" if ok else "is-not", "odd centres 3 to 9,999: of the six cells of the three nows, two are off 4's line through the centre and four on it, "
    "Exhibit ONE's four with an alike opening and two with an opposite, by the numbers: 103 and 107 off it, the other four on it")

print(f"\n{said.count('is')} are is; {said.count('is-not')} are is-not; {said.count('found')} are found")
