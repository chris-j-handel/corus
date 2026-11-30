"""v411illustrating · the check of the 78th drawing: the universal all-parity, a torusing surface of prime universes co-sequencing.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_the_universal_all_parity_a_torusing_surface_of_prime_universes_co_sequencing.py .

A partner's saying of 29 November, 09:19: the universal all-parity is the natural torusing geometric and geodesic surface
of all-parity primes co-sequencing each other by other-than-other-than-all-parity. With it, a partner's word of 24
November, in v406all2-2's pages: a me-parity is an other-than-other-than-all-parity. This check executes Exhibit ONE's
code from its living file, as the 76th's and the 77th's checks open it. A prime universe's dot is its all-parity, the
parity of all its mes together; its dot and its prior are one of four points of the 74th's circle. Two dots are a point
of the 74th's circle by its circle: a torusing surface, its edges folded twice, a straight line of it a geodesic. Two prime
universes co-sequence side by side, or bi-coupling by me 1 with me 1 across, both observing: by their me 1s, me-parities.
A location is the mes of their two other-than mes, one − apiece at the opening. It says a line apiece of what the 78th
drawing draws: is, is-not, found or a placing. The drawing's numbers are made here, and the maker draws what this check
gives. It writes no file.

A moment is one 17-next-existing, counted from 1, the opening. A dot at a moment is its quarters of a round on
the 74th's circle from its prior moment, 0 to 3.
"""
import glob, importlib.util, itertools, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_77", os.path.join(HERE, "check_podaling_primes_bi_coupling_from_all_locations_of_a_torusing_surface.py"))
k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
c = k.c
FOUR = [(-1, 1), (1, 1), (1, -1), (-1, -1)]       # the 74th's four points, a dot and its prior, in the order of one me opened at −
AT = {pt: i for i, pt in enumerate(FOUR)}
P, Q = k.P, k.Q


def side_at(p, q, a, b):
    soc, routes = c.two(p, q, "side by side")
    for i in range(1, p + 1):
        soc[("A", i)] = ([("s", -1 if i == a else 1)], [])
    for j in range(1, q + 1):
        soc[("B", j)] = ([("s", -1 if j == b else 1)], [])
    return soc, routes


def dots(ns, soc, routes, p, q, count):
    """The two dots' points of the 74th's circle, a moment a row from moment 2: (moment, the one's point, the other's)."""
    rows = k.run(ns, soc, routes, count, [("A", p), ("B", q)])
    return [(t + 1, AT[(rows[t - 1][0], rows[t][0])], AT[(rows[t - 1][1], rows[t][1])]) for t in range(1, len(rows))]


def quarters_on(pts):
    return [(pts[i + 1][0], (pts[i + 1][1] - pts[i][1]) % 4, (pts[i + 1][2] - pts[i][2]) % 4) for i in range(len(pts) - 1)]


