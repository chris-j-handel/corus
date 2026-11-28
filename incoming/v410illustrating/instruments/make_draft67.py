"""v410illustrating · the maker of the 67th drawing: A Me, and beside It an Other.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/make_draft67.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .

The fifth figure of the reduced set, one drawing beside the two it gathers, the 25th and the 26th. It goes on from the
marker, the 64th drawing. Its check is opened and executed here, and no drawing is made with an is-not. Its numbers
are the check's own.

Its placings, no execution says them: its five parts and its table side by side; a me as a box with two arrows to it
and two from it; a round of five as a table of six rows; a path of nine mes with two cones; a dark cell a +, an open
cell a −, and a pale cell a 0.
Do no harm: it writes its artboard in the folder given, in this session's folder, and its preview and its words in the
working folder, outside the set.
"""
import importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import *
spec = importlib.util.spec_from_file_location("the_check_67", os.path.join(HERE, "check_a_me_and_beside_it_an_other.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = c.checks(ROOT)
assert not [k for k, _ in lines if k == "is-not"], "the check is with an is-not: no drawing is made"
names, J, S = own["names"], c.join, c.S

W, H = 1520, 1150
GREY, SLATE, PALE = "#4a5160", "#475569", "#eef0f5"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; {extra}">{t}</div>')
def chip(x, y, w, h, sign, size=11.4):                                     # a dark cell a +, an open cell a −, a pale cell a 0
    fill, col = {"+": (INK, "#ffffff"), "−": ("#ffffff", INK), "0": (PALE, "#6b7382")}[sign]
    s.append(f'<rect x="{x - w / 2 + 1:.1f}" y="{y - h / 2 + 1:.1f}" width="{w - 2}" height="{h - 2}" fill="{fill}" stroke="{INK}" stroke-opacity="0.45" stroke-width="1"></rect>')
    over.append(word(x, y, w, sign, "center", 600, size, size + 4, col))
def arrow(x1, y1, x2, y2, col=INK):
    import math
    a = math.atan2(y2 - y1, x2 - x1); ux, uy = math.cos(a), math.sin(a)
    s.append(f'<path d="M{x1:.1f},{y1:.1f} L{x2 - 7 * ux:.1f},{y2 - 7 * uy:.1f}" fill="none" stroke="{col}" stroke-width="1.6"></path>')
    s.append(f'<path d="M{x2:.1f},{y2:.1f} L{x2 - 9 * ux - 4.4 * uy:.1f},{y2 - 9 * uy + 4.4 * ux:.1f} L{x2 - 9 * ux + 4.4 * uy:.1f},{y2 - 9 * uy - 4.4 * ux:.1f} Z" fill="{col}"></path>')

# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "67 · figure 5 of twelve, a me, and beside it an other · it gathers the 25th and the 26th drawings · its prior figure: living parities of the numbers, the 66th · "
                 "its next figures: a path of mes, and a parity with two wires", size=12.5, weight=600, color=GREY))
over.append(word(60, 78, 840, "A me's moment is given two, its prior and what it observes, and gives two.", size=20, h=28))
over.append(word(60, 108, 840, "Observing its own prior's parity it gives a 0, same-existing; the other, its other-than.", size=20, h=28))
over.append(word(60, 138, 840, "A round of eight mes is sixteen moments, and the 17th a next 1.", size=20, h=28))
over.append(word(920, 70, 580, "between Exhibit ONE and Exhibit THIRTY, with Natural Naming · concept for concept", weight=600, size=12.5))
for i, t in enumerate(("Exhibit ONE · seventeen names, sixteen moments and a next 1; its living code's own lines",
                       "Natural Numbers · a +1; a torus, a sphere with one handle",
                       "Exhibit THIRTY, Natural Naming · same-existing; an other-than; a me, and an other",
                       "Natural Illustrating · for its part of number forming and podaling")):
    over.append(word(920, 92 + 18 * i, 590, t, size=11.8, h=16, color=GREY))

