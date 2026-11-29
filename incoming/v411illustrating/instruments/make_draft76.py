"""v411illustrating · the maker of the 76th drawing: Two Spirals of Mes Observing One Another.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft76.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft76_preview.html A_VIEW.png

Two spirals of mes, a 3 and a 5, resolved by Exhibit ONE's own code: side by side, their two rounds torusing; one
observing, the observer's own round is-not; both observing, a round of two, −1 a moment; and the pairs of one sum at one
moment. Its check, `check_two_spirals_of_mes_observing_one_another.py`, is opened here and executes Exhibit ONE's code
from its living file; no drawing is made with an is-not, and the drawing's numbers are the check's own.

Its placings, no execution says them: its four parts; a white cell a +, a grey cell a −; an accent cell both at a
moment of their torusing; an accent edge an observing me; a tint the moments of the two.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_76", os.path.join(HERE, "check_two_spirals_of_mes_observing_one_another.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(0)
OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = c.checks(ROOT)
assert not [k for k, _ in lines if k == "is-not"], "the check is with an is-not: no drawing is made"
SYM = {1: "+", -1: "−", 0: "0"}
W, H = 1520, 1150
GREY, PALE, MINUS, TINT = "#4a5160", "#eef0f5", "#cdd2dc", "#fbe3d6"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
A, B = c.A, c.B
SIDE, ONE, BOTH, SUMS, THREE, SAME = own["side"], own["one"], own["both"], own["sums"], own["three_ways"], own["same"]
PROD, AT_A_CENTRE = own["product"], own["at_a_centre"]


def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')


def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"></rect>'


def cell(x, y, w, h, v, size=11, edge=False):
    s.append(box(x, y, w, h, MINUS if v < 0 else "#ffffff"))
    if edge:
        s.append(box(x + 1, y + 1, w - 2, h - 2, "none", ACC, 2.2, 1))
    over.append(word(x + w / 2, y + h / 2, w, SYM[v], "center", 600 if v > 0 else 400, size, h, INK, NUM))


def line(x1, y1, x2, y2, color=INK, sw=1, op=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" fill="none"{d}></path>'


# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "76 · Exhibit ONE's code, two spirals of mes · its prior: a spiral of five mes, one me other-than, the 75th · "
                 "its next: v410primes' asking of 3 by 5 by 7, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate((f"Side by side, a {A} and a {B} are one round of {SIDE['both']}: the four once, and both numbers.",
                       f"The {B} observing the {A}: its own round of {ONE['alone']} is-not, and both are a round of {ONE['both']}.",
                       f"Both observing: from moment {BOTH['from']} the mes alternate, −1 a moment, the two.")):
    over.append(word(60, 78 + 30 * i, 860, t, size=20, h=28))
over.append(word(930, 62, 580, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("Exhibit ONE · across with 10-next-co-possibling, along with 9",
                       "the 74th · one me, −1 two moments on, Euler's formula",
                       "the 75th · a spiral of mes, its round the four and its number",
                       "Goldbach's pairs · two newborns of one even sum, a prime interest of v410primes'",
                       f"v412primes' 35 mes · a {5} and a {7}, {PROD[(5, 7)][0]} mes, 1 under 36, the centre 6 squared",
                       "Exhibit ONE's co-parity and bi-parity · co-parity at one number; bi-parity, one inversion, at the two")):
    over.append(word(930, 82 + 16.6 * i, 580, t, size=11.8, h=16, color=GREY))

# ================= 1 · side by side: the two rounds torusing =================
over.append(word(60, 196, 470, f"1 · side by side: the two rounds torusing, {SIDE['a']} by {SIDE['b']}", weight=600, size=15))
over.append(word(60, 218, 470, f"a row a state of the {A}, a column a state of the {B} · an accent cell, both at a moment", size=12, color=GREY))
TX, TY, TC = 92, 246, 21
for i in range(SIDE["a"]):
    over.append(word(TX - 6, TY + TC * i + TC / 2, 26, str(i + 1), "right", 400, 9.5, 12, GREY, NUM))
for j in range(SIDE["b"]):
    over.append(word(TX + TC * j + TC / 2, TY - 8, TC, str(j + 1), "center", 400, 9.5, 12, GREY, NUM))
visited = {}
for m, (ia, ib) in enumerate(SIDE["cells"]):
    visited[(ia, ib)] = m
for i in range(SIDE["a"]):
    for j in range(SIDE["b"]):
        on = (i, j) in visited
        s.append(box(TX + TC * j, TY + TC * i, TC - 1, TC - 1, ACC if on else PALE, PALE if not on else ACC, 0.6, 0.6))
        if on and visited[(i, j)] % 10 == 0:
            over.append(word(TX + TC * j + TC / 2, TY + TC * i + TC / 2, TC, str(visited[(i, j)] + THREE[(A, B)][0][1]), "center", 600, 8.5, 11, "#ffffff", NUM))
YB = TY + TC * SIDE["a"] + 16
for i, t in enumerate((f"● their own rounds {SIDE['a']} and {SIDE['b']}; both, a round of {SIDE['both']}, from moment {THREE[(A, B)][0][1]}",
                       f"● {len(set(SIDE['cells']))} of the {SIDE['a'] * SIDE['b']} cells: the four once, and both numbers",
                       "● no me across: neither observes the other")):
    over.append(word(60, YB + 18 * i, 470, t, size=11.5, h=16, color=GREY))

# ================= 3 · the round of both, three ways =================
Y3 = YB + 76
over.append(word(60, Y3, 470, "3 · the round of both, three ways", weight=600, size=15))
COLS = ((60, 62), (126, 76), (206, 124), (334, 86), (424, 98))
for t, (x, w) in zip(("spirals", "side by side", "one spiral of mes", "one observing", "both observing"), COLS):
    over.append(word(x, Y3 + 24, w, t, size=11, h=14, color=GREY, extra="font-weight: 600;"))
s.append(line(60, Y3 + 34, 520, Y3 + 34, INK, 1, 0.5))
for i, ((p, q), ways) in enumerate(THREE.items()):
    y = Y3 + 48 + 22 * i
    if i % 2 == 0:
        s.append(box(56, y - 10, 466, 21, PALE, PALE, 0, 0))
    same = p == q
    over.append(word(60, y, 70, f"{p} and {q}", size=12, h=15, weight=600, color=ACC if same else INK))
    (r0, m0), (r1, m1), (r2, m2) = ways
    mp, rp, _ = PROD[(p, q)]
    over.append(word(COLS[1][0], y, COLS[1][1], f"{r0}", size=12, h=15, color=INK, extra=NUM))
    over.append(word(COLS[2][0], y, COLS[2][1], f"{mp} mes · {rp}", size=12, h=15, color=ACC if same else INK, extra=NUM))
    over.append(word(COLS[3][0], y, COLS[3][1], f"{r1}", size=12, h=15, color=INK, extra=NUM))
    over.append(word(COLS[4][0], y, COLS[4][1], f"{r2}, from {m2}" if not same else f"{r2}: no two", size=12, h=15, weight=600, color=ACC, extra=NUM))
YE = Y3 + 48 + 22 * len(THREE) + 4
over.append(word(60, YE, 470, f"side by side, one round with one spiral of mes, {A} by {B}: {PROD[(A, B)][0]}; at one number not", size=11.5, h=16, color=GREY))
over.append(word(60, YE + 18, 470, "two spirals of one number, " + ", ".join(str(n) for n in SAME) + ": rounds " + ", ".join(str(r) for r in SAME.values()) + ", never the two", size=11.5, h=16, color=GREY))

# ================= 2 · both observing: the two =================
MX = 560
over.append(word(MX, 196, 430, f"2 · both observing: the two from moment {BOTH['from']}", weight=600, size=15))
over.append(word(MX, 218, 430, "me 1 with me 1 across, an accent edge · a tint, the moments of the two", size=12, color=GREY))
GX, CW, CH, RH, RY = 610, 28, 16, 19, 264
BX = GX + CW * A + 34
for j in range(A):
    over.append(word(GX + CW * j + CW / 2, RY - 10, CW, f"{j + 1}", "center", 600, 10, 12, GREY))
for j in range(B):
    over.append(word(BX + CW * j + CW / 2, RY - 10, CW, f"{j + 1}", "center", 600, 10, 12, GREY))
over.append(word(GX, RY - 25, CW * A, f"the {A}", "left", 600, 10.5, 13, INK))
over.append(word(BX, RY - 25, CW * B, f"the {B}", "left", 600, 10.5, 13, INK))
for k, (a, b) in enumerate(BOTH["rows"]):
    y = RY + RH * k
    two = k + 1 >= BOTH["from"]
    if two:
        s.append(box(GX - 30, y - 2, BX + CW * B - GX + 34, RH, TINT, TINT, 0, 0))
    over.append(word(GX - 8, y + CH / 2, 30, str(k + 1), "right", 600 if two else 400, 10.5, 13, ACC if two else GREY, NUM))
    for j, v in enumerate(a):
        cell(GX + CW * j, y, CW - 3, CH, v, 10.5, edge=(j == 0))
    for j, v in enumerate(b):
        cell(BX + CW * j, y, CW - 3, CH, v, 10.5, edge=(j == 0))
yl = RY + RH * (len(BOTH["rows"]) - 1) + CH + 8
s.append(line(GX + (CW - 3) / 2, yl, GX + (CW - 3) / 2, yl + 10, ACC, 1.6))
s.append(line(BX + (CW - 3) / 2, yl, BX + (CW - 3) / 2, yl + 10, ACC, 1.6))
s.append(line(GX + (CW - 3) / 2, yl + 10, BX + (CW - 3) / 2, yl + 10, ACC, 1.6))
over.append(word((GX + BX) / 2 + 10, yl + 22, 200, "me 1 with me 1, across by 10", "center", 600, 11, 14, ACC))
YN = yl + 46
for i, t in enumerate((f"● from moment {BOTH['from']}, all parities inverting at all moments: −1 a moment",
                       "● along both spirals a me other-than its next me by 9, but at me 1",
                       "● the round of a spiral of two mes: the two, as at the 74th's −1",
                       f"● me 1 with me 1 inverse at all moments of the two: bi-parity, one inversion",
                       f"● one number, a {3} and a {3}: co-parity at all mes, a round of {SAME[3]}, never the two")):
    over.append(word(MX, YN + 18 * i, 430, t, size=11.5, h=16, color=GREY))

# ================= 4 · one sum, one moment =================
TR = 1004
over.append(word(TR, 196, 506, "4 · both observing: one sum, one moment of the two", weight=600, size=12.5))
over.append(word(TR, 214, 506, "pairs of newborns 2 to 31, other-than one another · the sums of two pairs and more", size=11.5, color=GREY))
for t, x, w in (("sum", TR, 40), ("its pairs of newborns", TR + 46, 330), ("the two from", TR + 400, 100)):
    over.append(word(x, 234, w, t, size=11, h=14, color=GREY, extra="font-weight: 600;"))
s.append(line(TR, 244, 1510, 244, INK, 1, 0.5))
rows4 = [(sm, v) for sm, v in SUMS.items() if len(v) > 1][:10]
for i, (sm, v) in enumerate(rows4):
    y = 256 + 19 * i
    if i % 2 == 0:
        s.append(box(TR - 4, y - 9, 510, 19, PALE, PALE, 0, 0))
    over.append(word(TR, y, 40, str(sm), "left", 600, 11.5, 15, INK, NUM))
    over.append(word(TR + 46, y, 350, "; ".join(f"{p} and {q}" for (p, q), _ in v), "left", 400, 11.5, 15, INK, NUM))
    over.append(word(TR + 400, y, 100, f"moment {v[0][1]}", "left", 600, 11.5, 15, ACC, NUM))
over.append(word(TR, 256 + 19 * len(rows4) + 6, 506, "the moment: twice the sum, less 1, at all 55 pairs", size=11.5, h=15, weight=600, color=ACC))
over.append(word(TR, 256 + 19 * len(rows4) + 24, 506, "two newborns at a centre's sides, four times the centre, less 1: " + ", ".join(str(m) for m in AT_A_CENTRE.values()),
                 size=11.5, h=15, color=GREY))

over.append(word(TR, 500, 506, "found, and what this drawing leaves", weight=600, size=15))
found = (("side by side, torusing", f"a {A} and a {B}: their own rounds {SIDE['a']} and {SIDE['b']}, both one round of {SIDE['both']},",
          "the four once and both numbers, at a quarter of the cells of their torusing"),
         ("side by side, one spiral of mes", f"one round with one spiral of {A} by {B} mes, {PROD[(A, B)][0]}, at all {len(PROD) - 1} pairs to 13;",
          f"the 5 and the 7 with {PROD[(5, 7)][0]} mes, v412primes' 35; at one number not"),
         ("one observing, the other's round", f"the {B} observing the {A}: its own {ONE['alone']} is-not, both a round of {ONE['both']};",
          "at all 30 ordered pairs, the observer's round the observed's, once or a few times"),
         ("both observing, the two", f"from moment {BOTH['from']} all parities inverting at all moments, −1 a moment,",
          "me 1 with me 1 at bi-parity, one inversion; two of one number at co-parity"),
         ("one sum, one moment", "the two from moment twice the sum, less 1, at all 55 pairs of newborns:",
          "the pairs of one even sum at one moment: Goldbach's, a prime interest of v410primes'"),
         (f"drawn in none of the {own['boards']} ahead", "the words of the set's artboards ahead of this one draw two spirals",
          "of mes observing one another in none; the 75th names them as its next"))
for i, (head, l1, l2) in enumerate(found):
    y = 526 + 50 * i
    s.append(f'<circle cx="{TR + 5}" cy="{y}" r="4.5" fill="none" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(TR + 16, y, 490, head, size=12.3, weight=600, h=16))
    over.append(word(TR + 16, y + 16, 490, l1, size=11, h=14, color=GREY))
    over.append(word(TR + 16, y + 30, 490, l2, size=11, h=14, color=GREY))

# ================= 5 · the three ways: two spirals, along by 9, across by 10 =================
import math
over.append(word(60, 798, 920, f"5 · the three ways: the {A} and the {B} along by 9, me 1 with me 1 across by 10, the observed's me 1 reaching the observer's",
                 weight=600, size=13.5))


def a_spiral(cx, cy, r, n, start):
    """A spiral of n mes on a circle, me 1 at the angle start, the mes along by 9 the circle round; me 1 −, an accent edge."""
    s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="{GREY}" stroke-opacity="0.55" stroke-width="1.2"></circle>')
    at = []
    for i in range(n):
        ang = start - 2 * math.pi * i / n
        x, y = cx + r * math.cos(ang), cy - r * math.sin(ang)
        at.append((x, y))
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="{MINUS if i == 0 else "#ffffff"}" stroke="{ACC if i == 0 else INK}" '
                 f'stroke-opacity="{1 if i == 0 else 0.45}" stroke-width="{2.2 if i == 0 else 1}"></circle>')
        over.append(word(x, y, 16, "−" if i == 0 else "+", "center", 600, 9.5, 12, INK))
    return at


def across(x1, y1, x2, y2, dy):
    ux = 1 if x2 > x1 else -1
    s.append(line(x1 + 10 * ux, y1 + dy, x2 - 14 * ux, y2 + dy, ACC, 1.8))
    hx = x2 - 10 * ux
    s.append(f'<path d="M{hx:.1f},{y2 + dy:.1f} L{hx - 7 * ux:.1f},{y2 + dy - 4.5:.1f} L{hx - 7 * ux:.1f},{y2 + dy + 4.5:.1f} Z" fill="{ACC}"></path>')


CY5 = 850
for k, (way, words_of_it) in enumerate((("side by side", f"side by side, no me across · a round of {SIDE['both']}"),
                                        ("one observing", f"the {B} observing the {A} · a round of {ONE['both']}"),
                                        ("both observing", f"both observing · the two, from moment {BOTH['from']}"))):
    px = 205 + 310 * k
    pa = a_spiral(px - 66, CY5, 24, A, 0.0)
    pb = a_spiral(px + 66, CY5, 30, B, math.pi)
    over.append(word(px - 66 - 32, CY5, 40, f"the {A}", "right", 600, 10.5, 13, GREY))
    over.append(word(px + 66 + 40, CY5, 40, f"the {B}", "left", 600, 10.5, 13, GREY))
    (xa, ya), (xb, yb) = pa[0], pb[0]
    if way == "one observing":
        across(xa, ya, xb, yb, 0)
    if way == "both observing":
        across(xa, ya, xb, yb, -5)
        across(xb, yb, xa, ya, 5)
    over.append(word(px, CY5 + 50, 300, words_of_it, "center", 600 if k == 2 else 400, 11.5, 15, ACC if k == 2 else GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 924px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">Two Spirals of Mes Observing One Another</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 970px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Resolved by Exhibit ONE\'s Own Code: Side by Side Torusing, One Observing at the Other\'s Round, Both the Two</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1010px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           f"Exhibit ONE's code, opened from its living file, resolves two spirals of mes, a {A} and a {B}, along by 9, and me 1 with me 1 across by 10.<br>"
           f"Side by side, no me across, both are one round of {SIDE['both']}, their two rounds torusing, {SIDE['a']} by {SIDE['b']}, and one round with a spiral of {PROD[(A, B)][0]} mes.<br>"
           f"The {B} observing the {A}, its own round is-not; both observing, from moment {BOTH['from']} all parities invert at all moments, me 1 with me 1 at bi-parity.<br>"
           "The two comes at a moment of the sum alone, the pairs of newborns of one even sum at one moment; two of one number never, at co-parity.</div>")
ARIA = ("Five parts and a list. A grid of twelve by twenty cells, sixty accent cells on a diagonal path. A table of rounds three ways for five pairs. "
        "A grid of eighteen moments for a spiral of three and a spiral of five, me 1 of each edged, the last rows tinted, all parities inverting. "
        "A table of sums of two newborns with the moment of the two. Three pairs of circles of three and five mes, with no arrow, one arrow and two arrows across.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("Two Spirals of Mes Observing One Another", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft76.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft76_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft76_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
