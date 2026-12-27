"""Neighbours exchanging, each pair once, at 4.2 of The Prime and Other-than Numbers, One binary, other-than-the-other-ing each other.

A candidate drawing, deciding nothing. Nine numbers, 0 to 8, a row a round, a line a number going on.
- Two neighbours ask one is-or-is-not: is the lower of us two on the prior side. If it is not, the two exchange.
- No number knows the order. Rounds alternate the two pairings of neighbours, and each pair of a round asks at once.
- An exchange changes the order of its own two numbers and of no other two, so an exchange resolves one pair:
  the exchanges are as many as the pairs out of order, and no pair exchanges twice.
- Left, each of the thirty-six pairs out of order: each number exchanges once with each other number.
- Right, a disorder of fewer pairs: the same asking brings it to the same order.
Run: python3 -I gathering-value/drawings/The_Prime_and_Other-than_Numbers_neighbours_exchanging_each_pair_once.py > gathering-value/drawings/The_Prime_and_Other-than_Numbers_neighbours_exchanging_each_pair_once.svg
     python3 -I gathering-value/drawings/The_Prime_and_Other-than_Numbers_neighbours_exchanging_each_pair_once.py check
"""
import sys
from itertools import permutations

W, H = 1200, 745
STARTS = ([8, 7, 6, 5, 4, 3, 2, 1, 0], [4, 8, 0, 5, 2, 7, 1, 6, 3])


def out_of_order(row):
    """the pairs of a row with the higher number on the prior side."""
    return [(row[i], row[j]) for i in range(len(row)) for j in range(i + 1, len(row)) if row[i] > row[j]]


def rounds(start):
    """each round: the row it ends with, the pairs of places asked, and the places exchanging. It ends with a round of the
    first pairing and a round of the second each exchanging nothing."""
    row, out, r, quiet = list(start), [], 0, 0
    while quiet < 2:
        r += 1
        asked = [(i, i + 1) for i in range(0 if r % 2 else 1, len(row) - 1, 2)]
        done = [(i, j) for i, j in asked if row[i] > row[j]]
        for i, j in done:
            row[i], row[j] = row[j], row[i]
        quiet = 0 if done else quiet + 1
        if done:
            out.append((list(row), asked, done))
    return out


def reading(start):
    """the exchanges of a start, as pairs of numbers, and whether it comes to order."""
    row, pairs = list(start), []
    for after, asked, done in rounds(start):
        pairs += [tuple(sorted((row[i], row[j]))) for i, j in done]
        row = after
    return pairs, row == sorted(start)


def check():
    is_, of = 0, 0

    def say(what, ok):
        nonlocal is_, of
        of += 1
        is_ += bool(ok)
        print(("is      " if ok else "is not  ") + what)

    for start in STARTS:
        pairs, ordered = reading(start)
        n = len(out_of_order(start))
        say(f"{' '.join(map(str, start))}: it comes to order", ordered)
        say(f"{' '.join(map(str, start))}: {n} pairs out of order and {len(pairs)} exchanges, each of a pair out of order",
            len(pairs) == n and sorted(pairs) == sorted(tuple(sorted(p)) for p in out_of_order(start)))
        say(f"{' '.join(map(str, start))}: no pair exchanges twice", len(set(pairs)) == len(pairs))
    say("each of the thirty-six pairs of nine numbers is out of order with the left start", len(out_of_order(STARTS[0])) == 36)
    five = [reading(p) for p in permutations(range(5))]
    say("each disorder of five numbers, all 120: it comes to order, its exchanges its pairs out of order, each once",
        all(ok and len(pairs) == len(set(pairs)) == len(out_of_order(p)) for (pairs, ok), p in zip(five, permutations(range(5)))))
    print(f"{is_} of {of} is")
    return is_ == of


def shade(n):
    """a number's colour, light with 0 and dark with 8."""
    lo, hi = (201, 220, 242), (18, 59, 122)
    return "#" + "".join(f"{round(a + (b - a) * n / 8):02x}" for a, b in zip(lo, hi))


