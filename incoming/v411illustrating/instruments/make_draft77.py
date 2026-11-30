"""v411illustrating · the maker of the 77th drawing: Podaling Primes, Bi-Coupling From All Locations of a Torusing Surface.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft77.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft77_preview.html A_VIEW.png

Two prime universes, a 5 and a 7, bi-coupling me 1 with me 1, resolved by Exhibit ONE's own code from all locations of
their other-than mes: the between surface of their mes in spacings, a cell the moment of the two; the dot, a universe's
all-parity, bi-folding alone and podaling at the two; all locations of 21 pairs; and a universe's all-parity given
in it. Its check, `check_podaling_primes_bi_coupling_from_all_locations_of_a_torusing_surface.py`, is opened here and
executes Exhibit ONE's code from its living file; no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its five parts; a white cell a +, a grey cell a −; an accent cell the line of
one spacing; a warm tint the 5's spacing setting a row, a cool tint the 7's setting a column; arrowheads on the
between surface's edges, its two folds; a tint the moments of the two.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_77", os.path.join(HERE, "check_podaling_primes_bi_coupling_from_all_locations_of_a_torusing_surface.py"))
k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)

if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(0)
OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = k.checks(ROOT)
assert not [x for x, _ in lines if x == "is-not"], "the check is with an is-not: no drawing is made"
SYM = {1: "+", -1: "−"}
W, H = 1520, 1150
GREY, PALE, MINUS, TINT, WARM, COOL = "#4a5160", "#eef0f5", "#cdd2dc", "#fbe3d6", "#fdeee5", "#e6ebf3"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
P, Q = k.P, k.Q
GRID, GRID35, PAIRS, DOT, ROWS, OPEN = own["grid"], own["grid35"], own["pairs"], own["dot"], own["rows"], own["openings"]


def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')


def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"{d}></rect>'


def cell(x, y, w, h, v, size=10, edge=False):
    s.append(box(x, y, w, h, MINUS if v < 0 else "#ffffff"))
    if edge:
        s.append(box(x + 1, y + 1, w - 2, h - 2, "none", ACC, 2, 1))
    over.append(word(x + w / 2, y + h / 2, w, SYM[v], "center", 600 if v > 0 else 400, size, h, INK, NUM))


def line(x1, y1, x2, y2, color=INK, sw=1, op=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" fill="none"{d}></path>'


def head(x1, y1, x2, y2, color=INK, size=6.5):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a) + size * 0.6 * math.sin(a), y2 - size * math.sin(a) - size * 0.6 * math.cos(a))
    p2 = (x2 - size * math.cos(a) - size * 0.6 * math.sin(a), y2 - size * math.sin(a) + size * 0.6 * math.cos(a))
    return f'<path d="M{x2:.1f},{y2:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} Z" fill="{color}"></path>'


def arrow(x1, y1, x2, y2, color=INK, sw=1.4, pad=9):
    a = math.atan2(y2 - y1, x2 - x1)
    xa, ya, xb, yb = x1 + pad * math.cos(a), y1 + pad * math.sin(a), x2 - pad * math.cos(a), y2 - pad * math.sin(a)
    s.append(line(xa, ya, xb, yb, color, sw))
    s.append(head(xa, ya, xb, yb, color))


# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "77 · Exhibit ONE's code, two prime universes bi-coupling · its prior: two spirals of mes observing one another, the 76th · "
                 "its next: the next scale up, prime universes as its mes, ahead", size=12.5, weight=600, color=GREY))
line5 = [GRID[(t, t)] for t in range(P)]
for i, t in enumerate((f"A {P} and a {Q}, bi-coupling me 1 with me 1, come to the two from all {P * Q} locations.",
                       "The spacings between set the moment: at one spacing for both a line, the latest, odd.",
                       "Alone, a universe's all-parity bi-folds; at the two, both podal at all moments.")):
    over.append(word(60, 78 + 30 * i, 860, t, size=20, h=28))
over.append(word(930, 62, 580, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner's saying · living spacing betweens of prime spiralling universes",
                       "Exhibit ONE · a bi-folding: a cycle of four, two folds alternating; the podal, 9 less and 17 less",
                       "Exhibit ONE · across with 10-next-co-possibling, the bi-coupling, me 1 with me 1",
                       "the 74th · one me, its four points of one circle",
                       "the 76th · two spirals both observing, the two, −1 a moment",
                       f"v412primes' {P * Q} mes · the {P} and the {Q}")):
    over.append(word(930, 82 + 16.6 * i, 580, t, size=11.8, h=16, color=GREY))

# ================= 1 · the between surface of the 5's and the 7's mes =================
over.append(word(60, 196, 470, f"1 · the between surface of the {P}'s and the {Q}'s mes", weight=600, size=15))
over.append(word(60, 218, 470, f"a row the {P}'s spacing, a column the {Q}'s: mes along to me 1", size=12, color=GREY))
over.append(word(60, 236, 470, "from its other-than me · a cell, the moment of the two from it", size=12, color=GREY))
GX, GY, CW, CH = 126, 284, 54, 44
over.append(word(GX, 256, CW * Q, f"the {Q}'s spacing →", "left", 600, 11, 14, GREY))
over.append(word(60, 256, 62, f"the {P}'s ↓", "left", 600, 11, 14, GREY))
for t in range(Q):
    over.append(word(GX + CW * t + CW / 2, 272, CW, str(t), "center", 600, 11, 14, GREY, NUM))
for r_ in range(P):
    over.append(word(GX - 18, GY + CH * r_ + CH / 2, 30, str(r_), "right", 600, 11, 14, GREY, NUM))
for r_ in range(P):
    for t in range(Q):
        m = GRID[(r_, t)]
        on_line = r_ == t
        odd_one = (r_, t) == (0, Q - 1)
        fill = ACC if on_line else (WARM if r_ < t else COOL)
        s.append(box(GX + CW * t, GY + CH * r_, CW - 2, CH - 2, fill, ACC if on_line else INK, 1, 0.9 if on_line else 0.18, "3 2" if odd_one else ""))
        over.append(word(GX + CW * t + (CW - 2) / 2, GY + CH * r_ + (CH - 2) / 2, CW, str(m), "center", 700 if on_line else 500, 16, 20,
                         "#ffffff" if on_line else INK, NUM))
x0, y0, x1, y1 = GX - 1, GY - 1, GX + CW * Q - 1, GY + CH * P - 1
s.append(box(x0, y0, x1 - x0, y1 - y0, "none", INK, 1.2, 0.7))
for (xa, ya, xb, yb, n) in ((x0, y0, x1, y0, 1), (x0, y1, x1, y1, 1), (x0, y0, x0, y1, 2), (x1, y0, x1, y1, 2)):
    mx, my = (xa + xb) / 2, (ya + yb) / 2
    for j in range(n):
        if ya == yb:
            s.append(head(mx - 8 + 9 * j, my, mx + 1 + 9 * j, my, INK, 7))
        else:
            s.append(head(mx, my - 8 + 9 * j, mx, my + 1 + 9 * j, INK, 7))
over.append(word(60, y1 + 16, 470, "its edges folded twice, top with bottom and side with side, torusing: no me its origin", size=11.5, h=16, color=GREY))
YN = y1 + 40
row_ = [GRID[(r_, Q - 1)] for r_ in range(1, P)]
for i, t in enumerate((f"● the line of one spacing for both: {', '.join(str(x) for x in line5)}, odd, the latest",
                       f"● above it the {P}'s spacing sets a row: {', '.join(str(2 * Q + 2 * r_) for r_ in range(P))}, even",
                       f"● below it the {Q}'s sets a column: {', '.join(str(2 * Q - 2 + 2 * t) for t in range(P - 1))}, even",
                       f"● dashed, the one location other-than its row: {GRID[(0, Q - 1)]}, the {P}'s at me 1, the {Q}'s at its me 2")):
    over.append(word(60, YN + 18 * i, 470, t, size=11.5, h=16, color=GREY))

# ================= 4 · in a universe, its all-parity given =================
Y4 = YN + 18 * 4 + 22
over.append(word(60, Y4, 470, "4 · in a universe, its all-parity given", weight=600, size=15))
over.append(word(60, Y4 + 22, 470, "a spiral of 1 to 8 mes a row, one − at me 1 · a cell its all-parity at a moment", size=12, color=GREY))
RX, RY, RC = 122, Y4 + 40, 13
for n in range(1, 9):
    y = RY + (RC + 1) * (n - 1)
    over.append(word(RX - 8, y + RC / 2, 56, f"{n} me" + ("s" if n > 1 else ""), "right", 600, 10, 13, GREY))
    for kk, v in enumerate(ROWS[n]):
        s.append(box(RX + RC * kk, y, RC - 1, RC, MINUS if v < 0 else "#ffffff", INK, 0.6, 0.3))
    over.append(word(RX + RC * 24 + 6, y + RC / 2, 90, "one me's" if n % 2 else "its opening's", "left", 600, 10, 13, ACC if n % 2 else GREY))
YO = RY + (RC + 1) * 8 + 10
over.append(word(60, YO, 470, f"odd: one me's at all {sum(v for n, v in OPEN.items() if n % 2):,} openings of 1 to 11 mes, the 74th's four", size=11.5, h=16, color=GREY))
over.append(word(60, YO + 18, 470, f"even: its opening's at all {sum(v for n, v in OPEN.items() if not n % 2):,} openings of 2 to 10 mes, given", size=11.5, h=16, color=GREY))

# ================= 2 · the dot: bi-folding alone, podaling at the two =================
MX = 560
over.append(word(MX, 196, 430, "2 · the dot: a universe's all-parity, its prior and its now", weight=600, size=15))
over.append(word(MX, 218, 430, "a point: across its prior, up its now · the 74th's circle", size=12, color=GREY))
R = 40
for cx, cy, label, pts, title_ in ((662, 330, "alone: four points, a fold a moment", DOT["alone"], "bi-folding, alone"),
                                   (884, 330, "at the two: two points on one line", [(1, -1), (-1, 1)], "podaling, at the two")):
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{R * 1.414:.1f}" fill="none" stroke="{GREY}" stroke-opacity="0.35" stroke-width="1"></circle>')
    s.append(line(cx - 70, cy, cx + 70, cy, GREY, 0.8, 0.45))
    s.append(line(cx, cy - 66, cx, cy + 66, GREY, 0.8, 0.45))
    xy = [(cx + R * a, cy - R * b) for a, b in pts]
    if len(pts) == 4:
        for j in range(4):
            arrow(*xy[j], *xy[(j + 1) % 4], ACC, 1.6, 10)
    else:
        s.append(line(cx - 62, cy - 62, cx + 62, cy + 62, ACC, 1.2, 0.5, "4 3"))
        arrow(xy[0][0] - 4, xy[0][1] - 4, xy[1][0] - 4, xy[1][1] - 4, ACC, 1.6, 10)
        arrow(xy[1][0] + 4, xy[1][1] + 4, xy[0][0] + 4, xy[0][1] + 4, ACC, 1.6, 10)
    for (a, b), (x, y) in zip(pts, xy):
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="{MINUS if b < 0 else "#ffffff"}" stroke="{INK}" stroke-width="1.2"></circle>')
        over.append(word(x + (18 if a > 0 else -18), y - (14 if b > 0 else -14), 30, f"{SYM[a]}{SYM[b]}", "center", 600, 10.5, 13, INK))
    over.append(word(cx, cy - 82, 210, title_, "center", 600, 13, 16, ACC))
    over.append(word(cx, cy + 82, 214, label, "center", 400, 11, 14, GREY))
SY, SC = 458, 11
over.append(word(MX, SY - 22, 430, f"the {P} and the {Q} from spacings 0 and 0, a moment a cell, 1 to {len(DOT['rows'])}", size=11.5, h=15, weight=600))
for kk in range(len(DOT["rows"])):
    if kk + 1 >= DOT["from"]:
        s.append(box(MX + 98 + SC * kk, SY - 4, SC, 4 * (SC + 3) + 5, TINT, TINT, 0, 0))
    if (kk + 1) % 4 == 3 or kk + 1 == DOT["from"]:
        over.append(word(MX + 98 + SC * kk + SC / 2, SY - 10, 24, str(kk + 1), "center", 600, 8.5, 10, ACC if kk + 1 == DOT["from"] else GREY, NUM))
for r_, lab in enumerate((f"the {P}'s all-parity", f"the {Q}'s all-parity", f"the {P}'s me 1", f"the {Q}'s me 1")):
    y = SY + (SC + 3) * r_
    over.append(word(MX + 92, y + SC / 2, 96, lab, "right", 600, 9.5, 12, GREY))
    for kk, row in enumerate(DOT["rows"]):
        s.append(box(MX + 98 + SC * kk, y, SC - 1, SC + 1, MINUS if row[r_] < 0 else "#ffffff", INK, 0.6, 0.35))
YD = SY + 4 * (SC + 3) + 18
for i, t in enumerate((f"● from moment {DOT['from']} both all-parities invert at all moments: both podal",
                       "● me 1 with me 1 inverse at all moments: bi-inversioning",
                       "● Exhibit ONE's bi-folding: a cycle of four, two folds alternating",
                       "● two on, across its bi-folding, the podal: 9 less, 17 less")):
    over.append(word(MX, YD + 18 * i, 430, t, size=11.5, h=16, color=GREY))

# ================= 5 · the 3 and the 5: the between surface of 15 mes =================
Y5 = YD + 18 * 4 + 22
over.append(word(MX, Y5, 430, "5 · the 3 and the 5: the between surface of 15 mes, in spacings", weight=600, size=15))
G3X, G3Y, C3W, C3H = 622, Y5 + 34, 46, 36
over.append(word(G3X, Y5 + 22, C3W * 5, "the 5's spacing →", "left", 600, 10.5, 13, GREY))
over.append(word(MX, Y5 + 22, 56, "the 3's ↓", "left", 600, 10.5, 13, GREY))
for r_ in range(3):
    over.append(word(G3X - 8, G3Y + C3H * r_ + C3H / 2, 24, str(r_), "right", 600, 10.5, 13, GREY, NUM))
    for t in range(5):
        m = GRID35[(r_, t)]
        on_line = r_ == t
        odd_one = (r_, t) == (0, 4)
        s.append(box(G3X + C3W * t, G3Y + C3H * r_, C3W - 2, C3H - 2, ACC if on_line else (WARM if r_ < t else COOL), ACC if on_line else INK, 1,
                     0.9 if on_line else 0.18, "3 2" if odd_one else ""))
        over.append(word(G3X + C3W * t + (C3W - 2) / 2, G3Y + C3H * r_ + (C3H - 2) / 2, C3W, str(m), "center", 700 if on_line else 500, 14, 18,
                         "#ffffff" if on_line else INK, NUM))
over.append(word(G3X + C3W * 5 + 12, G3Y + 18, 150, f"the line: {', '.join(str(GRID35[(t, t)]) for t in range(3))}", "left", 600, 11, 15, ACC))
over.append(word(G3X + C3W * 5 + 12, G3Y + 38, 150, "above, the 3's row", "left", 400, 11, 15, GREY))
over.append(word(G3X + C3W * 5 + 12, G3Y + 56, 150, "below, the 5's column", "left", 400, 11, 15, GREY))
over.append(word(G3X + C3W * 5 + 12, G3Y + 74, 150, "0 and 0: the 76th's 15", "left", 400, 11, 15, GREY))

# ================= 3 · all locations, 21 pairs =================
TR = 1004
over.append(word(TR, 196, 506, f"3 · all {own['count']:,} locations of 21 pairs of odd newborns 3 to 19", weight=600, size=12.5))
over.append(word(TR, 214, 506, "all at the two · on the line odd moments, off it even", size=11.5, color=GREY))
for t, x, w in (("pair", TR, 70), ("locations", TR + 74, 70), ("the line, odd", TR + 150, 170), ("off it, even", TR + 330, 170)):
    over.append(word(x, 234, w, t, size=11, h=14, color=GREY, extra="font-weight: 600;"))
s.append(line(TR, 244, 1510, 244, INK, 1, 0.5))
show = [(3, 5), (3, 7), (5, 7), (3, 11), (5, 11), (7, 11), (11, 13), (13, 17), (13, 19), (17, 19)]
for i, pq in enumerate(show):
    y = 256 + 19 * i
    n_, ln, (lo, hi) = PAIRS[pq]
    p_, q_ = pq
    if i % 2 == 0:
        s.append(box(TR - 4, y - 9, 510, 19, PALE, PALE, 0, 0))
    over.append(word(TR, y, 70, f"{p_} and {q_}", "left", 600 if pq == (P, Q) else 500, 11.5, 15, ACC if pq == (P, Q) else INK, NUM))
    over.append(word(TR + 74, y, 70, str(n_), "left", 400, 11.5, 15, INK, NUM))
    over.append(word(TR + 150, y, 170, f"{ln[0]} to {ln[-1]}", "left", 600, 11.5, 15, ACC, NUM))
    over.append(word(TR + 330, y, 170, f"{lo} to {hi}", "left", 400, 11.5, 15, INK, NUM))
YT = 256 + 19 * len(show) + 6
for i, t in enumerate(("on the line: twice the sum, less 1, and twice the spacing",
                       "off it: twice the larger and twice the smaller spacing, less 2 at the larger's")):
    over.append(word(TR, YT + 18 * i, 506, t, size=11.5, h=15, color=GREY))

over.append(word(TR, YT + 58, 506, "found, and what this drawing leaves", weight=600, size=15))
found = (("from all locations, the two", f"at all {own['count']:,} locations of 21 pairs to 19, bi-coupling me 1 with me 1,",
          "both observing come to the two: no location other-than it"),
         ("the spacings between set the moment", "on the line of one spacing for both, odd and the latest; off it even,",
          "the smaller spacing's: no me a fixed origin, a moment from the betweens"),
         ("the dot bi-folds alone, podals at the two", "a universe's all-parity alone, four points, a fold a moment;",
          "at the two, two points on one line, both universes inverting a moment"),
         ("in a universe, the all-parity given", "one me's at an odd number of mes, its opening's at an even, at all openings",
          "of 1 to 11 mes: the universe at the next scale up as one me"),
         (f"drawn in none of the {own['boards']} ahead", "the words of the set's artboards ahead of this one draw two universes",
          "bi-coupling from all locations, with the moment by the spacings, in none"))
for i, (hd, l1, l2) in enumerate(found):
    y = YT + 84 + 50 * i
    s.append(f'<circle cx="{TR + 5}" cy="{y}" r="4.5" fill="none" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(TR + 16, y, 490, hd, size=12.3, weight=600, h=16))
    over.append(word(TR + 16, y + 16, 490, l1, size=11, h=14, color=GREY))
    over.append(word(TR + 16, y + 30, 490, l2, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">Podaling Primes, Bi-Coupling From All Locations of a Torusing Surface</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Resolved by Exhibit ONE\'s Own Code: the Two From All {P * Q} Locations, the Moment by the Spacings Between</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           f"Exhibit ONE's code, opened from its living file, resolves two prime universes, a {P} and a {Q}, bi-coupling me 1 with me 1 across by 10.<br>"
           f"From all {P * Q} locations of their other-than mes on the between surface of their mes they come to the two, at a moment the spacings between set.<br>"
           f"At one spacing for both the locations are a line, the latest, odd; off it the smaller spacing sets an even moment, at all {own['count']:,} of 21 pairs.<br>"
           "Alone, a universe's all-parity, its dot, bi-folds round the 74th's four points; at the two, both podal at all moments, on one line.</div>")
ARIA = ("Five parts and a list. A grid of five by seven cells with a moment number in each, an accent diagonal, warm cells above it and cool below, "
        "arrowheads on its edges. Two small plane diagrams: four points round a square with arrows, and two points on one line. Four strips of "
        "plus and minus cells over twenty-eight moments. A grid of eight rows of plus and minus cells. A three by five grid. A table of ten pairs.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("Podaling Primes, Bi-Coupling From All Locations of a Torusing Surface", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft77.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft77_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft77_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
