"""v411illustrating · a working view: a prime-priming surface explored, a parity across, a carry its own side.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_a_working_view_of_a_prime_priming_surface_explored.py A_WORKING_FOLDER .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_WORKING_FOLDER/a_working_view_a_prime_priming_surface_explored_preview.html A_VIEW.png

It is a working view and no drawing of the set: no number and no artboard are its own. It is with the 71st
drawing of v410illustrating, a partner's saying of 28 November explored: prime-priming surface into transmissioning
pixelation into open spaces in a prime universing from a local 0 me now. What it draws is executed by
`check_a_prime_priming_surface_explored.py`, opened here, and no view is made with an is-not. Its numbers are the
check's own.

Its placings, no execution says them: its four parts and its table side by side; a tint a crosser; an accent cell a
newborn's crossing; a white cell with a dark edge a newborn; a grey cell two newborns multiplied; an arc a fold.
Do no harm: it writes its preview and its words in the folder named, outside the set.
"""
import importlib.util, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the drawings' ink and accent, geom.py, of v406geodesic
from geom import INK, DEFAULT_ACCENT
spec = importlib.util.spec_from_file_location("the_check_of_a_surface_explored", os.path.join(HERE, "check_a_prime_priming_surface_explored.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(0)
WORK = sys.argv[1]; ROOT = sys.argv[2]
lines, own = c.checks(ROOT)
assert not [k for k, _ in lines if k == "is-not"], "the check is with an is-not: no view is made"

W, H = 1520, 1150
A = DEFAULT_ACCENT
GREY, PALE = "#4a5160", "#eef0f5"
TINT = {2: "#e6e9ef", 3: "#cdd2dc", 5: "#a3abb9"}
TWO = "#a3abb9"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []


def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')


def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"></rect>'


def least(n, primes=(2, 3, 5, 7, 11, 13)):
    return next((p for p in primes if n % p == 0), None)


f = lambda n: f"{n:,}"

# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "a working view, and no drawing of the set · a prime-priming surface explored · a partner's saying of 28 November · "
                 "with the 71st drawing, and v410primes' fold about the opener", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("A newborn is a local 0, a me-now: silent to its square, it opens at it.",
                       "A cell is across at the next round in copies, on a line at all of them or on no line at all.",
                       "One copy alone is at the newborn's 0, crossed: the open copies are the open spaces.")):
    over.append(word(60, 78 + 30 * i, 850, t, size=20, h=28))
over.append(word(920, 70, 580, "between Exhibit ONE and Exhibit THIRTY, with Natural Naming · concept for concept", weight=600, size=12.5))
for i, t in enumerate(("Natural Transmissioning · a parity across and a carry its own side; a +1 in neither alone",
                       "Natural Numbers · a seam and its +1; a sphere with one handle, its handle +1",
                       "v410illustrating, the 71st · a local 0, a cell in its copies, a universe",
                       "v410primes, 28 November · two multiplied, folded about the opener")):
    over.append(word(920, 92 + 18 * i, 590, t, size=11.8, h=16, color=GREY))

# ================= 1 · two rounds stay, torusing between: 6 by 5, the round of 30 =================
over.append(word(60, 196, 470, "1 · two rounds stay, torusing between: 6 by 5, the round of 30", weight=600, size=15))
over.append(word(60, 218, 470, "a column a cell of 6 · a row a cell of 5 · a number a cell of 30", size=12, color=GREY))
grid = own["grid65"]
GX, GY, CW, CH = 112, 256, 52, 38
over.append(word(60, 244, 48, "of 5 · of 6", size=10.5, h=14, color=GREY))
for col in range(6):
    over.append(word(GX + CW * col + CW / 2, 244, CW, str(col), "center", 600, 12, 14, GREY if col not in (1, 5) else INK))
for row in range(5):
    over.append(word(96, GY + CH * row + CH / 2, 30, str(row), "right", 600, 12, 14, GREY if row else A))
    for col in range(6):
        n = grid[row][col]; x, y = GX + CW * col, GY + CH * row
        open_col = col in (1, 5)
        if open_col and row == 0:
            s.append(box(x, y, CW, CH, A, A, 2, 1)); color, weight = "#ffffff", 600
        elif open_col:
            s.append(box(x, y, CW, CH, "#ffffff")); color, weight = INK, 600
        else:
            s.append(box(x, y, CW, CH, TINT[least(col if col else 6)])); color, weight = GREY, 400
        over.append(word(x + CW / 2, y + CH / 2, CW, str(n), "center", weight, 15, 22, color, NUM))
over.append(word(GX + CW * 6 + 8, GY + CH / 2, 120, "5's 0: 25 and 5", size=11.5, h=16, color=A, extra="font-weight: 600;"))
over.append(word(GX + CW * 1.5, GY + CH * 5 + 12, 110, "1's copies", "center", 400, 11, 14, GREY))
over.append(word(GX + CW * 5.5, GY + CH * 5 + 12, 110, "5's copies", "center", 400, 11, 14, GREY))
for i, t in enumerate(("● a column, a cell of 6 in 5 copies: on a line at all or on no line at all",
                       "● a row is a cell of 5: a cell's copies are at all 5, and one at 5's 0 is crossed",
                       "● 5 by the prior set, 1 and 5: 5, its own 0, and 25, its opening",
                       "● the open cells: 1, 7, 11, 13, 17, 19, 23 and 29, the eight of 30")):
    over.append(word(60, 490 + 18 * i, 470, t, size=12, h=16, color=GREY))

# ================= 2 · round to round: a cell in as many copies as the newborn =================
RX = 548
over.append(word(RX, 196, 440, "2 · round to round: a cell in as many copies as the newborn", weight=600, size=15))
over.append(word(RX, 218, 440, "one copy crossed, the others open · a seam by its newborn, the next round", size=12, color=GREY))
cols = (("the seam", RX, "left", 70), ("open", 684, "right", 60), ("newborn", 762, "right", 70), ("copies", 840, "right", 70), ("crossed", 908, "right", 60), ("open, next", 978, "right", 80))
for t, x, al, w in cols:
    over.append(word(x, 244, w, t, al, 600, 11.5, 16, GREY))
s.append(f'<path d="M{RX},254 L978,254" stroke="{INK}" stroke-opacity="0.35" stroke-width="1" fill="none"></path>')
for i, (P, p, o, copies, crossed, nxt) in enumerate(own["cascade"]):
    y = 270 + 25 * i
    if i % 2 == 0:
        s.append(box(RX - 4, y - 11, 978 - RX + 8, 22, PALE, PALE, 0, 0))
    for (t, x, al, w), v in zip(cols, (f(P), f(o), f(p), f(copies), f(crossed), f(nxt))):
        over.append(word(x, y, w, v, al, 600 if t in ("newborn", "open, next") else 400, 13, 20, A if t == "newborn" else INK, NUM))
over.append(word(RX, 404, 440, "the newborn's crossed copies: the newborn by the seam's open cells", weight=600, size=12.5))
cr = own["crossed"]
c7 = cr[(30, 7)]; c11 = cr[(210, 11)]
for i, t in enumerate((f"3 · by 1: 3, its own 0",
                       f"5 · by 1 and by 5: 5 and 25, its own 0 and its opening",
                       f"7 · by the eight of 30: {c.join(c7)}",
                       f"11 · by the 48 of 210: {', '.join(f(x) for x in c11[:6])} and on, 48")):
    over.append(word(RX, 426 + 18 * i, 440, t, size=12, h=16, color=INK if i < 2 else GREY, extra=NUM))
for i, t in enumerate(("● a seam is on all its priors' lines: a copy one seam on is on those lines",
                       "● a seam is on no line of the newborn: its copies are at all its cells, one at 0")):
    over.append(word(RX, 508 + 18 * i, 440, t, size=12, h=16, color=GREY))

# ================= 3 · a +1 and a −1 at a seam =================
over.append(word(60, 574, 920, "3 · a +1 and a −1 at a seam, on no line of the seam's own", weight=600, size=15))
pm = own["plusminus"]
LX, TX, TW = 60, 170, 104
for r, label in enumerate(("the seam", "its −1", "its +1")):
    y = 600 + 26 * r
    over.append(word(LX, y, 100, label, size=12.5, weight=600, color=GREY if r == 0 else INK))
    for k, (P, a, b, fa, fb) in enumerate(pm):
        x = TX + (TW + 8) * k
        if r == 0:
            s.append(box(x, y - 11, TW, 22, PALE, PALE, 0, 0))
            over.append(word(x + TW / 2, y, TW, f(P), "center", 400, 13, 20, GREY, NUM))
            continue
        n, fs = (a, fa) if r == 1 else (b, fb)
        if n == 1:
            s.append(box(x, y - 11, TW, 22, "#ffffff")); col, wt = GREY, 400
        elif len(fs) > 1:
            s.append(box(x, y - 11, TW, 22, TWO)); col, wt = INK, 400
        else:
            s.append(box(x, y - 11, TW, 22, "#ffffff", INK, 1.6, 0.9)); col, wt = INK, 600
        over.append(word(x + TW / 2, y, TW, f(n), "center", wt, 13, 20, col, NUM))
twos = [f"{f(n)} is {' by '.join(f(x) for x in fs)}" for P, a, b, fa, fb in pm for n, fs in ((a, fa), (b, fb)) if len(fs) > 1]
over.append(word(TX + (TW + 8) * 6 + 4, 626, 200, twos[0], size=11.5, h=16, color=GREY))
over.append(word(TX + (TW + 8) * 6 + 4, 652, 200, twos[1], size=11.5, h=16, color=GREY))
over.append(word(60, 680, 920, "a dark edge a newborn · a grey cell two newborns multiplied, past the seam's own · a seam's +1 is the cell 1's copy one seam on", size=11.5, h=16, color=GREY))

# ================= 4 · a prime universing: two multiplied, folded about the opener =================
over.append(word(60, 714, 920, "4 · a prime universing: two multiplied, folded about the opener · the universe of 5, 25 to 48", weight=600, size=15))
SX, SY, SW, SH = 60, 732, 37, 28
fold = {n: ab for n, ab in own["fold5"]}
for i, n in enumerate(range(25, 49)):
    x = SX + SW * i
    l = least(n, (2, 3, 5))
    if n == 25:
        s.append(box(x, SY, SW, SH, A, A, 2, 1)); col, wt = "#ffffff", 600
    elif l is None:
        s.append(box(x, SY, SW, SH, "#ffffff", INK, 1.6, 0.9)); col, wt = INK, 600
    else:
        s.append(box(x, SY, SW, SH, TINT[l])); col, wt = (INK if n in fold else GREY), (600 if n in fold else 400)
    over.append(word(x + SW / 2, SY + SH / 2, SW, str(n), "center", wt, 12.5, 18, col, NUM))
NBX = {p: 96 + 104 * i for i, p in enumerate((2, 3, 5, 7, 11, 13, 17, 19, 23))}
LY = 846
s.append(f'<path d="M80,{LY} L948,{LY}" stroke="{INK}" stroke-opacity="0.35" stroke-width="1" fill="none"></path>')
s.append(f'<path d="M{NBX[5]},770 L{NBX[5]},{LY + 22}" stroke="{A}" stroke-width="1.4" stroke-dasharray="4 4" fill="none"></path>')
for n, (a, b) in own["fold5"]:
    if a == b:
        s.append(f'<circle cx="{NBX[a]}" cy="{LY - 22}" r="9" fill="none" stroke="{A}" stroke-width="1.6"></circle>')
        over.append(word(NBX[a] + 14, LY - 24, 40, str(n), size=11, h=14, color=A, extra="font-weight: 600;"))
        continue
    xa, xb = NBX[a], NBX[b]; hgt = 10 + 0.075 * (xb - xa)
    s.append(f'<path d="M{xa},{LY} C{xa},{LY - hgt * 1.33:.1f} {xb},{LY - hgt * 1.33:.1f} {xb},{LY}" stroke="{INK}" stroke-opacity="0.6" stroke-width="1.2" fill="none"></path>')
    over.append(word((xa + xb) / 2, LY - hgt - 1, 26, str(n), "center", 600, 11, 13, INK, f"background: #ffffff; {NUM}"))
for p, x in NBX.items():
    s.append(f'<circle cx="{x}" cy="{LY}" r="12" fill="{A if p == 5 else "#ffffff"}" stroke="{A if p == 5 else INK}" stroke-opacity="{1 if p == 5 else 0.6}" stroke-width="1.4"></circle>')
    over.append(word(x, LY, 24, str(p), "center", 600, 12, 16, "#ffffff" if p == 5 else INK, NUM))
over.append(word(NBX[5] - 14, LY + 26, 250, "at or under 5: the cell's least crosser", "right", 400, 11.5, 14, GREY))
over.append(word(NBX[5] + 14, LY + 26, 300, "at or past 5 · 25, 5 by 5, the fold's middle", "left", 400, 11.5, 14, GREY))
total = re.search(r"([\d,]+) such cells", next(t for k, t in lines if t.startswith("folded about the opener"))).group(1)
over.append(word(612, LY + 26, 340, f"to 1,000: {total} cells of two multiplied, none other", "left", 400, 11.5, 14, GREY))

# ================= the table: a partner's saying, a word a row =================
TXR = 1004
over.append(word(TXR, 196, 506, "a partner's saying, a word a row · its sentence, executed · its part", weight=600, size=12.5))
s.append(f'<path d="M{TXR},208 L1510,208" stroke="{INK}" stroke-opacity="0.5" stroke-width="1" fill="none"></path>')
rows = (("from a local 0, a me-now", "a newborn at the 0 of its own round, on no line of its priors", "1"),
        ("priming", "silent to its square, opening at it: the newborn by the prior set", "1, 2"),
        ("surface", "two rounds torusing between: a cell, one cell of both", "1"),
        ("transmissioning", "a cell in copies, its line or no line at all of them; one crossed", "1, 2"),
        ("pixelation", "a round by its newborn, finer: 6, 30, 210 and 2,310 cells", "2"),
        ("into open spaces", "the cells on no line, 2, 8, 48 and 480; under a square, newborns", "2"),
        ("in a prime universing", "a square to the next, side by side, next and not ending; a fold", "4"))
for i, (w_, sent, part) in enumerate(rows):
    y = 224 + 46 * i
    if i % 2 == 0:
        s.append(box(TXR - 4, y - 10, 510, 44, PALE, PALE, 0, 0))
    over.append(word(TXR, y, 420, w_, size=12.5, weight=600, color=A if i == 3 else INK))
    over.append(word(TXR, y + 18, 470, sent, size=11.2, h=15, color=GREY))
    over.append(word(1506, y, 50, part, "right", 600, 12, 16, GREY))
over.append(word(TXR, 554, 506, "and a +1 at a seam, by a partner's aiming of 27 November: part 3", size=11.2, h=15, color=GREY))

over.append(word(TXR, 590, 506, "found, and what this view leaves", weight=600, size=15))
found = (("transmissioning, with the living file", "a parity across and a carry its own side: on the surface a cell's line or",
          "no line is at all its copies, one copy at the newborn's 0, crossed"),
         ("the fold's middle is the opening", "the 71st's silence to its square and v410primes' fold about the opener",
          "are one cell: the opener by itself"),
         ("a +1 in neither alone, with a seam's +1", "a seam's +1 is the cell 1's copy one seam on, on no line of its own:",
          "one saying with an other, not executed as an abundancing"),
         ("none of it new to the field's mathematics", "two rounds torusing, the remainder theorem; open cells, Euler's totient;",
          "a seam, a primorial; its +1, Euclid's number"),
         ("with the 71st as it was", "a working view, no drawing of the set: the 71st, the twelve and all 56",
          "drawings as they were, and no record of an other session written in"))
for i, (head, l1, l2) in enumerate(found):
    y = 616 + 56 * i
    s.append(f'<circle cx="{TXR + 5}" cy="{y}" r="4.5" fill="none" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(TXR + 16, y, 490, head, size=12.5, weight=600))
    over.append(word(TXR + 16, y + 17, 490, l1, size=11.2, h=15, color=GREY))
    over.append(word(TXR + 16, y + 32, 490, l2, size=11.2, h=15, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 906px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A Prime-Priming Surface</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 952px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {A}">Transmissioning a Cell in Its Copies: a Parity Across, a Carry Its Own Side</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 992px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "Two rounds stay, the seam's and the newborn's, and a cell is across between them, a cell of both, torusing: 6 by 5 the round of 30.<br>"
           "Its line or no line is at all its copies, other-than at none, a parity across; one copy alone is at the newborn's 0, crossed, a carry its own side.<br>"
           "The open copies are the open spaces, 2, 8, 48 and 480. A seam's +1 and −1 are on no line of its own, and two multiplied fold about the opener.<br>"
           "A working view and no drawing of the set, with the 71st: a partner's saying explored, for a partner's is or is-not ahead of a drawing.</div>")
body = (f'<svg role="img" aria-label="A working view in four parts and a table: a torusing surface of six by five cells; a table of five rounds; a table of a seam with its +1 and its −1; '
        f'a strip of the universe of 5 with arcs folding about the opener; and a partner\'s saying, a word a row." '
        f'width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">' + "".join(s) + "</svg>\n"
        + "\n".join(over) + "\n" + title + "\n" + subtitle + "\n" + caption)
os.makedirs(WORK, exist_ok=True)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">' + body + '</div></body></html>')
open(os.path.join(WORK, "a_working_view_a_prime_priming_surface_explored_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "a_working_view_a_prime_priming_surface_explored_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(pv), "bytes;", len([w for w in words if w]), "lines of words")
