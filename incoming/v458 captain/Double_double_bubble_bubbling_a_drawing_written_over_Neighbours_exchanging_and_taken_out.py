"""Double double bubble bubbling, at 4.2 of The Prime and Other-than Numbers, One binary, other-than-the-other-ing each other.

A candidate drawing, deciding nothing. Its labels are numbers, natural names and the words of the rows of the numbers.
- Nine same-named numbers, 0 to 8, each living in its same place at each now, with its one before and its one after.
- Nine same-named things, each with a number at each now; a line is a thing going on, a row is a now.
- Possibling next: each even number with its one after. Co-possibling next: each odd number with its one after.
- Then same or next. Same: the lower thing is with the lower number, and each of the two is with its same thing.
  Next: each of the two is with the other's thing.
- At the top each number is with the thing of its far side. Each two lines cross once.
  Then each number is with its same-named thing, and all is same.
Its prior is beside it, the same name with a leading zzz.
Run: python3 -I gathering-value/drawings/The_Prime_and_Other-than_Numbers_double_double_bubble_bubbling.py > gathering-value/drawings/The_Prime_and_Other-than_Numbers_double_double_bubble_bubbling.svg
     python3 -I gathering-value/drawings/The_Prime_and_Other-than_Numbers_double_double_bubble_bubbling.py check
"""
import sys

W, H = 1000, 880
NUMBERS = list(range(9))
TOP = [8 - k for k in NUMBERS]            # each number with the thing of its far side


def with_its_one_after(gap):
    """the numbers that are with their one after: each even number when possibling next, each odd number when co-possibling next."""
    return [k for k in NUMBERS[:-1] if k % 2 == (0 if gap % 2 else 1)]


def nows(top):
    """each now after the top: the things in the numbers' places, the numbers with their one after, and those of them going next.
    It goes on to a possibling next and a co-possibling next that are each all same."""
    row, out, gap, same = list(top), [], 0, 0
    while same < 2:
        gap += 1
        asked = with_its_one_after(gap)
        nexts = [k for k in asked if row[k] > row[k + 1]]
        for k in nexts:
            row[k], row[k + 1] = row[k + 1], row[k]
        same = 0 if nexts else same + 1
        out.append((list(row), asked, nexts))
    return out


def check():
    is_, of = 0, 0

    def say(what, ok):
        nonlocal is_, of
        of += 1
        is_ += bool(ok)
        print(("is      " if ok else "is not  ") + what)

    rs = nows(TOP)
    say("at the top each number is with the thing of its far side, the two adding to 8", all(k + TOP[k] == 8 for k in NUMBERS))
    say("possibling next is each even number with its one after, co-possibling next each odd number with its one after",
        with_its_one_after(1) == [0, 2, 4, 6] and with_its_one_after(2) == [1, 3, 5, 7])
    row, crossed = list(TOP), []
    for after, asked, nexts in rs:
        crossed += [tuple(sorted((row[k], row[k + 1]))) for k in nexts]
        row = after
    say("each two things cross once", sorted(crossed) == [(a, b) for a in NUMBERS for b in NUMBERS if a < b])
    say("then each number is with its same-named thing", rs[-1][0] == NUMBERS)
    say("and all is same: a possibling next and a co-possibling next with no next", not rs[-1][2] and not rs[-2][2] and bool(rs[-3][2]))
    print(f"{is_} of {of} is")
    return is_ == of


def shade(n):
    """a thing's colour, light with 0 and dark with 8."""
    lo, hi = (201, 220, 242), (18, 59, 122)
    return "#" + "".join(f"{round(a + (b - a) * n / 8):02x}" for a, b in zip(lo, hi))


