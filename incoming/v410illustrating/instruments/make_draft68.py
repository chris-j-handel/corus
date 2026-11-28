"""v410illustrating · the maker of the 68th drawing: A Path of Mes, a Row a Moment.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/make_draft68.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .

The sixth figure of the reduced set, one drawing beside the seven it gathers, the 27th, the 28th, the 32nd to the
34th, the 47th and the 51st. It goes on from the marker, the 64th drawing. Its check is opened and executed here, and
no drawing is made with an is-not. Its numbers are the check's own.

Its placings, no execution says them: its six parts and its table side by side; a path of five as a table, a row a
moment; a dark cell a +, an open cell a −; an accent edge the mark; a row of seventeen cells for a path of eight.
Do no harm: it writes its artboard in the folder given, in this session's folder, and its preview and its words in the
working folder, outside the set.
"""
import importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import *
spec = importlib.util.spec_from_file_location("the_check_68", os.path.join(HERE, "check_a_path_of_mes_a_row_a_moment.py"))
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
def chip(x, y, w, h, sign, edge=False, size=11.4):                         # a dark cell a +, an open cell a −; an accent edge the mark
    fill, col = (INK, "#ffffff") if sign == "+" else ("#ffffff", INK)
    s.append(f'<rect x="{x - w / 2 + 1:.1f}" y="{y - h / 2 + 1:.1f}" width="{w - 2}" height="{h - 2}" fill="{fill}" stroke="{ACC if edge else INK}" stroke-opacity="{1 if edge else 0.45}" stroke-width="{2.6 if edge else 1}"></rect>')
    over.append(word(x, y, w, sign, "center", 600, size, size + 4, col))

# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "68 · figure 6 of twelve, a path of mes, a row a moment · it gathers the 27th, the 28th, the 32nd to the 34th, the 47th and the 51st drawings · "
                 "its prior figure: a me beside an other, the 67th · its next figures: a parity with two wires, and one map", size=12.5, weight=600, color=GREY))
over.append(word(60, 78, 840, "A moment on, a me's prior is its now, and its now the other-than of its other's prior.", size=20, h=28))
over.append(word(60, 108, 840, "A number is two moments with one me, and its +1 the me one on.", size=20, h=28))
over.append(word(60, 138, 840, "A path of eight mes closing is sixteen moments, and the 17th a next 1.", size=20, h=28))
over.append(word(920, 70, 580, "between Exhibit ONE and Exhibit THIRTY, with Natural Naming · concept for concept", weight=600, size=12.5))
for i, t in enumerate(("Exhibit ONE · seventeen names, sixteen moments and a next 1",
                       "Natural Numbers · a +1; a number a waist its prior and its next straddle",
                       "Exhibit THIRTY, Natural Naming · an other-than; a prior, a now and a next; a co-chain",
                       "Natural Illustrating · for its part of number forming and podaling")):
    over.append(word(920, 92 + 18 * i, 590, t, size=11.8, h=16, color=GREY))

# ================= 1 · the lean line, on a path of five mes closing =================
over.append(word(60, 196, 440, "1 · the lean line, on a path of five mes closing", weight=600, size=15))
over.append(word(60, 216, 440, "v407nanding's, as the 47th and the 51st lay it · a row a moment: a me's now", size=11.3, h=14, color=GREY))
for q in range(5): over.append(word(196 + 46 * q, 240, 46, f"me {q + 1}", "center", 600, 10.4, 13, GREY))
m5 = own["m5"]
for r, st in enumerate(own["grid5"]):
    y = 260 + 21.5 * r
    over.append(word(160, y, 80, f"moment {r + 1}", "right", 400, 10.6, 13, GREY))
    for q in range(5): chip(196 + 46 * q, y, 44, 20, S[st[q][1]], edge=(m5[r][0] == q + 1 and m5[r][1] == "its now"), size=11)
    over.append(word(412, y, 100, f"me {m5[r][0]}, {m5[r][1]}", size=10.4, h=13, color=ACC if m5[r][1] == "its now" else GREY))
over.append(word(60, 528, 440, "an accent edge, and the far words: a mark, one me's now opening other", size=11.4, h=14))
over.append(word(60, 544, 440, "it is with one me, its now and then its prior, and the me one on two moments later", size=11.4, h=14, color=GREY))
over.append(word(60, 560, 440, "at moment 11, five numbers on, it is with me 1 as a +: its other-than, a seam of five", size=11.4, h=14, color=GREY))

