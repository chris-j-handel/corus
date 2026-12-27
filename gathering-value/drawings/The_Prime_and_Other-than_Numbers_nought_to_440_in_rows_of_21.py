"""Nought to 440 in rows of 21, at 6.1 of The Prime and Other-than Numbers, Seventeen names, every part of the device.

A candidate drawing, deciding nothing. Each of the 441 numbers is one cell, read from the bottom left, forward as up.
- Its form is the box's nine again, 0 to 8 in rows of three: evens across, each odd between evens, one number at the centre, 220,
  and four lines through the centre, stepping by 1, 20, 21 and 22.
- 440 less is through the centre: each number with its far side. A prime with a prime at its far side is filled.
- By rounds of sixteen each number from 1 has one of the sixteen names; an odd number's cell is tinted, one tint with a now name,
  1 3 5 7, and one with a next name, 9 11 13 15. 440 is twenty-seven rounds and a half, its name 8, at the crossing of the two bows.
The primes are executed here from the loops alone: a number from 2 on is living if no loop of a smaller living number arrives at it.
Run: python3 -I gathering-value/drawings/The_Prime_and_Other-than_Numbers_nought_to_440_in_rows_of_21.py > gathering-value/drawings/The_Prime_and_Other-than_Numbers_nought_to_440_in_rows_of_21.svg
     python3 -I gathering-value/drawings/The_Prime_and_Other-than_Numbers_nought_to_440_in_rows_of_21.py check
"""
import sys

W, H = 1200, 880
K, N = 21, 440
X0, Y0, C = 56, 818, 33          # the centre of the cell of 0, and a cell's side
NOW, NEXT = "#f3e3c3", "#cfe0f5"


def living(n):
    """the loops: a number from 2 on is living if no loop of a smaller living number arrives at it."""
    reached, out = set(), []
    for k in range(2, n + 1):
        if k not in reached:
            out.append(k)
            reached.update(range(k * k, n + 1, k))
    return out


