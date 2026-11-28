"""v410illustrating · the maker of the 69th drawing: A Parity, Two Wires.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/make_draft69.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .

The seventh figure of the reduced set, one drawing beside the three it gathers, the 29th, the 30th and the 35th. It
goes on from the marker, the 64th drawing. Its check is opened and executed here, and no drawing is made with an
is-not. Its numbers are the check's own.

Its placings, no execution says them: its five parts and its table side by side; a parity as two stacked wires, a
dark wire on; a name's four digits as four small wires; an accent edge the 17th.
Do no harm: it writes its artboard in the folder given, in this session's folder, and its preview and its words in the
working folder, outside the set.
"""
import importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import *
spec = importlib.util.spec_from_file_location("the_check_69", os.path.join(HERE, "check_a_parity_two_wires.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = c.checks(ROOT)
assert not [k for k, _ in lines if k == "is-not"], "the check is with an is-not: no drawing is made"
names, J = own["names"], c.join

W, H = 1520, 1150
GREY, SLATE, PALE = "#4a5160", "#475569", "#eef0f5"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; {extra}">{t}</div>')
def wires(x, y, bits, w=44, h=9, gap=4, edge=False):                       # wires stacked, a dark wire on
    n = len(bits); top = y - (n * h + (n - 1) * gap) / 2
    for i, b in enumerate(bits):
        s.append(f'<rect x="{x - w / 2:.1f}" y="{top + i * (h + gap):.1f}" width="{w}" height="{h}" rx="2" fill="{INK if b == "1" else "#ffffff"}" stroke="{ACC if edge else INK}" stroke-opacity="{1 if edge else 0.5}" stroke-width="{1.8 if edge else 1}"></rect>')

# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "69 · figure 7 of twelve, a parity, two wires · it gathers the 29th, the 30th and the 35th drawings · its prior figure: a path of mes, the 68th · "
                 "its next figures: one map of the twelve, and no more", size=12.5, weight=600, color=GREY))
over.append(word(60, 78, 840, "A parity is two wires: a +, a −, neither a 0, and both a 3. 0 and 3 are all-parity.", size=20, h=28))
over.append(word(60, 108, 840, "An other-than is a thing nanded with its own; nand-nanding is the thing as it was.", size=20, h=28))
over.append(word(60, 138, 840, "Sixteen is a seam of wires: its −1 is 15, 3 by 5, and its +1 is 17, a next 1.", size=20, h=28))
over.append(word(920, 70, 580, "between Exhibit ONE and Exhibit THIRTY, with Natural Naming · concept for concept", weight=600, size=12.5))
for i, t in enumerate(("Exhibit ONE · seventeen names, a name's number less 1 in four binary digits; its podal, 17 less",
                       "Natural Numbers · seventeen, 2 by 2 by 2 by 2 and 1; the chain three, five, nine, seventeen",
                       "Exhibit THIRTY, Natural Naming · an other-than; all-parity; a parity",
                       "Natural Illustrating · for its part of number forming and podaling")):
    over.append(word(920, 92 + 18 * i, 590, t, size=11.8, h=16, color=GREY))

# ================= 1 · a parity is two wires =================
over.append(word(60, 196, 440, "1 · a parity is two wires", weight=600, size=15))
over.append(word(60, 216, 440, "its + wire over its − wire · a dark wire on", size=11.4, h=14, color=GREY))
SX = lambda n: 120 + 100 * n
for n, (nm, bits) in enumerate((("a 0: neither", "00"), ("a −", "01"), ("a +", "10"), ("a 3: both", "11"))):
    wires(SX(n), 262, bits, w=60, h=12, gap=6); over.append(word(SX(n), 240, 90, str(n), "center", 600, 12, 14, GREY)); over.append(word(SX(n), 292, 100, nm, "center", 600, 11.6, 14))
for a, b, hgt in ((0, 3, 34), (1, 2, 16)):                                  # an other-than, wire by wire: 3 less
    s.append(f'<path d="M{SX(a)},{304} Q{(SX(a) + SX(b)) / 2},{304 + hgt * 2} {SX(b)},{304}" fill="none" stroke="{ACC}" stroke-width="1.5" stroke-dasharray="3 3"></path>')
over.append(word(SX(1.5), 350, 300, "an other-than, wire by wire: 3 less", "center", 600, 11, 14, ACC))
over.append(word(60, 378, 440, "observed alone a 3 is a 0: 0 and 3 are all-parity, the 35th's saying", size=11.5, h=14))
over.append(word(60, 394, 440, "on a round of three, 3 is at a next 0: the two between, a − and a +, one wire on", size=11.5, h=14, color=GREY))

# ================= 2 · nand, and nand-nanding =================
over.append(word(530, 196, 450, "2 · nand, and nand-nanding", weight=600, size=15))
over.append(word(530, 216, 450, "nand, v406Reiman's own: not both · a dark wire on", size=11.4, h=14, color=GREY))
for t, x in (("a thing", 580), ("an other", 660), ("their nand", 750)): over.append(word(x, 240, 90, t, "center", 600, 10.4, 13, GREY))
for i, (a, b, r) in enumerate(own["nand"]):
    y = 262 + 20 * i
    for v, x in ((a, 580), (b, 660), (r, 750)): wires(x, y, "1" if v else "0", w=44, h=11)
