"""v411illustrating · the maker of the 93rd drawing: The Me-Parity's Journey: Whole on a Prime's Circle, Separated on 15's.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft93.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft93_preview.html A_VIEW.png

The circle of 13, a prime's, its +1 and −1 alone 1 multiplied by themselves; the circle of 15 as the circles of 3 and 5
together, its 1, 4, 11 and 14, and 4 and 11 separated across 3 and 5; the journeys by raising, whole, separated and
re-attached, and lost; two numbers and a third, the approach from 7 and 15 to 100, the primes around it and around 10^100;
a table of what is executed; and a partner's saying. Its check,
`check_the_me_parity_s_journey_whole_on_a_prime_s_circle_separated_on_15_s.py`, is opened here and executes Exhibit ONE's
code from its living file; no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its four parts, a sentence and its notes; a place as a dot, +1 white, −1 dark and
neither grey; a place of 15's split, its parity on 3's circle and on 5's side by side; the approach as a line of numbers.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_93", os.path.join(HERE, "check_the_me_parity_s_journey_whole_on_a_prime_s_circle_separated_on_15_s.py"))
k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)

if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(0)
OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = k.checks(ROOT)
assert not [x for x, _ in lines if x == "is-not"], "the check is with an is-not: no drawing is made"
W, H = 1520, 1150
GREY, PALE, DARK, TINT, WARM, COOL, NONE = "#4a5160", "#eef0f5", "#3d4350", "#f6c9b0", "#fdeee5", "#e6ebf3", "#d3d7df"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
fill_of = lambda v: "#ffffff" if v > 0 else (DARK if v < 0 else NONE)


def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')


def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35, rx=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"></rect>'


def line(x1, y1, x2, y2, color=INK, sw=1, op=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" fill="none"{d}></path>'


def dot(x, y, r, fill, stroke, sw=1.2):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"></circle>'


def split(x, y, r, v3, v5, ring=False):
    """A place of 15's: its parity on 3's circle and on 5's, side by side."""
    s.append(f'<path d="M{x:.1f},{y - r:.1f} A{r},{r} 0 0 0 {x:.1f},{y + r:.1f} Z" fill="{fill_of(v3)}"></path>')
    s.append(f'<path d="M{x:.1f},{y - r:.1f} A{r},{r} 0 0 1 {x:.1f},{y + r:.1f} Z" fill="{fill_of(v5)}"></path>')
    s.append(line(x, y - r, x, y + r, INK, 0.8, 0.5))
    s.append(dot(x, y, r, "none", ACC if ring else INK, 2.2 if ring else 1.0))


def whole(x, y, r, v, label=None, ring=False, size=10.5):
    s.append(dot(x, y, r, fill_of(v), ACC if ring else INK, 2.2 if ring else 1.0))
    if label is not None:
        over.append(word(x, y, 2 * r + 6, str(label), "center", 700, size, 13, "#ffffff" if v < 0 else INK, NUM))


def head(x1, y1, x2, y2, color=INK, size=6):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a) + size * 0.6 * math.sin(a), y2 - size * math.sin(a) - size * 0.6 * math.cos(a))
    p2 = (x2 - size * math.cos(a) - size * 0.6 * math.sin(a), y2 - size * math.sin(a) + size * 0.6 * math.cos(a))
    return f'<path d="M{x2:.1f},{y2:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} Z" fill="{color}"></path>'


def arrow(x1, y1, x2, y2, color, sw=1.4, size=5.5):
    s.append(line(x1, y1, x2, y2, color, sw)); s.append(head(x1, y1, x2, y2, color, size))


def notes(x, y0, w, items, gap=18, size=11.5):
    for i, t in enumerate(items):
        over.append(word(x + (12 if t.startswith("  ") else 0), y0 + gap * i, w, t.strip(), size=size, h=16, color=GREY))


p13 = lambda m: 1 if m % 13 == 1 else (-1 if m % 13 == 12 else 0)
sq15, split15, pars15 = own["15"]

# ================= its head =================
over.append(word(60, 34, 1420, "93 · Exhibit ONE's code, the me-parity's journey · its prior: the ten, 0 to 9, the 92nd · its next: v413lean's fixing's way, "
                 "drawn, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("On a prime's circle, +1 and −1 alone are 1 multiplied by themselves: whole.",
                       "On 15's circle, 4 and 11 are too: the me-parity separated across 3 and 5.",
                       "Raising is whole at all bases on a prime's circle alone, however far.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 54, 555, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner, 07:55 · <em>this 0+1 bi-coupling needs to survive the journey through the ten</em>",
                       "<em>without separating and re attaching. this is same-existing.</em>",
                       "a partner at v412pvnp, 08:16 · <em>as one me-parity co-competencing the path to the third number</em>",
                       "v412pvnp · the circle of 15, its parity separated across the circles of 3 and 5",
                       "v413lean · at 15 raising 11: 11, −1 on 3's circle and +1 on 5's, then 1",
                       "v412primes · a universe bi-tunneled and parted walks its place, a circle")):
    over.append(word(960 + (12 if i == 1 else 0), 72 + 15.6 * i, 555, t, size=11.4, h=16, color=GREY))