PRIMES = set(living(N))
PAIRS = [(n, N - n) for n in range(1, N // 2) if n in PRIMES and N - n in PRIMES]


def cell(n):
    """a number's row from the bottom and its place along the row."""
    return n // K, n % K


def name(n):
    """a number's name by rounds of sixteen, 1 to 16; nought has none."""
    return (n - 1) % 16 + 1 if n else 0


def lines():
    return {s: [N // 2 - 10 * s + i * s for i in range(K)] for s in (1, 20, 21, 22)}


def check():
    is_, of = 0, 0

    def say(what, ok):
        nonlocal is_, of
        of += 1
        is_ += bool(ok)
        print(("is      " if ok else "is not  ") + what)

    say("441 numbers, 0 to 440, a cell each, 21 rows of 21", sorted(cell(n) for n in range(N + 1)) == [(r, c) for r in range(K) for c in range(K)])
    say("220 is the centre", cell(220) == (10, 10))
    say("evens across, each odd between evens: a number is even where its row and its place along are both even or both odd",
        all((n % 2 == 0) == ((cell(n)[0] + cell(n)[1]) % 2 == 0) for n in range(N + 1)))
    L = lines()
    say("four lines through 220, of 21 places each, stepping by 1, 20, 21 and 22, each going one cell on at a step",
        all(l[10] == 220 and len(l) == K and all(max(abs(cell(l[i])[0] - cell(l[i - 1])[0]), abs(cell(l[i])[1] - cell(l[i - 1])[1])) == 1
                                                 for i in range(1, K)) for l in L.values()))
    say("440 less is through the centre, each number with its far side",
        all(cell(N - n) == (K - 1 - cell(n)[0], K - 1 - cell(n)[1]) for n in range(N + 1)))
    say(f"{len(PAIRS)} pairs are a prime with a prime: " + ", ".join(f"{a} with {b}" for a, b in PAIRS), len(PAIRS) == 14)
    count = {k: sum(1 for n in range(1, N + 1) if name(n) == k) for k in range(1, 17)}
    say("by rounds of sixteen: each now name, 1 to 8, with 28 numbers, each next name, 9 to 16, with 27; 440 with 8",
        all(count[k] == 28 for k in range(1, 9)) and all(count[k] == 27 for k in range(9, 17)) and name(N) == 8)
    say("a number and its name are odd together and even together", all(n % 2 == name(n) % 2 for n in range(1, N + 1)))
    print(f"{is_} of {of} is")
    return is_ == of


def draw():
    o = []
    a = o.append
    X = lambda n: X0 + cell(n)[1] * C
    Y = lambda n: Y0 - cell(n)[0] * C
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">')
    a('<title>Nought to 440 in rows of 21</title>')
    a('<desc>Each number from 0 to 440 is one cell, read from the bottom left. Evens across and odds between them, 220 at the centre, '
      'four lines through it stepping by 1, 20, 21 and 22. Primes are ringed, and a prime with a prime at its far side is filled.</desc>')
    a(f'<rect width="{W}" height="{H}" fill="white"/>')
    a('<text x="40" y="38" font-size="22">Nought to 440 in rows of 21</text>')
    a('<text x="40" y="62" font-size="13" fill="#555">each number a cell, read from the bottom left, forward as up · the form of the box\'s nine again, 220 at the centre</text>')
    for n in range(N + 1):
        fill = "white" if n % 2 == 0 else (NOW if name(n) <= 8 else NEXT)
        a(f'<rect x="{X(n) - C / 2}" y="{Y(n) - C / 2}" width="{C}" height="{C}" fill="{fill}" stroke="#d8d8d8" stroke-width="0.6"/>')
    for s, l in lines().items():
        a(f'<line x1="{X(l[0])}" y1="{Y(l[0])}" x2="{X(l[-1])}" y2="{Y(l[-1])}" stroke="#e0b73c" stroke-width="17" stroke-linecap="round" opacity="0.33"/>')
    a(f'<rect x="{X(220) - C / 2}" y="{Y(220) - C / 2}" width="{C}" height="{C}" fill="none" stroke="#222" stroke-width="2.6"/>')
    paired = {p for pair in PAIRS for p in pair}
    for n in range(N + 1):
        if n in paired:
            a(f'<circle cx="{X(n)}" cy="{Y(n)}" r="13.5" fill="#c0392b"/>')
        elif n in PRIMES:
            a(f'<circle cx="{X(n)}" cy="{Y(n)}" r="13.5" fill="none" stroke="#c0392b" stroke-width="1.6"/>')
        colour, weight = ("white", "bold") if n in paired else (("#222", "bold") if n in PRIMES or n == 220 else ("#555", "normal"))
        a(f'<text x="{X(n)}" y="{Y(n) + 3.8}" text-anchor="middle" font-size="10.5" font-weight="{weight}" fill="{colour}">{n}</text>')
    for s, l, (dx, dy, anchor) in ((1, lines()[1], (C / 2 + 8, 4, "start")), (21, lines()[21], (0, -C / 2 - 8, "middle")),
                                   (22, lines()[22], (C / 2 + 4, -C / 2 - 8, "start")), (20, lines()[20], (-C / 2 - 4, -C / 2 - 8, "end"))):
        a(f'<text x="{X(l[-1]) + dx}" y="{Y(l[-1]) + dy}" text-anchor="{anchor}" font-size="12" fill="#8a6d10">by {s}</text>')

    tx, ty = 800, 150
    key = [(f'<rect x="{tx}" y="{{y}}" width="18" height="18" fill="white" stroke="#bbb"/>', "an even number"),
           (f'<rect x="{tx}" y="{{y}}" width="18" height="18" fill="{NOW}" stroke="#bbb"/>', "an odd number with a now name: 1, 3, 5, 7"),
           (f'<rect x="{tx}" y="{{y}}" width="18" height="18" fill="{NEXT}" stroke="#bbb"/>', "an odd number with a next name: 9, 11, 13, 15"),
           (f'<circle cx="{tx + 9}" cy="{{c}}" r="8.5" fill="none" stroke="#c0392b" stroke-width="1.6"/>', "a prime"),
           (f'<circle cx="{tx + 9}" cy="{{c}}" r="8.5" fill="#c0392b"/>', "a prime with a prime at its far side"),
           (f'<rect x="{tx}" y="{{y}}" width="18" height="18" fill="none" stroke="#222" stroke-width="2.4"/>', "220, the centre"),
           (f'<line x1="{tx - 2}" y1="{{c}}" x2="{tx + 20}" y2="{{c}}" stroke="#e0b73c" stroke-width="12" stroke-linecap="round" opacity="0.4"/>',
            "a line through 220, stepping by 1, 20, 21 or 22")]
    for i, (mark, words) in enumerate(key):
        y = ty + i * 30
        a(mark.format(y=y, c=y + 9))
        a(f'<text x="{tx + 32}" y="{y + 14}" font-size="13.5" fill="#222">{words}</text>')
    y = ty + len(key) * 30 + 26
    text = ["Evens across, each odd between evens,",
            "as with the box's nine, 0 to 8 in rows of three.",
            "",
            "440 less is through the centre:",
            "each number with its far side.",
            f"{len(PAIRS)} pairs are a prime with a prime:",
            " · ".join(f"{p}–{q}" for p, q in PAIRS[:5]),
            " · ".join(f"{p}–{q}" for p, q in PAIRS[5:10]),
            " · ".join(f"{p}–{q}" for p, q in PAIRS[10:]),
            "One is with 439, a prime.",
            "",
            "By rounds of sixteen each number from 1 has",
            "one of the sixteen names, a now name 1 to 8",
            "or a next name 9 to 16.",
            "440 is twenty-seven rounds and a half:",
            "its name is 8, at the crossing of the two bows."]
    for i, s in enumerate(text):
        if s:
            a(f'<text x="{tx}" y="{y + i * 22}" font-size="13.5" fill="#222">{s}</text>')
    a('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        sys.exit(0 if check() else 1)
    print(draw())
