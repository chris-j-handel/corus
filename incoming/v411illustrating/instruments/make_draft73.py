"""v411illustrating · the maker of the 73rd drawing: A Spiral of Mes, a Moment a Row; Exhibit ONE's code drawing itself.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft73.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft73_preview.html A_VIEW.png

A drawing with the twelve figures, of no row of them, gathering no drawing of the 72. Its check,
`check_a_spiral_of_mes_a_moment_a_row.py`, is opened here and executes Exhibit ONE's code from its living file; no
drawing is made with an is-not, and the drawing's numbers are the check's own.

Its placings, no execution says them: its three parts and its table side by side; an accent cell a me's possibling a 0; a dashed
line through the 0s; a grey cell a −, a white cell a +.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_73", os.path.join(HERE, "check_a_spiral_of_mes_a_moment_a_row.py"))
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


def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')


def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"></rect>'


def cell(x, y, w, h, v, size=13):
    if v == 0:
        s.append(box(x, y, w, h, ACC, ACC, 1.5, 1)); col, wt = "#ffffff", 600
    elif v < 0:
        s.append(box(x, y, w, h, MINUS)); col, wt = INK, 400
    else:
        s.append(box(x, y, w, h, "#ffffff")); col, wt = INK, 600
    over.append(word(x + w / 2, y + h / 2, w, SYM[v], "center", wt, size, h, col, NUM))


J = c.join

# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "73 · with the twelve figures, Exhibit ONE's code drawing itself · it gathers no drawing of the 72 · "
                 "its prior: a prime's round along and across, the 72nd · its next: two spirals and a torus of mes, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("Exhibit ONE's code resolves a spiral of mes: a moment a row, a me's parity or a 0.",
                       "A me with its prior's parity reaching it possibles a 0; two moments on, the 0 is one me on.",
                       "At all openings odd mes are whole at 4 by the mes, and even mes at 2 by the mes.")):
    over.append(word(60, 78 + 30 * i, 860, t, size=20, h=28))
over.append(word(930, 70, 580, "between Exhibit ONE and Exhibit THIRTY, with Natural Naming · concept for concept", weight=600, size=12.5))
for i, t in enumerate(("Exhibit ONE · its code from its living file; a spiral; seventeen names, three functions",
                       "Natural Intelligence · a moment, a next from a prior and a now; a 0 a between",
                       "Exhibit THIRTY, Natural Naming · a co-chain; a bi-coupling, a title and its subtitle",
                       "Natural Illustrating · a resolver society that animates, from inward and from outward")):
    over.append(word(930, 92 + 18 * i, 580, t, size=11.8, h=16, color=GREY))

# ================= 1 · one me, from inward =================
over.append(word(60, 196, 470, "1 · one me, from inward: its prior − at its opening", weight=600, size=15))
over.append(word(60, 218, 470, "a row of eight moments: its possibling, its 10, and under it its next prior, its 11", size=12, color=GREY))
CX, CW, CH = 232, 34, 20
for i in range(8):
    over.append(word(CX + CW * i + CW / 2, 238, CW, str(i + 1), "center", 600, 11, 14, GREY))
for k, (label, out10, out11) in enumerate(own["one_me"]):
    y = 250 + 40 * k
    over.append(word(60, y + CH / 2, 168, label, size=11.5, h=16, weight=600))
    for i, v in enumerate(out10):
        cell(CX + CW * i, y, CW - 2, CH, v, 12)
    over.append(word(60, y + CH + 8, 168, "its next prior", size=10.5, h=14, color=GREY))
    for i, v in enumerate(out11):
        over.append(word(CX + CW * i + CW / 2, y + CH + 8, CW, SYM[v], "center", 400, 11, 14, GREY, NUM))
over.append(word(60, 456, 470, "● its own − reaching it, a 0 at all moments: its prior same-existing", size=11.5, h=16, color=GREY))
over.append(word(60, 474, 470, "● none reaching it, or parities parting, its prior inverts at all moments", size=11.5, h=16, color=GREY))

# ================= 2 · a spiral of 3 and of 5 mes, from outward =================
MX = 545
over.append(word(MX, 196, 440, "2 · spirals of 3 and of 5 mes, from outward, a moment a row", weight=600, size=15))
over.append(word(MX, 218, 440, "a column a me · an accent cell a me's possibling a 0 · a dashed line, the 0 me to me", size=12, color=GREY))
RH = 21


def spiral_grid(x0, rows, n, last_label):
    for j in range(n):
        over.append(word(x0 + 30 * j + 15, 240, 30, f"me {j + 1}", "center", 600, 10.5, 14, GREY))
    for m, r in enumerate(rows):
        y = 250 + RH * m
        over.append(word(x0 - 6, y + RH / 2, 30, str(m + 1), "right", 600 if m in (0, len(rows) - 1) else 400, 11, 14, GREY))
        for j, v in enumerate(r):
            cell(x0 + 30 * j, y, 28, RH - 3, v, 12)
    yl = 250 + RH * (len(rows) - 1)
    s.append(box(x0 - 3, yl - 3, 30 * n + 2, RH + 3, "none", ACC, 1.2, 0.9))
    over.append(word(x0 + 15 * n, yl + RH + 10, 200, last_label, "center", 600, 10.5, 14, ACC))
    zs = [(m, j) for m, r in enumerate(rows) for j, v in enumerate(r) if v == 0]
    for (m1, j1), (m2, j2) in zip(zs, zs[1:]):
        x1, y1 = x0 + 30 * j1 + 14, 250 + RH * m1 + (RH - 3) / 2
        x2, y2 = x0 + 30 * j2 + 14, 250 + RH * m2 + (RH - 3) / 2
        if j2 > j1:
            s.append(f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{ACC}" stroke-width="1.4" stroke-dasharray="3 3" fill="none"></path>')
        else:   # the last me to the first: across the spiral's own seam
            xe, xs = x0 + 30 * n + 2, x0 - 2
            ym = (y1 + y2) / 2
            s.append(f'<path d="M{x1:.1f},{y1:.1f} L{xe:.1f},{ym:.1f} M{xs:.1f},{ym:.1f} L{x2:.1f},{y2:.1f}" stroke="{ACC}" stroke-width="1.4" stroke-dasharray="3 3" fill="none"></path>')


spiral_grid(MX + 40, own["grid3"], 3, "moment 13, a next of moment 1")
spiral_grid(MX + 245, own["grid5"], 5, "moment 21, a next of moment 1")
z3 = own["zeros3"]
for i, t in enumerate((f"● the 3's 0 at moments {J([m for m, _ in z3])}, at the mes {J([m for _, m in z3])}",
                       "● one me on, two moments on: a spiral of nexts through the moments",
                       "● the 5's ten 0s with them; at moment 13 and at 21 a next of moment 1",
                       "● no moment twice: a moment is one 17-next-existing")):
    over.append(word(MX, 730 + 18 * i, 440, t, size=11.5, h=16, color=GREY))

# ================= 3 · the newborns living =================
over.append(word(60, 506, 470, "3 · the newborns living: a newborn number of mes, a next at 4 by it", weight=600, size=15))
over.append(word(60, 528, 470, "the seventeen names' primes, at Exhibit ONE's opening, by its code", size=12, color=GREY))
PR = own["primes"]; P = sorted(PR)
TX, TW = 112, 23
for lab, y in (("name", 552), ("mes", 574), ("moments", 596)):
    over.append(word(60, y, 50, lab, size=10.5, h=14, color=GREY, extra="font-weight: 600;"))
for i, p in enumerate(P):
    x = TX + TW * i
    if i % 2 == 0:
        s.append(box(x, 542, TW, 64, PALE, PALE, 0, 0))
    over.append(word(x + TW / 2, 552, TW, str(i + 1), "center", 400, 10.5, 14, GREY, NUM))
    over.append(word(x + TW / 2, 574, TW, str(p), "center", 600, 11, 14, ACC if p == 2 else INK, NUM))
    over.append(word(x + TW / 2, 596, TW, str(PR[p]), "center", 400, 10.5, 14, INK, NUM))
over.append(word(60, 622, 470, "at all openings of + and −, a spiral of 1 to 8 mes, whole:", size=12, h=16, weight=600))
WH = own["whole"]; BC = own["by_cell"]
for lab, y in (("mes", 644), ("by the code", 666), ("by the cell", 688)):
    over.append(word(60, y, 90, lab, size=10.5, h=14, color=GREY, extra="font-weight: 600;"))
for n in range(1, 9):
    x = 160 + 40 * (n - 1)
    if n % 2:
        s.append(box(x, 634, 38, 64, PALE, PALE, 0, 0))
    over.append(word(x + 19, 644, 38, str(n), "center", 600, 11, 14, INK, NUM))
    over.append(word(x + 19, 666, 38, str(WH[n]), "center", 600, 11, 14, INK, NUM))
    over.append(word(x + 19, 688, 38, str(BC[n - 1]), "center", 400, 11, 14, GREY, NUM))
BS = own["side_by_side"]
for i, t in enumerate(("● odd mes at 4 by the mes, even mes at 2 by the mes: two codes, one round",
                       "● Exhibit ONE's table says 2 at an even spiral, of its one opening",
                       f"● two side by side: {'; '.join(f'{p} and {q} at {BS[(p, q)]}' for p, q in sorted(BS))}",
                       "● the newborns as numbers of mes, living, at 4 by the number and 4 by both")):
    over.append(word(60, 716 + 18 * i, 470, t, size=11.5, h=16, color=GREY))

# ================= the table: a name a row, at one moment =================
TR = 1004
at = own["traced"]
v = lambda lst: SYM[dict(lst)["s"]]
vals = {1: f"me 1's moment: in, {v(at['3'])} and {v(at['2'])}; out, a 0 and {v(at['11'])}",
        2: f"{v(at['2'])}, reaching it from me 3",
        3: f"{v(at['3'])}, its prior",
        4: f"{at['4']}, the spiral's one 4",
        5: "1 to 2, 2 to 3 and 3 to 1, along",
        6: f"{v(at['10'])}, its 10; no bi-coupling across",
        7: f"{SYM[at['7']['2']]} over 2, {SYM[at['7']['3']]} over 3, {SYM[at['7']['10']]} over 10",
        8: f"{SYM[dict(at['8'][1])['s']]}, me 1's next prior, in 17",
        9: f"its {v(at['9'][0][1])} along to me {at['9'][0][0]}",
        10: f"{v(at['10'])}, its possibling along",
        11: f"{v(at['11'])}, its next prior",
        12: f"{SYM[at['12']['s']]}: {v(at['3'])} and {v(at['2'])}, other-than, is-not",
        13: f"me {at['13']}, in 17's round of the mes",
        14: f"{SYM[at['14']['s']]}, surfacing",
        15: f"{SYM[at['15']]}, the parity surfacing",
        16: "priors " + ", ".join(v(at['16'][i][0]) for i in (1, 2, 3)) + "; reaching them " + ", ".join(v(at['16'][i][1]) for i in (1, 2, 3)),
        17: f"moment 3: the {v(at['17'][2][1])} reaching me 2"}
NAMES = re.findall(r"^\| (\d+) \| \*\*(\d+-[a-z-]+)\*\* \|", c.the_code(ROOT)[2], re.M)
over.append(word(TR, 196, 506, "a name a row · me 1 of the 3 at moment 2, its 0: the code's own frames", weight=600, size=12.5))
over.append(word(TR, 214, 30, "n", size=11, h=14, color=GREY, extra="font-weight: 600;"))
over.append(word(TR + 26, 214, 200, "its name, Exhibit ONE's own", size=11, h=14, color=GREY, extra="font-weight: 600;"))
over.append(word(TR + 228, 214, 280, "its value at that moment", size=11, h=14, color=GREY, extra="font-weight: 600;"))
s.append(f'<path d="M{TR},224 L1510,224" stroke="{INK}" stroke-opacity="0.5" stroke-width="1" fill="none"></path>')
for i, (n, name) in enumerate(NAMES):
    y = 236 + 19 * i
    if i % 2 == 0:
        s.append(box(TR - 4, y - 9, 510, 19, PALE, PALE, 0, 0))
    hot = int(n) in (10, 12)
    over.append(word(TR, y, 22, n, "right", 400, 11.5, 15, GREY, NUM))
    over.append(word(TR + 26, y, 200, name, size=11.5, h=15, color=ACC if hot else INK, extra="font-weight: 600; font-family: ui-monospace, SFMono-Regular, Menlo, monospace;"))
    over.append(word(TR + 228, y, 282, vals[int(n)], size=11.3, h=15, color=INK if hot else GREY))
over.append(word(TR, 568, 506, "functions 1, 9 and 17; the 3 at moment 2 possibles 0, +, −: its 0 at me 1", size=10.8, h=14, color=GREY))

over.append(word(TR, 598, 506, "found, and what this drawing leaves", weight=600, size=15))
found = (("two codes, one round", "at all openings Exhibit ONE's code and the 67th's cell resolve a spiral",
          f"of 1 to 8 mes to one round: {J([WH[n] for n in range(1, 9)])}"),
         ("a 0, a me with its prior same-existing", "me 1 with its prior + and a + reaching it possibles a 0, its next prior +:",
          "Natural Intelligence's opening, a 0 with its prior same-existing do-no-harming"),
         ("a next of its parities, no moment twice", "Exhibit ONE's tables say its parities again, the moment dropped;",
          "with its moment, other-than at all moments: a next, as 17 a next 1"),
         ("from inward and from outward", "one me's row and the spiral's rows: one execution, two views,",
          "as Natural Illustrating's resolver society that animates"),
         ("drawn in no drawing of the 72", "Exhibit ONE's code resolving a spiral of mes; the 67th and the 68th",
          "resolve a round by the cell, and are as they were"))
for i, (head, l1, l2) in enumerate(found):
    y = 624 + 52 * i
    s.append(f'<circle cx="{TR + 5}" cy="{y}" r="4.5" fill="none" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(TR + 16, y, 490, head, size=12.3, weight=600, h=16))
    over.append(word(TR + 16, y + 16, 490, l1, size=11, h=14, color=GREY))
    over.append(word(TR + 16, y + 30, 490, l2, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 916px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A Spiral of Mes, a Moment a Row</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 962px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Resolving by Exhibit ONE\'s Own Code, Its 0 One Me On at Two Moments On, a Spiral of Nexts</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1002px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "Exhibit ONE's code, opened from its living file, resolves a spiral of mes: a moment a row, a me's parity or a 0, and nothing in store but a me's own prior.<br>"
           "A me with the parity of its prior reaching it possibles a 0, its prior same-existing; two moments on, the 0 is one me on, a spiral of nexts through the moments.<br>"
           "A spiral of a newborn number of mes is at a next of its parities at 4 by its number, the newborns living as numbers of mes; odd mes are whole at 4 by them.<br>"
           "A candidate with the twelve figures, gathering no drawing and writing in none: the code draws, and the drawing shows its moments.</div>")
ARIA = ("Three parts and a table. Five rows of eight moments for one me. Two grids, a spiral of three mes in thirteen rows and of five mes in twenty-one, "
        "a dashed line through their zeros. A strip of the seventeen names' primes with their moments. A table of seventeen names, a name a row.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("A Spiral of Mes, a Moment a Row", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft73.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft73_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft73_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