def draw():
    o = []
    a = o.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
    a('<title>Neighbours exchanging, each pair once</title>')
    a('<desc>Nine numbers, 0 to 8, in a disorder. Each round two neighbours ask whether the lower of the two is on the prior side, '
      'and exchange if it is not. The exchanges are as many as the pairs out of order, and no pair exchanges twice.</desc>')
    a(f'<rect width="{W}" height="{H}" fill="white"/>')
    a(f'<text x="{W / 2}" y="38" text-anchor="middle" font-size="22">Neighbours exchanging: a disorder to order, each pair once</text>')
    a(f'<text x="{W / 2}" y="62" text-anchor="middle" font-size="13" fill="#555">nine numbers, 0 to 8 · a row a round · '
      'a shaded pair is asked · a red dot is an exchange, a red number a round\'s exchanges</text>')
    y0, dy, dx = 150, 46, 50
    for x0, start, head in ((120, STARTS[0], "Each of the thirty-six pairs out of order"), (690, STARTS[1], "A disorder of fewer pairs")):
        rs = rounds(start)
        X = lambda i: x0 + i * dx
        Y = lambda r: y0 + r * dy
        a(f'<text x="{X(4)}" y="{y0 - 42}" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#222">{head}</text>')
        a(f'<text x="{X(0) - 22}" y="{y0 - 20}" text-anchor="start" font-size="11.5" fill="#777">the prior side</text>')
        a(f'<text x="{X(8) + 22}" y="{y0 - 20}" text-anchor="end" font-size="11.5" fill="#777">the next side</text>')
        rows = [list(start)] + [r[0] for r in rs]
        for r, (after, asked, done) in enumerate(rs, 1):
            for i, j in asked:
                a(f'<rect x="{X(i) - 21}" y="{Y(r - 1) + 15}" width="{dx + 42}" height="{dy - 30}" rx="8" fill="#f1eee7"/>')
        for n in range(9):                       # a number's line, going on round by round
            d = ""
            for r in range(1, len(rows)):
                xa, xb = X(rows[r - 1].index(n)), X(rows[r].index(n))
                ya, yb = Y(r - 1), Y(r)
                d += f"M {xa} {ya} " + (f"L {xb} {yb} " if xa == xb else f"C {xa} {ya + dy * 0.55}, {xb} {yb - dy * 0.55}, {xb} {yb} ")
            a(f'<path d="{d.strip()}" fill="none" stroke="{shade(n)}" stroke-width="3.2"/>')
        for r, (after, asked, done) in enumerate(rs, 1):
            for i, j in done:
                a(f'<circle cx="{(X(i) + X(j)) / 2}" cy="{(Y(r - 1) + Y(r)) / 2}" r="3.6" fill="#c0392b"/>')
            a(f'<text x="{X(0) - 34}" y="{Y(r) + 4}" text-anchor="end" font-size="12" fill="#666">round {r}</text>')
            a(f'<text x="{X(8) + 34}" y="{(Y(r - 1) + Y(r)) / 2 + 4}" text-anchor="start" font-size="12" fill="#c0392b">{len(done)}</text>')
        a(f'<text x="{X(0) - 34}" y="{Y(0) + 4}" text-anchor="end" font-size="12" fill="#666">a disorder</text>')
        for r, row in enumerate(rows):
            for i, n in enumerate(row):
                a(f'<circle cx="{X(i)}" cy="{Y(r)}" r="13" fill="{shade(n)}" stroke="white" stroke-width="1.5"/>')
                a(f'<text x="{X(i)}" y="{Y(r) + 4.5}" text-anchor="middle" font-size="12.5" font-weight="bold" '
                  f'fill="{"#122b55" if n < 4 else "white"}">{n}</text>')
        n, e = len(out_of_order(start)), sum(len(r[2]) for r in rs)
        yb = Y(len(rows) - 1) + 40
        a(f'<text x="{X(4)}" y="{yb}" text-anchor="middle" font-size="13.5" fill="#222">{n} pairs out of order · {e} exchanges · '
          f'{len(rs)} rounds · no pair exchanges twice</text>')
    ty = y0 + 9 * dy + 96
    for i, s in enumerate(["Two neighbours ask one is-or-is-not: is the lower of us two on the prior side. If it is not, the two exchange.",
                           "No number knows the order. An exchange changes the order of its own two numbers and of no other two, so an exchange resolves one pair.",
                           "Rounds alternate the two pairings of neighbours, and each pair of a round asks at once. "
                           "With each pair out of order, each number exchanges once with each other number."]):
        a(f'<text x="{W / 2}" y="{ty + i * 23}" text-anchor="middle" font-size="13.5" fill="#222">{s}</text>')
    a('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        sys.exit(0 if check() else 1)
    print(draw())