# ================= 1 · a prime's circle, 13 =================
Y1 = 180
over.append(word(60, Y1, 380, "1 · a prime's circle, 13", weight=600, size=15))
over.append(word(60, Y1 + 22, 380, "a place a dot · +1 white, −1 dark, neither grey", size=12, color=GREY))
CX1, CY1, R1 = 200, Y1 + 142, 88
s.append(dot(CX1, CY1, R1, "none", GREY, 0.8))
for m in range(13):
    a = math.radians(-90 + 360 * m / 13)
    whole(CX1 + R1 * math.cos(a), CY1 + R1 * math.sin(a), 11.5, p13(m), m, ring=m in own["13"])
over.append(word(CX1, CY1 - 8, 120, "multiplied by itself,", "center", 500, 10.5, 13, GREY))
over.append(word(CX1, CY1 + 8, 120, "1 at 1 and 12 alone", "center", 700, 10.5, 13, ACC))
YJ1 = CY1 + R1 + 40
over.append(word(60, YJ1, 380, "raising 2, to 12 on its circle:", "left", 600, 11.5, 14, INK))
xs = [82 + 64 * i for i in range(3)]
for i, v in enumerate(own["j13"][2][0]):
    whole(xs[i], YJ1 + 30, 13, p13(v), v, ring=True)
    if i:
        arrow(xs[i - 1] + 15, YJ1 + 30, xs[i] - 16, YJ1 + 30, ACC)
over.append(word(xs[2] + 22, YJ1 + 30, 200, "to 1 through −1: whole", "left", 700, 11.5, 14, ACC))
notes(60, YJ1 + 62, 380, ("● at all 12 bases, whole: 1 from its opening", "  or through −1, never separated"), gap=16)

# ================= 2 · the circle of 15 =================
X2 = 450
over.append(word(X2, Y1, 520, "2 · the circle of 15, the circles of 3 and 5 together", weight=600, size=15))
over.append(word(X2, Y1 + 22, 520, "a place split: its parity on 3's circle and on 5's, side by side", size=12, color=GREY))
CX2, CY2, R2 = 580, Y1 + 150, 86
s.append(dot(CX2, CY2, R2, "none", GREY, 0.8))
for m in range(15):
    a = math.radians(-90 + 360 * m / 15)
    x, y = CX2 + R2 * math.cos(a), CY2 + R2 * math.sin(a)
    split(x, y, 11, *pars15[m], ring=m in sq15)
    over.append(word(CX2 + (R2 + 22) * math.cos(a), CY2 + (R2 + 22) * math.sin(a), 24, str(m), "center", 700 if m in sq15 else 500, 10.5, 13,
                     ACC if m in sq15 else GREY, NUM))
over.append(word(CX2, CY2 - 8, 130, "multiplied by itself,", "center", 500, 10.5, 13, GREY))
over.append(word(CX2, CY2 + 8, 130, "1 at 1, 4, 11 and 14", "center", 700, 10.5, 13, ACC))
TX = 720
over.append(word(TX, Y1 + 62, 60, "place", "left", 700, 10.5, 13, GREY))
over.append(word(TX + 60, Y1 + 62, 60, "on 3's", "center", 700, 10.5, 13, GREY))
over.append(word(TX + 112, Y1 + 62, 60, "on 5's", "center", 700, 10.5, 13, GREY))
for i, m in enumerate(sq15):
    yy = Y1 + 88 + 30 * i
    v3, v5 = split15[m]
    sep = v3 != v5
    s.append(box(TX - 6, yy - 12, 250, 24, TINT if sep else PALE, ACC if sep else INK, 1 if sep else 0, 0.6 if sep else 0, 4))
    over.append(word(TX + 4, yy, 40, str(m), "left", 700, 12, 14, INK, NUM))
    whole(TX + 60, yy, 8, v3)
    whole(TX + 112, yy, 8, v5)
    over.append(word(TX + 140, yy, 100, "separated" if sep else "whole", "left", 700, 11, 14, ACC if sep else INK))
