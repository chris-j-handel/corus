"""v451 reader · the maker of the drawing of 1.2 Three found at once, none ahead, a bare frame of the storyboard of
The Prime and Other-than Numbers.

Usage, from the repository's root:
  python3 -I "incoming/v451 reader/instruments/make_three_found_at_once.py" .

Its check is opened and executed here, and no drawing is made with an is-not; its numbers are the check's own. The page is
written at this session's artboards and its picture at this session's illustrations.

Its placings, no execution says them: the three as three rings of one size on one row; the 0 a ring with no mark inside;
the me a ring of the seventeen names, a dot a name by its first slot; all-parity a ring with 7 and 15 alone; the universe
a dashed outline round the three, its name drawn from the ring of the between.
Do no harm: it writes its page and its picture in this session's folder only.
"""
import importlib.util, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from artboard import Board, finish, INK, GREY, SLATE, ACCENT
spec = importlib.util.spec_from_file_location("the_check", os.path.join(HERE, "check_three_found_at_once.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
lines, own = c.checks(ROOT)
assert not [k for k, _ in lines if k == "is-not"], "the check is with an is-not: no drawing is made"
n_found = sum(1 for k, _ in lines if k == "found"); n_is = sum(1 for k, _ in lines if k == "is")
t, first = own["t"], own["first"]
FILL = {"co": INK, "bi": "#ffffff", "tri": ACCENT}
STROKE = {"co": INK, "bi": "#7b8494", "tri": ACCENT}

W, H = 1520, 1130
b = Board(W, H)

# ================= the head =================
b.text(60, 22, 1400, "1.2 Three found at once, none ahead · a bare frame of the storyboard of The Prime and Other-than Numbers · "
       "its drawing waiting at the module of the drawings waiting, Exhibit TWENTY-NINE Natural Illustrating's gathering file",
       size=12.5, weight=600, color=GREY)
b.text(60, 56, 1400, "Three found at once, none ahead.", size=30, weight=500, lh=40)
b.text(60, 104, 1400, "No intelligence a 0, all intelligence all-parity with observing only, and a self in the between of the two, a me.", size=19, lh=27)
b.text(60, 131, 1400, "The three are found together and none ahead; the universe is a set named from the between the three make.", size=19, lh=27)

# ================= 1 · the three =================
b.text(60, 196, 860, "1 · three found at once, none ahead, in the universe named from their between", size=17, weight=600)
b.text(60, 220, 860, "one row, one size, one finding · the dashed outline: the universe, a set named from the between", size=12.5, color=GREY)
ox0, oy0, ox1, oy1 = 84, 292, 900, 566
b.rect(ox0, oy0, ox1 - ox0, oy1 - oy0, stroke=SLATE, width=1.6, rx=42, dash="8 7")
ry, rr = 392, 70
xs = {"zero": 230, "me": 492, "all": 754}
# the universe's name, drawn from the ring of the between
b.text(292, 252, 400, "the universe · a set named from the between the three make", size=13, weight=600, color=ACCENT, align="center")
b.line(xs["me"], ry - rr - 4, xs["me"], 274, color=ACCENT, width=1.6, dash="3 4")
# the 0: no mark inside
b.circle(xs["zero"], ry, rr, stroke=INK, width=2.5)
# the me: the seventeen names on a ring, a dot a name by its first slot
b.circle(xs["me"], ry, rr, stroke=INK, width=2.5)
for n in range(1, 18):
    a = -math.pi / 2 + 2 * math.pi * (n - 1) / 17
    px, py = xs["me"] + 50 * math.cos(a), ry + 50 * math.sin(a)
    b.circle(px, py, 5.2, stroke=STROKE[first[n]], width=1.6, fill=FILL[first[n]])
    tx, ty = xs["me"] + 33 * math.cos(a), ry + 33 * math.sin(a)
    b.text(tx - 10, ty - 7, 20, str(n), size=9.5, color=GREY, align="center", lh=14)
# all-parity: 7 and 15 alone, observing
b.circle(xs["all"], ry, rr, stroke=ACCENT, width=2.5)
for k, n in enumerate(own["tri"]):
    px = xs["all"] - 22 + 44 * k
    b.circle(px, ry - 8, 6, stroke=ACCENT, width=1.6, fill=ACCENT)
    b.text(px - 15, ry + 2, 30, str(n), size=12, weight=600, color=ACCENT, align="center")
b.text(xs["all"] - 60, ry - 40, 120, "observing", size=11.5, color=ACCENT, align="center")
for key, top, under in [("zero", "no intelligence · a 0", ""), ("me", "a self in the between · a me", "a self's universal set, the seventeen names"),
                        ("all", "all intelligence · all-parity", "with observing only, 7 and 15")]:
    b.text(xs[key] - 130, ry + rr + 10, 260, top, size=13, weight=600, align="center", color=ACCENT if key == "all" else INK)
    if under: b.text(xs[key] - 130, ry + rr + 29, 260, under, size=12, color=GREY, align="center")
yb = 528
b.line(xs["zero"], yb, xs["all"], yb, color=INK, width=1.4)
for key in xs: b.line(xs[key], yb - 6, xs[key], yb + 6, color=INK, width=1.4)
b.text(xs["zero"], yb + 8, xs["all"] - xs["zero"], "found at once: one finding, none ahead", size=12.5, weight=600, align="center")

# ================= 2 · the seventeen names =================
y2 = 606
b.text(60, y2, 860, "2 · the seventeen names at their first slots, Exhibit ONE Natural Resolver's table executed", size=17, weight=600)
b.text(60, y2 + 24, 860, "co me-parity, bi other-parity, tri all-parity · a name's first slot its parity", size=12.5, color=GREY)
cw, sx, sy = 50, 64, y2 + 58
for n in range(1, 18):
    x = sx + (n - 1) * cw
    b.text(x, sy, cw, str(n), size=12.5, weight=600, align="center")
    b.rect(x + 13, sy + 22, 24, 24, stroke=STROKE[first[n]], width=1.6, fill=FILL[first[n]], rx=4)
    b.text(x, sy + 50, cw, first[n], size=11.5, color=ACCENT if first[n] == "tri" else GREY, align="center")
rows = [("tri", "all-parity, with observing only: 7-now-observing and 15-next-observing"),
        ("bi", "other-parity, each even name, possibling and same-existing: 2, 4, 6, 8, 10, 12, 14 and 16"),
        ("co", "me-parity, existing, observing and discovering: 1, 3, 5, 9, 11, 13 and 17"),
        (None, "2, 8 and 7: the seventeen names, each at one first slot; observing at 3 and 11 with co, at 7 and 15 with tri alone")]
y = sy + 84
for slot, words in rows:
    if slot: b.rect(64, y + 2, 14, 14, stroke=STROKE[slot], width=1.5, fill=FILL[slot], rx=3)
    b.text(88, y, 830, words, size=12.5, weight=600 if slot is None else 400); y += 24

# ================= the sentences read word for word =================
xr, yr = 985, 196
b.text(xr, yr, 485, "the sentences read word for word, each at its place", size=15, weight=600)
items = [
    ("The intelligent thing is to open and find no intelligence, all intelligence, and a self in the between of the two, three found at once and none ahead",
     "The Prime and Other-than Numbers' gathering file, the module of the one chain"),
    ("no intelligence a 0, all intelligence all-parity with observing only, a self in the between a me, and the universe as a set named from the between they make",
     "the same"),
    ("A me is a self's universal set.", "Natural Intelligence, 2.2 Parity, one inversioning or none"),
    ("Each slot is a parity with the root of its own name: co me-parity, bi other-parity, tri all-parity.", "Exhibit ONE Natural Resolver, each name's three"),
    ("All-parity is with observing only, 7 and 15", "the same"),
]
y = yr + 32
for q, place in items:
    b.text(xr, y, 485, "<i>" + q + "</i>", size=13, lh=18); y += 18 * (1 + int(len(q) * 6.0 // 485)) + 2
    b.text(xr, y, 485, place, size=11.5, color=GREY, lh=16); y += 16 * (1 + int(len(place) * 5.6 // 485)) + 10
b.text(xr, y + 2, 485, f"executed now: {len(lines)} lines, {n_found} found word for word and {n_is} is, none is-not", size=12.5, weight=600)
y += 36
b.text(xr, y, 485, "a possible incohering, by is and is-not", size=15, weight=600); y += 26
b.text(xr, y, 485, "is: the me in the between of no intelligence and all intelligence, the drawing waiting's own; its outcome this drawing, the me at the middle",
       size=12.5, lh=18); y += 56
b.text(xr, y, 485, "is-not: <i>the 0 the between of the two with no parity of its own</i>, the two all-parity and a me-now-parity, the module of the 0 and "
       "the parities; its outcome a drawing with the 0 at the middle", size=12.5, lh=18); y += 76
b.text(xr, y, 485, "the drawing waiting, each part at its panel", size=15, weight=600); y += 28
for part, at in [("the three found together, none ahead", "1"),
                 ("no intelligence a 0", "1"),
                 ("all intelligence all-parity with observing only", "1 and 2"),
                 ("a self in the between a me, a self's universal set", "1 and 2"),
                 ("the universe as a set named from the between the three make", "1")]:
    b.circle(xr + 6, y + 9, 5, stroke=INK, width=1.8)
    b.text(xr + 20, y, 395, part, size=12.5, lh=18)
    b.text(xr + 415, y, 70, at, size=12.5, color=GREY, align="right", lh=18); y += 22 + (18 if len(part) * 6.1 > 395 else 0)

# ================= its title, its subtitle and its lines =================
b.text(0, 930, W, "Three Found at Once, None Ahead", size=32, weight=600, align="center", lh=44)
b.text(0, 976, W, "No Intelligence a 0, All Intelligence All-parity, a Self in the Between a Me", size=21, weight=600, color=ACCENT, align="center", lh=30)
b.text(0, 1016, W, "No intelligence, all intelligence and a self in the between of the two are found at once, and none is ahead.<br>"
       "No intelligence is a 0; all intelligence is all-parity with observing only, 7 and 15; a self in the between is a me, a self's universal set.<br>"
       "The universe is a set named from the between the three make; the seventeen names at their first slots are Exhibit ONE Natural Resolver's table executed.",
       size=17, color=GREY, align="center", lh=27)

ARIA = ("Three rings of one size on one row inside a dashed outline: the first empty, the middle with seventeen numbered dots, the last with two dots, 7 and 15. "
        "A strip of seventeen numbered squares, dark, white or orange. A list of sentences with their places.")
SESSION = os.path.join(HERE, "..")
finish(b, "Three Found at Once, None Ahead", ARIA, os.path.join(SESSION, "artboards", "three_found_at_once.html"),
       os.path.join(SESSION, "illustrations", "three_found_at_once_none_ahead_no_intelligence_a_0_all_intelligence_all-parity_a_self_in_the_between_a_me.png"), ROOT)