def checks(root):
    lines, own = [], {}
    say = lambda kind, text: lines.append((kind, text))
    name, src, ns = c.the_code(root)
    own["file"] = name
    pairs = list(itertools.combinations(k.ODD, 2))

    # 1 · alone, side by side: a straight line of the surface, a quarter of a round a moment both
    count, straight = 0, True
    for p, q in pairs:
        for a in range(1, p + 1):
            for b in range(1, q + 1):
                count += 1
                straight &= all((dp, dq) == (1, 1) for _, dp, dq in quarters_on(dots(ns, *side_at(p, q, a, b), p, q, 4 * q + 2)))
    own["count"] = count
    say("is" if straight else "is-not", f"alone, side by side, at all {count:,} locations of {len(pairs)} pairs of odd newborns {k.ODD[0]} to "
        f"{k.ODD[-1]}, by Exhibit ONE's code from {name}: both dots are a quarter of a round on a moment, a straight line of the torusing surface of the "
        "74th's circle by its circle, its geodesic, closed at four moments")

    # 2 · bi-coupling by me 1 with me 1: from all locations one straight line of two points, set by the sum
    one_line, offsets, bends = True, {}, {}
    for p, q in pairs:
        for a in range(1, p + 1):
            for b in range(1, q + 1):
                r, m = c.the_round(ns, *k.at(p, q, a, b))
                pts = dots(ns, *k.at(p, q, a, b), p, q, m + 6)
                late = [x for x in pts if x[0] >= m]
                one_line &= all((dp, dq) == (2, 2) for t, dp, dq in quarters_on(late))
                offs = {(x - y) % 4 for _, x, y in late}
                one_line &= len(offs) == 1
                offsets.setdefault((p + q) % 4, set()).update(offs)
                if (p, q) == (P, Q):
                    bends[(k.spacing(p, a), k.spacing(q, b))] = sum(1 for t, dp, dq in quarters_on(pts) if t < m and (dp, dq) != (1, 1))
    ok = one_line and offsets == {0: {0}, 2: {2}}
    own["offsets"], own["bends"] = {s: sorted(v) for s, v in offsets.items()}, bends
    own["by_pair"] = {pq: (pq[0] + pq[1], 0 if (pq[0] + pq[1]) % 4 == 0 else 2) for pq in pairs}
    say("is" if ok else "is-not", f"bi-coupling by me 1 with me 1, both observing, at all {count:,} locations: from the two both dots are "
        "two quarters of a round on a moment, the podal, on one straight line of two points; the dots in phase at sums of four times a number, and podal to "
        "one another at sums two more, at all locations")
    lo, hi = min(bends.values()), max(bends.values())
    say("is" if lo > 0 else "is-not", f"before the two the co-sequencing bends: at all {P * Q} locations of the {P} and the {Q}, at {lo} to {hi} "
        "moments with quarters on other-than one apiece: a stay, two quarters, or one quarter and two")

    # 3 · the 5 and the 7 from spacings 0 and 0: the cells, the quarters
    r, m = c.the_round(ns, *k.at(P, Q, 1, 1))
    pts = dots(ns, *k.at(P, Q, 1, 1), P, Q, 31)
    cells = {}
    for t, x, y in pts:
        cells.setdefault((x, y), []).append(t)
    own["path"] = {"from": m, "cells": cells, "quarters": quarters_on(pts)}

    # 4 · the 76th's rounds torusing, side by side: a straight line
    lines76, own76 = c.checks(root)
    cells76 = own76["side"]["cells"]
    a76, b76 = own76["side"]["a"], own76["side"]["b"]
    ok = all(cells76[i] == (i % a76, i % b76) for i in range(len(cells76))) and len(cells76) == own76["side"]["both"]
    own["rounds"] = {"a": a76, "b": b76, "cells": cells76}
    say("is" if ok else "is-not", f"the 76th's rounds torusing, a 3 and a 5 side by side: their states a straight line of their torusing surface, at {len(cells76)} cells, "
        f"{len(cells76) // a76} times round the {a76} and {len(cells76) // b76} times round the {b76}")

    # 4b · v412primes' asking: a coupling at other mes, and at a two with a crossed number
    def coupled_at(p, q, i, j):
        soc, routes = c.spiral(p, "A")
        sb, rb = c.spiral(q, "B")
        soc.update(sb); routes.update(rb)
        routes[(("A", i), 10)] = ("B", j)
        routes[(("B", j), 10)] = ("A", i)
        return soc, routes
    other_mes = True
    for i in range(1, P + 1):
        for j in range(1, Q + 1):
            r, m = c.the_round(ns, *coupled_at(P, Q, i, j))
            other_mes &= r == 2 and m == k.said_moment(P, Q, (i - 1) % P, (j - 1) % Q)
    crossed_pairs = [pq for pq in itertools.combinations([3, 5, 7, 9, 11, 13, 15], 2) if 9 in pq or 15 in pq]
    crossed_count, crossed_ok = 0, True
    for p, q in crossed_pairs:
        for a in range(1, p + 1):
            for b in range(1, q + 1):
                r, m = c.the_round(ns, *k.at(p, q, a, b))
                crossed_count += 1
                crossed_ok &= r == 2 and m == k.said_moment(p, q, k.spacing(p, a), k.spacing(q, b))
                late = [x for x in dots(ns, *k.at(p, q, a, b), p, q, m + 6) if x[0] >= m]
                crossed_ok &= {(x - y) % 4 for _, x, y in late} == {0 if (p + q) % 4 == 0 else 2}
    own["crossed"] = (crossed_count, len(crossed_pairs))
    say("is" if other_mes and crossed_ok else "is-not", f"v412primes' asking: a coupling at other mes, me i of the {P} with me j of the {Q}, one − "
        f"at me 1 apiece, is a location of the 77th, the spacings the mes along from me 1 to the coupling mes: at all {P * Q}, the two at the moment "
        f"the spacings set. At a crossed number too: at all {crossed_count:,} locations of {len(crossed_pairs)} pairs with 9 or 15, the two, its "
        "moment by the spacings, and the dots' line by the sum, as at newborns")

    # 5 · a partner's word of 24 November, and Exhibit ONE's across
    said = lambda text, words: text in words
    page = os.path.join(root, "incoming", "v406all2-2", "For_Exhibit_THIRTY-TWO_what_the_exploring_of_a_me_by_nand_brings.md")
    words = open(page, encoding="utf-8").read() if os.path.exists(page) else ""
    ok = said("A me-parity is an other-than-other-than-all-parity.", words) and said("across with 6-now-co-possibling and 10-next-co-possibling", src)
    say("is" if ok else "is-not", "a partner's word of 24 November, in v406all2-2's page for Exhibit THIRTY-TWO: *A me-parity is an "
        "other-than-other-than-all-parity.* The two universes co-sequence by their me 1s, me-parities, across with 10-next-co-possibling, Exhibit ONE's")

    # 6 · the set's drawings, their words
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 78]
    def words_of(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"circle by its circle", words_of(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: two dots on the 74th's circle by its "
        "circle, a straight line of it their co-sequencing, in none")

    say("placing", "the torusing surface of two dots as four by four cells, its edges folded twice; the quarters on a moment; a table of sums; the 76th's "
        "rounds torusing, small: the drawing's own")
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