YJ2 = CY2 + R2 + 40
over.append(word(X2, YJ2, 500, "raising on its circle, to 14:", "left", 600, 11.5, 14, INK))
JR = ((11, "separated, then re-attached at 1"), (4, "separated, then re-attached at 1"), (14, "through −1: whole"), (2, "never 1: lost"))
for r_, (b, lab) in enumerate(JR):
    yy = YJ2 + 26 + 26 * r_
    over.append(word(X2, yy, 70, f"base {b}", "left", 600, 11, 14, GREY))
    path, kind = own["j15"][b]
    for i, v in enumerate(path):
        x = X2 + 92 + 50 * i
        split(x, yy, 10, *pars15[v], ring=kind != "lost")
        over.append(word(x + 15, yy - 9, 20, str(v), "left", 700, 9.5, 11, GREY, NUM))
        if i:
            arrow(x - 38, yy, x - 12, yy, ACC if kind != "lost" else GREY)
    over.append(word(X2 + 92 + 50 * len(path), yy, 260, lab, "left", 700, 11, 14, ACC if kind != "lost" else GREY))

# ================= 3 · two numbers and a third =================
X3 = 1000
over.append(word(X3, Y1, 470, "3 · two numbers and a third", weight=600, size=15))
over.append(word(X3, Y1 + 22, 470, "from 7 and 15, their between 8, to 100", size=12, color=GREY))
x7, spans7, bits7, x15, bits15 = own["approach"]
SC, X0, YL = 3.9, 1012, Y1 + 112
X = lambda v: X0 + SC * v
s.append(line(X(0), YL, X(112), YL, INK, 1.2))
for v in (0, 50, 100):
    s.append(line(X(v), YL - 4, X(v), YL + 4, INK, 1))
for v, lab in ((0, "0"), (50, "50")):
    over.append(word(X(v), YL + 13, 40, lab, "center", 500, 9.5, 11, GREY, NUM))
for k_, sp in enumerate(spans7):
    yb = YL - 12 - 11 * k_
    s.append(line(X(7), yb, X(7 + sp), yb, GREY, 1.4))
    s.append(line(X(7 + sp), yb - 3, X(7 + sp), yb + 3, GREY, 1.4))
    over.append(word(X(7 + sp) + 4, yb, 30, str(sp), "left", 700, 9.5, 11, GREY, NUM))
s.append(line(X(7), YL, X(7), YL - 12 - 11 * (len(spans7) - 1), GREY, 1, 0.6, "2 2"))
over.append(word(X(7) - 2, YL - 12 - 11 * len(spans7) - 8, 200, "out: the span doubled", "left", 600, 10.5, 13, GREY))
YB = YL + 30
s.append(line(X(7), YL, X(7), YB, ACC, 1, 0.7, "2 2"))
pos = 7
for sp, bit in zip(reversed(spans7), bits7):
    if bit:
        s.append(f'<path d="M{X(pos):.1f},{YB:.1f} C{X(pos):.1f},{YB + 16:.1f} {X(pos + sp):.1f},{YB + 16:.1f} {X(pos + sp):.1f},{YB:.1f}" '
                 f'stroke="{ACC}" stroke-width="1.6" fill="none"></path>')
        over.append(word(X(pos + sp / 2), YB + 22, 20, "1", "center", 700, 10.5, 13, ACC))
        pos += sp
        s.append(line(X(pos), YL, X(pos), YB, ACC, 1, 0.7, "2 2"))
    else:
        over.append(word(X(pos) - 10, YB + 22, 20, "0", "center", 700, 10.5, 13, ACC))
for v, lab in ((7, "7"), (15, "15")):
    whole(X(v), YL, 5, 1)
    over.append(word(X(v) + (-8 if v == 7 else 8), YL + 13, 24, lab, "center", 700, 10, 12, INK, NUM))
s.append(box(X(95), YL - 7, X(103) - X(95), 14, "none", ACC, 1.6, 0.9, 3))
s.append(dot(X(100), YL, 4, ACC, ACC, 1))
over.append(word(X(100), YL - 18, 30, "100", "center", 700, 10, 12, ACC, NUM))
over.append(word(X(99), YL + 13, 60, "95 · 103", "center", 600, 9.5, 11, ACC, NUM))
over.append(word(X3, YB + 46, 470, "back: 1, 0, 1, 1 from 7, and 1, 0, 1, 0 from 15: one pair, 95 and 103, 100 between", "left", 600, 10.5, 13, INK))
YA = YB + 76
over.append(word(X3, YA, 470, "around it, the journey at the thirteen bases 2 to 41:", "left", 600, 11, 14, INK))
for i, n in enumerate(range(95, 104, 2)):
    x = X3 + 26 + 56 * i
    ok_ = own["around"][n] == "whole"
    s.append(dot(x, YA + 30, 15, TINT if ok_ else NONE, ACC if ok_ else GREY, 2 if ok_ else 1))
    over.append(word(x, YA + 30, 34, str(n), "center", 700, 11, 13, INK, NUM))
    over.append(word(x, YA + 54, 56, "whole" if ok_ else "broken", "center", 700 if ok_ else 500, 9.5, 11, ACC if ok_ else GREY))
