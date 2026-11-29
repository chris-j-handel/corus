"""v410illustrating · the maker of the 72nd drawing: A Prime's Round, Along and Across.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/make_draft72.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .

A drawing beside the 71st, for interests of the prime table that no drawing draws. It gathers no drawing of the 56,
and it is of no row of the twelve. It goes on from the marker, the 64th drawing. Its check is opened and executed
here, and no drawing is made with an is-not. Its numbers are the check's own.

Its placings, no execution says them: its four parts and its table side by side; two rows of cells, along and across;
a cell tied to its other; a chain of five.
Do no harm: it writes its artboard in the folder given, in this session's folder, and its preview and its words in the
working folder, outside the set.
"""
import importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import *
spec = importlib.util.spec_from_file_location("the_check_72", os.path.join(HERE, "check_a_prime_s_round_along_and_across.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = c.checks(ROOT)
assert not [k for k, _ in lines if k == "is-not"], "the check is with an is-not: no drawing is made"
J = c.join; P, AC = own["P"], own["across"]

W, H = 1520, 1150
GREY, PALE = "#4a5160", "#eef0f5"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')
def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"></rect>'
def cell(x, y, w, h, t, fill="#ffffff", color=INK, weight=600, stroke=INK, sw=1, op=0.35, size=12.4):
    s.append(box(x + 1, y + 1, w - 2, h - 2, fill, stroke, sw, op)); over.append(word(x + w / 2, y + h / 2, w, str(t), "center", weight, size, 16, color, NUM))

# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "72 · beside the 71st, a prime's round, along and across · it gathers no drawing of the 56 · its prior: a newborn priming a surface, the 71st · "
                 "its next figures: one map of the twelve, the 70th", size=12.5, weight=600, color=GREY))
over.append(word(60, 78, 840, "Along, by +1, a prime's round is whole; across, by a doubling, a part of its prior.", size=20, h=28))
over.append(word(60, 108, 840, "A cell and its other, multiplied, are 1: all the cells multiplied are a prime's −1.", size=20, h=28))
over.append(word(60, 138, 840, "A me-parity transmits across to a larger one: 2 to 3 to 7 to 29 to 59, a tree to 2.", size=20, h=28))
over.append(word(920, 70, 580, "between Exhibit ONE and Exhibit THIRTY, with Natural Naming · concept for concept", weight=600, size=12.5))
for i, t in enumerate(("Exhibit ONE · seventeen names, a name with its prime's round across",
                       "Natural Numbers, Natural Transmissioning · along and across; a parity goes across",
                       "Exhibit THIRTY, Natural Naming · a co-chain; a bi-coupling, a title and its subtitle",
                       "Natural Illustrating · a drawing's labels in natural naming, and its part of number forming")):
    over.append(word(920, 92 + 18 * i, 590, t, size=11.8, h=16, color=GREY))

# ================= 1 · along and across, round a prime =================
over.append(word(60, 196, 900, f"1 · round {P}, along and across: by +1 all {P} cells; by a doubling {len(AC)}, a next 1 at the {len(AC)}th step", weight=600, size=15))
X1, CW1 = 150, 44
over.append(word(60, 219, 86, "its step", size=10.4, h=14, color=GREY))
over.append(word(60, 244, 86, "along, by +1", size=11, h=15)); over.append(word(60, 278, 86, "across, by 2", size=11, h=15))
for i in range(P):
    x = X1 + CW1 * i
    over.append(word(x + CW1 / 2, 219, CW1, str(i), "center", 600, 10.4, 14, GREY, NUM))
    cell(x, 230, CW1, 28, i, PALE if i == 0 else "#ffffff", GREY if i == 0 else INK, 400)
    v = AC[i] if i < len(AC) else 1; mine = v == 7 and i == 7; nx = i == len(AC)
    cell(x, 264, CW1, 28, v, ACC if mine else "#ffffff", "#ffffff" if mine else INK, 600, ACC if (nx or i == 0) else INK, 2 if (nx or i == 0) else 1, 1 if (nx or i == 0) else 0.35)