# ================= 2 · one me, its other its own: four moments =================
over.append(word(530, 196, 450, "2 · one me, its other its own: four moments", weight=600, size=15))
over.append(word(530, 216, 450, "next is other-than now · now is other-than prior: the 33rd's sentences", size=11.5, h=14, color=GREY))
over.append(word(600, 262, 70, "its prior", "right", 400, 10.8, 13, GREY)); over.append(word(600, 286, 70, "its now", "right", 400, 10.8, 13, GREY))
for k, st in enumerate(own["one"]):
    x = 640 + 62 * k
    over.append(word(x, 240, 62, f"moment {k + 1}", "center", 600, 10.4, 13, GREY)); chip(x, 262, 40, 22, S[st[0][0]]); chip(x, 286, 40, 22, S[st[0][1]])
over.append(word(530, 312, 450, "a next is the other-than of its now, two moments on", size=11.5, h=14))
over.append(word(530, 328, 450, "four other-thans: a next of its opening", size=11.5, h=14, color=GREY))

# ================= 3 · a path's moments, and its numbers =================
over.append(word(530, 358, 450, "3 · a path's moments, and its numbers", weight=600, size=15))
R3 = [("mes of a path", [str(p) for p in range(1, 9)]), ("its moments, whole", [str(own["whole"][p]) for p in range(1, 9)]), ("its numbers", [str(own["whole"][p] // 2) for p in range(1, 9)])]
for i, (label, vals) in enumerate(R3):
    y = 382 + 19 * i
    if i == 1: s.append(f'<rect x="526" y="{y - 9.5}" width="456" height="19" fill="{ACC}" fill-opacity="0.10"></rect>')
    over.append(word(530, y, 140, label, weight=600, size=11.6, h=15, color=GREY if i != 1 else INK))
    for j, v in enumerate(vals): over.append(word(690 + 37 * j + 15, y, 36, v, "center", 600 if i == 1 else 400, 11.6, 15, extra=NUM))
over.append(word(530, 444, 450, "twice the mes at an even path; four by the mes at an odd path", size=11.5, h=14))
over.append(word(530, 460, 450, "at five mes: five numbers to its other-than, ten to a next of its opening", size=11.5, h=14, color=GREY))

# ================= 4 · two co-chains, even and odd =================
over.append(word(530, 490, 450, "4 · a path is two co-chains, even and odd", weight=600, size=15))
over.append(word(530, 512, 450, "a me's opening now is in the nows of the odd moments alone, 1, 3, 5 and on;", size=11.5, h=14))
over.append(word(530, 528, 450, "its opening prior, in the even moments' nows alone: the 51st's saying, executed", size=11.5, h=14))
over.append(word(530, 544, 450, "zero is two moments, as all numbers are: its now, and a prior", size=11.5, h=14, color=GREY))

# ================= 5 · a mark on a path of eight closing =================
over.append(word(60, 600, 920, "5 · a mark on a path of eight mes closing: sixteen moments, and the 17th a next 1", weight=600, size=15))
X5 = lambda n: 86 + 53 * (n - 1)
for n in range(1, 18):
    me, which, sg = own["m8"][n - 1]
    over.append(word(X5(n), 626, 52, str(n), "center", 600, 10.4, 13, GREY)); chip(X5(n), 648, 50, 24, sg, edge=(n in (1, 17)), size=11.4)
    over.append(word(X5(n), 670, 52, f"me {me}", "center", 600, 10.6, 13)); over.append(word(X5(n), 684, 52, which, "center", 400, 9.8, 12, GREY))
over.append(word(60, 708, 920, "a moment a cell: the mark's me, its now or its prior, and its own parity · the mes 1 to 8 at moments 1 to 16, a me two moments · at moment 17, me 1, its now, a − as it opened", size=11.6, h=14))

# ================= 6 · with the seven drawings, and from the marker =================
th = own["theirs"]
over.append(word(60, 744, 920, "6 · with the seven drawings, and from the marker", weight=600, size=15))
over.append(word(60, 766, 920, "their own checks, executed whole by their own usage: " + "; ".join(f"{n}: {a} of {b}" for n, (a, b) in th.items()) + f" · {sum(a for a, _ in th.values())} lines is", size=11.6, h=14))
over.append(word(60, 783, 920, "the 27th's path of universes through a me; the 28th's three of a name, its next, its now and its prior; the 32nd's is and is-not of the lean line: with them, as they were", size=11.6, h=14, color=GREY))
over.append(word(60, 800, 920, "the 34th's sentence: a me's next is the parity surfacing to it, and with none surfacing the other-than of its now · the lean line is that sentence at one other", size=11.6, h=14, color=GREY))
over.append(word(60, 828, 920, "it goes on from the marker, the 64th drawing: a between is one thing from two sides, a partner's is.", size=11.8, h=15, weight=600))
over.append(word(60, 846, 920, "At an is-not, the incohering is sought, and the work is laid on from it, a next laying.", size=11.8, h=15))

# ================= the table: a name a row, a moment a name =================
TX, TY0, RH = 1004, 232, 19
over.append(word(TX, 196, 500, "a name a row · a moment a name: a mark on a path of eight", weight=600, size=12.8))
for t, x, w_, al in (("n", 20, 20, "right"), ("its name, Exhibit ONE's own", 28, 164, "left"), ("the mark's me", 250, 90, "center"), ("its now or its prior", 350, 110, "center"), ("its parity", 440, 60, "center")):
    over.append(word(TX + x, 216, w_, t, al, 600, 10.4, 14, GREY))
s.append(f'<path d="M{TX},{226} L{TX + 508},{226}" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
for n in range(1, 18):
    y = TY0 + RH * (n - 1) + 7; me, which, sg = own["m8"][n - 1]
    if n % 2 == 0: s.append(f'<rect x="{TX - 4}" y="{y - RH / 2:.1f}" width="516" height="{RH:.1f}" fill="{PALE}"></rect>')
    over.append(word(TX + 20, y, 20, str(n), "right", 600, 11.2, 16, extra=NUM)); over.append(word(TX + 28, y, 164, names[n], weight=600, size=11.2, h=16))
    over.append(word(TX + 250, y, 90, f"me {me}", "center", 600, 11.2, 16)); over.append(word(TX + 350, y, 110, which, "center", 400, 11, 16, GREY)); chip(TX + 440, y, 24, 16, sg, size=10.6)
    if n in (1, 17): over.append(word(TX + 462, y, 60, "opening" if n == 1 else "a next 1", size=10.4, h=14, weight=600, color=ACC))
yb = TY0 + RH * 17 + 8
s.append(f'<path d="M{TX},{yb - 8:.1f} L{TX + 508},{yb - 8:.1f}" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
for i, t in enumerate(("a path of eight mes closing, by the lean line, me 1's now opening a − and all more a +",
                       "the mark's me: the one me other than with no mark, at that moment",
                       "sixteen moments are eight mes, a me its now and its prior: two eights, and the 17th a next 1")):
    over.append(word(TX, yb + 3 + 15.5 * i, 510, t, size=10.5, h=14, color=GREY))

# ================= found, and what this drawing leaves with the seven =================
FX, FY = 1004, 630
over.append(word(FX, FY, 500, "found, and what this drawing leaves with the seven", weight=600, size=15))
FOUND = [("a number is two moments, and its +1 the me one on", ["a mark is with one me, its now and then its prior: the 47th's saying, executed"]),
         ("sixteen moments are two eights, and the 17th a next 1", ["a path of eight mes closing; twice the mes at an even path, four by them at an odd"]),
         ("a seam of a path: the opening me, its other-than", ["at five mes, five numbers on a + for a −; ten numbers to a next of its opening"]),
         ("a path is two co-chains, even and odd", ["an opening now in the odd moments' nows alone, an opening prior in the even's"]),
         ("with the seven drawings, as they were", ["the 27th's universes; the 28th's three of a name; the 32nd's is and is-not;", "the 33rd's and the 34th's sentences; the 47th's and the 51st's paths: 51 lines is"])]
y = FY + 26
for head, body in FOUND:
    s.append(f'<circle cx="{FX + 5}" cy="{y}" r="4" fill="#ffffff" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(FX + 15, y, 480, head, weight=600, size=12.2, h=16))
    for i, t in enumerate(body): over.append(word(FX + 15, y + 15 + 14 * i, 500, t, size=11, h=14, color=GREY))
    y += 19 + 14 * len(body) + 5

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 916px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A Path of Mes, a Row a Moment</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 962px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Surfacing a Me\'s Next, or the Other-Than of Its Now</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1002px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "A moment on, a me's prior is its now, and its now the other-than of its other's prior: the lean line, on a path of mes closing.<br>"
           "A number is two moments with one me, its now and then its prior, and its +1 the me one on. A path is two co-chains, even and odd.<br>"
           "A path of eight mes closing is sixteen moments, two eights, and the 17th a next 1. At an odd path a seam on is the opening me, its other-than.<br>"
           "A candidate, the sixth figure of twelve, beside the seven drawings it gathers and writing in none.</div>")
ARIA = ("Six parts and a table. A table of twelve rows by five columns of plus and minus, a row a moment. Five pairs of cells for one me. A table of paths of one to eight. Three lines. "
        "A row of seventeen cells. Five lines. A table of seventeen names, a name a row.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("A Path of Mes, a Row a Moment", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft68.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft68_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft68_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
