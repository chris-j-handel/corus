"""The box of now with its two bows, at 6.3 of The Prime and Other-than Numbers, The box of now, and its four places.

A candidate drawing, deciding nothing. Each mark is a number or one of the seventeen names; each line is a connection of sequencing.
- Sixteen names go round one path of two bows; 17 is a next 1. The eight now names are one bow, the eight next names the other.
- A place is half a step from each between: 4)(5 and 12)(13 are the far ends, 8)(9 and 16)(17 the crossing. No number is at a between.
- 8 up is left with right. 9 less, with the now names, and 25 less, with the next names, are above with below.
  17 less is through the crossing. Each is executed here from the places, nothing given.
- Four rings of four, 1-9-8-16, 2-15-7-10, 3-11-6-14 and 4-13-5-12, each add to 34; with 0 and 17 the ring about the crossing is six.
- The box at the crossing is nine places, 0 to 8 in rows of three, read from the bottom left: its evens are its two crossing lines,
  its odds are each between two evens, and its four lines through 4 step by 1, 2, 3 and 4.
  0 to 440 in rows of 21 is this form again, 220 at the centre, its four lines stepping by 1, 20, 21 and 22.
Its prior is beside it, the same name with a leading zzz: a working drawing with the bows named prior and next, the discs and the selves.
Run: python3 -I gathering-value/drawings/The_Prime_and_Other-than_Numbers_the_box_of_now_with_its_two_bows.py > gathering-value/drawings/The_Prime_and_Other-than_Numbers_the_box_of_now_with_its_two_bows.svg
     python3 -I gathering-value/drawings/The_Prime_and_Other-than_Numbers_the_box_of_now_with_its_two_bows.py check
"""
import sys
from math import pi, sin, cos, atan2
from html import escape

NAMES = {1: "now-existing", 2: "now-possibling", 3: "now-co-observing", 4: "now-co-same-existing", 5: "now-co-existing",
         6: "now-co-possibling", 7: "now-observing", 8: "now-same-existing", 9: "next-co-discovering", 10: "next-co-possibling",
         11: "next-co-observing", 12: "next-co-same-existing", 13: "next-discovering", 14: "next-possibling",
         15: "next-observing", 16: "next-same-existing", 17: "next-existing"}
W, H = 1200, 960
CX, CY, A, SY = 600.0, 372.0, 440.0, 1.55
RING = {1: "#c0392b", 2: "#2a5db0", 3: "#2a8a5a", 4: "#7a4fb0"}


def at(t):
    """a point of the path of two bows, the crossing at (CX, CY)."""
    d = 1 + sin(t) ** 2
    return CX + A * cos(t) / d, CY + SY * A * sin(t) * cos(t) / d


def place(n):
    """the place of a number, half a step from each between."""
    return at(pi / 2 + (2 * n - 1) * pi / 16)


def ring(n):
    """which ring of four a number of 1 to 16 is with: 1 about the crossing, 4 at the far ends."""
    return min(n, 9 - n) if n <= 8 else min(n - 8, 17 - n)


def rings():
    """the rings, each stepped from its lowest number by 8 up and 17 less in turn, 8 up first from 1 and 3, 17 less first from 2 and 4."""
    out = []
    for k in range(1, 5):
        r, n, up = [k], k, k % 2 == 1
        while True:
            n = (n + 8 if n <= 8 else n - 8) if up else 17 - n
            up = not up
            if n == k:
                break
            r.append(n)
        out.append(r)
    return out


def near(p, q):
    return abs(p[0] - q[0]) < 1e-6 and abs(p[1] - q[1]) < 1e-6