over.append(word(60, 306, 600, f"a number's own cell across is its step: 7 is at the 7th · an accent edge: 1, and a next 1 at the {len(AC)}th step", size=11.2, h=15, color=GREY))
SX = 690
over.append(word(SX, 219, 290, "round 7, a part: two rounds of three", weight=600, size=12.2, h=16))
for r, row in enumerate(own["seven"]):
    for j, v in enumerate(row): cell(SX + 40 * j, 230 + 34 * r, 40, 28, v, "#ffffff", INK, 600, ACC if (r == 0 and j == 0) else INK, 2 if (r == 0 and j == 0) else 1, 1 if (r == 0 and j == 0) else 0.35)
over.append(word(SX + 132, 244, 160, "from 1: 3 of its 6 cells", size=11, h=15, color=GREY)); over.append(word(SX + 132, 278, 160, "the other three, by 3", size=11, h=15, color=GREY))
over.append(word(SX, 306, 290, f"all the cells at {len(own['whole'])} of the sixteen; a part at {len(own['part'])}", size=11.2, h=15, color=GREY))

# ================= 2 · a cell and its other across =================
over.append(word(60, 340, 900, "2 · a cell and its other across, multiplied a 1: all the cells multiplied are a prime's −1", weight=600, size=15))
for r, p in enumerate((11, 13, 17)):
    y = 358 + 32 * r; x = 150
    over.append(word(60, y + 13, 86, f"round {p}", size=11, h=15))
    cell(x, y, 34, 26, 1, "#ffffff", INK, 600, ACC, 2, 1); x += 44
    for a, b in own["pairs"][p]:
        cell(x, y, 30, 26, a, PALE, INK, 600, size=11.6); cell(x + 30, y, 30, 26, b, PALE, INK, 600, size=11.6)
        s.append(f'<path d="M{x + 8},{y + 27.5} L{x + 52},{y + 27.5}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"></path>'); x += 68
    cell(x, y, 34, 26, p - 1, "#ffffff", INK, 600, ACC, 2, 1)
    over.append(word(720, y + 13, 260, f"{len(own['pairs'][p])} pairs · all multiplied: {p - 1}, its −1", size=11.2, h=15, color=GREY, extra=NUM))
over.append(word(60, 464, 920, f"an accent edge: 1 and the −1, their own other · round a crossing of two odd primes four cells are their own other: {J(own['fifteen'])} round 15: "
                 "a prime seen in few moments", size=11.2, h=15, color=GREY))
over.append(word(60, 480, 920, "all the cells multiplied are 0 at a crossed number past 4: a prime seen across by its own round", size=11.2, h=15, color=GREY))
over.append(word(60, 496, 920, "beside a partner's loose suggesting, a pattern alone: five pairs round 13, and seven round 17", size=11.2, h=15, color=GREY))

# ================= 3 · passing as a prime, a prime's own square, a doubling less 1 =================
over.append(word(60, 526, 900, "3 · passing as a prime, a prime's own square, and a doubling less 1", weight=600, size=15))
ITEMS = [("a crossing passing as a prime by doubling, and seen crossed",
          f"341 is 11 by 31: a doubling's round at it is 10, a part of 340; its cells multiplied are 0 · to 1,000 three pass: {J(own['passing'])}"),
         ("a doubling round a prime's own square",
          f"the prime's round by the prime: 2 to 6 at 3, 4 to 20 at 5, 3 to 21 at 7, at all sixteen · to 10,000 the prime's own round at two alone, {J(own['same'])}"),
         ("a prime one less than a doubling, and one more than a doubling's doubling",
          "3, 7, 31 and 127: its round across its doublings, 2, 3, 5 and 7; 11 doublings less 1 is 23 by 89 · 3, 5, 17 and 257: its round a doubling, 2, 4, 8 and 16"),
         ("a path of mes passing all its cells but one",
          f"3 mes, a next me either but not both of two priors: all 7 cells of 3 binaries but the all-0; 4 mes, 15; 5, 31; 17, {own['reg'][17]:,}: a doubling less 1")]
