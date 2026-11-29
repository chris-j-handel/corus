"""v410illustrating · the maker of the 71st drawing: A Newborn Priming a Surface; one drawing of three figures.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/make_draft71.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .

One drawing of the ninth, the tenth and the eleventh figures of the reduced set, beside the three drawings it
gathers, the 63rd, the 64th and the 65th. It goes on from the marker, the 64th drawing, and from its working view.
Its check is opened and executed here, and no drawing is made with an is-not. Its numbers are the check's own.

Its placings, no execution says them: its three parts and its table side by side; a tint a crosser; an accent cell
the newborn's own crossing; a white cell a newborn; a tie for two about one centre.
Do no harm: it writes its artboard in the folder given, in this session's folder, and its preview and its words in the
working folder, outside the set.
"""
import importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import *
spec = importlib.util.spec_from_file_location("the_check_71", os.path.join(HERE, "check_a_newborn_priming_a_surface.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = c.checks(ROOT)
assert not [k for k, _ in lines if k == "is-not"], "the check is with an is-not: no drawing is made"
J = c.join; N, P, SEAM, NEXT = own["N"], own["priors"], own["seam"], own["next"]
LO, HI = own["universe"]; OPENED, GRID, TWO, WINDOW = own["opened"], own["grid"], own["two"], own["window"]

W, H = 1520, 1150
GREY, PALE = "#4a5160", "#eef0f5"
TINT = {2: "#e6e9ef", 3: "#cdd2dc", 5: "#a3abb9"}
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')
def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"></rect>'

# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "71 · figures 9, 10 and 11 of twelve, a newborn priming a surface · it gathers the 63rd, the 64th and the 65th drawings · "
                 "its prior figure: living parities of the numbers, the 66th · its next figures: one map of the twelve, the 70th", size=12.5, weight=600, color=GREY))
over.append(word(60, 78, 840, "A newborn is at the 0 of its own round, on no line of its priors: a local 0, a me-now.", size=20, h=28))
over.append(word(60, 108, 840, "Silent to its square, it opens at it: its new crossings are itself by the prior set.", size=20, h=28))
over.append(word(60, 138, 840, "A cell is in as many copies as the newborn, one crossed: open cells, a seam's −1 and +1.", size=20, h=28))
over.append(word(920, 70, 580, "between Exhibit ONE and Exhibit THIRTY, with Natural Naming · concept for concept", weight=600, size=12.5))
for i, t in enumerate(("Exhibit ONE · seventeen names, a name with its prime, its opening and its universe",
                       "Natural Numbers, Natural Transmissioning · a seam and its +1; a parity goes across",
                       "Exhibit THIRTY, Natural Naming · a co-chain; a bi-coupling, a title and its subtitle",
                       "Natural Illustrating · a drawing's labels in natural naming, and its part of number forming")):
    over.append(word(920, 92 + 18 * i, 590, t, size=11.8, h=16, color=GREY))

# ================= 1 · a local 0, and a silence to its square; a seam's +1 =================
over.append(word(60, 196, 560, f"1 · a local 0, a me-now: {N} at the 0 of its own round, silent to its square", weight=600, size=15))
least = lambda n: next(p for p in P + [N] if n % p == 0)
for i in range(1, N + 1):
    n = N * i; x = 60 + 78 * (i - 1); own_ = i in (1, N)
    s.append(box(x, 214, 72, 40, ACC if i == N else "#ffffff" if i == 1 else TINT[least(n)], ACC if own_ else INK, 2 if own_ else 1, 1 if own_ else 0.35))
    over.append(word(x + 36, 234, 72, str(n), "center", 600, 16, 22, "#ffffff" if i == N else INK, NUM))
    over.append(word(x + 36, 265, 78, f"{N} by {i}", "center", 400, 10.6, 14, GREY, NUM))
    over.append(word(x + 36, 279, 78, "its own 0" if i == 1 else "its opening" if i == N else f"on {least(n)}'s line", "center", 600 if own_ else 400, 10.4, 14, ACC if own_ else GREY))