def draw():
    o = []
    a = o.append
    rs = nows(TOP)
    rows = [list(TOP)] + [r[0] for r in rs]
    x0, dx, yh, y0, dy = 300, 58, 122, 176, 44
    X = lambda k: x0 + k * dx
    Y = lambda r: y0 + r * dy
    yf = Y(len(rows) - 1) + 52
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
    a('<title>Double double bubble bubbling</title>')
    a('<desc>Nine same-named numbers, 0 to 8, each living in its same place at each now. Nine same-named things, each with a number at each now. '
      'Possibling next is each even number with its one after, co-possibling next each odd number with its one after, then same or next. '
      'From each number with the thing of its far side, each two things cross once, and then each number is with its same-named thing.</desc>')
    a(f'<rect width="{W}" height="{H}" fill="white"/>')
    a(f'<text x="{W / 2}" y="38" text-anchor="middle" font-size="22">Double double bubble bubbling</text>')
    a(f'<text x="{W / 2}" y="62" text-anchor="middle" font-size="13" fill="#555">nine same-named numbers, 0 to 8, each living in its same place · '
      'nine same-named things, each with a number at each now</text>')
    a(f'<text x="{W / 2}" y="82" text-anchor="middle" font-size="13" fill="#555">a row is a now · a line is a thing going on · '
      'a shaded two are a number with its one after</text>')
    for k in NUMBERS:                            # a number, living in its same place at each now
        a(f'<line x1="{X(k)}" y1="{yh}" x2="{X(k)}" y2="{yf}" stroke="#bbb" stroke-width="1" stroke-dasharray="1 5"/>')
    for r, (after, asked, nexts) in enumerate(rs, 1):
        for k in asked:
            a(f'<rect x="{X(k) - 23}" y="{Y(r - 1) + 15}" width="{dx + 46}" height="{dy - 30}" rx="7" fill="#f1eee7"/>')
    for n in NUMBERS:                            # a thing's line, going on now by now
        d = ""
        for r in range(1, len(rows)):
            xa, xb = X(rows[r - 1].index(n)), X(rows[r].index(n))
            ya, yb = Y(r - 1), Y(r)
            d += f"M {xa} {ya} " + (f"L {xb} {yb} " if xa == xb else f"C {xa} {ya + dy * 0.55}, {xb} {yb - dy * 0.55}, {xb} {yb} ")
        a(f'<path d="{d.strip()}" fill="none" stroke="{shade(n)}" stroke-width="3.2"/>')
    for r, (after, asked, nexts) in enumerate(rs, 1):
        ym = (Y(r - 1) + Y(r)) / 2
        for k in nexts:
            a(f'<circle cx="{X(k) + dx / 2}" cy="{ym}" r="3.6" fill="#c0392b"/>')
        a(f'<text x="{X(0) - 44}" y="{ym + 4}" text-anchor="end" font-size="12.5" fill="#444">{"possibling next" if r % 2 else "co-possibling next"}</text>')
        a(f'<text x="{X(8) + 44}" y="{ym + 4}" text-anchor="start" font-size="12.5" fill="{"#c0392b" if nexts else "#777"}">{"next" if nexts else "same"}</text>')
    for r, row in enumerate(rows):
        for k, n in enumerate(row):
            a(f'<circle cx="{X(k)}" cy="{Y(r)}" r="13" fill="{shade(n)}" stroke="white" stroke-width="1.5"/>')
            a(f'<text x="{X(k)}" y="{Y(r) + 4.5}" text-anchor="middle" font-size="12.5" font-weight="bold" '
              f'fill="{"#122b55" if n < 4 else "white"}">{n}</text>')
    for y, words in ((yh, "the numbers"), (yf, "the numbers")):
        for k in NUMBERS:
            a(f'<rect x="{X(k) - 14}" y="{y - 14}" width="28" height="28" rx="3" fill="#222"/>')
            a(f'<text x="{X(k)}" y="{y + 5}" text-anchor="middle" font-size="14" font-weight="bold" fill="white">{k}</text>')
        a(f'<text x="{X(0) - 44}" y="{y + 4}" text-anchor="end" font-size="12.5" font-weight="bold" fill="#222">{words}</text>')
    a(f'<text x="{X(8) + 44}" y="{Y(0) + 4}" text-anchor="start" font-size="12.5" fill="#444">each with its far side</text>')
    a(f'<text x="{X(8) + 44}" y="{Y(len(rows) - 1) + 4}" text-anchor="start" font-size="12.5" fill="#444">each with its same-named</text>')
    ty = yf + 50
    for i, s in enumerate(["Each number is living in its same place at each now, with its one before and its one after.",
                           "Possibling next: each even number with its one after. Co-possibling next: each odd number with its one after.",
                           "Then same or next. Same: the lower thing is with the lower number, and each of the two is with its same thing.",
                           "Next: each of the two is with the other's thing.",
                           "From each number with the thing of its far side, each two lines cross once; "
                           "then each number is with its same-named thing, and all is same."]):
        a(f'<text x="{W / 2}" y="{ty + i * 23}" text-anchor="middle" font-size="13.5" fill="#222">{s}</text>')
    a('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        sys.exit(0 if check() else 1)
    print(draw())