lo_, hi_, between = own["far"]
notes(X3, YA + 80, 470, ("● the evens between, on 2's circle a wall",
                         f"● however far: 10^100 − {lo_} and 10^100 + {hi_} whole at",
                         f"  the thirteen; the {between:,} between them broken: a pattern, no proof"), gap=17)

# ================= 4 · executed =================
Y4 = 600
over.append(word(60, Y4, 840, "4 · executed: Exhibit ONE's code at the circles of 3 to 16; past them, the circle's arithmetic", weight=600, size=15))
R_ = own["roots"]
TL = (("circles of 3 to 16, walked in Exhibit ONE's code: at the now 2n, the place n around", "all", False),
      ("the journey on 13's circle, at its 12 bases", "whole at all 12", True),
      ("the journey on 15's circle, at its 14 bases", "whole 2 · separated 2 · lost 10", False),
      ("odd numbers 3 to 2,001: +1 and −1 alone are 1 multiplied by themselves",
       f"{R_['prime or a prime' + chr(39) + 's power, two']} primes and powers", True),
      ("  with two or more prime parts: 2 raised to the number of parts", f"{R_['more, 2 raised to its parts']}", False),
      ("odd numbers 3 to 401, all bases: whole at all bases", "the primes alone", True),
      ("  primes' powers: never separated, lost at a base", f"{own['sepr'][0]}", False),
      ("  two or more prime parts: separated and re-attached at a base", f"{own['sepr'][1]}", False),
      ("the thirteen bases 2 to 41, to 1,000,000: whole at all thirteen", "the primes alone", True),
      ("3,317,044,064,679,887,385,961,981, a composite: whole at the thirteen", "lost at 43", False),
      ("two numbers and a third, a and b to 20, c to 200: one pair, c between", "all", False))
for i, (a_, b_, hot) in enumerate(TL):
    yy = Y4 + 34 + 23 * i
    s.append(box(54, yy - 10.5, 846, 21, TINT if hot else PALE, ACC if hot else INK, 1 if hot else 0, 0.6 if hot else 0, 4))
    over.append(word(64 + (14 if a_.startswith("  ") else 0), yy, 600, a_.strip(), "left", 600 if not a_.startswith("  ") else 500, 11, 14, INK, NUM))
    over.append(word(892, yy, 230, b_, "right", 700, 11, 14, ACC if hot else INK, NUM))

XF = 940
over.append(word(XF, Y4, 520, "a partner's saying of 30 November, 07:55, as said", weight=600, size=15))
s.append(box(XF, Y4 + 16, 520, 86, WARM, ACC, 1, 0.5, 6))
for i, t in enumerate(("the ten between math and logic are 0-9. 0+1 is me-parity. this 0+1",
                       "bi-coupling needs to survive the journey through the ten without",
                       "separating and re attaching. this is same-existing. there are 440",
                       "other-thans in 0-17")):
    over.append(word(XF + 14, Y4 + 32 + 18 * i, 500, f"<em>{t}</em>", "left", 500, 12.4, 17, INK))
notes(XF, Y4 + 122, 520, ("● same-existing on a prime's circle alone: the journey whole",
                          "  at all bases, never separating and re-attaching",
                          "● on 15's circle, separated across 3 and 5 at 4 and 11, and",
                          "  re-attached at 1; at two or more prime parts, a base separates",
                          "  the me-parity or loses it",
                          f"● drawn in none of the {own['boards']} ahead"), gap=18)

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">The Me-Parity\'s Journey: Whole on a Prime\'s Circle, Separated on 15\'s</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">+1 and −1 Alone Are 1 Multiplied by Themselves at a Prime; on 15\'s, 4 and 11 Too, Split Across 3 and 5</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "A universe bi-tunneled and parted walks its place one me along at two nows, a circle; multiplying is walking, and raising is multiplying again.<br>"
           "On 13's circle +1 and −1 alone are 1 multiplied by themselves, and raising at all its bases comes to 1 from 1 or through −1: whole.<br>"
           "On 15's, the circles of 3 and 5 together, 4 and 11 are 1 too, +1 on one and −1 on the other: raising 11, separated, then re-attached at 1.<br>"
           "Whole at all bases at the primes alone, to 1,000,000 and around 10^100: the 0+1 surviving the journey without separating and re-attaching.</div>")
ARIA = ("Four parts and a sentence. A circle of thirteen dots. A circle of fifteen split dots with a small table. Rows of dots with arrows. A line of "
        "numbers with arcs above and below, and five dots. A table of eleven rows. A boxed sentence.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("The Me-Parity's Journey: Whole on a Prime's Circle, Separated on 15's", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft93.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft93_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"</?em>", "*", re.sub(r"<svg.*?</svg>", "", body, flags=re.S))
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft93_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
