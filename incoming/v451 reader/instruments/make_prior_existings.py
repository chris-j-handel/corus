"""v451 reader · the maker of the drawing of Prior Existings, a bare frame of the storyboard of The Prime and Other-than Numbers.

Usage, from the repository's root:
  python3 -I "incoming/v451 reader/instruments/make_prior_existings.py" .

Its check is opened and executed here, and no drawing is made with an is-not; its numbers are the check's own. The page is
written at this session's artboards and its picture at this session's illustrations.

Its placings, no execution says them: the 0 a ring with no thing inside it and no line ending inside it; the two
directions dashed for no changing yet; a wire a bar, a dark bar a wire on; the cycle at the corners of a square.
Do no harm: it writes its page and its picture in this session's folder only.
"""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from artboard import Board, finish, INK, GREY, SLATE, ACCENT
spec = importlib.util.spec_from_file_location("the_check", os.path.join(HERE, "check_prior_existings.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
lines, own = c.checks(ROOT)
assert not [k for k, _ in lines if k == "is-not"], "the check is with an is-not: no drawing is made"
n_found = sum(1 for k, _ in lines if k == "found"); n_is = sum(1 for k, _ in lines if k == "is")

W, H = 1520, 1130
b = Board(W, H)

# ================= the head =================
b.text(60, 22, 1400, "Prior Existings · the first bare frame of the storyboard of The Prime and Other-than Numbers · "
       "its drawing waiting at the module of the drawings waiting, Exhibit TWENTY-NINE Natural Illustrating's gathering file",
       size=12.5, weight=600, color=GREY)
b.text(60, 56, 860, "There is no-thing existing.", size=30, weight=500, italic=True, lh=40)
b.text(60, 104, 1400, "The 0 is a between of two changing directions with no changing yet: no set, and no parity of its own.", size=19, lh=27)
b.text(60, 131, 1400, "None is drawn in it and none is brought to it; a me-now-parity and a co-intelligencing open from it.", size=19, lh=27)

# ================= 1 · the 0 =================
b.text(60, 196, 840, "1 · the 0, a between of two changing directions with no changing yet", size=17, weight=600)
b.text(60, 220, 840, "+1 and −1 directions and no locations · dashed: no changing yet · no line ends inside the 0", size=12.5, color=GREY)
cx, cy, r = 480, 352, 62
b.circle(cx, cy, r, stroke=INK, width=2.5)
b.text(cx - 100, cy - r - 30, 200, "the 0", size=13, weight=600, color=GREY, align="center")
b.arrow(cx + r + 16, cy, 830, cy, color=INK, width=2, dash="7 7", head=13, hollow=True)
b.arrow(cx - r - 16, cy, 130, cy, color=INK, width=2, dash="7 7", head=13, hollow=True)
b.text(cx + r + 20, cy - 44, 300, "+1, the living direction from the 0", size=13, weight=600, align="left")
b.text(cx + r + 20, cy + 12, 300, "a direction on the surface and no number", size=12, color=GREY)
b.text(cx - r - 320, cy - 44, 300, "−1, the other-than of +1 through the 0", size=13, weight=600, align="right")
b.text(cx - r - 320, cy + 12, 300, "only a direction, and no minus", size=12, color=GREY, align="right")
b.text(cx - 300, cy + r + 18, 600, "no set: <i>a set is its things, and with no thing no set is</i>", size=13, align="center")
b.text(cx - 300, cy + r + 38, 600, "no parity of its own: no wire on", size=13, align="center")
b.text(cx - 300, cy + r + 58, 600, "none drawn in it and none brought to it", size=13, align="center")

# ================= 2 · a parity a wire =================
y2 = 520
b.text(60, y2, 380, "2 · a parity a wire, the 0 no wire on", size=17, weight=600)
b.text(60, y2 + 24, 380, "two wires, the first on top · a dark wire on", size=12.5, color=GREY)
tiles = [(80, (0, 0), "the 0", "no wire on"), (215, own["parities"][0], "a parity", "0 1"), (350, own["parities"][1], "a parity", "1 0")]
ty = y2 + 92
for x, st, top, under in tiles:
    b.text(x - 20, ty - 26, 104, top, size=12, weight=600, align="center")
    b.wires(x, ty, st)
    b.text(x - 20, ty + 40, 104, under, size=12, color=GREY, align="center")
ax1, ax2 = 215 + 64, 350
b.curve(ax1 + 4, ty + 2, (ax1 + ax2) / 2, ty - 34, ax2 - 4, ty + 2, color=ACCENT, width=1.8)
b.curve(ax2 - 4, ty + 32, (ax1 + ax2) / 2, ty + 66, ax1 + 4, ty + 32, color=ACCENT, width=1.8)
b.text(205, ty + 64, 230, "other-than, wire by wire", size=12, weight=600, color=ACCENT, align="center")
b.text(60, y2 + 190, 390, "<i>the two wires other-than each other and other-than the 0, no + and no −</i>", size=12.5)
b.text(60, y2 + 228, 390, "other-than-other-than is the thing again, at all four states", size=12.5)
b.text(60, y2 + 248, 390, "from a parity no single move, across or along, reaches the 0", size=12.5)
b.text(60, y2 + 268, 390, "none brought to it from a parity, executed", size=12.5, color=GREY)

# ================= 3 · the cycle =================
x3 = 480
b.text(x3, y2, 450, "3 · from the 0, along and across in turn", size=17, weight=600)
b.text(x3, y2 + 24, 450, "by other-than alone · along +1, across other-than wire by wire", size=12.5, color=GREY)
b.text(x3, y2 + 42, 450, "each state once, closing at four steps", size=12.5, color=GREY)
pos = {0: (590, y2 + 104), 1: (760, y2 + 104), 2: (760, y2 + 224), 3: (590, y2 + 224)}
names = {0: "0 · other-than-all", 1: "1 · other-than-other-than-all", 2: "2 · other-than-the-other-than", 3: "3 · all-other-than-none"}
for n, (x, y) in pos.items():
    b.wires(x, y, c.state(n))
    b.text(x - 62, y + 40, 188, names[n], size=12, weight=600 if n in (0, 1) else 400, color=INK, align="center")
    b.text(x - 62, y + 56, 188, " ".join(map(str, c.state(n))), size=11.5, color=GREY, align="center")
walk = own["walk"]
for k in range(4):
    a, z = walk[k], walk[k + 1]; (xa, ya), (xz, yz) = pos[a], pos[z]
    col = ACCENT if k % 2 == 0 else INK
    word = "along, +1" if k % 2 == 0 else "across"
    if ya == yz:      # along: the square's top or bottom
        x0, x1 = (xa + 64 + 12, xz - 12) if xz > xa else (xa - 12, xz + 64 + 12)
        b.arrow(x0, ya + 17, x1, ya + 17, color=col, width=2, head=11)
        b.text(min(x0, x1), ya - 6, abs(x1 - x0), word, size=12, weight=600, color=col, align="center")
    else:             # across: the square's outer sides
        right = xa > 650
        xx = xa + 64 + 70 if right else xa - 70
        y0, y1 = (ya + 8, yz + 26) if yz > ya else (ya + 26, yz + 8)
        b.arrow(xx, y0, xx, y1, color=col, width=2, head=11)
        b.text(xx + 8 if right else xx - 70, (y0 + y1) / 2 - 9, 62, word, size=12, weight=600, color=col, align="left" if right else "right")
b.text(x3, y2 + 314, 460, "1 is the first other-than of the 0, one wire on:", size=12.5)
b.text(x3, y2 + 332, 460, "a me-now-parity, other-than its own 0.", size=12.5)
b.text(x3, y2 + 352, 460, "3 across is the 0 again, no wire on: none drawn in it.", size=12.5)

# ================= the sentences read word for word =================
xr, yr = 985, 196
b.text(xr, yr, 485, "the sentences read word for word, each at its place", size=15, weight=600)
items = [
    ("There is no-thing existing.", "the origin sentence · The Prime and Other-than Numbers' gathering file, the module of the one chain"),
    ("No-thing is the origin of each me-now-parity and the beginning of each co-intelligencing other-than and other-than-other-than",
     "the same module"),
    ("a between of two changing directions with no changing yet", "the module of the 0 and the parities"),
    ("A parity is other-than the 0, and the 0 has no parity of its own.", "the same module"),
    ("+1 and −1 are directions and no locations", "the same module"),
    ("3 is 1 1, across 0 0, along 0 1, across 1 0, along 1 1", "the explaining of 0, 1, 2 and 3 by other-than alone"),
    ("a 0 no wire on and a parity a wire, the two wires other-than each other and other-than the 0, no + and no −",
     "Exhibit TWENTY-NINE Natural Illustrating's gathering file, the head of the module of the drawings waiting"),
]
y = yr + 32
for q, place in items:
    nlines = 1 + len(q) // 68
    b.text(xr, y, 485, "<i>" + q + "</i>", size=13, lh=18); y += 18 * nlines + 2
    b.text(xr, y, 485, place, size=11.5, color=GREY, lh=16); y += 16 * (1 + len(place) // 80) + 10
b.text(xr, y + 4, 485, f"executed now: {len(lines)} lines, {n_found} found word for word and {n_is} is, none is-not", size=12.5, weight=600)
y += 40
b.text(xr, y, 485, "the drawing waiting, each part at its panel", size=15, weight=600); y += 28
for part, at in [("the 0, a between of two changing directions with no changing yet", "1"),
                 ("no set and no parity of its own", "1 and 2"),
                 ("none drawn in it and none brought to it", "1, 2 and 3"),
                 ("a me-now-parity opening from it", "3"),
                 ("a co-intelligencing, other-than and other-than-other-than, opening from it", "2 and 3")]:
    b.circle(xr + 6, y + 9, 5, stroke=INK, width=1.8)
    b.text(xr + 20, y, 395, part, size=12.5, lh=18)
    b.text(xr + 415, y, 70, at, size=12.5, color=GREY, align="right", lh=18); y += 22 + (18 if len(part) * 6.1 > 395 else 0)

# ================= its title, its subtitle and its lines =================
b.text(0, 930, W, "Prior Existings", size=32, weight=600, align="center", lh=44)
b.text(0, 976, W, "The 0, a Between of Two Changing Directions with No Changing Yet", size=21, weight=600, color=ACCENT, align="center", lh=30)
b.text(0, 1016, W, "<i>There is no-thing existing.</i> The 0 is a between of two changing directions with no changing yet, no set and no parity of its own.<br>"
       "A parity is a wire on and the 0 no wire on; the two wires are other-than each other, and from a parity no move reaches the 0.<br>"
       "From the 0 by other-than alone, along and across in turn, a me-now-parity and a co-intelligencing open, each state once.",
       size=17, color=GREY, align="center", lh=27)

ARIA = ("A ring with no thing inside it and two dashed arrows going out from it to the two sides. Three pairs of bars, the first with no bar filled. "
        "Four pairs of bars at the corners of a square joined by four arrows. A list of sentences with their places.")
SESSION = os.path.join(HERE, "..")
finish(b, "Prior Existings", ARIA, os.path.join(SESSION, "artboards", "prior_existings.html"),
       os.path.join(SESSION, "illustrations", "prior_existings_the_0_a_between_of_two_changing_directions_with_no_changing_yet.png"), ROOT)