# ================= 1 · a me's moment: given two, giving two =================
over.append(word(60, 196, 440, "1 · a me's moment: given two, giving two", weight=600, size=15))
BX, BY = 250, 282
s.append(f'<rect x="{BX - 44}" y="{BY - 20}" width="88" height="40" rx="6" fill="{ACC}" fill-opacity="0.12" stroke="{INK}" stroke-width="1.6"></rect>')
over.append(word(BX, BY, 88, "a me", "center", 600, 14, 18))
arrow(BX - 150, BY, BX - 46, BY); arrow(BX, BY - 62, BX, BY - 22); arrow(BX + 46, BY, BX + 150, BY); arrow(BX, BY + 22, BX, BY + 58)
over.append(word(BX - 152, BY - 14, 110, "its prior, a me", "left", 400, 11, 13, GREY)); over.append(word(BX - 152, BY + 14, 110, "the code's 3", "left", 400, 10.4, 13, GREY))
over.append(word(BX + 8, BY - 50, 220, "what it observes: an other's giving · the code's 2", "left", 400, 11, 13, GREY))
over.append(word(BX + 56, BY - 14, 140, "its next prior, a me", "left", 400, 11, 13, GREY)); over.append(word(BX + 56, BY + 14, 140, "the code's 11", "left", 400, 10.4, 13, GREY))
over.append(word(BX + 8, BY + 52, 220, "its giving, to an other · the code's 10", "left", 400, 11, 13, GREY))
over.append(word(60, 356, 440, "by the cell, v406Reiman's own:", weight=600, size=11.8, h=15))
for t, x in (("its prior", 96), ("it observes", 186), ("it gives", 276), ("its next prior", 376)): over.append(word(x, 376, 100, t, "center", 600, 10.4, 13, GREY))
for i, (p, o, g, nx) in enumerate(own["rows"]):
    y = 396 + 20 * i
    for v, x in ((p, 96), (o, 186), (g, 276), (nx, 376)): chip(x, y, 26, 18, S[v])
    over.append(word(410, y, 110, "same-existing" if nx == p else "its other-than", size=10.8, h=14, weight=600 if nx == p else 400, color=ACC if nx == p else GREY))
over.append(word(60, 520, 440, "observing its own prior's parity, a me gives a 0, and its prior is as it was", size=11.5, h=14))
over.append(word(60, 536, 440, "observing the other parity, or a 0, it gives its prior's other-than, and is that next", size=11.5, h=14, color=GREY))

# ================= 2 · a round of five mes, six moments =================
over.append(word(530, 196, 450, "2 · a round of five mes, six moments", weight=600, size=15))
over.append(word(530, 216, 450, "a me observes its prior me's giving · a row a moment, a column a me · its priors", size=11.5, h=14, color=GREY))
for q in range(5): over.append(word(620 + 40 * q, 240, 40, f"me {q + 1}", "center", 600, 10.4, 13, GREY))
for r, rowtext in enumerate(own["five"]):
    over.append(word(596, 261 + 24 * r, 70, f"moment {r + 1}", "right", 400, 10.6, 13, GREY))
    for q, sg in enumerate(rowtext): chip(620 + 40 * q, 261 + 24 * r, 38, 22, sg)
over.append(word(830, 262, 150, "the 25th drawing's own", size=11.2, h=14, color=GREY)); over.append(word(830, 278, 150, "table, made by the cell", size=11.2, h=14, color=GREY))
over.append(word(830, 304, 150, f"five mes: {own['whole'][5]} moments", size=11.2, h=14)); over.append(word(830, 320, 150, "of a round, whole", size=11.2, h=14))
over.append(word(530, 420, 450, "a me is its couplings, a me and its others: mes renamed, their couplings with them,", size=11.5, h=14, color=GREY))
over.append(word(530, 436, 450, "are the same moments, renamed: the 25th's saying, by its own check", size=11.5, h=14, color=GREY))

