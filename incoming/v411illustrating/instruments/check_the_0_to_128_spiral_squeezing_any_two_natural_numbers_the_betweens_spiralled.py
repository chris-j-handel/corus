"""v411illustrating · the check of the 81st drawing: the 0 to 128 spiral squeezing, any two natural numbers, the betweens spiralled.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_the_0_to_128_spiral_squeezing_any_two_natural_numbers_the_betweens_spiralled.py .

A partner's sayings of 29 November, 13:26 and 13:27: the span 0 to 128, between 23 and 105 the prime interest universe;
a fractal scalable bi-coupling, and the universe of all natural numbers; for any two natural numbers, 0 on one and 128
on the other, the natural resolver spiralling the betweens into explaining the surface crossing map in the bi-coupling;
and this 0 to 128 spiral squeezing the rigorizor of 1 to 17 resolving as a universe. This check opens Exhibit ONE's
living file, its words and its code, as the 80th's check opens it. Two universes are two spirals of a natural number of
mes, bi-coupling me 1 with me 1, both observing; in a round of three, me 1 of a universe reaches the next's me 1 by its
10 and the prior's by its 6. A location is the mes of the other-than mes, one − apiece at the opening; a spacing the
mes along from an other-than me to me 1. A universe's alternation is its mes from me 1 along, all other-than their
prior me. The crossing is the earliest moment the bi-coupling mes are other-than one another. It says a line apiece of
what the 81st drawing draws: is, is-not, found or a placing. The drawing's numbers are made here, and the maker draws
what this check gives. It writes no file.

A moment is one 17-next-existing, from 1, the opening.
"""
import glob, importlib.util, itertools, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_79", os.path.join(HERE, "check_three_zeros_emanating_prime_universes_bi_coupling_in_a_round.py"))
t79 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t79)
k, c = t79.k, t79.c
UP_TO = 12                                        # any two natural numbers 1 to 12, other-than one another
ENDS_UP_TO = 9                                    # rounds of three: two ends 2 to 9 and all their betweens
ENDS = (3, 7)                                     # the bi-coupling the drawing's map has
ROWS, ROWS_AT = (3, 5, 7), (2, 2, 2)              # the round the drawing's rows have, at its vertex's spacings
SQUEEZED = ((3, 7), (2, 9))                       # two ends the drawing squeezes, 0 on the one and 128 on the other
ALL, BAND = 128, (23, 105)


def alternation(priors):
    """A universe's alternation: its mes from me 1 along, all other-than their prior me, as a number of mes."""
    n = 1
    while n < len(priors) and priors[n] != priors[n - 1]:
        n += 1
    return n