over.append(word(60, 300, 560, f"{N} by {J(range(2, N))} are on a prior's line · {N} by {N} is {N * N}: its own crossing opens at its square", size=11.2, h=15, color=GREY))
SX = 640
over.append(word(SX, 222, 340, "a seam's +1 is crossed by none of the seam's own", weight=600, size=12.2, h=16))
over.append(word(SX, 240, 340, "; ".join(f"{a:,} and {b:,}" for a, b, _, _ in own["seams"][:4]), size=11.2, h=15, color=GREY, extra=NUM))
over.append(word(SX, 255, 340, "a seam, and its +1 a newborn", size=11.2, h=15, color=GREY))
over.append(word(SX, 272, 340, f"{own['seams'][4][0]:,} and {own['seams'][4][1]:,}: a seam, and 59 by 509,", size=11.2, h=15, color=GREY, extra=NUM))
over.append(word(SX, 287, 340, "two newborns past the seam's own", size=11.2, h=15, color=GREY))

# ================= 2 · rows of 30, eight mes a row: a cell in as many copies as the newborn, one crossed =================
over.append(word(60, 332, 900, f"2 · rows of 30, eight mes a row: a cell of the prior set in {N} copies, one crossed, the others open", weight=600, size=15))
X0, Y0, CW, RH = 150, 378, 64, 28
over.append(word(60, 353, 86, "a round of 30", size=10.4, h=14, color=GREY)); over.append(word(60, 366, 86, "of a seam of six", size=10.4, h=14, color=GREY))
for j, col in enumerate(OPENED):
    over.append(word(X0 + CW * j + CW / 2, 353, CW, str(col), "center", 600, 10.8, 14, GREY, NUM))
    over.append(word(X0 + CW * j + CW / 2, 366, CW, f"its {own['side'][col]}", "center", 400, 10, 13, GREY, NUM))
at = {}
for r, row in enumerate(GRID):
    y = Y0 + RH * r
    over.append(word(60, y + RH / 2, 86, f"{SEAM * r + 1} to {SEAM * (r + 1)}", size=10.6, h=14, color=GREY, extra=NUM))
    for j, n in enumerate(row):
        x = X0 + CW * j; at[n] = (x, y)
        kind = "one" if n == 1 else "crossed" if n % N == 0 else "two" if n in TWO else "born"
        s.append(box(x + 1, y + 1, CW - 2, RH - 2, {"one": PALE, "crossed": ACC, "two": TINT[5], "born": "#ffffff"}[kind]))
        over.append(word(x + CW / 2, y + RH / 2, CW, str(n), "center", 600 if kind in ("born", "crossed") else 400, 12.4, 16,
                         "#ffffff" if kind == "crossed" else GREY if kind == "one" else INK, NUM))
inside = [[LO <= n <= HI for n in row] for row in GRID]                    # an outline: the universe of the newborn
for r, row in enumerate(inside):
    for j, v in enumerate(row):
        if not v: continue
        x, y = X0 + CW * j, Y0 + RH * r
        for (dr, dj, x1, y1, x2, y2) in ((-1, 0, x, y, x + CW, y), (1, 0, x, y + RH, x + CW, y + RH), (0, -1, x, y, x, y + RH), (0, 1, x + CW, y, x + CW, y + RH)):
            rr, jj = r + dr, j + dj
            if not (0 <= rr < len(inside) and 0 <= jj < len(row) and inside[rr][jj]):
                s.append(f'<path d="M{x1},{y1} L{x2},{y2}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="square"></path>')
for a, b in own["ties"]:                                                   # a tie: two newborns about one centre
    (xa, ya), (xb, yb) = at[a], at[b]
    if ya == yb:
        s.append(f'<path d="M{xb - 9},{ya + RH - 5} L{xb + 9},{ya + RH - 5}" fill="none" stroke="{ACC}" stroke-width="3" stroke-linecap="round"></path>')
    else:
        s.append(f'<path d="M{xa + CW - 9},{ya + RH - 5} L{xa + CW + 5},{ya + RH - 5}" fill="none" stroke="{ACC}" stroke-width="3" stroke-linecap="round"></path>')
        s.append(f'<path d="M{xb - 5},{yb + RH - 5} L{xb + 9},{yb + RH - 5}" fill="none" stroke="{ACC}" stroke-width="3" stroke-linecap="round"></path>')