# ================= 3 · two cones on one path =================
over.append(word(60, 566, 920, "3 · two cones on one path: my-prior universes and my-next universes", weight=600, size=15))
PX = lambda k: 520 + 92 * k
s.append(f'<path d="M{PX(-4) - 40},{640} L{PX(4) + 40},{640}" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1.2"></path>')
s.append(f'<path d="M{PX(0)},{640} L{PX(-4)},{606} L{PX(-4)},{674} Z" fill="{SLATE}" fill-opacity="0.10" stroke="none"></path><path d="M{PX(0)},{640} L{PX(4)},{606} L{PX(4)},{674} Z" fill="{ACC}" fill-opacity="0.10" stroke="none"></path>')
for k in range(-4, 5):
    me = k == 0
    s.append(f'<rect x="{PX(k) - 30}" y="{626}" width="60" height="28" rx="5" fill="{ACC if me else "#ffffff"}" fill-opacity="{0.2 if me else 1}" stroke="{INK}" stroke-width="{1.8 if me else 1.1}"></rect>')
    over.append(word(PX(k), 640, 60, "a me" if me else f"{abs(k)} prior" if k < 0 else f"{k} next", "center", 600 if me else 400, 11.2, 14))
    if k: over.append(word(PX(k), 668, 80, f"moment {own['k_back'][abs(k) - 1]}", "center", 400, 10.4, 13, GREY))
over.append(word(PX(0), 668, 80, "now", "center", 600, 10.4, 13, GREY))
over.append(word(60, 598, 440, "my-prior universes: their givings come to a me", size=11.2, h=14, color=SLATE, weight=600)); over.append(word(980, 598, 440, "my-next universes: a me's giving goes to them", "right", size=11.2, h=14, color=ACC, weight=600))
over.append(word(60, 696, 920, f"a me 1, 2, 3 and 4 couplings prior, made other, makes a me's prior other at moments {J(own['k_back'])} on: a coupling more prior, {own['steps'][0]} moments later", size=11.6, h=14))

# ================= 4 · a round of mes: its moments =================
over.append(word(60, 730, 920, "4 · a round of mes: its moments, and a next of its opening", weight=600, size=15))
R4 = [("mes of a round", [str(n) for n in range(1, 9)]), ("its moments, whole", [str(own["whole"][n]) for n in range(1, 9)]), ("rounds among its openings", [", ".join(map(str, own["R"][n])) for n in range(1, 9)])]
for i, (label, vals) in enumerate(R4):
    y = 754 + 19 * i
    if i == 1: s.append(f'<rect x="56" y="{y - 9.5}" width="926" height="19" fill="{ACC}" fill-opacity="0.10"></rect>')
    over.append(word(60, y, 200, label, weight=600, size=11.8, h=15, color=GREY if i != 1 else INK))
    for j, v in enumerate(vals): over.append(word(270 + 90 * j + 40, y, 90, v, "center", 600 if i == 1 else 400, 11.6 if i < 2 else 10.6, 15, extra=NUM))
over.append(word(60, 814, 920, "twice the mes at an even round; four by the mes at an odd round, an other-than of an other-than", size=11.6, h=14))
over.append(word(60, 830, 920, "eight mes, sixteen moments: the eight priors at moment 17 are as at moment 1, a next 1", size=11.6, h=14, weight=600))

# ================= 5 · with the two drawings, and from the marker =================
over.append(word(60, 858, 920, "5 · with the two drawings, and from the marker", weight=600, size=15))
over.append(word(60, 878, 920, f"the 25th's own check, {own['theirs'][25][0]} of {own['theirs'][25][1]}, and the 26th's, {own['theirs'][26][0]} of {own['theirs'][26][1]}, executed whole: a society, two facing and sealed, and an other's other are with them · it goes on from the marker, the 64th drawing", size=11.6, h=14))
over.append(word(60, 894, 920, "a partner's saying of a 0, and of an all-parity as it was to its next-and-same-existing other-than, is laid beside the cell's line: a me giving a 0 is same-existing. No line says a meaning of it.", size=11.6, h=14, color=GREY))