over.append(word(810, 258, 170, "an other-than: a thing", size=11.4, h=14)); over.append(word(810, 274, 170, "nanded with its own", size=11.4, h=14))
over.append(word(810, 298, 170, "nand-nanding, two in", size=11.4, h=14)); over.append(word(810, 314, 170, "sequence: as it was", size=11.4, h=14))
over.append(word(530, 362, 450, "a universal-me-now on a single path, by nand alone: the 29th's", size=11.5, h=14, color=GREY))
over.append(word(530, 378, 450, "two nands in sequence, its is and its is-not explored forward: the 30th's", size=11.5, h=14, color=GREY))

# ================= 3 · four wires: a name's four binary digits =================
over.append(word(60, 432, 920, "3 · four wires: a name's number less 1, in four binary digits · and its wires on", weight=600, size=15))
X3 = lambda n: 88 + 53.5 * (n - 1)
for n in range(1, 18):
    bits = own["own_digits"][n] if n < 17 else "0000"
    wires(X3(n), 483, bits, w=40, h=7, gap=3, edge=(n == 17)); over.append(word(X3(n), 454, 50, str(n), "center", 600, 10.6, 13, ACC if n == 17 else GREY))
    over.append(word(X3(n), 510, 52, bits, "center", 400, 10.2, 13, GREY, NUM))
    kind = "a next 1" if n == 17 else next(k for k, v in own["kinds"].items() if n in v)
    over.append(word(X3(n), 524, 56, kind, "center", 600 if kind in ("none on", "all on", "a next 1") else 400, 9.2, 12, ACC if kind in ("none on", "all on", "a next 1") else INK))
k = own["kinds"]
over.append(word(60, 548, 920, f"one on, {J(k['one on'])}, and one not on, {J(k['one not on'])}: the eight between of a torus of 3 by 5 · two on, {J(k['two on'])}: on a crossing", size=11.6, h=14))
over.append(word(60, 565, 920, "none and all, 1 and 16: its one opening cell · a name's podal, 17 less, is its four digits, on for not on · the 17th is at 0000, a next 1", size=11.6, h=14, color=GREY))

# ================= 4 · a doubling of wires =================
over.append(word(60, 598, 920, "4 · a doubling of wires: a seam, its −1 and its +1", weight=600, size=15))
prior = ["1", "3", "3 by 5", "3 by 5 by 17", "3 by 5 by 17 by 257"]
R4 = [("wires", [str(x) for x in own["wires"]]), ("a seam", [str(x) for x in own["seam"]]), ("its −1: all wires on", [str(x) for x in own["minus"]]), ("its priors' +1s, multiplied", prior), ("its +1, a me-parity", [str(x) for x in own["plus"]])]
for i, (label, vals) in enumerate(R4):
    y = 624 + 19 * i
    if i == 4: s.append(f'<rect x="56" y="{y - 9.5}" width="926" height="19" fill="{ACC}" fill-opacity="0.10"></rect>')
    over.append(word(60, y, 220, label, weight=600, size=11.8, h=15, color=GREY if i < 2 else INK))
    for j, v in enumerate(vals): over.append(word(300 + 136 * j + 60, y, 134, v, "center", 600 if i in (1, 4) else 400, 11.6, 15, extra=NUM))
over.append(word(60, 724, 920, f"at 32 wires the +1, {own['nxt']}, is 641 by 6700417, and no me-parity: the five are all a field knows", size=11.6, h=14, color=GREY))
over.append(word(60, 741, 920, "sixteen, between its two sides: 15 is 3 by 5, the torus of the eight between; and 17 is a me-parity, sixteen and a next 1", size=11.8, h=15, weight=600))

# ================= 5 · with the three drawings, and from the marker =================
th = own["theirs"]
over.append(word(60, 778, 920, "5 · with the three drawings, and from the marker", weight=600, size=15))
over.append(word(60, 800, 920, "their own checks, executed whole by their own usage: " + "; ".join(f"{n}: {a} of {b}" for n, (a, b) in th.items()) + f" · {sum(a for a, _ in th.values())} lines is", size=11.6, h=14))
over.append(word(60, 817, 920, "the 35th's 0 and 3 beside a parity, at a birth and at all nows; the 30th's two me-nows incohering; the 29th's lines by nand alone: with them, as they were", size=11.6, h=14, color=GREY))
over.append(word(60, 846, 920, "it goes on from the marker, the 64th drawing: a between is one thing from two sides, a partner's is.", size=11.8, h=15, weight=600))
over.append(word(60, 864, 920, "At an is-not, the incohering is sought, and the work is laid on from it, a next laying.", size=11.8, h=15))