y = 550
for head, body in ITEMS:
    s.append(f'<circle cx="65" cy="{y}" r="4" fill="{INK}"></circle>')
    over.append(word(76, y, 880, head, weight=600, size=12.2, h=16)); over.append(word(76, y + 15, 904, body, size=11, h=14, color=GREY)); y += 39

# ================= 4 · a me-parity transmitting across to a larger one =================
over.append(word(60, 718, 900, "4 · a me-parity transmitting across to a larger one: its giver by a number, and 1", weight=600, size=15))
CH, BY = own["chain"], own["by"]
for i, n in enumerate(CH):
    x = 60 + 124 * i; last = i == len(CH) - 1
    s.append(box(x, 738, 60, 34, ACC if last else "#ffffff", ACC if last else INK, 2 if last else 1.4, 1 if last else 0.7))
    over.append(word(x + 30, 755, 60, str(n), "center", 600, 16, 22, "#ffffff" if last else INK, NUM))
    if i < len(CH) - 1:
        s.append(f'<path d="M{x + 64},755 L{x + 118},755 M{x + 111},750 L{x + 118},755 L{x + 111},760" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"></path>')
        over.append(word(x + 91, 743, 64, f"by {BY[i]}, and 1", "center", 400, 9.8, 12, GREY, NUM))
over.append(word(640, 747, 340, "59's tree of primes to 2, the same four from its far side:", weight=600, size=11.4, h=15))
over.append(word(640, 763, 340, "58 is 2 by 29 · 28 is 2 by 2 by 7 · 6 is 2 by 3", size=11.2, h=15, color=GREY, extra=NUM))
over.append(word(60, 792, 920, "the larger one's own round, aimed by its giver, says all its parts 1 past a crossing of the giver, and past its side: 7 by 7 is past 29, and 29 by 29 past 59",
                 size=11.2, h=15))
over.append(word(60, 808, 920, "the prime table's own naming of its 63rd row; and of its 9th, a prime seen across by its tree of primes to 2 · 59 is the 17th name's prime", size=11.2, h=15, color=GREY))
over.append(word(60, 824, 920, "beside a partner's saying of transmissioning, and Natural Transmissioning's a parity goes across: one word in all three, and not said one thing here",
                 size=11.2, h=15, color=GREY))

# ================= a name a row: its prime's round across =================
TX, TY0, RHt = 1004, 232, 19
over.append(word(TX, 196, 500, "a name a row · its prime's round across, by a doubling", weight=600, size=13.5))
for t, x, w_, al in (("n", TX + 16, 22, "right"), ("its name, Exhibit ONE's own", TX + 26, 170, "left"), ("its prime", TX + 232, 50, "right"), ("its round", TX + 288, 50, "right"),
                     ("of its prior", TX + 300, 70, "left"), ("its pairs", TX + 412, 50, "right"), ("its prior's prime", TX + 500, 84, "right")):
    over.append(word(x, 216, w_, t, al, 600, 10.2, 14, GREY))