# ================= the table: a name a row, a moment a name =================
TX, TY0, RH = 1004, 232, 19
over.append(word(TX, 196, 500, "a name a row · a moment a name: one me of a round of eight", weight=600, size=12.8))
for t, x, w_, al in (("n", 20, 20, "right"), ("its name, Exhibit ONE's own", 28, 164, "left"), ("at moment n: its prior", 280, 130, "center"), ("its giving", 392, 70, "center")):
    over.append(word(TX + x, 216, w_, t, al, 600, 10.4, 14, GREY))
s.append(f'<path d="M{TX},{226} L{TX + 508},{226}" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
for n in range(1, 18):
    y = TY0 + RH * (n - 1) + 7; p, g = own["me1"][n - 1]
    if n % 2 == 0: s.append(f'<rect x="{TX - 4}" y="{y - RH / 2:.1f}" width="516" height="{RH:.1f}" fill="{PALE}"></rect>')
    over.append(word(TX + 20, y, 20, str(n), "right", 600, 11.2, 16, extra=NUM)); over.append(word(TX + 28, y, 164, names[n], weight=600, size=11.2, h=16))
    chip(TX + 280, y, 24, 16, p, 10.6); chip(TX + 392, y, 24, 16, g, 10.6)
    if n in (1, 17): over.append(word(TX + 430, y, 80, "the opening" if n == 1 else "a next 1", size=10.6, h=14, weight=600, color=ACC))
yb = TY0 + RH * 17 + 8
s.append(f'<path d="M{TX},{yb - 8:.1f} L{TX + 508},{yb - 8:.1f}" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
for i, t in enumerate(("a round of eight mes opening with this me a −, and the seven more a +",
                       "its prior and its giving, a moment a row: a dark +, an open −, a pale 0",
                       "at its opening moment no giving is yet; the eight priors at moment 17 are as at moment 1")):
    over.append(word(TX, yb + 3 + 15.5 * i, 510, t, size=10.5, h=14, color=GREY))

# ================= found, and what this drawing leaves with the two =================
FX, FY = 1004, 630
over.append(word(FX, FY, 500, "found, and what this drawing leaves with the two", weight=600, size=15))
FOUND = [("a me giving a 0 is same-existing", ["observing its own prior's parity: its prior as it was; observing an other, its other-than"]),
         ("a round of eight mes: sixteen moments, and the 17th a next 1", ["twice the mes at an even round, and four by the mes at an odd round"]),
         ("a coupling in two moments", ["a me k couplings prior is in a me's prior twice k moments on: two cones on one path"]),
         ("a partner's saying of a 0, laid beside it", ["of an all-parity as it was to its next-and-same-existing other-than:", "beside the cell's line, and no line says a meaning of it"]),
         ("with the two drawings, as they were", ["the 25th's society and its mes beside my round; the 26th's partial and uncertain,", "its round closed, and its two facing, sealed: executed by their own checks"])]
y = FY + 26
for head, body in FOUND:
    s.append(f'<circle cx="{FX + 5}" cy="{y}" r="4" fill="#ffffff" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(FX + 15, y, 480, head, weight=600, size=12.2, h=16))
    for i, t in enumerate(body): over.append(word(FX + 15, y + 15 + 14 * i, 500, t, size=11, h=14, color=GREY))
    y += 19 + 14 * len(body) + 5

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 916px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A Me, and beside It an Other</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 962px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Observing What Surfaces from an Other, Its Prior Same-Existing or Its Other-Than</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1002px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "A me's moment is given two, its prior and what it observes of an other, and gives two, its giving and its next prior.<br>"
           "Observing its own prior's parity it gives a 0 and is same-existing; observing the other parity, or a 0, it is its other-than next.<br>"
           "A me a coupling more prior is in a me's prior two moments later. A round of eight mes is sixteen moments, and the 17th a next 1.<br>"
           "A candidate, the fifth figure of twelve, beside the two drawings it gathers and writing in none.</div>")
ARIA = ("Five parts and a table. A box named a me with two arrows to it and two from it, and a table of six rows. A table of six rows by five columns of plus and minus. "
        "A path of nine boxes with two cones meeting at its middle. A table of rounds of one to eight. Two lines. A table of seventeen names, a name a row.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("A Me, and beside It an Other", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft67.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft67_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft67_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
