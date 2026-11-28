"""v410illustrating · the maker of the 70th drawing: A Drawing a Row, All Drawings One Set; one map of the twelve.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/make_draft70.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .

The twelfth figure of the reduced set, one map of the twelve, beside the three drawings it gathers, the 31st, the
42nd and the 44th. It goes on from the marker, the 64th drawing. Its check is opened and executed here, and no
drawing is made with an is-not. Its numbers are the check's own.

Its placings, no execution says them: its three parts and its table side by side; a figure a row; a thing a row and
a figure a column, a dark cell a thing said.
Do no harm: it writes its artboard in the folder given, in this session's folder, and its preview and its words in the
working folder, outside the set.
"""
import importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import *
spec = importlib.util.spec_from_file_location("the_check_70", os.path.join(HERE, "check_a_drawing_a_row_all_drawings_one_set.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = c.checks(ROOT)
assert not [k for k, _ in lines if k == "is-not"], "the check is with an is-not: no drawing is made"
names, F, J = own["names"], own["figures"], c.join

W, H = 1520, 1150
GREY, SLATE, PALE = "#4a5160", "#475569", "#eef0f5"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')
def gathered(g):                                                           # a figure's drawings, said short
    g = sorted(g)
    if g == list(range(g[0], g[-1] + 1)) and len(g) > 2: return f"{g[0]} to {g[-1]}"
    return ", ".join(map(str, g))

# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "70 · figure 12 of twelve, a drawing a row, all drawings one set · it gathers the 31st, the 42nd and the 44th drawings · its prior figure: a parity with two wires, the 69th · "
                 "its next figures: none, the twelve are drawn", size=12.5, weight=600, color=GREY))
over.append(word(60, 78, 840, "Fifty-six drawings are twelve figures, a figure one drawing: the 59th to the 70th.", size=20, h=28))
over.append(word(60, 108, 840, "A figure is with a seam and its +1; the eleven are one set, by a thing said in both.", size=20, h=28))
over.append(word(60, 138, 840, "A drawing's head says its prior figure: a co-chain, the 59th to the 69th.", size=20, h=28))
over.append(word(920, 70, 580, "between Exhibit ONE and Exhibit THIRTY, with Natural Naming · concept for concept", weight=600, size=12.5))
for i, t in enumerate(("Exhibit ONE · seventeen names, a name across five figures",
                       "Natural Numbers · a +1; a seam; a torus, a sphere with one handle",
                       "Exhibit THIRTY, Natural Naming · a co-chain; a bi-coupling, a title and its subtitle",
                       "Natural Illustrating · a drawing's labels in natural naming, and its part of number forming")):
    over.append(word(920, 92 + 18 * i, 590, t, size=11.8, h=16, color=GREY))

# ================= 1 · the twelve figures, a figure a row =================
over.append(word(60, 196, 920, "1 · the twelve figures, a figure a row: its drawing, its title and its subtitle, what it gathers, and its seam and its +1", weight=600, size=15))
for t, x, w_, al in (("figure", 60, 40, "left"), ("drawing", 106, 50, "left"), ("its title · its subtitle, as its drawing says them", 164, 400, "left"), ("gathers", 596, 140, "left"), ("its seam, and its +1: this session's saying", 742, 240, "left")):
    over.append(word(x, 218, w_, t, al, 600, 10.4, 14, GREY))