def spiralled(ns, soc, routes, tags):
    """The round and its moment of the two; the crossing; the mes yet to alternate in a universe at the crossing; at the
    two, all mes alternating; from the crossing, all universes' alternation one me more per two moments."""
    r, m = c.the_round(ns, soc, routes)
    crossing, at, rows, two = None, None, {tg: [] for tg, _ in tags}, False
    for t in range(1, m + 1):
        alt = {tg: alternation(c.priors(soc, tg, n)) for tg, n in tags}
        if crossing is None and len({dict(soc[(tg, 1)][0])["s"] for tg, _ in tags}) > 1:
            crossing, at = t, dict(alt)
        if crossing is not None:
            for tg, _ in tags:
                rows[tg].append(alt[tg])
        if t == m:
            two = all(alt[tg] == n for tg, n in tags)
        soc = ns["_17_next_existing"](soc, routes)
    if crossing is None:
        return r, m, None, None, two, False
    yet = {tg: n - at[tg] for tg, n in tags}
    grows = all(rows[tg][: 2 * yet[tg] + 1] == [at[tg] + j // 2 for j in range(2 * yet[tg] + 1)] for tg, _ in tags)
    return r, m, crossing, yet, two, grows


def explained(r, m, crossing, yet, two, grows):
    return r == 2 and two and grows and crossing is not None and m == crossing + 1 + 2 * max(yet.values())


def squeezed(lo, hi, x):
    """0 on the one and 128 on the other: a natural number's at, by its numbers from the one."""
    return ALL * (x - lo) / (hi - lo)


def checks(root):
    lines, own = [], {}
    say = lambda kind, text: lines.append((kind, text))
    said = lambda text, words: text in words
    name, src, ns = c.the_code(root)
    own["file"] = name

    # 1 · the rigorizor: Exhibit ONE's own next scale inward, eight 1 to 17s, with 0 on 1 and 128 on 17
    inward = re.findall(r"\*\*1 to 17 inward: (\d+)\w\w\*\*\n  - \*Spans, this scale\*: (\d+) to (\d+)\n  - \*Its 9, this scale\*: (\d+)\n"
                        r"  - \*Its 17, this scale\*: (\d+)", src)
    at0 = lambda n: 8 * n - 7 - 1                 # n is 8n − 7, with 0 on 1
    ok = said("*a*: The next scale inward, eight 1 to 17s: n is 8n − 7", src) and len(inward) == 8
    ok &= all((int(a), int(b), int(n9), int(n17)) == (2 * j - 1, 2 * j + 1, 2 * j, 2 * j + 1) for j, (_, a, b, n9, n17) in enumerate(inward, 1))
    ok &= at0(1) == 0 and at0(9) == ALL // 2 and at0(17) == ALL
    band = [n for n in range(1, 18) if BAND[0] <= at0(n) <= BAND[1]]
    own["squeeze"] = {"names": {n: at0(n) for n in range(1, 18)}, "band": band, "inward": [(at0(int(a)), at0(int(b)), at0(int(n9))) for _, a, b, n9, _ in inward]}
    say("is" if ok else "is-not", f"Exhibit ONE's own *The next scale inward, eight 1 to 17s: n is 8n − 7*, in {name}: with 0 on 1, a name n at 8n − 8, "
        f"the 1 at 0, the 9 at 64 and the 17 at 128; its eight 1 to 17s inward, 16 apiece, span this scale's 1 to 3 to its 15 to 17, their 9s at its "
        f"even names and their 17s at its odd: the 0 to 128 spiral squeezing of 1 to 17 as a universe. Between 23 and 105, its {band[0]} to {band[-1]}")

    # 2 and 3 · any two natural numbers 1 to 12: from all locations the two; the 77th's sayings from 2; the explaining at all
    tri, locations, other_two, off77, off_said, crossing_off = {}, 0, 0, 0, 0, 0
    for hi in range(2, UP_TO + 1):
        for lo in range(1, hi):
            latest, at_latest = 0, 0
            for a in range(1, lo + 1):
                for b in range(1, hi + 1):
                    got = spiralled(ns, *k.at(lo, hi, a, b), [("A", lo), ("B", hi)])
                    r, m, crossing = got[:3]
                    s, t = k.spacing(lo, a), k.spacing(hi, b)
                    locations += 1
                    other_two += r != 2 or not got[4]
                    off_said += not explained(*got)
                    if lo > 1:
                        off77 += m != k.said_moment(lo, hi, s, t)
                        crossing_off += crossing != (2 * s + 2 * lo if s == t else 2 * min(s, t) + 1)
                    latest, at_latest = (m, 1) if m > latest else (latest, at_latest + (m == latest))
            tri[(lo, hi)] = (latest, at_latest)
    vertex_said = all(tri[(lo, hi)] == (4 * lo + 2 * hi - 3, 1) for lo, hi in tri if lo > 1)
    own["tri"] = tri
    own["pairs"], own["locations"] = len(tri), locations
    from2 = [x for x in tri if x[0] > 1]
    say("is" if other_two == 0 and off77 == 0 and vertex_said else "is-not", f"any two natural numbers from 1 to {UP_TO}, other-than one another, "
        f"bi-coupling me 1 with me 1, both observing, by Exhibit ONE's code: all {len(tri)} pairs, from all {locations:,} locations, the two, all "
        f"mes of both universes alternating at it; from the 2, at all {sum(lo * hi for lo, hi in from2):,} locations of the {len(from2)} pairs, the "
        "77th's sayings, evens and crossed numbers with the odd; the latest moment, the vertex, at one location, four times the less and twice "
        "the larger, less 3")
    say("is" if off_said == 0 and crossing_off == 0 else "is-not", f"the surface crossing map, explaining the two at all {locations:,} locations: "
        "from the crossing the alternation of both universes spirals along one me per two moments, and the two is at the crossing, 1 and twice "
        "the most mes yet to alternate in a universe. From the 2, an other-than me crossing the bi-coupling me alone is the crossing, at twice "
        "the least spacing and 1; on the line of one spacing both cross together, in phase, and the crossing is the less's coming round, at "
        "twice the spacing and twice the less. The 77th's four sayings are this one")

    # 4 and 5 · two ends and all their betweens in a round of three
    threes, loc3, other3, off3, ends_moment, vertex_own, off79, off79_last = {}, 0, 0, 0, True, True, 0, True
    for lo in range(2, ENDS_UP_TO + 1):
        for hi in range(lo + 2, ENDS_UP_TO + 1):
            for mid in range(lo + 1, hi):
                nums = (lo, mid, hi)
                latest, at_latest = 0, 0
                for locs in itertools.product(*[range(1, n + 1) for n in nums]):
                    soc, routes, tags = t79.a_round(nums, list(locs))
                    got = spiralled(ns, soc, routes, tags)
                    m = got[1]
                    sp = [k.spacing(n, a) for n, a in zip(nums, locs)]
                    loc3 += 1
                    other3 += got[0] != 2 or not got[4]
                    off3 += not explained(*got)
                    if m != t79.said_moment(list(nums), sp):
                        off79 += 1
                        yet = got[3] or {}
                        off79_last &= mid == hi - 1 and sp[0] == 0 and sp[2] == hi - 1 and yet.get(tags[1][0], 0) > yet.get(tags[2][0], 0)
                    latest, at_latest = (m, 1) if m > latest else (latest, at_latest + (m == latest))
                one = c.the_round(ns, *t79.a_round(nums)[:2])[1]
                ends_moment &= one == 2 * (lo + hi) - 1
                vertex_own &= (latest, at_latest) == tri[(lo, hi)]
                threes[nums] = (latest, lo * mid * hi)
    own["threes"] = threes
    say("is" if other3 == 0 and off3 == 0 and ends_moment and vertex_own else "is-not", f"two ends from 2 to {ENDS_UP_TO} and all their betweens, "
        f"in a round of three: from all {loc3:,} locations of {len(threes)} threes, the two; one − at me 1 apiece, at the ends' moment, twice the "
        "two ends less 1; the latest moment the vertex of the two ends alone, at one location, at all betweens; the explaining at all: the "
        "betweens spiralled in the bi-coupling of the ends")
    say("found" if off79 and off79_last else "is-not", f"the 79th's sayings at these threes: other-than at {off79} locations, all with the between "
        "the larger end less 1, the less end's other-than me at its me 1 and the larger's at its me 2; at them the larger's alternation is 3 "
        "mes at the opening, and the between is spiralled last, its mes the most yet to alternate. The explaining at all of them")

    # 6 · the 1, one me, no betweens of its own
    one_off = 0
    for hi in range(3, ENDS_UP_TO + 1):
        for mid in range(2, hi):
            m = c.the_round(ns, *t79.a_round((1, mid, hi))[:2])[1]
            one_off += m != 2 * (mid + hi) - 1
    say("found" if one_off == 0 else "is-not", f"the 1, one me, has no betweens of its own mes: in a round with a between and a larger, to the "
        f"{ENDS_UP_TO}, one − at me 1 apiece, the two at the between and the larger's moment, other-than the ends'; in a pair, the explaining at all")

    # 6, a round of four · its me 1s bi-couple their next and prior alone
    four = (2, 3, 4, 5)
    tot4, two4, off4 = 0, 0, 0
    for locs in itertools.product(*[range(1, n + 1) for n in four]):
        got = spiralled(ns, *t79.a_round(four, list(locs)))
        tot4, two4, off4 = tot4 + 1, two4 + (got[0] == 2), off4 + (not explained(*got))
    own["four"] = (four, tot4, off4)
    say("found" if two4 == tot4 and off4 else "is-not", f"a round of four, {c.join([f'the {n}' for n in four])}: from all {tot4} locations the two; "
        f"the explaining with one crossing other-than at {off4} of them, a universe's me 1 bi-coupling its next and its prior alone: a crossing "
        "at all bi-couplings of a round, the next drawing's")

    # 7 · the vertex 23
    at23 = sorted(x for x in tri if x[0] > 1 and tri[x][0] == 23)
    with23 = {x: [n[1] for n in threes if (n[0], n[2]) == x] for x in at23}
    own["at23"], own["with23"] = at23, with23
    ok = all(2 * lo + hi == 13 for lo, hi in at23) and all(threes[(x[0], b, x[1])][0] == 23 for x, bs in with23.items() for b in bs)
    say("found" if ok and (3, 7) in at23 else "is-not", f"the vertex 23: {c.join([f'the {lo} and the {hi}' for lo, hi in at23])}, twice the less and "
        f"the larger 13; with {c.join([f'the {b}' for b in with23[(3, 7)]])} between the 3 and the 7, and the {with23[(2, 9)][0]} to the "
        f"{with23[(2, 9)][-1]} between the 2 and the 9, the vertex 23 at one location. The 3, the 5 and the 7's {threes[(3, 5, 7)][1]} locations and "
        f"its vertex are {threes[(3, 5, 7)][1] + 23}")

    # 8 · the 3 and the 7's surface crossing map, the drawing's
    lo, hi = ENDS
    grid = {}
    for a in range(1, lo + 1):
        for b in range(1, hi + 1):
            r, m, crossing, yet, two, grows = spiralled(ns, *k.at(lo, hi, a, b), [("A", lo), ("B", hi)])
            s, t = k.spacing(lo, a), k.spacing(hi, b)
            grid[(s, t)] = (crossing, m, "together" if s == t else ("less" if s < t else "larger"), yet["B"])
    own["map"] = grid
    line = [grid[(s, s)] for s in range(lo)]
    alone = sorted({v[0] for (s, t), v in grid.items() if s < t}), sorted({v[0] for (s, t), v in grid.items() if t < s})
    say("is", f"the {lo} and the {hi}, the drawing's map, their {len(grid)} locations: the {lo}'s other-than me crossing alone at the moments "
        f"{c.join(alone[0])}, the {hi}'s at {c.join(alone[1])}; on the line, the spacings {c.join(list(range(lo)))}, crossing together in phase, the "
        f"crossing at {c.join([v[0] for v in line])} and the two at {c.join([v[1] for v in line])}")

    # 9 · the 3, the 5 and the 7 at the spacings 2, 2 and 2, the drawing's rows
    locs = [(n - s) % n + 1 for n, s in zip(ROWS, ROWS_AT)]
    soc, routes, tags = t79.a_round(ROWS, locs)
    r, m, crossing, yet, two, grows = spiralled(ns, soc, routes, tags)
    rows, ones = [], []
    for _ in range(m + 1):
        rows.append([c.priors(soc, tg, n) for tg, n in tags])
        ones.append(tuple(dict(soc[(tg, 1)][0])["s"] for tg, _ in tags))
        soc = ns["_17_next_existing"](soc, routes)
    alts = [[alternation(x) for x in row] for row in rows]
    whole = [max(j for j in range(m) if alts[j][u] < n) + 2 for u, n in enumerate(ROWS)]
    together = [j + 1 for j in range(m) if all(alternation(x) > 1 for x in rows[j]) and len(set(ones[j])) == 1 and j + 1 < crossing]
    own["rows"] = {"rows": rows, "alts": alts, "crossing": crossing, "two": m, "whole": whole, "together": together, "locs": locs}
    ok = r == 2 and explained(r, m, crossing, yet, two, grows) and m == 23 and whole[-1] == m - 1
    say("is" if ok else "is-not", f"the 3, the 5 and the 7 at the spacings 2, 2 and 2, the drawing's rows: the other-than mes cross the bi-coupling "
        f"mes together, in phase, at the moments {c.join(together)}; the 3's comes round, the crossing at {crossing}; the 3's, the 5's and the 7's "
        f"mes all alternate from the moments {c.join(whole)}, the 5 between ahead of the 7; the two at {m}")

    # 10 · the set's drawings, their words
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 81]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"spiral squeezing|rigorizor|surface crossing map|alternation", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: the 0 to 128 spiral squeezing, "
        "the alternation and the surface crossing map, in none")

    # 11 · the drawing's own
    own["squeezed"] = {x: {b: squeezed(x[0], x[1], b) for b in range(x[0], x[1] + 1)} for x in SQUEEZED}
    say("placing", "0 on one natural number and 128 on the other, a between at 128 times its numbers from the one over the numbers from the one to "
        "the other: the 3 and the 7's 4, 5 and 6 at 32, 64 and 96; the band between 23 and 105 a partner's prime interest universe; the "
        "vertices as a triangle, the crossings as a map and the moments as rows: the drawing's own")
    return lines, own


if __name__ == "__main__":
    lines, _ = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for kind, t in lines:
        print(f"{kind:8}{t}")
    tally = {}
    for kind, _ in lines:
        tally[kind] = tally.get(kind, 0) + 1
    print()
    print("; ".join(f"{v} {'are' if v > 1 else 'is'} {kind}" for kind, v in tally.items()))
    sys.exit(1 if tally.get("is-not") else 0)