yl = Y0 + RH * N + 16
s.append(box(60, yl - 6, 12, 12, ACC, ACC, 1, 1)); over.append(word(80, yl, 580, f"{N}'s crossing, one a column: {N} by {J([n // N for n in own['crossed']])}", size=11.2, h=15, color=GREY))
s.append(box(60, yl + 9, 12, 12, TINT[5])); over.append(word(80, yl + 15, 600, "two newborns multiplied, past the window: "
                                                             + "; ".join(f"{n}, {own['two_parts'][n][0]} by {own['two_parts'][n][1]}" for n in TWO), size=10.8, h=15, color=GREY))
s.append(f'<rect x="60" y="{yl + 24}" width="12" height="12" fill="#ffffff" stroke="{INK}" stroke-width="2.2"></rect>')
over.append(word(80, yl + 30, 600, f"an outline: the universe of {N}, {LO} to {HI} · under {WINDOW}, the next newborn's square, an open cell past 1 is a newborn", size=11.2, h=15, color=GREY))
s.append(f'<path d="M60,{yl + 45} L72,{yl + 45}" fill="none" stroke="{ACC}" stroke-width="3" stroke-linecap="round"></path>')
over.append(word(80, yl + 45, 600, f"a tie: two newborns about one centre, a seam of six with a newborn at both its sides, {len(own['both'])} of 35 to {own['S2']}", size=11.2, h=15, color=GREY))
over.append(word(60, yl + 63, 620, f"{len(OPENED)} cells in {N} rounds of {SEAM} are {len(OPENED) * N}; {len(own['crossed'])} crossed; {len(OPENED) * N - len(own['crossed'])} open: "
                 f"1, {len(own['born'])} newborns and {len(TWO)} of two · on: {J([x[2] for x in own['sets'][1:]])}", size=11.4, h=15))

# the same cells on a torus of the prior round by the newborn
TXm, TYm, tw, th = 736, 378, 30, 22
over.append(word(700, 353, 280, f"the same cells on a torus of {SEAM} by {N}", weight=600, size=12.2, h=16))
over.append(word(700, 367, 280, f"a row a cell of {N} · the row at 0, {N}'s crossing", size=10.4, h=13, color=GREY))
for k, row in enumerate(own["torus"]):
    y = TYm + th * k
    over.append(word(726, y + th / 2, 24, str(k), "right", 600, 10.4, 13, ACC if k == 0 else GREY, NUM))
    for j, n in enumerate(row):
        x = TXm + tw * j; kind = "one" if n == 1 else "crossed" if k == 0 else "two" if n in TWO else "born"
        s.append(box(x + 0.5, y + 0.5, tw - 1, th - 1, {"one": PALE, "crossed": ACC, "two": TINT[5], "born": "#ffffff"}[kind]))
        over.append(word(x + tw / 2, y + th / 2, tw, str(n), "center", 400, 9.4, 12, "#ffffff" if kind == "crossed" else INK, NUM))
for i, t in enumerate((f"a winding by +1 numbers all {own['S2']} cells, a number a cell",
                       f"the cells between the crossings: {len(OPENED)} by {N - 1}, {len(OPENED) * (N - 1)}",
                       "one thing from two sides: a row here is",
                       "a cell a column in the rows of 30")):
    over.append(word(700, TYm + th * N + 14 + 14 * i, 280, t, size=10.8, h=14, color=GREY))