def check():
    is_, of = 0, 0

    def say(what, ok):
        nonlocal is_, of
        of += 1
        is_ += bool(ok)
        print(("is      " if ok else "is not  ") + what)

    P = {n: place(n) for n in range(1, 17)}
    say("8 up is left with right, 1 to 8 each with its number 8 up",
        all(near(P[n + 8], (2 * CX - P[n][0], P[n][1])) for n in range(1, 9)))
    say("9 less is above with below, with the now names",
        all(near(P[9 - n], (P[n][0], 2 * CY - P[n][1])) for n in range(1, 9)))
    say("25 less is above with below, with the next names",
        all(near(P[25 - n], (P[n][0], 2 * CY - P[n][1])) for n in range(9, 17)))
    say("17 less is through the crossing, 1 to 16",
        all(near(P[17 - n], (2 * CX - P[n][0], 2 * CY - P[n][1])) for n in range(1, 17)))
    say("8 up and on with 17 less is 9 less; 17 less and on with 8 up is 25 less",
        all(17 - (n + 8) == 9 - n for n in range(1, 9)) and all((17 - n) + 8 == 25 - n for n in range(9, 17)))
    R = rings()
    say("four rings of four, each number of 1 to 16 with one ring: " + " · ".join("-".join(map(str, r)) for r in R),
        sorted(sum(R, [])) == list(range(1, 17)) and all(len(r) == 4 for r in R))
    say("each ring adds to 34", all(sum(r) == 34 for r in R))
    say("with 0 and 17 the ring about the crossing is six, 0-8-16-1-9-17, each with its next by 8 up or 17 less",
        all(abs(a - b) == 8 or a + b == 17 for a, b in zip([0, 8, 16, 1, 9, 17], [8, 16, 1, 9, 17, 0])))
    say("the crossing and the far ends are betweens, no number there",
        near(at(pi / 2), (CX, CY)) and near(at(3 * pi / 2), (CX, CY)) and all(not near(P[n], (CX, CY)) for n in P)
        and near(at(pi), (CX - A, CY)) and near(at(2 * pi), (CX + A, CY)))
    nine = [[r * 3 + c for c in range(3)] for r in range(3)]
    lines = [[3, 4, 5], [2, 4, 6], [1, 4, 7], [0, 4, 8]]
    say("the nine: four lines through 4, stepping by 1, 2, 3 and 4",
        [l[1] - l[0] for l in lines] == [1, 2, 3, 4] and all(l[2] - l[1] == l[1] - l[0] for l in lines))
    say("the nine: its evens are its corners and its centre, its odds each between two evens",
        all((nine[r][c] % 2 == 0) == ((r + c) % 2 == 0) for r in range(3) for c in range(3)))
    big = [[220 - 10 * s + i * s for i in range(21)] for s in (1, 20, 21, 22)]
    say("0 to 440 in rows of 21: 220 at the centre, four lines through it of 21 places, stepping by 1, 20, 21 and 22",
        all(l[10] == 220 and 0 <= l[0] and l[-1] <= 440 for l in big) and big[3][0] == 0 and big[3][-1] == 440
        and all(abs((l[i] // 21) - (l[i - 1] // 21)) <= 1 and abs((l[i] % 21) - (l[i - 1] % 21)) <= 1 for l in big for i in range(1, 21)))
    print(f"{is_} of {of} is")
    return is_ == of


def draw():
    o = []
    a = o.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
    a('<title>The box of now with its two bows</title>')
    a('<desc>Sixteen names round one path of two bows, 17 a next 1. 8 up is left with right, 9 less and 25 less are above with below, '
      '17 less is through the crossing. Four rings of four each add to 34. The box at the crossing is nine places, 0 to 8.</desc>')
    a(f'<rect width="{W}" height="{H}" fill="white"/>')
    a(f'<text x="{CX}" y="38" text-anchor="middle" font-size="22">The box of now with its two bows</text>')
    a(f'<text x="{CX}" y="62" text-anchor="middle" font-size="13" fill="#555">sixteen names round one path, 17 a next 1 · '
      'each mark a number or a name, each line a connection of sequencing</text>')

    def band(t0, t1, colour, width, steps=90):
        pts = [at(t0 + (t1 - t0) * i / steps) for i in range(steps + 1)]
        a(f'<polyline fill="none" stroke="{colour}" stroke-width="{width}" stroke-linejoin="round" points="'
          + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '"/>')

    out, back = "#efe9dc", "#d3c9b4"
    band(2 * pi, 5 * pi / 2, back, 30)          # 13 to 16, coming back, the strand passing under
    band(pi / 2, pi, out, 30)                   # 1 to 4, going out
    band(3 * pi / 2 - 0.2, 3 * pi / 2 + 0.2, "white", 40, 20)
    band(pi, 3 * pi / 2, back, 30)              # 5 to 8, coming back, the strand passing over
    band(3 * pi / 2, 2 * pi, out, 30)           # 9 to 12, going out
    pts = [at(pi / 2 + 2 * pi * i / 360) for i in range(361)]
    a('<polyline fill="none" stroke="#8a8272" stroke-width="1.1" stroke-dasharray="5 4" points="'
      + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '"/>')
    for q in range(4):                           # the direction of going on, an arrow in each quarter
        t = pi / 2 + (2 * q + 1) * pi / 4
        (x, y), (x2, y2) = at(t), at(t + 0.01)
        g = atan2(y2 - y, x2 - x) * 180 / pi
        a(f'<path d="M 9 0 L -6 -6 L -6 6 Z" fill="#6f6857" transform="translate({x:.1f},{y:.1f}) rotate({g:.1f})"/>')

    a(f'<line x1="{CX}" y1="{CY - 268}" x2="{CX}" y2="{CY + 268}" stroke="#777" stroke-width="1" stroke-dasharray="1 5"/>')
    a(f'<line x1="{CX - A - 8}" y1="{CY}" x2="{CX + A + 8}" y2="{CY}" stroke="#777" stroke-width="1" stroke-dasharray="1 5"/>')
    a(f'<text x="{CX}" y="{CY - 276}" text-anchor="middle" font-size="12.5" fill="#444">8 up turns about this line: left with right</text>')
    a(f'<text x="{CX}" y="{CY + 288}" text-anchor="middle" font-size="12.5" fill="#444">17 less turns about the crossing</text>')
    for sx, fold, names in ((-1, "9 less", "the bow of the now names, 1 to 8"), (1, "25 less", "the bow of the next names, 9 to 16")):
        a(f'<text x="{CX + sx * 245}" y="{CY - 9}" text-anchor="middle" font-size="12.5" fill="#444">{fold} turns about this line: above with below</text>')
        a(f'<text x="{CX + sx * 245}" y="{CY + 21}" text-anchor="middle" font-size="12.5" fill="#444">{names}</text>')
    a(f'<text x="{CX - A - 24}" y="{CY + 4}" text-anchor="end" font-size="12.5" fill="#444">4)(5</text>')
    a(f'<text x="{CX + A + 24}" y="{CY + 4}" text-anchor="start" font-size="12.5" fill="#444">12)(13</text>')

    P = {n: place(n) for n in range(1, 17)}
    for k in range(1, 5):                        # a ring's sides, 8 up across and 9 less or 25 less up and down
        dx, dy = CX - P[k][0], CY - P[k][1]
        a(f'<rect x="{CX - dx:.1f}" y="{CY - dy:.1f}" width="{2 * dx:.1f}" height="{2 * dy:.1f}" fill="none" stroke="{RING[k]}" '
          'stroke-width="1.2" stroke-dasharray="2 4" opacity="0.6"/>')
    for n in range(1, 9):                        # 17 less, through the crossing
        (x, y), (x2, y2) = P[n], P[17 - n]
        a(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{RING[ring(n)]}" stroke-width="1" opacity="0.28"/>')
    a(f'<circle cx="{CX}" cy="{CY}" r="10" fill="white" stroke="#333" stroke-width="1.4"/>')
    a(f'<text x="{CX}" y="{CY + 4}" text-anchor="middle" font-size="11.5" fill="#333">0</text>')

    for n in range(1, 17):
        x, y = P[n]
        a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="18" fill="white" stroke="{RING[ring(n)]}" stroke-width="3.5"/>')
        a(f'<text x="{x:.1f}" y="{y + 5.5:.1f}" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#222">{n}</text>')
        left, upper = n <= 8, n in (1, 2, 3, 4, 9, 10, 11, 12)
        if ring(n) == 4:
            lx, ly, anchor = (x - 27, y + 5, "end") if left else (x + 27, y + 5, "start")
        elif ring(n) == 1:
            lx, anchor = (x - 23, "end") if left else (x + 23, "start")
            ly = y + 27 if upper else y - 18
        elif ring(n) == 2:
            lx, anchor = (x + 27, "start") if left else (x - 27, "end")
            ly = y - 8 if upper else y + 17
        else:
            lx, ly, anchor = x, (y - 28 if upper else y + 41), "middle"
        a(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" font-size="13" fill="#333">{escape(NAMES[n])}</text>')

    a(f'<line x1="60" y1="672" x2="{W - 60}" y2="672" stroke="#ddd" stroke-width="1"/>')
    # the box, nine places
    a('<text x="60" y="700" font-size="13.5" font-weight="bold" fill="#222">The box: nine places, 0 to 8 in rows of three</text>')
    gx, gy, cell = 118, 898, 62

    def spot(m):
        return gx + (m % 3) * cell, gy - (m // 3) * cell

    for line, step, (lx, ly, anchor) in (([3, 4, 5], 1, (40, 4, "start")), ([2, 4, 6], 2, (-30, -26, "end")),
                                         ([1, 4, 7], 3, (0, -34, "middle")), ([0, 4, 8], 4, (30, -26, "start"))):
        (x, y), (x2, y2) = spot(line[0]), spot(line[2])
        ex, ey = (x2 - x) * 0.2, (y2 - y) * 0.2
        a(f'<line x1="{x - ex:.1f}" y1="{y - ey:.1f}" x2="{x2 + ex:.1f}" y2="{y2 + ey:.1f}" stroke="#888" stroke-width="1.3"/>')
        a(f'<text x="{x2 + lx}" y="{y2 + ly}" text-anchor="{anchor}" font-size="12.5" fill="#444">by {step}</text>')
    for m in range(9):
        x, y = spot(m)
        even = m % 2 == 0
        a(f'<circle cx="{x}" cy="{y}" r="17" fill="{"white" if even else "#222"}" stroke="#222" stroke-width="2"/>')
        a(f'<text x="{x}" y="{y + 5.5}" text-anchor="middle" font-size="15.5" font-weight="bold" fill="{"#222" if even else "white"}">{m}</text>')

    # the connections, each executed from the numbers
    tx, ty, dy = 400, 700, 23
    pairs = lambda ns, f: " · ".join(f"{n}–{f(n)}" for n in ns)
    rows = [("8 up", "left with right: " + pairs(range(1, 9), lambda n: n + 8)),
            ("9 less", "above with below, the now names: " + pairs(range(1, 5), lambda n: 9 - n)),
            ("25 less", "above with below, the next names: " + pairs(range(9, 13), lambda n: 25 - n)),
            ("17 less", "through the crossing: " + pairs(range(1, 9), lambda n: 17 - n))]
    for i, (head, rest) in enumerate(rows):
        a(f'<text x="{tx}" y="{ty + i * dy}" font-size="13.5" fill="#222"><tspan font-weight="bold">{head}</tspan> · {escape(rest)}</text>')
    R = rings()
    y = ty + 4 * dy
    a(f'<text x="{tx}" y="{y}" font-size="13.5" fill="#222">Four rings of four, each adding to {sum(R[0])}: '
      + " · ".join(f'<tspan fill="{RING[k + 1]}" font-weight="bold">{"-".join(map(str, r))}</tspan>' for k, r in enumerate(R)) + '</text>')
    more = ["With 0 and 17 the ring about the crossing is six: 0-8-16-1-9-17. 17 is a next 1.",
            "No number is at a between: 4)(5 and 12)(13 are the far ends, 8)(9 and 16)(17 the crossing.",
            "",
            "The box: its evens, 0 2 4 6 8, are its two crossing lines, 0-4-8 and 2-4-6, as the two strands cross;",
            "its odds, 1 3 5 7, are each between two evens. Two lines of evens through 4: two in, two out, and 4 the fifth.",
            "0 to 440 in rows of 21 is this form again: 220 at the centre, its four lines stepping by 1, 20, 21 and 22."]
    for i, s in enumerate(more):
        if s:
            a(f'<text x="{tx}" y="{y + (i + 1) * dy}" font-size="13.5" fill="#222">{escape(s)}</text>')
    a('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        sys.exit(0 if check() else 1)
    print(draw())
