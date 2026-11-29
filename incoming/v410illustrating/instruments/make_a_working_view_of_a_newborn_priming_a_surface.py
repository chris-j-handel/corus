"""v410illustrating · a working view: a newborn priming a surface.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/make_a_working_view_of_a_newborn_priming_a_surface.py A_FOLDER_FOR_ITS_WORKING_PREVIEW .

It is a working view and no drawing of the set: no number and no artboard are its own. It is a beginning of
illustrating a partner's saying of 28 November, prime-priming surface into transmissioning pixelation into open
spaces in a prime universing from a local 0 me now, with v410primes' numbers of the same day made anew, apart.
What it draws is executed by `check_a_newborn_priming_a_surface.py`, opened here, and no view is made with an
is-not. Its numbers are the check's own.

Its placings, no execution says them: its four parts side by side; a tint a crosser; an accent cell the newborn's
own crossing; a white cell a newborn.
Do no harm: it writes its preview and its words in the folder given, outside the set.
"""
import importlib.util, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's tints, geom.py, of v406geodesic
from geom import *
spec = importlib.util.spec_from_file_location("the_check_of_a_newborn", os.path.join(HERE, "check_a_newborn_priming_a_surface.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

WORK = sys.argv[1]; ROOT = sys.argv[2] if len(sys.argv) > 2 else "."
lines, own = c.checks(ROOT)
assert not [k for k, _ in lines if k == "is-not"], "the check is with an is-not: no view is made"
J = c.join; N, P, SEAM, NEXT = own["N"], own["priors"], own["seam"], own["next"]
LO, HI = own["universe"]

W, H = 1520, 1150
A = DEFAULT_ACCENT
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
over.append(word(60, 34, 1420, "a working view, and no drawing of the set · a newborn priming a surface · a partner's saying of 28 November, by its numbers · "
                 "beside the 63rd, the 64th and the 65th drawings, with v410primes' page of 28 November", size=12.5, weight=600, color=GREY))
over.append(word(60, 78, 840, "A newborn is at the 0 of its own round, on no line of its priors: a local 0, a me-now.", size=20, h=28))
over.append(word(60, 108, 840, "Silent to its square, it opens at it: its new crossings are itself by the prior set.", size=20, h=28))
over.append(word(60, 138, 840, "A cell is in as many copies as the newborn, one crossed: open cells, a universe, a pixel.", size=20, h=28))
over.append(word(920, 70, 580, "between Exhibit ONE and Exhibit THIRTY, with Natural Naming · concept for concept", weight=600, size=12.5))
for i, t in enumerate(("Natural Numbers · a seam and its +1; a torus's cells between the crossings",
                       "Natural Transmissioning · a parity goes across a between, and a carry stays its own side",
                       "v410primes, 28 November · a newborn's new crossings; a universe a pixel of the surface",
                       "a partner, as said · <i>prime-priming surface into transmissioning pixelation into open spaces</i>")):
    over.append(word(920, 92 + 18 * i, 590, t, size=11.8, h=16, color=GREY))

# ================= 1 · a local 0, and a silence to its square =================
over.append(word(60, 196, 640, f"1 · a local 0, a me-now: {N} at the 0 of its own round, silent to its square", weight=600, size=15))
least = lambda n: next(p for p in P + [N] if n % p == 0)
for i in range(1, N + 1):
    n = N * i; x = 60 + 90 * (i - 1); own_ = i in (1, N)
    s.append(box(x, 216, 82, 44, A if i == N else "#ffffff" if i == 1 else TINT[least(n)], A if own_ else INK, 2 if own_ else 1, 1 if own_ else 0.35))
    over.append(word(x + 41, 238, 82, str(n), "center", 600, 17, 22, "#ffffff" if i == N else INK, NUM))
    over.append(word(x + 41, 272, 88, f"{N} by {i}", "center", 400, 11, 14, GREY, NUM))
    over.append(word(x + 41, 287, 88, "its own 0" if i == 1 else "its opening" if i == N else f"on {least(n)}'s line", "center", 600 if own_ else 400, 10.6, 14, A if own_ else GREY))
over.append(word(60, 312, 640, f"{N} by {J(range(2, N))} are on a prior's line already · {N} by {N} is {N * N}: its own crossing opens at its square",
                 size=11.4, h=15, color=GREY))

# ================= 2 · pixelation: a cell in as many copies as the newborn, one crossed =================
OPENED, GRID = own["opened"], own["grid"]; TWO, WINDOW = own["two"], own["window"]
over.append(word(60, 350, 640, f"2 · pixelation: a cell of the prior set in {N} copies, one crossed, the others open", weight=600, size=15))
X0, Y0, CW, RH = 150, 392, 64, 30
over.append(word(60, 374, 86, "a round of 30", size=10.4, h=14, color=GREY))
for j, col in enumerate(OPENED): over.append(word(X0 + CW * j + CW / 2, 374, CW, str(col), "center", 600, 10.8, 14, GREY, NUM))
for r, row in enumerate(GRID):
    y = Y0 + RH * r
    over.append(word(60, y + RH / 2, 86, f"{SEAM * r + 1} to {SEAM * (r + 1)}", size=10.6, h=14, color=GREY, extra=NUM))
    for j, n in enumerate(row):
        x = X0 + CW * j
        kind = "one" if n == 1 else "crossed" if n % N == 0 else "two" if n in TWO else "born"
        s.append(box(x + 1, y + 1, CW - 2, RH - 2, {"one": PALE, "crossed": A, "two": TINT[5], "born": "#ffffff"}[kind]))
        over.append(word(x + CW / 2, y + RH / 2, CW, str(n), "center", 600 if kind in ("born", "crossed") else 400, 12.6, 16,
                         "#ffffff" if kind == "crossed" else GREY if kind == "one" else INK, NUM))
# an outline: the universe of the newborn, from its square to the next newborn's square less 1
inside = [[LO <= n <= HI for n in row] for row in GRID]
for r, row in enumerate(inside):
    for j, v in enumerate(row):
        if not v: continue
        x, y = X0 + CW * j, Y0 + RH * r
        for (dr, dj, x1, y1, x2, y2) in ((-1, 0, x, y, x + CW, y), (1, 0, x, y + RH, x + CW, y + RH), (0, -1, x, y, x, y + RH), (0, 1, x + CW, y, x + CW, y + RH)):
            rr, jj = r + dr, j + dj
            if not (0 <= rr < len(inside) and 0 <= jj < len(row) and inside[rr][jj]):
                s.append(f'<path d="M{x1},{y1} L{x2},{y2}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="square"></path>')
yl = Y0 + RH * N + 18
s.append(box(60, yl - 6, 12, 12, A, A, 1, 1)); over.append(word(80, yl, 600, f"{N}'s crossing, one a column: {N} by {J([n // N for n in own['crossed']])}", size=11.4, h=15, color=GREY))
s.append(box(60, yl + 12, 12, 12, TINT[5])); over.append(word(80, yl + 18, 660, "two newborns multiplied, past the window: "
                                                              + "; ".join(f"{n}, {own['two_parts'][n][0]} by {own['two_parts'][n][1]}" for n in TWO),
                                                              size=11, h=15, color=GREY))
s.append(f'<rect x="60" y="{yl + 30}" width="12" height="12" fill="#ffffff" stroke="{INK}" stroke-width="2.2"></rect>')
over.append(word(80, yl + 36, 600, f"an outline: the universe of {N}, {LO} to {HI} · under {WINDOW}, the next newborn's square, an open cell past 1 is a newborn", size=11.4, h=15, color=GREY))
over.append(word(60, yl + 56, 640, f"{len(OPENED)} cells in {N} rounds of {SEAM} are {len(OPENED) * N}; {len(own['crossed'])} are crossed; {len(OPENED) * N - len(own['crossed'])} are open: "
                 f"1, {len(own['born'])} newborns, and {len(TWO)} of two multiplied", size=11.8, h=15))
over.append(word(60, yl + 74, 640, f"the open cells of a round, at the newborns {J([x[0] for x in own['sets'][1:]])}: {J([x[2] for x in own['sets'][1:]])}", size=11.8, h=15))

# ================= 3 · open spaces in a universe =================
RX = 760
over.append(word(RX, 196, 720, f"3 · open spaces in a universe: {LO} to {HI}, the between, {own['between']}, by the two added, {N + NEXT}", weight=600, size=15))
cw, ch, cols = 40, 34, N + NEXT
for k, n in enumerate(range(LO, HI + 1)):
    r, j = divmod(k, cols); x, y = RX + cw * j, 216 + ch * r; lp = own["least"][n]
    born = lp == n
    s.append(box(x + 1, y + 1, cw - 2, ch - 2, "#ffffff" if born else A if lp == N else TINT[lp], INK, 1.6 if born else 1, 0.9 if born else 0.3))
    over.append(word(x + cw / 2, y + ch / 2, cw, str(n), "center", 600 if born or lp == N else 400, 11.4, 15, "#ffffff" if lp == N else INK if born else GREY, NUM))
yl3 = 216 + ch * own["between"] + 18; cx = RX
for p in P:
    s.append(box(cx, yl3 - 6, 12, 12, TINT[p])); t = f"{p} carries in {own['carried'][p]}"; over.append(word(cx + 18, yl3, 140, t, size=11.4, h=15, color=GREY)); cx += 132
s.append(box(cx, yl3 - 6, 12, 12, A, A, 1, 1)); over.append(word(cx + 18, yl3, 330, f"{N}, the newborn, {own['carried'][N]}: {N} by {J(own['by_in'])}", size=11.4, h=15, color=GREY))
s.append(f'<rect x="{RX}" y="{yl3 + 12}" width="12" height="12" fill="#ffffff" stroke="{INK}" stroke-width="1.6"></rect>')
over.append(word(RX + 18, yl3 + 18, 700, f"a white cell a newborn: {own['numbers']} less {J(list(own['carried'].values()))} is {len(own['born_in'])}, {own['born_in'][0]} to {own['born_in'][-1]}", size=11.4, h=15, color=GREY))
over.append(word(RX, yl3 + 38, 720, f"a newborn of a universe is a next local 0: its own crossing opens at its square, {own['squares'][0]:,} to {own['squares'][-1]:,}, past the universe", size=11.8, h=15))

# ================= 4 · a universe, a pixel of the surface =================
over.append(word(RX, 470, 720, "4 · a universe, a pixel of the surface: from a newborn's square to the next newborn's", weight=600, size=15))
for t, x, w_, al in (("a universe", RX, 130, "left"), ("numbers", RX + 178, 52, "right"), ("between", RX + 232, 50, "right"), ("newborns", RX + 292, 56, "right"),
                     ("in 100", RX + 340, 44, "right"), ("its numbers a length, a mark a newborn", RX + 356, 300, "left")):
    over.append(word(x, 492, w_, t, al, 600, 10.4, 14, GREY))
s.append(f'<path d="M{RX},502 L{RX + 720},502" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"></path>')
BX, SC = RX + 356, 1.16
for i, u in enumerate(own["table"]):
    y = 520 + 27 * i; mine = u["p"] == N
    if i % 2 == 1: s.append(f'<rect x="{RX - 4}" y="{y - 13.5}" width="728" height="27" fill="{PALE}"></rect>')
    over.append(word(RX, y, 130, f"of {u['p']} · {u['a']} to {u['b']}", weight=600 if mine else 400, size=11.6, h=15, color=A if mine else INK, extra=NUM))
    for v, x in ((u["numbers"], RX + 178), (u["between"], RX + 232), (u["born"], RX + 292), (round(u["in100"]), RX + 340)):
        over.append(word(x, y, 56, str(v), "right", 600 if mine else 400, 11.6, 15, INK, NUM))
    s.append(f'<rect x="{BX}" y="{y - 7}" width="{u["numbers"] * SC:.1f}" height="14" fill="#ffffff" stroke="{A if mine else INK}" stroke-opacity="{1 if mine else 0.45}" stroke-width="{1.6 if mine else 1}"></rect>')
    for n in range(u["a"], u["b"] + 1):
        if all(n % d for d in range(2, int(n ** 0.5) + 1)):
            xx = BX + (n - u["a"] + 0.5) * SC
            s.append(f'<path d="M{xx:.1f},{y - 7} L{xx:.1f},{y + 7}" fill="none" stroke="{INK}" stroke-width="1.1"></path>')
lo100, mid100, hi100 = own["in100"]
mine = next(u for u in own["table"] if u["p"] == N); by_rate = 100 * mine["born"] / mine["in100"]
over.append(word(RX, 714, 720, "in 100: a universe's newborns, over its numbers by its round's own rate: a rate, and no number of the names", size=11.4, h=15, color=GREY))
over.append(word(RX, 729, 720, f"of {N}: {mine['numbers']} numbers by {len(own['open2'])} of {own['S2']} are {int(by_rate)} and a little; {mine['born']} newborns over it, {round(mine['in100'])} in 100",
                 size=11.4, h=15, color=GREY))
over.append(word(RX, 744, 720, f"at the newborns 101 to 1,000: {lo100} to {hi100}, {mid100} in the middle · v410primes: 89 in the middle of 1,232 universes · more than the 100 at none",
                 size=11.4, h=15, color=GREY))
over.append(word(RX, 759, 720, f"the field's own value, e to Euler's gamma, over 2: {own['field']} and a little in 100; in 1,000, {own['field_1000']}", size=11.4, h=15, color=GREY))

# ================= found, and one thing with two names =================
FOUND = [("a local 0, a me-now", f"a newborn at the 0 of its own round, on no line of its priors: {N}, with {J(P)}"),
         ("priming", f"silent to its square: {N} by {N}, {N * N}, its opening, and the opening of its universe"),
         ("transmissioning", f"its new crossings are itself by the prior set: {N} by {J(own['by_in'])} · not executed: a parity goes across, a carry stays"),
         ("pixelation into open spaces", f"a cell in {N} copies, one crossed: {len(OPENED)} to {len(OPENED) * N - len(own['crossed'])} open, and on: {J([x[2] for x in own['sets'][1:]])}"),
         ("a universing", f"{LO} to {HI}: {len(own['born_in'])} newborns, a next local 0 a newborn; the universes are pixels, at a rate of {own['field']} in 100 of the round's own")]
y = 716
for head, body in FOUND:
    s.append(f'<circle cx="65" cy="{y}" r="4" fill="#ffffff" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(75, y, 600, head, weight=600, size=12.2, h=16)); over.append(word(75, y + 15, 640, body, size=11, h=14, color=GREY)); y += 37
over.append(word(RX, 784, 720, "one thing, two names · in this session's drawings, and in v410primes' pages", weight=600, size=12.2, h=16))
for i, t in enumerate(("a me-parity at its opening · a newborn", "a cell between the crossings · a cell on no line, an open cell",
                       "a window under a square · a universe, from a newborn's square to the next newborn's",
                       "a seam's cells between the crossings · the prior set", "a seam with its next me-parity multiplied in · the next round")):
    over.append(word(RX, 802 + 15 * i, 720, t, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 916px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A Newborn Priming a Surface</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 962px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {A}">Opening at Its Square, a Cell in Its Copies, One Crossed and the Others Open</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1002px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           f"A newborn is a local 0, a me-now: at the 0 of its own round, and on no line of its priors. Its crossing is silent to its square, and opens at it.<br>"
           f"Its new crossings are itself by the prior set, and a cell of the prior set is in as many copies as the newborn, one crossed and the others open.<br>"
           f"Under the next newborn's square an open cell is a newborn, a next local 0. A universe's now is a square to the next, a pixel; at the next it is next, not ending.<br>"
           "A working view, a beginning, for a partner's is or is-not ahead of a drawing; v410primes' numbers of 28 November, made anew by a second hand.</div>")
body = (f'<svg role="img" aria-label="A working view in four parts: a strip of seven cells; a table of seven rows by eight columns; a table of four rows by eighteen columns; and seven rows, a row a universe." '
        f'width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">' + "".join(s) + "</svg>\n"
        + "\n".join(over) + "\n" + title + "\n" + subtitle + "\n" + caption)
os.makedirs(WORK, exist_ok=True)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">' + body + '</div></body></html>')
open(os.path.join(WORK, "a_working_view_a_newborn_priming_a_surface_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "a_working_view_a_newborn_priming_a_surface_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(pv), "bytes;", len([w for w in words if w]), "lines of words")