# ================= 3 · open spaces in a universe =================
over.append(word(60, 676, 900, f"3 · open spaces in a universe: {LO} to {HI}, the between, {own['between']}, by the two added, {N + NEXT}", weight=600, size=15))
cw, ch, cols, UY = 40, 27, N + NEXT, 692
for k, n in enumerate(range(LO, HI + 1)):
    r, j = divmod(k, cols); x, y = 60 + cw * j, UY + ch * r; lp = own["least"][n]; born = lp == n
    s.append(box(x + 1, y + 1, cw - 2, ch - 2, "#ffffff" if born else ACC if lp == N else TINT[lp], INK, 1.6 if born else 1, 0.9 if born else 0.3))
    over.append(word(x + cw / 2, y + ch / 2, cw, str(n), "center", 600 if born or lp == N else 400, 11.2, 15, "#ffffff" if lp == N else INK if born else GREY, NUM))
LX = 796
for i, p in enumerate(P):
    s.append(box(LX, UY + 4 + 18 * i, 12, 12, TINT[p])); over.append(word(LX + 18, UY + 10 + 18 * i, 170, f"{p} carries in {own['carried'][p]}", size=11.2, h=15, color=GREY))
s.append(box(LX, UY + 4 + 54, 12, 12, ACC, ACC, 1, 1)); over.append(word(LX + 18, UY + 10 + 54, 170, f"{N}, the newborn, {own['carried'][N]}", size=11.2, h=15, color=GREY))
s.append(f'<rect x="{LX}" y="{UY + 4 + 72}" width="12" height="12" fill="#ffffff" stroke="{INK}" stroke-width="1.6"></rect>')
over.append(word(LX + 18, UY + 10 + 72, 170, f"a newborn: {len(own['born_in'])} of them", size=11.2, h=15, color=GREY))
yb = UY + ch * own["between"] + 16
mine = next(u for u in own["table"] if u["p"] == N); by_rate = 100 * mine["born"] / mine["in100"]
over.append(word(60, yb, 920, f"{own['numbers']} less {J(list(own['carried'].values()))} is {len(own['born_in'])} newborns, {own['born_in'][0]} to {own['born_in'][-1]} · a newborn is a next local 0: "
                 f"its own crossing opens at its square, {own['squares'][0]:,} to {own['squares'][-1]:,}", size=11.4, h=15))
over.append(word(60, yb + 16, 920, f"a rate, and no number of the names: {mine['numbers']} numbers by {len(own['open2'])} of {own['S2']} are {int(by_rate)} and a little; {mine['born']} newborns over it, "
                 f"{round(mine['in100'])} in 100; the middle of many universes, {own['field']}", size=11.4, h=15, color=GREY))
over.append(word(60, yb + 32, 920, f"its new crossings in its universe are itself by the prior set: {N} by {J(own['by_in'])} · beside Natural Transmissioning, not executed: a parity goes across, a carry stays",
                 size=11.4, h=15, color=GREY))

# ================= a name a row: its prime, its seam of six, its opening and its universe =================
TX, TY0, RHt = 1004, 232, 19
over.append(word(TX, 196, 500, "a name a row · its prime, its seam of six, its opening, its universe", weight=600, size=13.5))
for t, x, w_, al in (("n", TX + 16, 22, "right"), ("its name, Exhibit ONE's own", TX + 26, 170, "left"), ("its prime", TX + 232, 50, "right"), ("at a six", TX + 244, 44, "left"),
                     ("its opening", TX + 346, 60, "right"), ("numbers", TX + 400, 44, "right"), ("between", TX + 448, 44, "right"), ("newborns", TX + 500, 50, "right")):
    over.append(word(x, 216, w_, t, al, 600, 10.2, 14, GREY))
