"""v411illustrating · the maker of the 78th drawing: The Universal All-Parity, a Torusing Surface of Prime Universes Co-Sequencing.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft78.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft78_preview.html A_VIEW.png

Two prime universes' dots, their all-parities, as a point of the 74th's circle by its circle, a torusing surface: alone a straight
line of it, a quarter of a round a moment both; bi-coupling by me 1 with me 1, bending, then one straight line of two
points from all locations, set by the sum; and the 76th's rounds torusing, side by side a straight line. Its check,
`check_the_universal_all_parity_a_torusing_surface_of_prime_universes_co_sequencing.py`, is opened here and executes
Exhibit ONE's code from its living file; no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its five parts; the torusing surface of two dots as four by four cells, a row a point of the
5's dot and a column of the 7's, its edges folded twice; an accent the straight lines; a moment's number in a cell the
pair of dots at it; a tint the moments of the two.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_78", os.path.join(HERE, "check_the_universal_all_parity_a_torusing_surface_of_prime_universes_co_sequencing.py"))
k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)

if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(0)
OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = k.checks(ROOT)
assert not [x for x, _ in lines if x == "is-not"], "the check is with an is-not: no drawing is made"
W, H = 1520, 1150
GREY, PALE, MINUS, TINT, WARM = "#4a5160", "#eef0f5", "#cdd2dc", "#fbe3d6", "#fdeee5"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
P, Q = k.P, k.Q
PATH, ROUNDS, BY_PAIR, BENDS = own["path"], own["rounds"], own["by_pair"], own["bends"]
FOUR_WORDS = ["−+", "++", "+−", "−−"]


def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')


def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"{d}></rect>'


def line(x1, y1, x2, y2, color=INK, sw=1, op=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" fill="none"{d}></path>'


def head(x1, y1, x2, y2, color=INK, size=6.5):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a) + size * 0.6 * math.sin(a), y2 - size * math.sin(a) - size * 0.6 * math.cos(a))
    p2 = (x2 - size * math.cos(a) - size * 0.6 * math.sin(a), y2 - size * math.sin(a) + size * 0.6 * math.cos(a))
    return f'<path d="M{x2:.1f},{y2:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} Z" fill="{color}"></path>'


def arrow(x1, y1, x2, y2, color=INK, sw=1.6, pad=0):
    a = math.atan2(y2 - y1, x2 - x1)
    xa, ya, xb, yb = x1 + pad * math.cos(a), y1 + pad * math.sin(a), x2 - pad * math.cos(a), y2 - pad * math.sin(a)
    s.append(line(xa, ya, xb, yb, color, sw))
    s.append(head(xa, ya, xb, yb, color))


def torusing_surface(gx, gy, cw, labels=True):
    """Four by four cells, its edges folded twice: a row a point of the 5's dot, a column of the 7's."""
    for r_ in range(4):
        for t in range(4):
            s.append(box(gx + cw * t, gy + cw * r_, cw - 2, cw - 2, "#ffffff", INK, 1, 0.18))
    x0, y0, x1, y1 = gx - 1, gy - 1, gx + cw * 4 - 1, gy + cw * 4 - 1
    s.append(box(x0, y0, x1 - x0, y1 - y0, "none", INK, 1.2, 0.7))
    for (xa, ya, xb, yb, n) in ((x0, y0, x1, y0, 1), (x0, y1, x1, y1, 1), (x0, y0, x0, y1, 2), (x1, y0, x1, y1, 2)):
        mx, my = (xa + xb) / 2, (ya + yb) / 2
        for j in range(n):
            if ya == yb:
                s.append(head(mx - 8 + 9 * j, my, mx + 1 + 9 * j, my, INK, 7))
            else:
                s.append(head(mx, my - 8 + 9 * j, mx, my + 1 + 9 * j, INK, 7))
    if labels:
        for i, w_ in enumerate(FOUR_WORDS):
            over.append(word(gx + cw * i + cw / 2, gy - 12, cw, w_, "center", 600, 11, 14, GREY))
            over.append(word(gx - 10, gy + cw * i + cw / 2, 30, w_, "right", 600, 11, 14, GREY))
    return x0, y0, x1, y1


# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "78 · Exhibit ONE's code, the universal all-parity · its prior: podaling primes from all locations, the 77th · "
                 "its next: three prime universes, three dots torusing, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("Two prime universes' dots are a point of a torusing surface: the 74th's circle by its circle.",
                       "Alone they co-sequence on a straight line of it, a quarter of a round a moment both.",
                       "Bi-coupling by their me 1s, from all locations they come to one line of two points.")):
    over.append(word(60, 78 + 30 * i, 860, t, size=20, h=28))
over.append(word(930, 62, 580, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner's saying · the universal all-parity, a torusing, geometric and geodesic surface",
                       "a partner's word · a me-parity, an other-than-other-than-all-parity",
                       "Exhibit ONE · across with 10-next-co-possibling, me 1 with me 1",
                       "the 74th · one me, its four points of one circle",
                       "the 76th · two spirals side by side, their rounds torusing on a straight line",
                       "the 77th · from all locations the two, both podal")):
    over.append(word(930, 82 + 16.6 * i, 580, t, size=11.8, h=16, color=GREY))

# ================= 1 · the surface: alone, a straight line =================
over.append(word(60, 196, 470, f"1 · the surface: the {P}'s dot by the {Q}'s dot", weight=600, size=15))
over.append(word(60, 218, 470, f"a row a point of the {P}'s dot, a column of the {Q}'s: its prior and its now", size=12, color=GREY))
over.append(word(60, 236, 470, "alone, side by side: a quarter of a round a moment both", size=12, color=GREY))
G1X, G1Y, C1 = 160, 272, 66
x0, y0, x1, y1 = torusing_surface(G1X, G1Y, C1)
for i in range(4):
    cx, cy = G1X + C1 * i + (C1 - 2) / 2, G1Y + C1 * i + (C1 - 2) / 2
    s.append(box(G1X + C1 * i, G1Y + C1 * i, C1 - 2, C1 - 2, WARM, ACC, 1.4, 0.9))
    over.append(word(cx, cy + 12, C1 - 6, ", ".join(str(m) for m in range(i + 2, 11, 4)) + " …", "center", 600, 10.5, 14, INK, NUM))
    j = (i + 2) % 4
    s.append(box(G1X + C1 * j + 6, G1Y + C1 * i + 6, C1 - 14, C1 - 14, "none", ACC, 1, 0.55, "3 3"))
for i in range(3):
    arrow(G1X + C1 * i + C1 * 0.72, G1Y + C1 * i + C1 * 0.72, G1X + C1 * (i + 1) + C1 * 0.22, G1Y + C1 * (i + 1) + C1 * 0.22, ACC, 1.8)
arrow(x1 - 8, y1 - 8, x1 + 10, y1 + 10, ACC, 1.8)
arrow(x0 - 8, y0 - 8, x0 + 8, y0 + 8, ACC, 1.8)
YN1 = y1 + 26
for i, t in enumerate((f"● alone, at all {own['count']:,} locations of 21 pairs: a quarter both a moment",
                       "● a straight line of a torusing surface, its edges folded twice: its geodesic",
                       "● dashed, the line of an opening at the other phase, parallel to it")):
    over.append(word(60, YN1 + 18 * i, 470, t, size=11.5, h=16, color=GREY))

# ================= 5 · the 76th's rounds torusing =================
Y5 = YN1 + 18 * 3 + 24
over.append(word(60, Y5, 470, "5 · the 76th's rounds torusing: side by side a straight line", weight=600, size=15))
over.append(word(60, Y5 + 22, 470, f"a row a state of the 3, a column a state of the 5 · {ROUNDS['a']} by {ROUNDS['b']}", size=12, color=GREY))
RX, RY, RC = 110, Y5 + 42, 11
on = set(ROUNDS["cells"])
for i in range(ROUNDS["a"]):
    for j in range(ROUNDS["b"]):
        s.append(box(RX + RC * j, RY + RC * i, RC - 1, RC - 1, ACC if (i, j) in on else PALE, ACC if (i, j) in on else PALE, 0.5, 0.6))
n_ = len(ROUNDS["cells"])
over.append(word(RX + RC * ROUNDS["b"] + 14, RY + 24, 220, f"{n_} cells, one straight line:", "left", 600, 11.5, 15, INK))
over.append(word(RX + RC * ROUNDS["b"] + 14, RY + 42, 220, f"{n_ // ROUNDS['a']} times round the {ROUNDS['a']},", "left", 400, 11.5, 15, GREY))
over.append(word(RX + RC * ROUNDS["b"] + 14, RY + 60, 220, f"{n_ // ROUNDS['b']} times round the {ROUNDS['b']}", "left", 400, 11.5, 15, GREY))

# ================= 2 · bi-coupling: bending, then one line of two points =================
MX = 560
over.append(word(MX, 196, 430, f"2 · bi-coupling by me 1 with me 1: the {P} and the {Q}", weight=600, size=15))
over.append(word(MX, 218, 430, "from spacings 0 and 0 · a cell the moments the two dots are at it", size=12, color=GREY))
over.append(word(MX, 236, 430, f"before the two, bending; from moment {PATH['from']}, one line of two points", size=12, color=GREY))
G2X, G2Y, C2 = 650, 272, 66
torusing_surface(G2X, G2Y, C2)
m2 = PATH["from"]
two_cells = {(x, y) for (x, y), ts in PATH["cells"].items() if any(t >= m2 for t in ts)}
for (x, y), ts in PATH["cells"].items():
    gx, gy = G2X + C2 * y, G2Y + C2 * x
    before = [t for t in ts if t < m2]
    after = [t for t in ts if t >= m2]
    if after:
        s.append(box(gx, gy, C2 - 2, C2 - 2, ACC, ACC, 1.2, 0.9))
    else:
        s.append(box(gx, gy, C2 - 2, C2 - 2, PALE, INK, 1, 0.18))
    txt = ", ".join(str(t) for t in before)
    over.append(word(gx + (C2 - 2) / 2, gy + (C2 - 2) / 2 - (8 if after else 0), C2 - 4, txt, "center", 500, 10, 13, "#ffffff" if after else INK, NUM))
    if after:
        over.append(word(gx + (C2 - 2) / 2, gy + (C2 - 2) / 2 + 9, C2 - 4, f"{after[0]}, {after[1]} …", "center", 700, 10.5, 13, "#ffffff", NUM))
(ax, ay), (bx, by) = sorted(two_cells)
pa = (G2X + C2 * ay + C2 / 2, G2Y + C2 * ax + C2 / 2)
pb = (G2X + C2 * by + C2 / 2, G2Y + C2 * bx + C2 / 2)
s.append(line(pa[0] + 14, pa[1] + 14, pb[0] - 14, pb[1] - 14, ACC, 1.8))
s.append(head(pa[0] + 14, pa[1] + 14, pb[0] - 14, pb[1] - 14, ACC))
s.append(head(pb[0] - 14, pb[1] - 14, pa[0] + 14, pa[1] + 14, ACC))
YN2 = G2Y + C2 * 4 + 24
lo, hi = min(BENDS.values()), max(BENDS.values())
for i, t in enumerate((f"● before moment {m2}, bending: a stay, two quarters, one quarter and two",
                       f"● from moment {m2}, two quarters of a round a moment both: the podal",
                       f"● at all {P * Q} locations, bending at {lo} to {hi} moments, then one line")):
    over.append(word(MX, YN2 + 18 * i, 430, t, size=11.5, h=16, color=GREY))

# ================= 3 · the quarters on a moment =================
Y3 = YN2 + 18 * 3 + 24
over.append(word(MX, Y3, 430, "3 · the quarters on a moment, of a round", weight=600, size=15))
over.append(word(MX, Y3 + 22, 430, f"the {P} and the {Q} from spacings 0 and 0, moments 3 to {PATH['quarters'][-1][0]}", size=12, color=GREY))
SX, SY, SC = MX + 70, Y3 + 52, 12
for kk, (t, dp, dq) in enumerate(PATH["quarters"]):
    if t > m2:
        s.append(box(SX + SC * kk, SY - 4, SC, 2 * (SC + 4) + 4, TINT, TINT, 0, 0))
    if (t % 4 == 3 and t != m2) or t == m2 + 1:
        over.append(word(SX + SC * kk + SC / 2, SY - 11, 24, str(t), "center", 600, 8.5, 10, ACC if t == m2 + 1 else GREY, NUM))
    for r_, v in enumerate((dp, dq)):
        y = SY + (SC + 4) * r_
        s.append(box(SX + SC * kk, y, SC - 1, SC + 2, "#ffffff" if v == 1 else (MINUS if v == 0 else WARM), INK, 0.6, 0.35))
        over.append(word(SX + SC * kk + (SC - 1) / 2, y + (SC + 2) / 2, SC, str(v), "center", 600 if v == 2 else 400, 9.5, 12, INK, NUM))
over.append(word(SX - 6, SY + (SC + 2) / 2, 64, f"the {P}'s", "right", 600, 10, 12, GREY))
over.append(word(SX - 6, SY + SC + 4 + (SC + 2) / 2, 64, f"the {Q}'s", "right", 600, 10, 12, GREY))
YN3 = SY + 2 * (SC + 4) + 20
for i, t in enumerate(("● 1 and 1: a quarter both, the straight line of alone",
                       f"● from moment {m2 + 1}, 2 and 2: two quarters both, the podal at all moments")):
    over.append(word(MX, YN3 + 18 * i, 430, t, size=11.5, h=16, color=GREY))

# ================= 4 · from all locations, one line set by the sum =================
TR = 1004
over.append(word(TR, 196, 506, f"4 · from all {own['count']:,} locations of 21 pairs: one line, by the sum", weight=600, size=12.5))
over.append(word(TR, 214, 506, "at the two, the dots in phase, or podal to one another", size=11.5, color=GREY))
for t, x, w in (("pair", TR, 90), ("sum", TR + 94, 50), ("at the two, the two dots", TR + 150, 300)):
    over.append(word(x, 234, w, t, size=11, h=14, color=GREY, extra="font-weight: 600;"))
s.append(line(TR, 244, 1510, 244, INK, 1, 0.5))
show = [(3, 5), (3, 7), (5, 7), (3, 11), (5, 11), (7, 11), (3, 17), (13, 17), (11, 13), (17, 19)]
for i, pq in enumerate(show):
    y = 256 + 19 * i
    sm, off = BY_PAIR[pq]
    if i % 2 == 0:
        s.append(box(TR - 4, y - 9, 510, 19, PALE, PALE, 0, 0))
    over.append(word(TR, y, 90, f"{pq[0]} and {pq[1]}", "left", 600 if pq == (P, Q) else 500, 11.5, 15, ACC if pq == (P, Q) else INK, NUM))
    over.append(word(TR + 94, y, 50, str(sm), "left", 400, 11.5, 15, INK, NUM))
    over.append(word(TR + 150, y, 300, "in phase, on one line" if off == 0 else "podal to one another", "left", 600 if off == 0 else 400, 11.5, 15,
                     ACC if off == 0 else INK))
YT = 256 + 19 * len(show) + 4
over.append(word(TR, YT, 506, "in phase at sums of four times a number; podal at sums two more", size=11.5, h=15, color=GREY))
CR = own["crossed"]
over.append(word(TR, YT + 18, 506, f"a coupling at other mes, me i with me j: a location, the mes along from me 1, at all {P * Q}", size=11.5, h=15, color=GREY))
over.append(word(TR, YT + 36, 506, f"at a crossed number too: {CR[0]:,} locations of {CR[1]} pairs with 9 or 15, one line", size=11.5, h=15, weight=600, color=ACC))
YT += 36
for j, (off, lab) in enumerate(((0, "in phase"), (2, "podal to one another"))):
    gx, gy, cw = TR + 40 + 230 * j, YT + 28, 22
    for r_ in range(4):
        for t in range(4):
            hit = (t - r_) % 4 == off and r_ % 2 == 0
            s.append(box(gx + cw * t, gy + cw * r_, cw - 2, cw - 2, ACC if hit else "#ffffff", ACC if hit else INK, 1, 0.9 if hit else 0.2))
    over.append(word(gx + cw * 4 + 10, gy + cw * 2, 130, lab, "left", 600, 11.5, 15, ACC if off == 0 else INK))

over.append(word(TR, YT + 136, 506, "found, and what this drawing leaves", weight=600, size=15))
found = (("alone, a straight line", f"at all {own['count']:,} locations of 21 pairs, side by side, both dots a quarter",
          "of a round a moment: a straight line of the torusing surface, its geodesic"),
         ("bi-coupling, bending, then one line", "by me 1 with me 1 the co-sequencing bends; from the two both dots two quarters",
          "of a round a moment, one straight line of two points, from all locations"),
         ("one line, by the sum", "the dots in phase at sums of four times a number, podal to one another at sums",
          f"two more, at all 2,301 locations; at {CR[0]:,} with a crossed number, 9 or 15, too"),
         ("the 76th's rounds, a straight line", f"side by side a 3 and a 5 are {n_} cells of one straight line,",
          f"{n_ // ROUNDS['a']} times round the {ROUNDS['a']} and {n_ // ROUNDS['b']} times round the {ROUNDS['b']}"),
         (f"drawn in none of the {own['boards']} ahead", "the words of the set's artboards ahead of this one draw two dots",
          "on the 74th's circle by its circle in none"))
for i, (hd, l1, l2) in enumerate(found):
    y = YT + 162 + 50 * i
    s.append(f'<circle cx="{TR + 5}" cy="{y}" r="4.5" fill="none" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(TR + 16, y, 490, hd, size=12.3, weight=600, h=16))
    over.append(word(TR + 16, y + 16, 490, l1, size=11, h=14, color=GREY))
    over.append(word(TR + 16, y + 30, 490, l2, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">The Universal All-Parity, a Torusing Surface of Prime Universes Co-Sequencing</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Resolved by Exhibit ONE\'s Own Code: Two Dots, the 74th\'s Circle by Its Circle; Alone a Straight Line, Bi-Coupling One Line</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           f"Exhibit ONE's code resolves two prime universes, a {P} and a {Q}: a universe's dot, its all-parity, with its prior is a point of the 74th's circle.<br>"
           "Two dots are a point of the 74th's circle by its circle, torusing; alone they co-sequence on a straight line of it, a quarter of a round a moment both.<br>"
           "Bi-coupling by their me 1s, me-parities, the co-sequencing bends, and from all locations comes to one straight line of two points, the podal.<br>"
           f"At sums of four times a number the dots are in phase on it, at sums two more podal to one another: at all {own['count']:,} locations of 21 pairs.</div>")
ARIA = ("Five parts and a list. A four by four grid with an accent diagonal of four cells and arrows along it, and a dashed parallel. A second four by "
        "four grid with moment numbers in its cells and two accent cells joined by a double arrow. Two strips of numbers 0, 1 and 2 over twenty-nine "
        "moments. A table of ten pairs with two small four by four grids. A twelve by twenty grid with sixty accent cells on a straight line.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("The Universal All-Parity, a Torusing Surface of Prime Universes Co-Sequencing", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft78.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft78_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft78_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