# ================= the table: a name a row, its four digits and its podal's =================
TX, TY0, RH = 1004, 232, 19
over.append(word(TX, 196, 500, "a name a row · its four digits, its wires on, and its podal's", weight=600, size=12.8))
for t, x, w_, al in (("n", 20, 20, "right"), ("its name, Exhibit ONE's own", 28, 164, "left"), ("its digits", 222, 60, "center"), ("wires on", 286, 70, "center"), ("17 less", 372, 50, "center"), ("its podal's digits", 446, 100, "center")):
    over.append(word(TX + x, 216, w_, t, al, 600, 10.4, 14, GREY))
s.append(f'<path d="M{TX},{226} L{TX + 508},{226}" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
for n in range(1, 18):
    y = TY0 + RH * (n - 1) + 7
    if n % 2 == 0: s.append(f'<rect x="{TX - 4}" y="{y - RH / 2:.1f}" width="516" height="{RH:.1f}" fill="{PALE}"></rect>')
    over.append(word(TX + 20, y, 20, str(n), "right", 600, 11.2, 16, extra=NUM)); over.append(word(TX + 28, y, 164, names[n], weight=600, size=11.2, h=16))
    if n < 17:
        d = own["own_digits"][n]; p = own["podal"][n]; kind = next(kk for kk, v in own["kinds"].items() if n in v)
        over.append(word(TX + 222, y, 60, d, "center", 600, 11.2, 16, extra=NUM)); over.append(word(TX + 286, y, 76, kind, "center", 400, 10.6, 16, GREY))
        over.append(word(TX + 372, y, 50, str(p), "center", 400, 11.2, 16, extra=NUM)); over.append(word(TX + 446, y, 100, own["own_digits"][p], "center", 400, 11.2, 16, GREY, NUM))
    else:
        over.append(word(TX + 222, y, 60, "0000", "center", 600, 11.2, 16, extra=NUM)); over.append(word(TX + 286, y, 76, "a next 1", "center", 600, 10.6, 16, ACC))
yb = TY0 + RH * 17 + 8
s.append(f'<path d="M{TX},{yb - 8:.1f} L{TX + 508},{yb - 8:.1f}" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
for i, t in enumerate(("its digits: a name's number less 1 in four binary digits, the one table's own column",
                       "17 less: its podal from 1 to 16, Exhibit ONE's own · its podal's digits: on for not on, all four",
                       "wires on: none, one, two, one not on, or all · the 17th: sixteen and a next 1")):
    over.append(word(TX, yb + 3 + 15.5 * i, 510, t, size=10.5, h=14, color=GREY))

# ================= found, and what this drawing leaves with the three =================
FX, FY = 1004, 630
over.append(word(FX, FY, 500, "found, and what this drawing leaves with the three", weight=600, size=15))
FOUND = [("0 and 3 are all-parity: none on and all on, one cell", ["an other-than, wire by wire, is 3 less; observed alone a 3 is a 0"]),
         ("a name's podal, 17 less, is its four wires' other-than", ["Exhibit ONE's own podal, and the one table's own four digits: on for not on, all four"]),
         ("sixteen is a seam of wires: 15 and 17 its two sides", ["its −1, 3 by 5, the torus of the eight between; its +1, 17, a next 1"]),
         ("it is known mathematics, and a next of its own", ["a field's five primes of a doubling's +1; and the figure's candidate said a me", "to its own by a word of a second time: said here as a next"]),
         ("with the three drawings, as they were", ["the 29th's universal-me-now by nand; the 30th's is and is-not explored forward;", "the 35th's 0 and 3 beside a parity: 22 lines is, by their own checks"])]
y = FY + 26
for head, body in FOUND:
    s.append(f'<circle cx="{FX + 5}" cy="{y}" r="4" fill="#ffffff" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(FX + 15, y, 480, head, weight=600, size=12.2, h=16))
    for i, t in enumerate(body): over.append(word(FX + 15, y + 15 + 14 * i, 500, t, size=11, h=14, color=GREY))
    y += 19 + 14 * len(body) + 5

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 916px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A Parity, Two Wires</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 962px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Nand-Nanding a Me to a Next of Its Own, 0 and 3 All-Parity</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1002px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "A parity is two wires: a +, a −, neither a 0, and both a 3. An other-than, wire by wire, is 3 less, and 0 and 3 are all-parity.<br>"
           "An other-than is a thing nanded with its own, and nand-nanding is the thing as it was. A name's podal, 17 less, is its four wires' other-than.<br>"
           "A doubling of wires is a seam: its −1 all wires on, its priors' +1s multiplied, and its +1 a me-parity at five. Sixteen is between 15, 3 by 5, and 17, a next 1.<br>"
           "A candidate, the seventh figure of twelve, beside the three drawings it gathers and writing in none.</div>")
ARIA = ("Five parts and a table. Four pairs of stacked wires numbered 0 to 3, with two arcs. A table of nand with four rows. A row of seventeen stacks of four wires. "
        "A table of doublings of wires with their seams. Four lines. A table of seventeen names, a name a row.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("A Parity, Two Wires", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft69.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft69_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft69_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