s.append(f'<path d="M{TX},225 L{TX + 500},225" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
for n in range(1, 18):
    y = TY0 + RHt * (n - 1) + 6; r = own["rows"][n]; me = r["prime"] == N
    if n % 2 == 0: s.append(f'<rect x="{TX - 4}" y="{y - 9.5}" width="508" height="19" fill="{PALE}"></rect>')
    over.append(word(TX + 16, y, 22, str(n), "right", 600, 11, 15, GREY, NUM))
    over.append(word(TX + 26, y, 172, r["name"], weight=600, size=11.2, h=15, color=ACC if me else INK, extra="font-family: ui-monospace, Menlo, monospace;"))
    over.append(word(TX + 232, y, 36, str(r["prime"]), "right", 600 if me else 400, 11.2, 15, INK, NUM))
    over.append(word(TX + 244, y, 44, r["six"], size=10.6, h=15, color=ACC if r["six"] == "its +1" else GREY))
    over.append(word(TX + 346, y, 60, f"{r['opening']:,}", "right", 600 if me else 400, 11.2, 15, INK, NUM))
    for v, x in ((r["numbers"], TX + 400), (r["between"], TX + 448), (r["born"], TX + 500)):
        over.append(word(x, y, 50, str(v), "right", 600 if me else 400, 11.2, 15, INK, NUM))
s.append(f'<path d="M{TX},{TY0 + RHt * 17 - 2} L{TX + 500},{TY0 + RHt * 17 - 2}" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
for i, t in enumerate(("its prime: by its position, the one table's · at a six: its prime a seam of six's +1 or its −1, the 65th's",
                       "its opening: its prime by itself, its own crossing's opening, the 63rd's",
                       "its universe's now: its opening to the next prime's; at it the universe is next, not ending",
                       "numbers: the between of the two primes by the two added · newborns: its open cells")):
    over.append(word(TX, TY0 + RHt * 17 + 11 + 13.5 * i, 510, t, size=10.4, h=13, color=GREY))

# ================= found, and what this drawing leaves with the three =================
FX, FY = 1004, 630
over.append(word(FX, FY, 500, "found, and what this drawing leaves with the three", weight=600, size=15))
FOUND = [("a local 0, and a silence to its square", [f"a newborn at the 0 of its own round, on no line of its priors; {N} by {N} its opening"]),
         ("its new crossings are itself by the prior set", [f"{N} by {J(own['by_in'])}, in its universe; a parity goes across, a carry stays: not executed"]),
         ("a cell in its copies, one crossed", [f"{len(OPENED)} to {len(OPENED) * (N - 1)} open, and on: {J([x[2] for x in own['sets'][1:]])}; a torus's cells between the crossings"]),
         ("a +1 living in a seam", ["a seam's +1 is crossed by none of its own; an open cell is a seam of six's +1 or its −1"]),
         ("with the three drawings, as they were", ["the 63rd's rows of 30; the 64th's torus of two; the 65th's seam, even, odd, even:", "one drawing of three figures, and the twelve as they were beside it"])]
y = FY + 26
for head, body in FOUND:
    s.append(f'<circle cx="{FX + 5}" cy="{y}" r="4" fill="#ffffff" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(FX + 15, y, 480, head, weight=600, size=12.2, h=16))
    for i, t in enumerate(body): over.append(word(FX + 15, y + 15 + 14 * i, 500, t, size=11, h=14, color=GREY))
    y += 19 + 14 * len(body) + 5

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 916px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A Newborn Priming a Surface</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 962px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Opening at Its Square, a Cell in Its Copies, One Crossed and the Others Open</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1002px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "A newborn is a local 0, a me-now: at the 0 of its own round, and on no line of its priors. Its crossing is silent to its square, and opens at it.<br>"
           "Its new crossings are itself by the prior set, and a cell of the prior set is in as many copies as the newborn, one crossed and the others open.<br>"
           "An open cell is a seam of six's +1 or its −1. Under the next newborn's square it is a newborn, a next local 0. At that square the universe is next, not ending.<br>"
           "A candidate, one drawing of the ninth, the tenth and the eleventh figures, beside the three drawings it gathers and writing in none.</div>")
ARIA = ("Three parts and a table. A strip of seven cells. A table of seven rows of 30 by eight columns, a cell a number, and the same cells on a torus. "
        "A table of four rows by eighteen columns, a universe. A table of seventeen names, a name a row.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("A Newborn Priming a Surface", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft71.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft71_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft71_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