s.append(f'<path d="M60,228 L980,228" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
for i in range(1, 13):
    y = 245 + 27 * (i - 1); f = F[i]
    if i % 2 == 0: s.append(f'<rect x="56" y="{y - 13.5}" width="926" height="27" fill="{PALE}"></rect>')
    if f["drawing"] == 64: s.append(f'<rect x="56" y="{y - 13.5}" width="4" height="27" fill="{ACC}"></rect>')
    title, sub = (f["title"], f["subtitle"]) if i < 12 else ("A Drawing a Row, All Drawings One Set", "Co-Chaining Twelve Figures, a Figure's Prior, Its Now and Its Next")
    over.append(word(60, y, 40, str(i), "left", 600, 12, 16, extra=NUM)); over.append(word(106, y, 50, c.ordinal(f["drawing"]), "left", 600, 11.6, 16, ACC if f["drawing"] == 64 else INK, NUM))
    over.append(word(164, y - 6, 430, title, weight=600, size=11.6, h=14)); over.append(word(164, y + 7, 430, sub, size=9.8, h=12, color=GREY))
    over.append(word(596, y, 142, gathered(f["gathers"]), size=10.2, h=14, color=GREY, extra=NUM)); over.append(word(742, y, 240, own["SEAM"][i], size=10.3, h=14))
over.append(word(60, 574, 920, "an accent mark: the marker, the 64th · the opening figure's 59th is one drawing of the 57th and the 58th, laid beside it", size=11.2, h=14, color=GREY))

# ================= 2 · things said by more than one figure =================
over.append(word(60, 606, 520, "2 · things said by more than one figure: a figure to a figure", weight=600, size=15))
for j in range(1, 12): over.append(word(262 + 26 * (j - 1), 628, 26, str(j), "center", 600, 10.2, 13, GREY))
over.append(word(60, 628, 180, "a thing · a column a figure", size=10.2, h=13, color=GREY))
for r, t in enumerate(own["THINGS"]):
    y = 645 + 14.4 * r; v = own["where"][t]
    over.append(word(60, y, 190, t, size=10.6, h=13, weight=600 if len(v) > 1 else 400))
    for j in range(1, 12):
        on = j in v
        s.append(f'<rect x="{262 + 26 * (j - 1) - 11}" y="{y - 5.6:.1f}" width="22" height="11.2" rx="2" fill="{INK if on else "#ffffff"}" stroke="{INK}" stroke-opacity="{0.6 if on else 0.22}" stroke-width="1"></rect>')
    over.append(word(262 + 26 * 11 + 4, y, 30, str(len(v)), size=10.2, h=13, color=GREY, extra=NUM))

# ================= 3 · all drawings one set =================
over.append(word(600, 606, 380, "3 · all drawings one set", weight=600, size=15))
total = sum(F[i]["words"] for i in range(1, 12)); shared = own["shared"]
L3 = [(f"56 drawings, a drawing in one figure alone", INK), ("twelve figures, a figure one drawing: the 59th to the 70th", INK),
      (f"the eleven drawings are with {total} words in all", GREY),
      (f"{len(shared)} of {len(own['THINGS'])} things are said by two figures or more", INK), (f"two figures are with {own['fewest']} things of both, or more: one set", INK),
      ("a co-chain by the drawings' own heads: its prior figure", GREY), ("is the drawing one less, from the 60th to the 69th", GREY),
      ("the marker is the 64th, the tenth figure:", ACC), ("a between is one thing from two sides, a partner's is", ACC),
      ("at an is-not, the incohering is sought, and the work", GREY), ("is laid on from the marker, a next laying", GREY),
      ("the twelve are candidates, one session's hand:", INK), ("a second session's going through is asked of all", INK),
      ("the 31st, the 42nd and the 44th are tables of the work,", GREY), ("with them as they were", GREY)]
for i, (t, col) in enumerate(L3): over.append(word(600, 630 + 17.6 * i, 380, t, size=11.5, h=14, color=col, weight=600 if col == ACC else 400))

# ================= the table: a name a row, across five figures =================
TX, TY0, RH = 1004, 232, 19
cols = [("n", 0, 20, "right"), ("its name, Exhibit ONE's own", 28, 164, "left"), ("its prime", 190, 46, "right"), ("at a six", 244, 46, "left"), ("its cell of a diamond", 296, 104, "left"), ("its digits", 404, 50, "center"), ("its me", 462, 44, "center")]
over.append(word(TX, 196, 500, "a name a row · a name across five figures", weight=600, size=12.8))
for t, x, w_, al in cols: over.append(word(TX + x + (w_ if al == "right" else w_ / 2 if al == "center" else 0), 216, w_, t, al, 600, 10.4, 14, GREY))
s.append(f'<path d="M{TX},{226} L{TX + 508},{226}" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
for n in range(1, 18):
    y = TY0 + RH * (n - 1) + 7; p, at_, kind, dg, me = own["across"][n]
    if n % 2 == 0: s.append(f'<rect x="{TX - 4}" y="{y - RH / 2:.1f}" width="516" height="{RH:.1f}" fill="{PALE}"></rect>')
    vals = [str(n), names[n], str(p), at_, kind, dg, f"me {me}"]
    for (t, x, w_, al), v in zip(cols, vals):
        over.append(word(TX + x + (w_ if al == "right" else w_ / 2 if al == "center" else 0), y, w_, v, al, 600 if t in ("n", "its name, Exhibit ONE's own", "its prime") else 400, 11.2 if t != "its cell of a diamond" else 10.6, 16,
                         ACC if (t == "at a six" and v == "its +1") else INK, NUM))
yb = TY0 + RH * 17 + 8
s.append(f'<path d="M{TX},{yb - 8:.1f} L{TX + 508},{yb - 8:.1f}" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
for i, t in enumerate(("its prime: the 63rd's · at a six: its prime at a seam of six, its +1 or its −1, the 65th's",
                       "its cell of a diamond: the 62nd's · its digits: its number less 1 in four wires, the 69th's",
                       "its me: the mark's me at its moment on a path of eight, the 68th's · the 17th: 0000, me 1, a next 1")):
    over.append(word(TX, yb + 3 + 15.5 * i, 510, t, size=10.5, h=14, color=GREY))

# ================= found =================
FX, FY = 1004, 630
over.append(word(FX, FY, 500, "found, and what this map leaves with the three", weight=600, size=15))
FOUND = [("a figure one drawing, and all 56 in one figure alone", ["twelve figures, the 59th to the 70th; the 57th and the 58th beside the 59th"]),
         ("the eleven are one set, by a thing said in both", [f"{len(shared)} things of {len(own['THINGS'])} are said by two figures or more; a figure to a figure by one"]),
         ("a figure is with a seam and its +1", ["this session's saying of its eleven drawings, a line a figure: judged, and said as judged"]),
         ("a name is across the figures", ["its prime, its seam of six, its cell of a diamond, its four digits, and its me"]),
         ("with the three drawings, as they were", ["the 31st's measure of nand; the 42nd's form of interests; the 44th's map of a set:", "tables of the work, and this map is of the twelve figures alone"])]
y = FY + 26
for head, body in FOUND:
    s.append(f'<circle cx="{FX + 5}" cy="{y}" r="4" fill="#ffffff" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(FX + 15, y, 480, head, weight=600, size=12.2, h=16))
    for i, t in enumerate(body): over.append(word(FX + 15, y + 15 + 14 * i, 500, t, size=11, h=14, color=GREY))
    y += 19 + 14 * len(body) + 5

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 916px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A Drawing a Row, All Drawings One Set</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 962px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Co-Chaining Twelve Figures, a Figure\'s Prior, Its Now and Its Next</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1002px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "Fifty-six drawings are twelve figures, and a figure is one drawing, the 59th to the 70th: a drawing a row, with its title, its subtitle, and its seam and its +1.<br>"
           "The eleven are one set: a figure to a figure by a thing said in both, and a drawing's head says its prior figure, a co-chain.<br>"
           "A name is across the figures: its prime, its seam of six, its cell of a diamond, its four digits, and its me at its moment.<br>"
           "A candidate, the twelfth figure of twelve, one map, beside the three drawings it gathers and writing in none.</div>")
ARIA = ("Three parts and a table. A table of twelve figures, a figure a row. A table of eighteen things by eleven figures, a dark cell a thing said. Fifteen lines. "
        "A table of seventeen names, a name a row, across five figures.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("A Drawing a Row, All Drawings One Set", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft70.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft70_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft70_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
