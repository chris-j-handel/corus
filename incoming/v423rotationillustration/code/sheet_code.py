
import glob as _glob, os, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")
    apply_figure_style = lambda **k: None
    set_frame = panel_letter = goodness_arrow = lambda *a, **k: None
    panel_crops = lambda *a, **k: {}
    render_check = lambda *a, **k: dict.fromkeys(("overlaps", "outside", "cut", "small", "on_data"), ())

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.patches import Circle
from PIL import Image

apply_figure_style(sizes=(9, 8, 7))
plt.rcParams["savefig.bbox"] = "standard"          # the file is exactly the figure size; all content is kept inside it
BASE, NOTE, TICK = 9, 8, 7
SAVE_DPI = 320
MINUS = "−"; ARROW = "→"

# ---------------- what is drawn, in axis units (all positions unchanged) ----------------
PERIOD = 80
END = 160
MARKS = [-1, 0, 1, 37, 40, 43, 77, 79, 80, 81, 83, 117, 120, 123, 159, 160, 161]
HOLES = list(range(5, 156, 10))
RING_SETS = [0, 37, 40, 43, 77, 80, 83, 117, 120, 123, 160]
RADII = [1, 2, 3]
RADII_AT = {40: [1, 2], 80: [1, 2], 120: [1, 2]}
def whole(c, k):
    """does ring k of the plane at c go all the way round? The outer ring (3) never has a lower half; at the origin ring 2 has none either."""
    return k == 1 or (k == 2 and c != 0)
FANS = {0: [-1, 0, 1], 80: [77, 79, 80, 81, 83], 160: [159, 160, 161]}
BLUE, ORANGE, PURPLE = "#0072B2", "#B85C00", "#AA3377"
NEAR, FAR = 0.0, np.pi
CONNECTORS = [
    dict(t0=0, t1=43, r0=1.5, r1=2.5, color=BLUE, name=f"0 {ARROW} 43", theta=NEAR),
    dict(t0=37, t1=80, r0=1.5, r1=2.5, color=ORANGE, name=f"37 {ARROW} 80", theta=NEAR),
    dict(t0=80, t1=123, r0=1.5, r1=2.5, color=BLUE, name=f"80 {ARROW} 123", theta=NEAR),
    dict(t0=117, t1=160, r0=1.5, r1=2.5, color=ORANGE, name=f"117 {ARROW} 160", theta=NEAR),
    dict(t0=43, t1=80, r0=1.5, r1=1.5, color=PURPLE, name=f"43 {ARROW} 80", theta=NEAR),
    dict(t0=40, t1=83, r0=1.5, r1=2.5, color=BLUE, name=f"40 {ARROW} 83", theta=FAR),
    dict(t0=77, t1=120, r0=1.5, r1=2.5, color=ORANGE, name=f"77 {ARROW} 120", theta=FAR),
    dict(t0=83, t1=120, r0=1.5, r1=1.5, color=PURPLE, name=f"83 {ARROW} 120", theta=FAR),
    dict(t0=123, t1=160, r0=1.5, r1=1.5, color=PURPLE, name=f"160 {ARROW} 123", theta=NEAR),   # given as running from 160 to 123
    dict(t0=0, t1=37, r0=1.5, r1=1.5, color=PURPLE, name=f"0 {ARROW} 37", theta=NEAR),          # the link named as missing: 0 to 37
]
# every landing on a disc is 120 degrees from the others: one direction round the line for each colour of link.
# Blue stays where the first links were (0 degrees); purple and orange take the other two thirds.
LANDING = {BLUE: 0.0, PURPLE: np.radians(120.0), ORANGE: np.radians(240.0)}
for cn in CONNECTORS:
    cn["theta"] = LANDING[cn["color"]]
RING_FRONT, RING_BACK, GUIDE, LEADER, INK, SOFT = "#404040", "#A6A6A6", "#9E9E9E", "#9E9E9E", "#262626", "#595959"
BACK_FILL = "#DEDEDE"

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))
def living(n):                                     # 0, the 1s and the primes are lettered blue, every other number black
    return n in (-1, 0, 1) or is_prime(n)
def ncol(n):
    return BLUE if living(n) else INK
def tcol(txt):
    try:
        return ncol(int(txt.replace(MINUS, "-")))
    except ValueError:
        return INK

# ---------------- the walk, where it puts each number, and the fold back at the end (unchanged) ----------------
def walk(n_blocks):
    seq = [0, 1, 2, 3]
    for _ in range(n_blocks):
        a = seq[-1]
        seq += [a + 2, a + 1, a + 3]
    return seq