s.append(f'<path d="M{TX},225 L{TX + 500},225" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
for n in range(1, 18):
    y = TY0 + RHt * (n - 1) + 6; r = own["rows"][n]; me = r["prime"] == P; all_ = r["share"] == "all"
    if n % 2 == 0: s.append(f'<rect x="{TX - 4}" y="{y - 9.5}" width="508" height="19" fill="{PALE}"></rect>')
    over.append(word(TX + 16, y, 22, str(n), "right", 600, 11, 15, GREY, NUM))
    over.append(word(TX + 26, y, 172, r["name"], weight=600, size=11.2, h=15, color=ACC if me else INK, extra="font-family: ui-monospace, Menlo, monospace;"))
    over.append(word(TX + 232, y, 36, str(r["prime"]), "right", 600 if me else 400, 11.2, 15, INK, NUM))
    over.append(word(TX + 288, y, 40, "none" if r["round"] is None else str(r["round"]), "right", 600 if me else 400, 11.2, 15, INK if r["round"] else GREY, NUM))
    over.append(word(TX + 300, y, 70, r["share"], size=10.8, h=15, color=ACC if all_ else GREY, extra=NUM))
    over.append(word(TX + 412, y, 40, str(r["pairs"]), "right", 600 if me else 400, 11.2, 15, INK, NUM))
    over.append(word(TX + 500, y, 50, "none" if r["giver"] is None else str(r["giver"]), "right", 600 if me else 400, 11.2, 15, INK if r["giver"] else GREY, NUM))
s.append(f'<path d="M{TX},{TY0 + RHt * 17 - 2} L{TX + 500},{TY0 + RHt * 17 - 2}" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
for i, t in enumerate(("its round: a doubling's round across, from 1 to a next 1 · of its prior: all the cells past its 0, or a part",
                       "its pairs: a cell and its other, multiplied a 1; 1 and the −1 are their own",
                       "its prior's prime: the largest prime of the number one less, a giver in its tree to 2",
                       "2 is with one cell past its 0, and no round by a doubling")):
    over.append(word(TX, TY0 + RHt * 17 + 11 + 13.5 * i, 510, t, size=10.4, h=13, color=GREY))

# ================= found =================
FX, FY = 1004, 630
over.append(word(FX, FY, 500, "found, and the prime table's rows it draws", weight=600, size=15))
FOUND = [("along whole, across a part of its prior", ["a doubling's round is a part of the prime's prior, at all odd me-parities to 3,000: its 12th row"]),
         ("all the cells, or a part", [f"all at {len(own['whole'])} of the sixteen, a part at {len(own['part'])}: its 13th row; with no last, a field's open asking"]),
         ("a prime seen across", ["by its cells multiplied, its −1: the 7th; in few moments: the 10th; by its tree to 2: the 9th;", "a number's own cell: the 52nd; passing as a prime: the 11th"]),
         ("transmitting across to a larger one", ["2 to 3 to 7 to 29 to 59: its 63rd row; beside a partner's transmissioning, not said one thing"]),
         ("a doubling less 1, and a prime's own square", ["its 14th, its 56th and its 17th rows; its 16th is the 69th drawing's"])]
y = FY + 26
for head, body in FOUND:
    s.append(f'<circle cx="{FX + 5}" cy="{y}" r="4" fill="#ffffff" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(FX + 15, y, 480, head, weight=600, size=12.2, h=16))
    for i, t in enumerate(body): over.append(word(FX + 15, y + 15 + 14 * i, 500, t, size=11, h=14, color=GREY))
    y += 19 + 14 * len(body) + 5

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 916px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A Prime\'s Round, Along and Across</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 962px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Doubling to a Next 1 at a Part of Its Prior, a Me-Parity Transmitting Across to a Larger One</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1002px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "Along, by +1, a prime's round is whole. Across, by a doubling, it is from 1 to a next 1 at a part of the prime's prior: all its cells, or a part.<br>"
           "A cell and its other across, multiplied, are 1, and all the cells multiplied are a prime's −1: a prime seen across by its own round.<br>"
           "A me-parity transmits across to a larger one, its giver by a number and 1: 2 to 3 to 7 to 29 to 59, and 59's tree of primes to 2.<br>"
           "A candidate, beside the 71st, for interests of the prime table that no drawing draws: the field's own sentences, in small numbers.</div>")
ARIA = ("Four parts and a table. Two rows of eleven cells, along and across. Three rows of cells in pairs. Four lines. A chain of five numbers. "
        "A table of seventeen names, a name a row.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("A Prime's Round, Along and Across", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft72.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft72_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft72_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
