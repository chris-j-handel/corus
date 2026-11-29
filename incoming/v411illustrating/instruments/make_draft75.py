"""v411illustrating · the maker of the 75th drawing: A Spiral of Five Mes, One Me Other-Than in a Many.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft75.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft75_preview.html A_VIEW.png

A spiral of five mes, Exhibit ONE's spiral of selves, resolved by its own code: one − at the opener, one me other-than
the mes at its sides, one me on at two moments, in a many with the four of the spiral of one; the opening's other-than
at 10 moments; a newborn number of mes with two rounds over all openings, and a 9 with three. Its check, `check_a_spiral_of_five_mes_one_me_other_than.py`, is opened here and
executes Exhibit ONE's code from its living file; no drawing is made with an is-not, and the drawing's numbers are the
check's own.

Its placings, no execution says them: its four parts; a white cell a +, a grey cell a −; an accent edge the other-than
me; a dashed line through it.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_75", os.path.join(HERE, "check_a_spiral_of_five_mes_one_me_other_than.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(0)
OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = c.checks(ROOT)
assert not [k for k, _ in lines if k == "is-not"], "the check is with an is-not: no drawing is made"
SYM = {1: "+", -1: "−", 0: "0"}
W, H = 1520, 1150
GREY, PALE, MINUS = "#4a5160", "#eef0f5", "#cdd2dc"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
P = c.P
PR, OT, MANY, ONE, ROUNDS, FAM, NINE = own["priors"], own["other_than"], own["many"], own["one"], own["rounds"], own["families"], own["nine"]
J = c.join


def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')


def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"></rect>'


def cell(x, y, w, h, v, size=12, edge=False):
    s.append(box(x, y, w, h, MINUS if v < 0 else "#ffffff"))
    if edge:
        s.append(box(x + 1, y + 1, w - 2, h - 2, "none", ACC, 2.4, 1))
    over.append(word(x + w / 2, y + h / 2, w, SYM[v], "center", 600 if (v > 0 or edge) else 400, size, h, ACC if edge else INK, NUM))


def line(x1, y1, x2, y2, color=INK, sw=1, op=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" fill="none"{d}></path>'


# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "75 · Exhibit ONE's code, a spiral of five mes · its prior: Euler's formula, a me's spiral fixed as one circle, the 74th · "
                 "its next: two spirals of mes observing one another, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("A spiral of five mes: one me other-than the mes at its sides, one me on at two moments.",
                       "The many with the four of the spiral of one; at 10 moments, the opening's other-than.",
                       "A newborn number of mes has two rounds alone: the four of all spirals, and its whole.")):
    over.append(word(60, 78 + 30 * i, 860, t, size=20, h=28))
over.append(word(930, 70, 580, "between Exhibit ONE and Natural Mathematics, with the 74th · concept for concept", weight=600, size=12.5))
for i, t in enumerate(("Exhibit ONE · its code from its living file; a me's 9 to its next me, the last to me 1",
                       "Natural Mathematics · four right spiral steps reach 1 again by parities, by moments none",
                       "the 74th · the spiral of one, Euler's formula at the odd eighths of a round",
                       "the field's own · 5 divides 30, 7 divides 126: the little theorem of Fermat")):
    over.append(word(930, 92 + 18 * i, 580, t, size=11.8, h=16, color=GREY))

# ================= 1 · a spiral of 5 mes, a moment a row =================
over.append(word(60, 196, 470, f"1 · a spiral of {P} mes, a moment a row", weight=600, size=15))
over.append(word(60, 218, 470, "one − at the opener · an accent edge, the other-than me · a dashed line through it", size=12, color=GREY))
GX, CW, CH, RH = 132, 40, 19, 23
for j in range(P):
    over.append(word(GX + CW * j + CW / 2, 240, CW, f"me {j + 1}", "center", 600, 10.5, 14, GREY))
centres = []
for k, v in enumerate(PR):
    y = 250 + RH * k
    hot = k in (0, 2 * P, 4 * P)
    over.append(word(GX - 8, y + CH / 2, 40, str(k + 1), "right", 600 if hot else 400, 11, 14, ACC if hot else GREY, NUM))
    for j, x in enumerate(v):
        cell(GX + CW * j, y, CW - 3, CH, x, 11.5, edge=(OT[k] == j + 1))
    centres.append((GX + CW * (OT[k] - 1) + (CW - 3) / 2 + 9, y + CH / 2 + 5))   # through the cell's lower edge, its parity clear
for (x1, y1), (x2, y2) in zip(centres, centres[1:]):
    if x2 >= x1:
        s.append(line(x1, y1, x2, y2, ACC, 1.4, 1, "3 3"))
    else:                                            # the last me to me 1: across the spiral's own seam
        xe, xs, ym = GX + CW * P, GX - 3, (y1 + y2) / 2
        s.append(line(x1, y1, xe, ym, ACC, 1.4, 1, "3 3")); s.append(line(xs, ym, x2, y2, ACC, 1.4, 1, "3 3"))
NX = GX + CW * P + 14
for k, t, col in ((0, "1 · the opening, − at me 1", GREY), (2 * P, f"{2 * P + 1} · the opening's other-than, −1", ACC),
                  (4 * P, f"{4 * P + 1} · a next of moment 1", ACC)):
    over.append(word(NX, 250 + RH * k + CH / 2, 196, t, size=11, h=15, weight=600, color=col))
over.append(word(NX, 250 + RH * 4 * P + CH / 2 + 15, 196, f"a round of {4 * P}", size=11, h=15, weight=600, color=ACC))
for k in range(1, 4 * P):
    if k % 2 == 0 and k not in (2 * P,):
        over.append(word(NX, 250 + RH * k + CH / 2, 160, f"me {OT[k]}", size=10.5, h=14, color=GREY))
YB = 250 + RH * (4 * P + 1) + 14
for i, t in enumerate(("● one me other-than both mes at its sides, at all moments",
                       "● one me on at two moments: the other-than me's round, 10 moments",
                       "● the many with the four; at moment 11 the opening's other-than")):
    over.append(word(60, YB + 18 * i, 470, t, size=11.5, h=16, color=GREY))

# ================= 2 · the many with the four =================
MX = 560
over.append(word(MX, 196, 430, "2 · the many with the four of the spiral of one", weight=600, size=15))
over.append(word(MX, 218, 430, "a moment a column: the many's parity, and the spiral of one's prior", size=12, color=GREY))
SX, SW = 640, 17.2
for k in range(4 * P):
    over.append(word(SX + SW * k + SW / 2, 240, SW, str(k + 1), "center", 600 if k in (0, 2 * P) else 400, 9.5, 13, ACC if k == 2 * P else GREY, NUM))
for lab, y, row in (("the many", 252, MANY), ("spiral of one", 278, ONE)):
    over.append(word(MX, y + 10, 78, lab, size=10.5, h=14, color=GREY, extra="font-weight: 600;"))
    for k in range(4 * P):
        cell(SX + SW * k, y, SW - 2, 20, row[k], 10.5)
over.append(word(MX, 316, 78, "other-than", size=10.5, h=14, color=GREY, extra="font-weight: 600;"))
over.append(word(MX, 336, 78, "its prior", size=10.5, h=14, color=GREY, extra="font-weight: 600;"))
for k in range(4 * P):
    over.append(word(SX + SW * k + SW / 2, 316, SW, str(OT[k]), "center", 600, 10.5, 14, ACC, NUM))
    cell(SX + SW * k, 326, SW - 2, 20, PR[k][OT[k] - 1], 10.5, edge=True)
for i, t in enumerate(("● the many is the spiral of one at all moments: +, −, −, +, its four",
                       "● the other-than me, the many's other-than, me 1 to me 5 two moments a me",
                       "● two moments of the many, both parities their other-than: −1, as at the 74th")):
    over.append(word(MX, 370 + 18 * i, 430, t, size=11.5, h=16, color=GREY))

# ================= 3 · a newborn's two rounds, over all openings =================
over.append(word(MX, 450, 430, "3 · a newborn's two rounds, over all openings of + and −", weight=600, size=15))
over.append(word(MX, 472, 430, "a round, and at how many openings; the openings at its whole, by rotation", size=12, color=GREY))
for t, x, w in (("mes", MX, 40), ("its rounds, at how many openings", MX + 48, 250), ("at its whole, by rotation", MX + 300, 130)):
    over.append(word(x, 496, w, t, size=11, h=14, color=GREY, extra="font-weight: 600;"))
s.append(line(MX, 506, MX + 430, 506, INK, 1, 0.5))
rows = [(p, ROUNDS[p], f"{FAM[p]} families of {p}") for p in c.NEWBORNS] + [(c.NINE, ROUNDS[c.NINE], "a round of the 3 in it")]
for i, (n, rd, fam) in enumerate(rows):
    y = 520 + 24 * i
    if i % 2 == 0:
        s.append(box(MX - 4, y - 11, 438, 23, PALE, PALE, 0, 0))
    over.append(word(MX + 8, y, 30, str(n), "center", 600, 12.5, 16, ACC if n == c.NINE else INK, NUM))
    over.append(word(MX + 48, y, 250, " · ".join(f"{r} at {k:,}" for r, k in rd.items()), "left", 600 if n != c.NINE else 400, 12, 16, INK, NUM))
    over.append(word(MX + 300, y, 130, fam, "left", 400, 11.5, 16, ACC if n == c.NINE else GREY))
over.append(word(MX, 520 + 24 * len(rows) + 6, 430, "5 divides 30, 7 divides 126: families of the number by rotation", size=12.5, h=16, weight=600, color=ACC))
for i, t in enumerate(("● a newborn number: the four of all spirals, and its whole, 4 by it",
                       "● a 9: a round of 12 in it, the 3's own, at openings of period 3",
                       "● the field's little theorem of Fermat, as a number of openings")):
    over.append(word(MX, 680 + 18 * i, 430, t, size=11.5, h=16, color=GREY))

# ================= 4 · a 9 at its opening of period 3 =================
TR = 1004
over.append(word(TR, 196, 506, "4 · a 9 at −, +, + three times: a round of the 3 in it", weight=600, size=12.5))
over.append(word(TR, 214, 506, "three mes other-than at all moments, one in a three apiece", size=11.5, color=GREY))
NX9, CW9, CH9, RH9 = 1040, 27, 14, 16
for j in range(9):
    over.append(word(NX9 + CW9 * j + CW9 / 2, 232, CW9, str(j + 1), "center", 600, 9.5, 12, GREY))
for k, v in enumerate(NINE):
    y = 240 + RH9 * k
    over.append(word(NX9 - 6, y + CH9 / 2, 30, str(k + 1), "right", 600 if k in (0, 12) else 400, 10, 13, ACC if k == 12 else GREY, NUM))
    ots = c.other_than_mes(v)
    for j, x in enumerate(v):
        cell(NX9 + CW9 * j, y, CW9 - 3, CH9, x, 9.5, edge=(j + 1 in ots))
over.append(word(NX9 + CW9 * 9 + 10, 240 + RH9 * 12 + CH9 / 2, 200, "13 · a next of moment 1", size=10.5, h=14, weight=600, color=ACC))

over.append(word(TR, 470, 506, "found, and what this drawing leaves", weight=600, size=15))
found = (("one me other-than, one me on at two moments", "at all moments of a spiral of mes with one − at the opener,",
          "at odd numbers 3 to 39: the other-than me's round, twice its number"),
         ("the many with the four", "the many's parity is the spiral of one's prior: the four of the 74th,",
          "Euler's i, a quarter of a round a moment, in all spirals"),
         ("−1 at 10 moments, 1 at 20", "the opening's other-than at moment 11, and a next of the opening at 21:",
          "a round of 20, four times the mes, the moment dropped"),
         ("a newborn's two rounds, a 9's three", "over all openings a newborn number has 4 and 4 by it alone; a 9 has 4, 12 and 36,",
          "a round of the 3 in it"),
         ("5 divides 30, 7 divides 126", "the openings at a whole are families of the number by rotation: the",
          "field's little theorem of Fermat, as a number of a spiral's openings"),
         (f"drawn in none of the {own['boards']} ahead", "the words of the set's artboards ahead of this one draw a spiral's openings",
          "in families of its number in none"))
for i, (head, l1, l2) in enumerate(found):
    y = 496 + 52 * i
    s.append(f'<circle cx="{TR + 5}" cy="{y}" r="4.5" fill="none" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(TR + 16, y, 490, head, size=12.3, weight=600, h=16))
    over.append(word(TR + 16, y + 16, 490, l1, size=11, h=14, color=GREY))
    over.append(word(TR + 16, y + 30, 490, l2, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 916px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A Spiral of Five Mes, One Me Other-Than in a Many</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 962px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Resolved by Exhibit ONE\'s Own Code, a Newborn Number of Mes: the Four and Its Whole</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1002px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "Exhibit ONE's code, opened from its living file, resolves a spiral of five mes: a me's possibling reaches its next me, and the last me's reaches me 1.<br>"
           "With one − at the opener, one me is other-than the mes at its sides, one me on at two moments, in a many with the four of the spiral of one.<br>"
           "At 10 moments the whole spiral is the opening's other-than, −1, and at 20 a next of the opening: the four of all spirals, and a round its own.<br>"
           "Over all openings a newborn number of mes has two rounds alone, 4 and 4 by its number, and its openings at the whole are families of its number.</div>")
ARIA = ("Four parts and a list. A grid of twenty-one moments for a spiral of five mes, the other-than me edged in the accent with a dashed line through it. "
        "A strip of twenty moments: the many's parity, the spiral of one's prior, and the other-than me. A table of rounds over all openings for 3, 5, 7, 11 and 9 mes. "
        "A grid of thirteen moments for a spiral of nine mes at an opening of period three, three mes edged at all moments.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("A Spiral of Five Mes, One Me Other-Than in a Many", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft75.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft75_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft75_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