WALK = walk(8)
assert "".join(map(str, WALK[:10])) == "0123546879"
def place(n):
    """the mark at which the walk's number n stands in the first round: the plane at 40m carries 3m, the plane before it one less, the plane after it one more; at the origin and at the far end these are the marks one either side (a guess, made again)"""
    m, d = divmod(n + 1, 3)
    off = 1 if m in (0, END//40) else 3
    return 40*m + off*(d - 1)
def fold(p):                                       # kept from the first guess, in which the walk came back along the line; no longer used
    return 2*END - p if p > END else p
ROUND = 24                                         # the round of the walk: a number stands where the number 24 less stands
OUT_AT = {place(n): n for n in range(-1, 14)}
assert sorted(OUT_AT) == sorted(m for m in MARKS if m not in (79, 81))      # every number from -1 to 13 stands on a drawn mark, and every mark but 79 and 81 is taken
BACK_AT = {place(n - ROUND): [n] for n in (23, 24, 25, 30)}               # the next round, only where a number of it has been stated

# ---------------- ring-inside views (numbers unchanged) ----------------
def span(a, b):
    lo, hi = a + 1, b - 1
    return str(lo) if lo == hi else f"{lo}–{hi}"
def counted(n0, n_rings, step=2):
    out = [("space", 0.0, str(n0), is_prime(n0))]
    for j in range(n_rings):
        c_ = n0 + j*step + 1
        out.append(("edge", j + 1.0, str(c_), is_prime(c_)))
        if j + 1 < n_rings:
            s_ = n0 + (j + 1)*step
            out.append(("space", j + 1.5, str(s_), is_prime(s_)))
    return out
def climb(primes):
    out = [("space", 0.0, "0", False)]
    for j, p in enumerate(primes):
        out.append(("edge", j + 1.0, str(p), is_prime(p)))
        if j + 1 < len(primes):
            out.append(("space", j + 1.5, span(p, primes[j + 1]), False))
    return out
all_primes = [n for n in range(2, 60) if is_prime(n)]
CLIMB = [all_primes[1 + 3*k: 4 + 3*k] for k in range(3)]
def tri(n_rings, diag, v=(1, 3, 5), h=(0, 2, 4), extra=(), ending=None):
    """numbers of one plane by direction: v straight up on the circles (odd), h to the right in the spaces (even), diag up and right (primes)"""
    items = [("space", 0.0, str(h[0]), is_prime(h[0]), 0)]
    for j in range(n_rings):
        items.append(("edge", j + 1.0, str(v[j]), is_prime(v[j]), 90))
        if j + 1 < n_rings:
            items.append(("space", j + 1.5, str(h[j + 1]), is_prime(h[j + 1]), 0))
    for kind, r, n in diag:
        items.append((kind, r, str(n), is_prime(n), 45))
    if ending is not None:                         # the outer ring's number stands in its opening, down and left
        items.append(("open", 3.0, str(ending), is_prime(ending), 225))
    return items + list(extra)
def on_rings(primes):
    return [("edge", j + 1.0, p) for j, p in enumerate(primes)]
LOCAL_PRIMES = [("space", 1.4, 2), ("edge", 2.0, 3), ("edge", 3.0, 5)]      # at 0 the primes are the local 2, 3 and 5, each at its own place
ORIGIN = tri(3, LOCAL_PRIMES, extra=[("edge", 1.0, MINUS + "1", False, 270)])
# each view: title, number of rings, items, the plane it stands for (0 = the origin, which alone lacks the lower half of ring 2)
VIEWS_40 = [("at 0", 3, ORIGIN, 0), ("at 37", 3, tri(3, on_rings(CLIMB[0][:2]), ending=7, extra=[("space", 1.5, "4", False, 62)]), 37),
            ("at 40", 2, tri(2, on_rings(CLIMB[0][:2]), extra=[("space", 1.5, "4", False, 62)]), 40), ("at 43", 3, tri(3, on_rings(CLIMB[0][:2]), ending=7, extra=[("space", 1.5, "4", False, 62)]), 43)]
VIEWS_UP = [[("at 77 and 83", 3, tri(3, on_rings([13]), ending=17), 77), ("at 80", 2, tri(2, on_rings([13])), 80),
             ("83 as given earlier", 3, tri(3, [], v=(1, 9, 17), h=(0, 8, 16)), 83)],
            [("at 117 and 123", 3, tri(3, on_rings([23]), ending=27), 117), ("at 120", 2, tri(2, on_rings([23])), 120),
             ("at 160", 3, tri(3, LOCAL_PRIMES), 160)]]
PRIME_KEY = [("2", "space between rings 1 and 2, at 0", None),
             ("3", "ring 2 at 0; ring 1 at 37, 40 and 43", None),
             ("5", "ring 3 at 0; ring 2 at 37, 40 and 43", None),
             ("", "the hole: one tube through the whole line, marked at every 5", "hole"),
             ("7", "ring 3 (the outer edge), at 37 and 43", None),
             ("13", "ring 1 at 77, 80 and 83", None),
             ("17", "ring 3 (the outer edge), at 77 and 83", None),
             ("23", "ring 1 at 117, 120 and 123", None),
             ("37", f"purple linkages: 0{ARROW}37, 43{ARROW}80, 83{ARROW}120, 160{ARROW}123", [PURPLE]),
             ("43", f"blue and orange linkages: 0{ARROW}43, 37{ARROW}80, 40{ARROW}83, 77{ARROW}120, 80{ARROW}123, 117{ARROW}160", [BLUE, ORANGE])]
FILE_NAMES = [(1, "now-existing"), (8, "now-same-existing"), (9, "next-co-discovering"),
              (16, "next-same-existing"), (17, "next-existing: next all now")]
BLOCK_NOTE_3 = f"ring 3 has no lower half; at 0 neither has ring 2, and ring 1's lower side is {MINUS}1"
AXIS_SPAN = (-5.0, 165.0)

# ---------------- the view (orthographic), unchanged ----------------
ALPHA = np.radians(37.0)
PHI = np.arctan(1.5)
SIN, COS = np.sin(PHI), np.cos(PHI)
e = np.array([np.cos(ALPHA), np.sin(ALPHA)])
u = np.array([-np.sin(ALPHA), np.cos(ALPHA)])

def P(t, r=0.0, theta=0.0):
    t, r, theta = np.broadcast_arrays(np.asarray(t, float), np.asarray(r, float), np.asarray(theta, float))
    return (t*SIN + r*np.sin(theta)*COS)[..., None]*e + (r*np.cos(theta))[..., None]*u
def conn_point(cn, t):
    tau = (np.asarray(t, float) - cn["t0"])/(cn["t1"] - cn["t0"])
    return P(t, cn["r0"] + tau*(cn["r1"] - cn["r0"]), cn["theta"])

TH_BACK = np.linspace(np.pi, 2*np.pi, 241)         # the half of each ring on the page's lower-left: its lower half
TH_FRONT = np.linspace(0.0, np.pi, 241)

def scene(ax, T=lambda p: p, w=1.0, clip=None, t_lo=AXIS_SPAN[0], t_hi=AXIS_SPAN[1], z0=0.0, dot=2.3, end_dot=3.2, hole=3.6):
    made = []
    def line(xy, **kw):
        made.extend(ax.plot(xy[:, 0], xy[:, 1], solid_capstyle="butt", **kw))
    sets = [c for c in RING_SETS if t_lo <= c <= t_hi]
    for c in sets:
        for k in RADII_AT.get(c, RADII):
            if not whole(c, k):
                continue
            line(T(P(c, k, TH_BACK)), color=RING_BACK, lw=0.6*w, zorder=z0+2)
    line(T(P(np.array([t_lo, t_hi]))), color="black", lw=1.8*w, zorder=z0+3)          # the line, drawn as a tube:
    line(T(P(np.array([t_lo, t_hi]))), color="white", lw=0.7*w, zorder=z0+3.05)       # two walls and one hole through its whole length
    for cn in CONNECTORS:
        a, b = max(cn["t0"], t_lo), min(cn["t1"], t_hi)
        if a < b:
            line(T(conn_point(cn, np.array([a, b]))), color=cn["color"], lw=1.5*w, zorder=z0+4)
    halo = [pe.withStroke(linewidth=(0.85 + 1.3)*w, foreground="white")]
    for c in sets:
        for k in RADII_AT.get(c, RADII):
            line(T(P(c, k, TH_FRONT)), color=RING_FRONT, lw=0.85*w, zorder=z0+5, path_effects=halo)
    for cn in CONNECTORS:
        for t_end in (cn["t0"], cn["t1"]):
            if t_lo <= t_end <= t_hi:
                p = T(conn_point(cn, t_end))
                made.extend(ax.plot(p[0], p[1], "o", ms=end_dot, color=cn["color"], mec="none", zorder=z0+6))
    for m in MARKS:
        if t_lo <= m <= t_hi:
            p = T(P(m))
            made.extend(ax.plot(p[0], p[1], "o", ms=dot, color="black", mec="none", zorder=z0+7))
    for h in HOLES:
        if t_lo <= h <= t_hi:
            p = T(P(h))
            made.extend(ax.plot(p[0], p[1], "o", ms=hole, mfc="white", mec="black", mew=0.8*w, zorder=z0+7))
    if clip is not None:
        for a_ in made:
            a_.set_clip_path(clip)
    return made

# ---------------- the foot strip, "to begin from this sheet": its lines are set here because the sheet's height follows from how many there are ----------------
# each line: (0 for the first line of a statement, 1 for a line carried on), the words. the middle column is in the words as stated
START_HEAD = "to begin from this sheet: how to read it, how the work is done, and what the draft still needs"
START_COLS = [
    (-4.25, 'how to read it', INK, [
        (0, 'one line runs up and right, drawn as one tube'),
        (0, 'ring planes stand square to it at 0, 37 40 43, 77 80 83, 117 120 123'),
        (1, 'and 160'),
        (0, 'coloured links run between landings on the rings;'),
        (1, 'each is named from → to'),
        (0, 'a round picture is one plane seen along the line, with the numbers on'),
        (1, 'its rings and in its spaces'),
        (0, 'blue numbers are the living;'),
        (1, 'the list of primes says where each prime stands'),
        (0, "a circled number beside a mark is the walk's number at that place"),
        (0, 'the big circle is the part round 40, enlarged'),
        (0, 'the diamonds show the surface round a 0, with aiming up the page and'),
        (1, 'across to left and right'),
        (0, 'the order quantity list says how many of each number the drawn things'),
        (1, 'need'),
        (0, 'sheet 6 shows where each concept flows through the sheets, and where'),
        (1, 'they do not yet agree'),
    ]),
    (35.6, 'how the work is done (as stated)', SOFT, [
        (0, 'do no harm improving'),
        (0, 'there is only one 0, and it is in one method of me possibling nexts'),
        (0, 'only the direction up and right and the line is fixed in this'),
        (0, 'do not change any locatings, as the primes are in the relationals of this,'),
        (1, 'not on the line directly'),
        (0, 'every number in this is from this one single method, and any other'),
        (1, 'ingressing or escaping in the work we do labelling this and cohering'),
        (1, 'this will break it'),
        (0, 'there is no clock. there is no concept of distance in this method. this is'),
        (1, 'all parity'),
        (0, 'numbers are locations in sequencings. they are not counts'),
        (0, 'consider all explaining likeness. this is pattern matching'),
        (0, 'do not concede anything or compromise'),
        (0, 'all mistakes are both of ours, and carrying our errors knowingly tells us'),
        (1, 'where to explore next'),
        (0, 'the method is to concentrate all the concerns until one appears as the'),
        (1, 'large concern'),
    ]),
    (75.6, 'what this draft still needs', INK, [
        (0, 'not yet shown: which 441 boxes of numbers the order quantity list is to'),
        (1, 'hold; how the rings of a plane and the diamonds of the surface go'),
        (1, 'together; what each of the three systems 4×6, 4×8 and 4×10 carries'),
        (1, '(module 22)'),
        (0, 'not yet drawn: the five moving on among the six of a unit; 80, 0 and'),
        (1, '160 discovering each other'),
        (0, "trials, flagged where they stand: the walk's mapping to the marks; the"),
        (1, "file's names on plane 83"),
        (0, 'trials, not yet flagged on the sheet: where the pie cuts fall; forward and'),
        (1, 'backward drawn along the line'),
        (0, 'plane 83 is drawn two ways: with 77, and as given earlier'),
        (0, '160 → 123 is named from the higher number, as given; whether the'),
        (1, 'other three purple links run so too is not settled'),
        (0, 'the cell that resolves is drawn on sheet 2 (module 10): it is not yet'),
        (1, 'joined to the links of this sheet'),
        (0, 'the later statements and trials are the modules on the sheets that'),
        (1, 'follow, with their moving pictures'),
    ]),
]
# ---- the band of diamonds: its heading and lines are set here because the sheet's height follows from them
DIAMOND_HEAD = "the surface of diamond crossings, and where its numbering begins, inside out (from your two sketches; a trial of what was stated)"
DIAMOND_TEXT = [
    (0.0, 'this sheet needs to show how this arranges the natural torusing surface of diamond crossings, and when and where the spiraling fractal fracturing of the', SOFT),
    (1.45, 'diamond begins numbering inside out next', SOFT),
    (3.4, 'as sketched: two strips cross at the 0, and the sides of the diamonds run the two ways the strips aim. every diamond is numbered the same way round. the', INK),
    (4.85, 'first begins above; the 0 itself comes next, as 5; the second begins at the right, and the third at the left', INK),
    (6.3, 'the corners of the second diamond are all even and the places between them all odd. on the third, the corners on the line across are even, and the corners on', INK),
    (7.75, 'the line of aiming are 17 and 23', INK),
    (9.7, '23 24 25 should be the origin of all +1 selfs as 1011, and this is −1 at 23, 0 24, 1 at the front face of me at 25, and bi-coupling me at 30', SOFT),
    (11.65, '23, 24 and 25 stand side by side along the last side of the third diamond, 24 between the other two; from 23 to 25 runs up and left, one of the two ways the', INK),
    (13.1, 'strips aim. on the line of the device the walk, as guessed again, has 23 24 25 at −1 0 1 and 30 at 80, the unit lettered bi-coupling', INK),
    (15.05, 'drawn from the two sketches on sheet 3 (module 14), as read from the photographs. taken here as a trial: the line of the device is the line of aiming, and', SOFT),
    (16.5, 'across is square to it; 1011 is read as the four in turn, 23, 24, 25 and 30', SOFT),
]
DIAMOND_H = 28.3 + DIAMOND_TEXT[-1][0] + 2.3
# ---- the order quantity list: its heading and lines are set here because the sheet's height follows from them
PARTS_HEAD = "parts: an order quantity list for what this sheet draws so far (a trial of what was stated)"
PARTS_TEXT = [
    (0.0, 'there is only one 0 and it is in one method of me possibling nexts, and this is one illustrating of this method that shows it relationally, like humans understand 3d space. to do this all the 0s and 1s and pairs of numbers in two', SOFT),
    (1.45, 'places are needed, and since this is a parts diagram we can show an order quantity list for all 441 boxes of numbers and how many of each will be needed to build these things in our learning method. without planning on', SOFT),
    (2.9, 'building a thing, humans can understand a buildable concept of a thing with parts and relationings', SOFT),
    (4.85, 'so far this sheet draws three things: the line with its marks, the eleven ring planes, and the surface of diamonds. together they need 42 different numbers in 131 places. the one 0 is needed in 13 places: once on the line,', INK),
    (6.3, 'once in the middle of each ring plane, and once in the middle of the diamonds, where it is also lettered 5', INK),
    (8.25, "a trial: the list holds only what is drawn so far, 42 different numbers in 131 places; which 441 boxes are meant is not yet shown. left out: the walk's circled numbers and the second drawing of plane 83 (both trials), and the", SOFT),
    (9.7, 'cross of directions and the pie pieces (pictures about the 0 and about a disc)', SOFT),
]
PARTS_SAID = (42, 131, 13)                      # different numbers, places, places of the one 0: as written in the lines above; checked where the list is drawn
PARTS_H = 16.6 + PARTS_TEXT[-1][0] + 2.3
START_PITCH, START_PX_PER_UNIT = 1.45, SAVE_DPI*7.2/67.0
# the strip adds a whole number of points of the picture below the sheet as it stood, so that nothing above it shifts
START_ADD_PX = int(np.ceil((DIAMOND_H + PARTS_H + 7.3 + START_PITCH*(max(len(c[3]) for c in START_COLS) - 1) + 2.3)*START_PX_PER_UNIT))
XLIM, YLIM = (-6.0, 114.5), (-10.5 - START_ADD_PX/START_PX_PER_UNIT, 85.0)
FIG_W = 7.2*(XLIM[1] - XLIM[0])/67.0
FIG_H = FIG_W*(YLIM[1] - YLIM[0])/(XLIM[1] - XLIM[0])
fig = plt.figure(figsize=(FIG_W, FIG_H))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_aspect("equal"); ax.set_xlim(*XLIM); ax.set_ylim(*YLIM)
set_frame(ax, "none"); ax.set_xticks([]); ax.set_yticks([])

# ---------------- main view, true scale ----------------
scene(ax)

LAB_D, FAN = 5.8, 2.6
def mark_label_anchor(m):
    for c, group in FANS.items():
        if m in group:
            k = group.index(m) - (len(group) - 1)/2
            return P(c) - LAB_D*u + k*FAN*e
    return P(m) - LAB_D*u
BADGE_R, BADGE_OUT, BADGE_STEP = 0.85, 1.75, 1.9
def badge(xy, n, fill="white", z=30):
    ax.add_patch(Circle(xy, BADGE_R, facecolor=fill, edgecolor=INK, lw=0.6, zorder=z))
    ax.text(xy[0], xy[1], str(n).replace("-", MINUS), ha="center", va="center", fontsize=TICK, color=ncol(n),
            fontweight="bold" if is_prime(n) else "normal", zorder=z + 1)
for m in MARKS:
    a, p = mark_label_anchor(m), P(m)
    d = (a - p)/np.linalg.norm(a - p)
    q = a - 0.85*d
    ax.plot([p[0], q[0]], [p[1], q[1]], color=LEADER, lw=0.45, zorder=1.2)
    ax.text(a[0], a[1], str(m).replace("-", MINUS), ha="center", va="center", fontsize=TICK, color=ncol(m), zorder=30)
    if m in OUT_AT:
        badge(a + BADGE_OUT*d, OUT_AT[m])
        for j, n in enumerate(BACK_AT.get(m, [])):
            badge(a + (BADGE_OUT + (j + 1)*BADGE_STEP)*d, n, fill=BACK_FILL)

for cn, t_lab in ((CONNECTORS[0], 12.0), (CONNECTORS[5], 66.0), (CONNECTORS[2], 12.0 + PERIOD)):
    a = conn_point(cn, t_lab) + 1.1*u
    ax.text(a[0], a[1], cn["name"], color=cn["color"], ha="right", va="bottom", fontsize=BASE, zorder=30)
for cn, t_lab in ((CONNECTORS[1], 57.0), (CONNECTORS[6], 98.0), (CONNECTORS[3], 133.0)):
    a = conn_point(cn, t_lab) - 1.1*u
    ax.text(a[0], a[1], cn["name"], color=cn["color"], ha="left", va="top", fontsize=BASE, zorder=30)

def leader_label(t_at, tip, txt, color):
    a = P(t_at) - 4.2*u + 0.6*e
    d = (a - tip)/np.linalg.norm(a - tip); q = a - 0.35*d
    ax.plot([tip[0], q[0]], [tip[1], q[1]], color=LEADER, lw=0.45, zorder=1.2)
    ax.text(a[0], a[1], txt, ha="left", va="center", fontsize=BASE, color=color, zorder=30)
leader_label(62.0, P(62.0), "one tube", INK)
leader_label(50.0, conn_point(CONNECTORS[4], 50.0), CONNECTORS[4]["name"], CONNECTORS[4]["color"])
leader_label(108.0, conn_point(CONNECTORS[7], 108.0), CONNECTORS[7]["name"], CONNECTORS[7]["color"])
leader_label(141.0, conn_point(CONNECTORS[8], 141.0), CONNECTORS[8]["name"], CONNECTORS[8]["color"])
leader_label(24.0, conn_point(CONNECTORS[9], 24.0), CONNECTORS[9]["name"], CONNECTORS[9]["color"])

# ---------------- walk panel ----------------
WX, WY = 12.0, 1.4
badge((WX + BADGE_R, WY), 6)
ax.text(WX + 2.2, WY, "first round", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
badge((WX + 10.4, WY), 30, fill=BACK_FILL)
ax.text(WX + 11.75, WY, "next round, 24 on: the walk's numbers at the marks (a guess, made again)",
        fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
blocks = [WALK[:4]] + [WALK[4 + 3*i: 7 + 3*i] for i in range(8)]
panel = ["walk: " + " · ".join(" ".join(map(str, b)) for b in blocks),
         'plane at 40m: 3m · the plane before it: one less · the plane after it: one more',
         'the round is 24: 23 24 25 stand at −1 0 1 again, as stated, and 30 at 80',
         '−1 to 13 all stand on drawn marks; 14 to 22 lie on the part of the round not drawn',
         ]
for i, txt in enumerate(panel):
    ax.text(WX, WY - 1.9 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- the two letterings, above the primes key ----------------
KX, KY, KDESC = 66.0, 34.5, 2.0
ax.text(KX, KY + 6.2, "landings on a disc are 120\u00b0 apart: one direction round the line for each colour of link", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.text(KX, KY + 4.6, "blue numbers: the living — 0, the 1s and the primes", fontsize=BASE, color=BLUE, ha="left", va="center", zorder=30)
ax.text(KX, KY + 3.0, "black numbers: all the others, pixelating the surface between", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)

# ---------------- primes key ----------------
ax.text(KX, KY, "primes", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
for i, (p_, desc, glyph) in enumerate(PRIME_KEY):
    y = KY - 1.9 - 1.5*i
    ax.text(KX, y, p_, fontsize=NOTE, color=BLUE, ha="left", va="center", zorder=30)
    x = KX + KDESC
    if glyph == "hole":
        ax.plot(x + 0.35, y, "o", ms=3.6, mfc="white", mec="black", mew=0.8, zorder=30)
        x += 1.2
    elif glyph:
        offs = np.linspace(0.24, -0.24, len(glyph)) if len(glyph) > 1 else [0.0]
        for col, dy in zip(glyph, offs):
            ax.plot([x, x + 1.6], [y + dy, y + dy], color=col, lw=1.5, solid_capstyle="butt", zorder=30)
        x += 2.2
    ax.text(x, y, desc, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)

# ---------------- numbers on the ring planes, each seen face-on along the line ----------------
PV_S = 2.0
circle_texts = set()
def draw_plane(cx, cy, title, n_rings, items, plane):
    for k in range(1, n_rings + 1):
        th = np.linspace(0.0, 2*np.pi if whole(plane, k) else np.pi, 241)     # a ring with no lower half is an upper arc
        ax.plot(cx + PV_S*k*np.cos(th), cy + PV_S*k*np.sin(th), color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")
    for item in items:
        kind, r, txt, bold = item[:4]
        ang = np.radians(item[4] if len(item) > 4 else (30 if kind == "edge" else 90))
        x, y = cx + PV_S*r*np.cos(ang), cy + PV_S*r*np.sin(ang)
        weight = "bold" if bold else "normal"
        if kind == "edge":
            circle_texts.add(txt)
            ax.text(x, y, txt, fontsize=NOTE, color=tcol(txt), fontweight=weight, ha="center", va="center", zorder=31,
                    bbox=dict(boxstyle="square,pad=0.12", fc="white", ec="none"))
        else:
            ax.text(x, y, txt, fontsize=NOTE, color=tcol(txt), fontweight=weight, ha="center", va="center", zorder=31)
    ax.text(cx, cy + PV_S*3 + 1.35, title, fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)

PV_X0, PV_DX, PV_Y, PV_LEFT = 68.0, 13.0, 6.5, 62.75
ax.text(PV_LEFT, PV_Y + 10.1, "numbers on the ring planes, each plane seen along the line", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
for i, (title, n_rings, items, plane) in enumerate(VIEWS_40):
    draw_plane(PV_X0 + i*PV_DX, PV_Y, title, n_rings, items, plane)
block_notes = ["straight up: odd, on the circles  ·  to the right: even, in the spaces  ·  up and right: global",
               "local: odd, even (alike on every plane)  \u00b7  global: threes and sevens, on by ten per unit",
               BLOCK_NOTE_3,
               "in the opening of the outer ring: the endings, going back into the all-parity",
               "3: now me next  \u00b7  13: now bi-coupling next  \u00b7  23: now all-parity next",
               "7: next me now  \u00b7  17: next bi-coupling now  \u00b7  27: next all-parity now",
               "at 0, \u22121: now next with nothing between"]
for i, txt in enumerate(block_notes):
    ax.text(PV_LEFT, PV_Y - 6.95 - 1.4*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

U_X0, U_DX, U_YS, U_LEFT = 1.0, 13.0, (73.6, 59.4), -4.25
ax.text(U_LEFT, U_YS[0] + 10.1, "the units at 80 and 120: the three and the seven of each, on by ten", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
for row, cy in zip(VIEWS_UP, U_YS):
    for i, (title, n_rings, items, plane) in enumerate(row):
        draw_plane(U_X0 + i*U_DX, cy, title, n_rings, items, plane)
ax.text(U_LEFT, U_YS[1] - 6.95, "up and right: the three on ring 1; the seven stands in the opening",
        fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- the file's names beside the plane given for 83 (a trial) ----------------
NX, NY = 35.2, 78.4
ax.text(NX - 0.9, NY, "trial: the file's names for the numbers on plane 83", fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
for i, (n, name) in enumerate(FILE_NAMES):
    y = NY - 1.7 - 1.45*i
    ax.text(NX + 0.9, y, str(n), fontsize=NOTE, color=ncol(n), fontweight="bold" if is_prime(n) else "normal", ha="right", va="center", zorder=30)
    ax.text(NX + 1.6, y, name, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)

# ---------------- the five (as stated; not drawn) ----------------
for i, txt in enumerate(["the three discs of a unit are six apart: six other-thans, cycling",
                         "one of the six is five for now; at each next the five moves on",
                         "to another, and the one it leaves is again of the six (not drawn)",
                         "3: other-than now  \u00b7  4: me now and same  \u00b7  5: now other-than same",
                         "all birthing of me parities is from inside the twin primings:",
                         "the other-than the other is the new other-than-all me parity,",
                         "going now or next and waiting as same",
                         "the birthing is from the between of rings 1 and 2:",
                         "the bi-coupling of 3, 4 and 5 into a me now"]):
    ax.text(NX - 0.9, 66.6 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- the pie pieces of a disc, seen along the line (as stated; the placing of the cuts is a trial) ----------------
QX, QY = 74.0, 75.0
for k in (1, 2, 3):
    th = np.linspace(0.0, 2*np.pi if k < 3 else np.pi, 241)
    ax.plot(QX + PV_S*k*np.cos(th), QY + PV_S*k*np.sin(th), color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")
def spoke(r_in, r_out, deg):
    a_ = np.radians(deg)
    ax.plot([QX + PV_S*r_in*np.cos(a_), QX + PV_S*r_out*np.cos(a_)], [QY + PV_S*r_in*np.sin(a_), QY + PV_S*r_out*np.sin(a_)],
            color=GUIDE, lw=0.6, zorder=4, solid_capstyle="butt")
for deg in range(0, 360, 60):                      # between rings 1 and 2: six pieces of 60 degrees
    spoke(1.0, 2.0, deg)
for deg in (30, 150, 270):                         # between rings 2 and 3: three pieces of 120 degrees
    spoke(2.0, 3.0, deg)
# the landings, each in the middle of its piece: blue at the top as on the device, purple and orange a third of a turn on
for col, deg, radii in ((BLUE, 90, (1.5, 2.5)), (PURPLE, 210, (1.5,)), (ORANGE, 330, (1.5, 2.5))):
    for r in radii:
        ax.plot(QX + PV_S*r*np.cos(np.radians(deg)), QY + PV_S*r*np.sin(np.radians(deg)), "o", ms=3.4, color=col, mec="none", zorder=6)
# the vertex at 270, between the cuts at 240 and 300, with the twins 269 and 271 either side (as stated)
for deg in (240, 300):
    a_ = np.radians(deg)
    ax.text(QX + PV_S*2.42*np.cos(a_), QY + PV_S*2.42*np.sin(a_), str(deg), fontsize=TICK, color=ncol(deg), ha="center", va="center", zorder=30)
for dx, n in ((-2.0, 269), (0.0, 270), (2.0, 271)):
    ax.text(QX + dx, QY - PV_S*3 - 1.0, str(n), fontsize=TICK, color=ncol(n), fontweight="bold" if is_prime(n) else "normal", ha="center", va="center", zorder=30)
ax.text(QX, QY + PV_S*3 + 1.35, "the pie pieces of a disc", fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
for i, txt in enumerate(["between rings 1 and 2:", "six pieces of 60\u00b0", "between rings 2 and 3:", "three pieces of 120\u00b0", "dots: the landings", "270: the vertex, now"]):
    ax.text(QX + PV_S*3 + 1.6, QY + 5.0 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- enlarged detail around 40 ----------------
C40 = P(40.0)
R0, M, GAP = 4.7, 2.5, 3.0
R1 = M*R0
Dc = C40 + (R0 + GAP + R1)*u
def T(p):
    return Dc + M*(np.asarray(p) - C40)

ax.add_patch(Circle(C40, R0, facecolor="none", edgecolor=GUIDE, lw=0.6, zorder=0.6))
L = np.linalg.norm(Dc - C40); w_ = (Dc - C40)/L; wp = np.array([w_[1], -w_[0]])
sb = (R0 - R1)/L; cb = np.sqrt(1 - sb**2)
for s in (1, -1):
    m_ = sb*w_ + s*cb*wp
    a, b = C40 + R0*m_, Dc + R1*m_
    ax.plot([a[0], b[0]], [a[1], b[1]], color=GUIDE, lw=0.6, zorder=0.5)
big = Circle(Dc, R1, facecolor="white", edgecolor="none", zorder=10)
ax.add_patch(big)
half = R0/SIN + 0.3
scene(ax, T, w=1.25, clip=big, t_lo=40 - half, t_hi=40 + half, z0=10, dot=3.4, end_dot=4.6, hole=5.2)
ax.add_patch(Circle(Dc, R1, facecolor="none", edgecolor=GUIDE, lw=0.8, zorder=19))

for m in (37, 40, 43):
    a = T(P(m) + 0.5*u)
    ax.text(a[0], a[1], str(m), ha="center", va="center", fontsize=TICK, color=ncol(m), zorder=30)

blk = T(C40 - 3.44*u)
for k, th_deg, dy in ((1, 125, 1.3), (2, 145, 0.0), (3, 160, -1.3)):
    tx = np.array([blk[0] - 1.5, blk[1] + dy])
    tip = T(P(37, k, np.radians(th_deg)))
    ax.plot([tx[0] - 0.25, tip[0]], [tx[1], tip[1]], color=LEADER, lw=0.45, zorder=11.5)
    ax.text(tx[0], tx[1], f"ring {k}", ha="left", va="center", fontsize=NOTE, color=INK, zorder=30)

for cn, c_set, r_dot, txt in ((CONNECTORS[0], 43, 2.5, "ends between\nrings 2 and 3"),):
    r_exit = np.sqrt(R0**2 - ((c_set - 40)*SIN)**2)
    p0, p1 = T(P(c_set, r_dot + 0.22, 0)), T(P(c_set, r_exit + 0.25, 0))
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=LEADER, lw=0.45, zorder=11.5)
    a = T(P(c_set, r_exit + 0.38, 0))
    ax.text(a[0], a[1], txt, color=cn["color"], ha="right", va="bottom", fontsize=NOTE, linespacing=1.15, zorder=30)

po = T(P(37, 1.5, LANDING[ORANGE]))                 # where the orange link 37 to 80 starts, in the detail
dirn = (po - Dc)/np.linalg.norm(po - Dc)
p0, p1 = po + 0.5*dirn, Dc + (R1 + 0.6)*dirn
ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=LEADER, lw=0.45, zorder=11.5)
a = Dc + (R1 + 0.9)*dirn
ax.text(a[0], a[1], "the birthing:\nstarts between\nrings 1 and 2", color=ORANGE, ha="right", va="top", fontsize=NOTE, linespacing=1.15, zorder=30)

a = Dc + 1.12*R1*np.array([np.cos(np.radians(210)), np.sin(np.radians(210))])
ax.text(a[0], a[1], f"enlarged {M:g}×", ha="right", va="top", fontsize=NOTE, color=SOFT, zorder=30)

# ---------------- how 0 is discovering where now it is (as stated; forward and backward are drawn along the line: a trial) ----------------
CX, CY = 100.5, 53.6
for sgn in (1, -1):                                 # each arm starts clear of the 0 in the middle
    ax.plot([CX, CX], [CY + sgn*1.0, CY + sgn*4.2], color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")     # up and down
    ax.plot([CX + sgn*1.0, CX + sgn*4.3], [CY, CY], color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")     # right and left
    for col_, lw_ in (("black", 1.8), ("white", 0.7)):                                                             # forward and backward: the line, as a tube
        ax.plot([CX + sgn*1.0*e[0], CX + sgn*4.7*e[0]], [CY + sgn*1.0*e[1], CY + sgn*4.7*e[1]], color=col_, lw=lw_, zorder=5.5, solid_capstyle="butt")
def straight(dx, dy, txt, word=None, wdx=0.0, ha="left"):
    val = int(txt.replace(MINUS, "-"))
    ax.text(CX + dx, CY + dy, txt, fontsize=NOTE, color=ncol(val), fontweight="bold" if is_prime(val) else "normal", ha="center", va="center", zorder=31)
    if word:
        ax.text(CX + dx + wdx, CY + dy, word, fontsize=TICK, color=SOFT, ha=ha, va="center", zorder=30)
straight(0.0, 0.0, "0")
straight(0.0, 5.0, "90", "up", 1.2)
straight(0.0, -5.0, "270", "down", 1.5)
straight(5.3, 0.0, "+2", "right", 1.2)
straight(-5.3, 0.0, MINUS + "2", "left", -1.2, "right")
straight(5.6*e[0], 5.6*e[1], "1", "forward", 0.9)
straight(-5.6*e[0], -5.6*e[1], MINUS + "1", "backward", -1.1, "right")
ax.text(CX, CY + 7.4, "how 0 is discovering where now it is", fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
for i, txt in enumerate(["other than all of this is here now: 0",
                         "locally flat, globally natural torusing",
                         "1 and " + MINUS + "1: the marks either side of 0 on the line"]):
    ax.text(CX, CY - 7.3 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="center", va="center", zorder=30)

# ---------------- 80, 0 and 160 discovering each other (as stated; not drawn) ----------------
EX, EY = 36.5, 19.6
ax.text(EX, EY, "80: the most self discovered location", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for i, txt in enumerate(["0 and 160 discovered 80",
                         "80 and 0 discovered 160",
                         "80 and 160 discovered 0",
                         "the sequential triangulating, and self orienting",
                         "into all parity as all parity or other-than",
                         "80 is in the middle of everything by being",
                         "other than everything not in the middle",
                         "all the method in all the places runs through 80"]):
    ax.text(EX, EY - 1.7 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- the surface of diamond crossings, and where its numbering begins, inside out (from the two sketches on sheet 3, module 14; a trial of what was stated) ----------------
DM_Y = -10.5
DM_STRIP = "#F2F2F2"
ax.plot([-4.25, 113.0], [DM_Y - 0.9, DM_Y - 0.9], color=GUIDE, lw=0.6, zorder=1, solid_capstyle="butt")
ax.text(-4.25, DM_Y - 3.0, DIAMOND_HEAD, fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
# each place round the 0, as (across, up), and its number: as read from the photograph of the sketch (the same as on sheet 3)
DIAMOND_NUM = {(0, 1): 1, (1, 0): 2, (0, -1): 3, (-1, 0): 4, (0, 0): 5,
               (2, 0): 6, (1, -1): 7, (0, -2): 8, (-1, -1): 9, (-2, 0): 10, (-1, 1): 11, (0, 2): 12, (1, 1): 13,
               (-3, 0): 14, (-2, 1): 15, (-1, 2): 16, (0, 3): 17, (1, 2): 18, (2, 1): 19, (3, 0): 20, (2, -1): 21, (1, -2): 22, (0, -3): 23, (-1, -2): 24, (-2, -1): 25}
DIAMOND_AT = {dm_n: dm_p for dm_p, dm_n in DIAMOND_NUM.items()}
DIAMOND_STAGES = [(1, 4, "1 to 4", "begins above"), (5, 5, "5", "the 0 itself"), (6, 13, "6 to 13", "begins at the right"), (14, 25, "14 to 25", "begins at the left")]
def dm_outline(cx, cy, g, k, **kw):
    ax.plot(cx + g*k*np.array([0, 1, 0, -1, 0]), cy + g*k*np.array([1, 0, -1, 0, 1]), solid_joinstyle="miter", **kw)
def dm_arrow(tail, tip, col, lw, size):
    ax.annotate("", xy=tuple(tip), xytext=tuple(tail), arrowprops=dict(arrowstyle="-|>", color=col, lw=lw, shrinkA=0, shrinkB=0, mutation_scale=size), zorder=6)
# the large picture: the surface round a 0, the line of aiming up the page, across to left and right
DM_C, DM_G = np.array([10.5, DM_Y - 18.6]), 2.9
for dm_sx in (1.0, -1.0):                              # the two strips cross at the 0: one aims up and right, one up and left
    dm_d = np.array([dm_sx, 1.0])/np.sqrt(2.0); dm_q = np.array([-dm_d[1], dm_d[0]])
    dm_cn = np.array([DM_C - 2.75*DM_G*dm_d - 0.95*dm_q, DM_C + 2.75*DM_G*dm_d - 0.95*dm_q, DM_C + 2.75*DM_G*dm_d + 0.95*dm_q, DM_C - 2.75*DM_G*dm_d + 0.95*dm_q])
    ax.fill(dm_cn[:, 0], dm_cn[:, 1], facecolor=DM_STRIP, edgecolor=GUIDE, lw=0.4, zorder=1.5)
dm_r = 3.75*DM_G
ax.plot([DM_C[0] - dm_r, DM_C[0] + dm_r], [DM_C[1], DM_C[1]], color=RING_FRONT, lw=0.85, zorder=2.1, solid_capstyle="butt")       # the line across
for dm_col, dm_lw in (("black", 1.8), ("white", 0.7)):                                                                      # the line of aiming, drawn as the tube of the device (a trial)
    ax.plot([DM_C[0], DM_C[0]], [DM_C[1] - dm_r, DM_C[1] + dm_r], color=dm_col, lw=dm_lw, zorder=2.2, solid_capstyle="butt")
dm_arrow(DM_C + np.array([0, dm_r + 0.2]), DM_C + np.array([0, dm_r + 1.9]), INK, 0.9, 7)
for dm_sx in (1.0, -1.0):
    dm_arrow(DM_C + np.array([dm_sx*(dm_r + 0.2), 0]), DM_C + np.array([dm_sx*(dm_r + 1.9), 0]), INK, 0.9, 7)
ax.text(DM_C[0] + 1.0, DM_C[1] + dm_r + 0.9, "aiming", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.text(DM_C[0] + dm_r + 2.5, DM_C[1], "across", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for dm_k in (1, 2, 3):
    dm_outline(DM_C[0], DM_C[1], DM_G, dm_k, color=INK, lw=0.9, zorder=3)
for (dm_a, dm_b), dm_n in DIAMOND_NUM.items():
    dm_x, dm_y = DM_C[0] + DM_G*dm_a, DM_C[1] + DM_G*dm_b
    if (dm_a, dm_b) == (0, 0):
        ax.add_patch(Circle((dm_x, dm_y), 1.05, facecolor="white", edgecolor=INK, lw=0.9, zorder=5))
        ax.text(dm_x, dm_y, "0", fontsize=NOTE, color=ncol(0), ha="center", va="center", zorder=6)
        ax.text(dm_x + 1.15, dm_y - 1.0, str(dm_n), fontsize=TICK, color=ncol(dm_n), fontweight="bold", ha="left", va="center", zorder=6, bbox=dict(boxstyle="square,pad=0.08", fc="white", ec="none"))
    else:
        ax.add_patch(Circle((dm_x, dm_y), 1.0, facecolor="white", edgecolor="none", zorder=5))
        ax.text(dm_x, dm_y, str(dm_n), fontsize=NOTE, color=ncol(dm_n), fontweight="bold" if is_prime(dm_n) else "normal", ha="center", va="center", zorder=6)
for dm_n in (1, 6, 14):                                # a ring round the number where a diamond's numbering begins
    dm_a, dm_b = DIAMOND_AT[dm_n]
    ax.add_patch(Circle((DM_C[0] + DM_G*dm_a, DM_C[1] + DM_G*dm_b), 1.12, facecolor="none", edgecolor=INK, lw=0.9, zorder=6.5))
dm_th = np.radians(np.linspace(66.0, 24.0, 40))        # the way round, the same for every diamond
ax.plot(DM_C[0] + 3.3*DM_G*np.cos(dm_th), DM_C[1] + 3.3*DM_G*np.sin(dm_th), color=SOFT, lw=0.8, zorder=4, solid_capstyle="butt")
dm_arrow(DM_C + 3.3*DM_G*np.array([np.cos(dm_th[-2]), np.sin(dm_th[-2])]), DM_C + 3.3*DM_G*np.array([np.cos(np.radians(20.5)), np.sin(np.radians(20.5))]), SOFT, 0.8, 6)
ax.add_patch(Circle((-3.2, DM_Y - 31.6), 0.8, facecolor="none", edgecolor=INK, lw=0.9, zorder=6))
ax.text(-1.8, DM_Y - 31.6, "where a diamond's numbering begins", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
# the small pictures: the numbering, one step after another; the fifth shows what was stated of 23, 24 and 25 (a trial)
DM_FX, DM_FY, DM_FG = (38.0, 54.0, 70.0, 86.0, 102.0), DM_Y - 14.2, 1.7
DIAMOND_ORIGIN = {23: MINUS + "1", 24: "0", 25: "1"}      # as stated: -1 at 23, 0 at 24, 1 at the front face of me at 25
for dm_i, dm_fx in enumerate(DM_FX):
    dm_lo, dm_hi = DIAMOND_STAGES[dm_i][:2] if dm_i < 4 else (23, 25)
    for dm_k in (1, 2, 3):
        dm_on = dm_i < 4 and dm_lo <= DIAMOND_NUM[(0, dm_k)] <= dm_hi
        dm_outline(dm_fx, DM_FY, DM_FG, dm_k, color=INK if dm_on else GUIDE, lw=0.9 if dm_on else 0.5, zorder=3)
    ax.add_patch(Circle((dm_fx, DM_FY), 0.74, facecolor="white", edgecolor=GUIDE, lw=0.5, zorder=5))
    for (dm_a, dm_b), dm_n in DIAMOND_NUM.items():
        dm_x, dm_y = dm_fx + DM_FG*dm_a, DM_FY + DM_FG*dm_b
        if dm_i < 4 and dm_n > dm_hi:                  # not yet numbered at this step
            if (dm_a, dm_b) == (0, 0):
                ax.text(dm_x, dm_y, "0", fontsize=TICK, color=GUIDE, ha="center", va="center", zorder=6)
            continue
        if (dm_a, dm_b) != (0, 0):
            ax.add_patch(Circle((dm_x, dm_y), 0.72, facecolor="white", edgecolor="none", zorder=5))
        ax.text(dm_x, dm_y, str(dm_n), fontsize=TICK, color=INK if dm_lo <= dm_n <= dm_hi else GUIDE, ha="center", va="center", zorder=6)
    if dm_i < 4:
        dm_p0 = np.array(DIAMOND_AT[dm_lo], float)
        ax.add_patch(Circle((dm_fx + DM_FG*dm_p0[0], DM_FY + DM_FG*dm_p0[1]), 0.86, facecolor="none", edgecolor=INK, lw=0.8, zorder=6.5))
        if dm_hi > dm_lo:                              # a short arrow beside the first side: the way round
            dm_p1 = np.array(DIAMOND_AT[dm_lo + 1], float); dm_out = (dm_p0 + dm_p1)/np.linalg.norm(dm_p0 + dm_p1)
            dm_o = np.array([dm_fx, DM_FY]) + 0.66*dm_out
            dm_arrow(dm_o + DM_FG*(dm_p0 + 0.38*(dm_p1 - dm_p0)), dm_o + DM_FG*(dm_p0 + 0.95*(dm_p1 - dm_p0)), INK, 0.8, 5)
        dm_caps = DIAMOND_STAGES[dm_i][2:]
        dm_arrow((dm_fx + 6.6, DM_FY), (dm_fx + 9.4, DM_FY), GUIDE, 0.7, 6)
    else:                                              # 23, 24 and 25 where they stand, with what was stated of them lettered beside
        dm_s0, dm_s1 = np.array(DIAMOND_AT[23], float), np.array(DIAMOND_AT[25], float)
        ax.plot(dm_fx + DM_FG*np.array([dm_s0[0], dm_s1[0]]), DM_FY + DM_FG*np.array([dm_s0[1], dm_s1[1]]), color=INK, lw=0.9, zorder=3.1, solid_capstyle="butt")
        for dm_n, dm_w in DIAMOND_ORIGIN.items():
            dm_p = np.array(DIAMOND_AT[dm_n], float)
            ax.text(dm_fx + DM_FG*dm_p[0] - 0.95, DM_FY + DM_FG*dm_p[1] - 0.95, dm_w, fontsize=TICK, color=BLUE, ha="center", va="center", zorder=6)
        dm_caps = ("23 24 25", MINUS + "1 0 1: the origin of all +1 selfs", "30: bi-coupling me: at 80 on the line (a guess)", "born at " + MINUS + "1 0 +1 2 3 (sheet 5, module 21)")
    for dm_j, dm_cap in enumerate(dm_caps):
        ax.text(dm_fx, DM_FY - 7.9 - 1.45*dm_j, dm_cap, fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
for dm_dy, dm_txt, dm_col in DIAMOND_TEXT:
    ax.text(30.0, DM_Y - 28.3 - dm_dy, dm_txt, fontsize=NOTE, color=dm_col, ha="left", va="center", zorder=30)

# ---------------- parts: an order quantity list for what this sheet draws so far (a trial of what was stated) ----------------
PARTS_Y = -10.5 - DIAMOND_H
ax.plot([-4.25, 113.0], [PARTS_Y - 0.9, PARTS_Y - 0.9], color=GUIDE, lw=0.6, zorder=1, solid_capstyle="butt")
ax.text(-4.25, PARTS_Y - 3.0, PARTS_HEAD, fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
# which picture gives the numbers of each ring plane ("at 77 and 83" and "at 117 and 123" each stand for two planes)
PARTS_PLANE_VIEW = {0: VIEWS_40[0], 37: VIEWS_40[1], 40: VIEWS_40[2], 43: VIEWS_40[3], 77: VIEWS_UP[0][0], 80: VIEWS_UP[0][1], 83: VIEWS_UP[0][0],
                    117: VIEWS_UP[1][0], 120: VIEWS_UP[1][1], 123: VIEWS_UP[1][0], 160: VIEWS_UP[1][2]}
assert sorted(PARTS_PLANE_VIEW) == sorted(RING_SETS)
PARTS = {"the line: its marks": {}, "the eleven ring planes": {}, "the surface of diamonds": {}}
def parts_add(thing, n):
    PARTS[thing][n] = PARTS[thing].get(n, 0) + 1
for pt_m in MARKS:
    parts_add("the line: its marks", pt_m)
for pt_view in PARTS_PLANE_VIEW.values():
    for pt_item in pt_view[2]:
        parts_add("the eleven ring planes", int(pt_item[2].replace(MINUS, "-")))
parts_add("the surface of diamonds", 0)                 # the middle of the diamonds is lettered twice: as the 0, and as 5
for pt_n in DIAMOND_NUM.values():
    parts_add("the surface of diamonds", pt_n)
PARTS_NUMBERS = sorted(set(pt_n for pt_d in PARTS.values() for pt_n in pt_d))
PARTS_ALL = {pt_n: sum(pt_d.get(pt_n, 0) for pt_d in PARTS.values()) for pt_n in PARTS_NUMBERS}
assert (len(PARTS_NUMBERS), sum(PARTS_ALL.values()), PARTS_ALL[0]) == PARTS_SAID       # the numbers written in the lines below are these
PT_X0, PT_DX, PT_XT = 17.5, 2.2, 111.4
ax.text(-4.25, PARTS_Y - 5.8, "number", fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
ax.text(PT_XT, PARTS_Y - 5.8, "places", fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
for pt_j, pt_n in enumerate(PARTS_NUMBERS):
    ax.text(PT_X0 + PT_DX*pt_j, PARTS_Y - 5.8, str(pt_n).replace("-", MINUS), fontsize=TICK, color=ncol(pt_n), fontweight="bold" if is_prime(pt_n) else "normal", ha="center", va="center", zorder=30)
for pt_y in (6.8, 12.3):
    ax.plot([-4.25, 113.0], [PARTS_Y - pt_y, PARTS_Y - pt_y], color=GUIDE, lw=0.4, zorder=1, solid_capstyle="butt")
for pt_i, (pt_thing, pt_d) in enumerate(list(PARTS.items()) + [("in all", PARTS_ALL)]):
    pt_y = PARTS_Y - (8.1 + 1.6*pt_i if pt_i < 3 else 13.5)
    ax.text(-4.25, pt_y, pt_thing, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
    for pt_j, pt_n in enumerate(PARTS_NUMBERS):
        if pt_d.get(pt_n):
            ax.text(PT_X0 + PT_DX*pt_j, pt_y, str(pt_d[pt_n]), fontsize=TICK, color=INK, ha="center", va="center", zorder=30)
    ax.text(PT_XT, pt_y, str(sum(pt_d.values())), fontsize=TICK, color=INK, ha="center", va="center", zorder=30)
for pt_dy, pt_txt, pt_col in PARTS_TEXT:
    ax.text(-4.25, PARTS_Y - 16.6 - pt_dy, pt_txt, fontsize=NOTE, color=pt_col, ha="left", va="center", zorder=30)

# ---------------- the foot strip: to begin from this sheet (added below the sheet as it stood; nothing above it is moved) ----------------
START_Y = -10.5 - DIAMOND_H - PARTS_H
ax.plot([-4.25, 113.0], [START_Y - 0.9, START_Y - 0.9], color=GUIDE, lw=0.6, zorder=1, solid_capstyle="butt")
ax.text(-4.25, START_Y - 3.0, START_HEAD, fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
for x, head, col, lines in START_COLS:
    ax.text(x, START_Y - 5.5, head, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
    for i, (hang, txt) in enumerate(lines):
        ax.text(x + 1.2*hang, START_Y - 7.3 - START_PITCH*i, txt, fontsize=NOTE, color=col, ha="left", va="center", zorder=30)

# ---------------- saving: a palette of 256 colours, no dithering, with the sheet's flat colours kept exactly ----------------
KEEP = ["#FFFFFF", "#000000", INK, SOFT, BLUE, ORANGE, PURPLE, RING_FRONT, RING_BACK, GUIDE, BACK_FILL]
KEEP_SHEET1 = KEEP + [DM_STRIP]                    # sheet 1 with its own band of diamonds
def save_sheet(fig, out, dpi, keep=None):
    """write a sheet as a 256-colour PNG; returns the picture as drawn and as saved, for comparing"""
    import io
    keep = KEEP if keep is None else keep
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi)
    buf.seek(0)
    drawn = Image.open(buf).convert("RGB")
    first = drawn.quantize(colors=256, method=Image.Quantize.MAXCOVERAGE, dither=Image.Dither.NONE)
    pal = np.array(first.getpalette()[:768], dtype=int).reshape(-1, 3)
    taken = set()
    for h in dict.fromkeys(c_.upper() for c_ in keep):           # each flat colour takes the place of the palette colour nearest to it
        want = np.array([int(h[i:i+2], 16) for i in (1, 3, 5)])
        for j in np.abs(pal - want).sum(axis=1).argsort():
            if int(j) not in taken:
                pal[j] = want; taken.add(int(j)); break
    holder = Image.new("P", (1, 1))
    holder.putpalette([int(v) for v in pal.flatten()])
    saved = drawn.quantize(palette=holder, dither=Image.Dither.NONE)
    saved.save(out, dpi=(dpi, dpi), optimize=True)
    return drawn, saved
