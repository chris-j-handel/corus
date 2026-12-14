
# ================ sheet 2: the statements and trials, as numbered modules ================
import os, pathlib
_scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
exec(compile((_scratch / "sheet_code.py").read_text(encoding="utf-8"), "sheet_code.py", "exec"), globals())    # sheet 1's code: its colours, sizes, view and helpers are used here
plt.close(fig)
XLIM2, YLIM2 = (6.0, 119.5), (-236.2, -7.6)           # the modules keep the places they had under the device on the single long sheet
FIG_W2 = 7.2*(XLIM2[1] - XLIM2[0])/67.0               # the same size of drawing and lettering as sheet 1
FIG_H2 = FIG_W2*(YLIM2[1] - YLIM2[0])/(XLIM2[1] - XLIM2[0])
fig = plt.figure(figsize=(FIG_W2, FIG_H2))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_aspect("equal"); ax.set_xlim(*XLIM2); ax.set_ylim(*YLIM2)
set_frame(ax, "none"); ax.set_xticks([]); ax.set_yticks([])
ax.text(12.0, -9.5, "sheet 2: statements and trials, as modules (sheet 1 is the device and its views)", fontsize=BASE, color=SOFT, ha="left", va="center", zorder=30)
MODULE_Y = (-12.4, -26.4, -40.6, -59.8, -77.2, -100.4, -121.6, -154.6, -180.2, -193.4)
for n, y in enumerate(MODULE_Y, start=1):
    ax.add_patch(Circle((9.0, y), 1.05, facecolor="white", edgecolor=INK, lw=0.6, zorder=30))
    ax.text(9.0, y, str(n), fontsize=NOTE, color=INK, fontweight="bold", ha="center", va="center", zorder=31)

# ---------------- the finds, as stated: each place found by two others (a band added at the bottom of the sheet) ----------------
FX, FY, FS = 12.0, -12.4, 0.25                     # the strip: 160 along the line is 40 sheet units
ax.text(FX, FY, "each place found by two others, as stated: bi-folding in from the outside and out from the inside",
        fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
FINDS = [((0, 160), 80, "0 and 160 discovered 80"),
         ((0, 80), 160, "80 and 0 discovered 160"),
         ((80, 160), 0, "80 and 160 discovered 0"),
         ((0, 80), 40, "0 uses 80 to find 40"),
         ((40, 80), 120, "80 and 40 find 120")]
F_ROW = [FY - 3.6 - 1.6*i for i in range(len(FINDS))]
for n in (0, 40, 80, 120, 160):
    ax.text(FX + FS*n, FY - 1.9, str(n), fontsize=TICK, color=ncol(n), ha="center", va="center", zorder=30)
    ax.plot([FX + FS*n]*2, [FY - 2.7, F_ROW[-1] - 0.7], color=GUIDE, lw=0.45, zorder=1.2)
for y, (finders, found_, words) in zip(F_ROW, FINDS):
    span_ = [min(*finders, found_), max(*finders, found_)]
    ax.plot([FX + FS*span_[0], FX + FS*span_[1]], [y, y], color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")
    for n in finders:
        ax.plot(FX + FS*n, y, "o", ms=3.6, color="black", mec="none", zorder=7)
    ax.plot(FX + FS*found_, y, "s", ms=4.8, mfc="white", mec="black", mew=0.9, zorder=7)
    ax.text(FX + FS*160 + 2.4, y, words, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.plot(FX + FS*160 + 2.9, FY - 1.9, "o", ms=3.6, color="black", mec="none", zorder=7)
ax.text(FX + FS*160 + 3.8, FY - 1.9, "the two finding", fontsize=TICK, color=SOFT, ha="left", va="center", zorder=30)
ax.plot(FX + FS*160 + 11.6, FY - 1.9, "s", ms=4.8, mfc="white", mec="black", mew=0.9, zorder=7)
ax.text(FX + FS*160 + 12.5, FY - 1.9, "the place found", fontsize=TICK, color=SOFT, ha="left", va="center", zorder=30)
for i, txt in enumerate(["the bi-coupling of this is bi-folding podalings up and down the numbers,",
                         "bi-inversioning-corecursioning at every number for two other places",
                         "out of three possible, while the third is waiting as same for next possibling",
                         "like two open water swimmers toward each other, using their co-slowing",
                         "to rhythmically do matching inversioning right spiral flip turning;",
                         "there is no wall of a swim pool, and the number is living",
                         "where the flip turning is living"]):
    ax.text(74.0, FY - 1.9 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- the module of transmissioning, between three less than even and three more than even (as stated; a second band) ----------------
MX, MY, CW = 12.0, -26.4, 3.0
ax.text(MX, MY, "the module of transmissioning, between three less than even and three more than even",
        fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M_NUMS = list(range(37, 44))
for i, n in enumerate(M_NUMS):
    x = MX + CW*(i + 0.5)
    ax.text(x, MY - 2.0, str(n), fontsize=NOTE, color=ncol(n), fontweight="bold" if is_prime(n) else "normal", ha="center", va="center", zorder=30)
    ax.text(x, MY - 3.5, "odd" if n % 2 else "even", fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
    ax.plot([x, x], [MY - 4.4, MY - 8.9], color=GUIDE, lw=0.45, zorder=1.2)
ax.text(MX + CW*7 + 1.5, MY - 2.0, "the same from 77 to 83 and from 117 to 123", fontsize=TICK, color=SOFT, ha="left", va="center", zorder=30)
for j, (first, words) in enumerate(((0, "odd/even/odd/even/odd"), (1, "even/odd/even/odd/even"), (2, "odd/even/odd/even/odd"))):
    y = MY - 5.2 - 1.5*j                           # the three places a run of five can take between 37 and 43
    xs = [MX + CW*(first + k + 0.5) for k in range(5)]
    ax.plot([xs[0], xs[-1]], [y, y], color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")
    ax.plot(xs, [y]*5, "o", ms=3.6, color="black", mec="none", zorder=7)
    ax.text(MX + CW*7 + 1.5, y, words, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.text(MX, MY - 10.2, "the middle one is adjacent up of the first and adjacent down of the third",
        fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
for i, txt in enumerate(["all of this is two right spiraling forward co-sequencings of two through two,",
                         "other-thanning each other. the module is at every odd/even/odd/even/odd,",
                         "and then next it is at both adjacent up and adjacent down,",
                         "where it becomes even/odd/even/odd/even: so the all parity is rolling this",
                         "both ways through each other, and other-thanning each other"]):
    ax.text(74.0, MY - 2.0 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- the two forward right spiralings (as stated; not drawn) ----------------
SX, SY = 12.0, -40.6
ax.text(SX, SY, "two forward right spiralings, going into and through each other (as stated; a trial is drawn at the right)",
        fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
for i, txt in enumerate(["there is a forward right spiraling running down the numberings, three stepping from all-parity,",
                         "and a forward right spiraling up the numbers, three stepping from me-parity, where every third step means both next",
                         "these are podaling into and through each other inside the transmissionings of six gaps, where the primes are connecting",
                         "all the living, and possibling and then co-possibling after possibling each other inside transmissioning",
                         "this is dna and rna co-spiraling through each other in forward right spiraling"]):
    ax.text(SX, SY - 1.9 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- a unit seen from the side, with the two spiralings (a trial: one piece of 60 degrees for each number, the two half a turn apart) ----------------
VO, VK, VA = np.array([98.0, -49.2]), 2.0, 2.0       # where 40 sits; sheet units for each number along the line; how far a spiraling stands off the line
V_RING = VA/1.5                                      # the spiralings run between rings 1 and 2, at 1.5; this is one ring width in the view
GREEN, GREEN_BACK = "#009E73", "#9BD8C6"
def side(n, off=0.0):
    n, off = np.broadcast_arrays(np.asarray(n, float), np.asarray(off, float))
    return VO + (VK*(n - 40.0))[..., None]*e + off[..., None]*u
def side_line(n, off, **kw):
    xy = side(n, off)
    return ax.plot(xy[..., 0], xy[..., 1], solid_capstyle="butt", **kw)
ax.text(74.0, SY, "a unit seen from the side, with the two spiralings (a trial)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
V_N = np.linspace(37.0, 43.0, 721)
V_TH = np.radians(60.0*(V_N - 37.0))                 # going up the numbers a right spiraling turns this way round; straight up at 37
for th, col, col_back in ((V_TH, GREEN, GREEN_BACK), (V_TH + np.pi, INK, RING_BACK)):
    off, front = VA*np.cos(th), np.sin(th) > 1e-9    # the half of a turn on the near side of the line is drawn dark and in front
    side_line(V_N, np.where(front, np.nan, off), color=col_back, lw=1.0, zorder=3)
    side_line(V_N, np.where(front, off, np.nan), color=col, lw=1.6, zorder=5, path_effects=[pe.withStroke(linewidth=3.2, foreground="white")])
side_line(np.array([36.3, 43.7]), 0.0, color="black", lw=1.8, zorder=4)          # the line, as a tube
side_line(np.array([36.3, 43.7]), 0.0, color="white", lw=0.7, zorder=4.05)
for n in range(37, 44):
    p = side(n)
    ax.plot(p[0], p[1], "o", ms=2.3, color="black", mec="none", zorder=7)
for n in (37, 40, 43):                               # each disc of the unit, edge-on, out to ring 2
    side_line(np.array([n, n]), np.array([-2*V_RING, 2*V_RING]), color=RING_FRONT, lw=0.85, zorder=3.5)
    p = side(n, -2*V_RING - 1.0)
    ax.text(p[0], p[1], str(n), fontsize=TICK, color=ncol(n), ha="center", va="center", zorder=30)
ax.annotate("", xy=side(43.5, VA), xytext=side(42.95, VA), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.6, mutation_scale=9, shrinkA=0, shrinkB=0), zorder=6)
ax.annotate("", xy=side(36.5, -VA), xytext=side(37.05, -VA), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.6, mutation_scale=9, shrinkA=0, shrinkB=0), zorder=6)
p = side(36.05, 2*V_RING)
ax.text(p[0], p[1], "up 90", fontsize=TICK, color=SOFT, ha="right", va="center", zorder=30)
p = side(36.05, -2*V_RING)
ax.text(p[0], p[1], "down 270", fontsize=TICK, color=SOFT, ha="right", va="center", zorder=30)
VY = SY - 1.9 - 1.45*4 - 2.9                          # under the statement
ax.plot([SX, SX + 2.0], [VY, VY], color=GREEN, lw=1.6, solid_capstyle="butt", zorder=30)
ax.text(SX + 2.6, VY, "up the numbers, from me-parity", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.plot([SX + 21.0, SX + 23.0], [VY, VY], color=INK, lw=1.6, solid_capstyle="butt", zorder=30)
ax.text(SX + 23.6, VY, "down the numbers, from all-parity", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for i, txt in enumerate(["a trial: each turns one piece of 60° for each number, and the two are half a turn apart",
                         "so three steps is half a turn: at 37, 40 and 43 the two change places, straight up and straight down"]):
    ax.text(SX, VY - 1.6 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- three consecutive cycling orthogonal golden rectangles (as stated; which way round the long sides cycle is a choice made here) ----------------
GX0, GY0, GS = 22.0, -66.3, 2.3                      # the middle; sheet units for 1
G_PHI = (1 + 5**0.5)/2
G_TILT = np.radians(30.0)                            # seen a little from above, so that all three show
G_AZ = np.arctan(np.tan(ALPHA)/np.sin(G_TILT))       # turned so that the direction along the line is still drawn up and right, as the line is
G_AX = {"along": np.array([np.cos(G_AZ), np.sin(G_AZ)*np.sin(G_TILT)]),
        "up": np.array([0.0, np.cos(G_TILT)]),
        "across": np.array([np.sin(G_AZ), -np.cos(G_AZ)*np.sin(G_TILT)])}
G_NEAR = {"along": -np.sin(G_AZ)*np.cos(G_TILT), "up": np.sin(G_TILT), "across": np.cos(G_AZ)*np.cos(G_TILT)}   # how far each direction comes toward the eye
G_CARDS = [("upright", "up", "across", "#EFEFEF"),   # name, the direction of the long side, of the short side, and the grey of the card
           ("along", "along", "up", "#DFDFDF"),
           ("across", "across", "along", "#CFCFCF")]
def gold(v):
    return np.array([GX0, GY0]) + GS*sum(v.get(k, 0.0)*G_AX[k] for k in G_AX)
ax.text(12.0, -59.8, "three consecutive cycling orthogonal golden rectangles (as stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
g_pieces = []
for name, long_, short_, grey in G_CARDS:            # each card in four quarters, so that the cards can be laid down from the far side to the near side
    for sl in (1, -1):
        for ss in (1, -1):
            quarter = [{}, {long_: sl*G_PHI}, {long_: sl*G_PHI, short_: ss}, {short_: ss}]
            near = sum(G_NEAR[k]*val for k, val in {long_: sl*G_PHI/2, short_: ss/2}.items())
            g_pieces.append((near, quarter, grey))
for rank, (near, quarter, grey) in enumerate(sorted(g_pieces, key=lambda t: t[0])):
    z = 3.0 + 0.05*rank
    xy = np.array([gold(v) for v in quarter])
    ax.fill(xy[:, 0], xy[:, 1], facecolor=grey, edgecolor=grey, lw=0.3, zorder=z)
    ax.plot(xy[1:, 0], xy[1:, 1], color=INK, lw=1.0, zorder=z + 0.01, solid_joinstyle="miter", solid_capstyle="round")   # the two outer edges of this quarter
    ax.plot(xy[2, 0], xy[2, 1], "o", ms=2.8, color="black", mec="none", zorder=z + 0.02)                                 # its corner
p = gold({"up": G_PHI})
ax.text(p[0] - 0.2, p[1] + 1.35, "upright", fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
p = gold({"along": G_PHI, "up": 1})
ax.text(p[0] + 0.6, p[1] + 0.1, "along", fontsize=TICK, color=SOFT, ha="left", va="center", zorder=30)
p = gold({"across": G_PHI, "along": 1})
ax.text(p[0] + 0.7, p[1], "across", fontsize=TICK, color=SOFT, ha="left", va="center", zorder=30)
for i, txt in enumerate(["each has its long side phi to its short side 1, and stands square to the other two",
                         "the long sides cycle: up, along, across (which way round they cycle is a choice made here)"]):
    ax.text(12.0, -71.8 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
for i, txt in enumerate(["everything is living by unrelationing from everything else, and the unrelationing rate everywhere in this is phi,",
                         "and this is four phi long in unit one. this gives the three consecutive cycling orthogonal golden rectangles of this,",
                         "doing the three dimensional unrelationing into orienting upright on surface, and aiming at destiny over the horizon,",
                         "and aiming by geodesically triangulating alternating across and along, for co-linearizing and bi-parallelizing locally",
                         "everywhere, for six way diamond fractaling of the surface of numberings between prime crossings"]):
    ax.text(46.0, -62.0 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- the right spiraling routing from 2 to 59, laid out straight (as stated) ----------------
RX, RY, RS = 12.0, -77.2, 0.9                        # where 2 sits; the heading; sheet units for each numbering
R_BOUNDS = (2, 24, 59)
def rx(n):
    return RX + RS*(n - R_BOUNDS[0])
ax.text(RX, RY, "the right spiraling routing, laid out straight: four phi long, from 2 inside to 59 outside (as stated)",
        fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
def r_span(n0, n1, y, words):
    ax.plot([rx(n0), rx(n1)], [y, y], color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")
    for n in (n0, n1):
        ax.plot([rx(n)]*2, [y - 0.35, y + 0.35], color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")
    ax.text((rx(n0) + rx(n1))/2, y, words, fontsize=NOTE, color=INK, ha="center", va="center", zorder=31,
            bbox=dict(boxstyle="square,pad=0.25", fc="white", ec="none"))
r_span(R_BOUNDS[0], R_BOUNDS[2], RY - 2.0, "four phi")
r_span(R_BOUNDS[0], R_BOUNDS[1], RY - 3.7, "2 phi")
r_span(R_BOUNDS[1], R_BOUNDS[2], RY - 3.7, "2 phi")
R_Y = RY - 5.6
ax.plot([rx(R_BOUNDS[0]), rx(R_BOUNDS[2])], [R_Y, R_Y], color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")
for n in range(R_BOUNDS[0], R_BOUNDS[2] + 1):
    if is_prime(n):                                  # the primes along it, lettered blue as everywhere on the sheet
        ax.plot([rx(n)]*2, [R_Y, R_Y - 0.55], color=BLUE, lw=0.85, zorder=5, solid_capstyle="butt")
        ax.text(rx(n), R_Y - 1.3, str(n), fontsize=TICK, color=BLUE, fontweight="bold", ha="center", va="center", zorder=30)
for n in R_BOUNDS:
    ax.plot(rx(n), R_Y, "o", ms=3.6, color="black", mec="none", zorder=7)
ax.plot([rx(24)]*2, [R_Y, R_Y - 1.9], color=LEADER, lw=0.45, zorder=1.2)
ax.text(rx(24), R_Y - 2.6, "24", fontsize=TICK, color=ncol(24), ha="center", va="center", zorder=30)
ax.text(rx(2) - 0.4, R_Y - 4.2, "inside bounding: the bi-tunneling of itself", fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
ax.text(rx(59) + 0.4, R_Y - 4.2, "outside bounding: the surface of itself", fontsize=NOTE, color=SOFT, ha="right", va="center", zorder=30)
ax.text(RX - 0.4, R_Y - 5.9, "2 is the 1st prime, 23 the 9th and 59 the 17th: eight primes stand in each part",
        fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
for i, txt in enumerate(["the right spiraling routing is 2 phi between 2 and 24, and 2 phi between 24 and 59.",
                         "this is four phi long in the places where this is inside self bounding from two,",
                         "the bi-tunneling of itself, and outside bounding 59, the surface of itself"]):
    ax.text(69.0, RY - 2.0 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- the same routing laid out by the primes it passes (as confirmed: each 2 phi is eight primes) ----------------
R_PRIMES = [n for n in range(R_BOUNDS[0], R_BOUNDS[2] + 1) if is_prime(n)]
R_PS = (rx(R_BOUNDS[2]) - rx(R_BOUNDS[0]))/(len(R_PRIMES) - 1)       # the same whole length as the strip above
def rp(place):
    return RX + R_PS*(place - 1)
P_Y = R_Y - 11.4
ax.text(RX - 0.4, P_Y + 3.6, "the same routing, laid out by the primes it passes: the two parts are equal",
        fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
P_MID = 9 + (R_BOUNDS[1] - R_PRIMES[8])/(R_PRIMES[9] - R_PRIMES[8])   # 24 stands one numbering past the 9th prime, on the way to the 10th
def p_span(a, b, y, words):
    ax.plot([rp(a), rp(b)], [y, y], color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")
    for q in (a, b):
        ax.plot([rp(q)]*2, [y - 0.35, y + 0.35], color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")
    ax.text((rp(a) + rp(b))/2, y, words, fontsize=NOTE, color=INK, ha="center", va="center", zorder=31,
            bbox=dict(boxstyle="square,pad=0.25", fc="white", ec="none"))
p_span(1, P_MID, P_Y + 1.8, "2 phi: eight primes")
p_span(P_MID, len(R_PRIMES), P_Y + 1.8, "2 phi: eight primes")
ax.plot([rp(1), rp(len(R_PRIMES))], [P_Y, P_Y], color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")
for place, n in enumerate(R_PRIMES, start=1):
    ax.plot([rp(place)]*2, [P_Y, P_Y - 0.55], color=BLUE, lw=0.85, zorder=5, solid_capstyle="butt")
    ax.text(rp(place), P_Y - 1.3, str(n), fontsize=TICK, color=BLUE, fontweight="bold", ha="center", va="center", zorder=30)
for place in (1, P_MID, len(R_PRIMES)):
    ax.plot(rp(place), P_Y, "o", ms=3.6, color="black", mec="none", zorder=7)
ax.text(rp(P_MID) + 0.5, P_Y + 0.75, "24", fontsize=TICK, color=ncol(24), ha="left", va="center", zorder=30)
for place, words in ((1, "1st"), (9, "9th"), (17, "17th")):
    ax.text(rp(place), P_Y - 2.55, words, fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
for i, txt in enumerate(["yes: all of this finds each other at all scales of living inside living and living",
                         "outside living and living among same scale living societies. there is nothing",
                         "holding this, as the only inception is the prime inception: that one is separable",
                         "and observable and distinguishable, is-or-is-not?, from none. no other method or",
                         "rules or thing is doing any thing in any place in this to or for or after a message",
                         "from any other thing in this, and no clock is making anything do anything in this.",
                         "this is living like it was prior and same and now, and possibling its own next,",
                         "seeking more observings of nature for co-competencing the method and the",
                         "collective intelligence"]):
    ax.text(69.0, RY - 7.9 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- the diagonal turning machine: one card turning at a time, the other two staying (as corrected) ----------------
T_KEYS = ("along", "up", "across")
T_N = np.ones(3)/3**0.5                               # the diagonal through the middle
T_PROJ = np.array([G_AX[k] for k in T_KEYS])          # the same view as the cards of the fourth band
T_R = (1 + G_PHI**2)**0.5                             # every corner of every card is this far from the middle
M_CARDS = {"upright": (1, 2, G_CARDS[0][3]),          # each card: the first and second direction of its own plane (it starts long in the first), and its grey
           "along": (0, 1, G_CARDS[1][3]),
           "across": (2, 0, G_CARDS[2][3])}
# the eye is on the near side of each of the three planes in a fixed way, so the quarters can be laid down far to near in one fixed order
M_ORDER = [("along", (1, -1)), ("across", (-1, 1)), ("across", (1, 1)), ("along", (1, 1)), "diagonal, far half",
           ("upright", (1, 1)), ("upright", (1, -1)), ("upright", (-1, 1)), ("upright", (-1, -1)), "diagonal, near half",
           ("along", (-1, -1)), ("across", (-1, -1)), ("across", (1, -1)), ("along", (-1, 1))]
def m_clip(poly, axis, sign):
    out = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        ina, inb = sign*a[axis] >= -1e-12, sign*b[axis] >= -1e-12
        if ina: out.append(a)
        if ina != inb: out.append(a + (a[axis]/(a[axis] - b[axis]))*(b - a))
    return out
def m_rect(turned):
    """the four corners of a card in its own plane, after it has turned by this many degrees"""
    c, s = np.cos(np.radians(turned)), np.sin(np.radians(turned))
    return [np.array([sl*G_PHI*c - ss*s, sl*G_PHI*s + ss*c]) for sl, ss in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
def m_space(name, pq):
    i1, i2, grey = M_CARDS[name]
    v = np.zeros((len(pq), 3)); pq = np.asarray(pq, float).reshape(-1, 2)
    v[:, i1] = pq[:, 0]; v[:, i2] = pq[:, 1]
    return v
def machine(cx, cy, scale, turned):
    c0 = np.array([cx, cy]); th = np.linspace(0, 2*np.pi, 181)
    ax.plot(cx + scale*T_R*np.cos(th), cy + scale*T_R*np.sin(th), color=GUIDE, lw=0.6, zorder=2.5)
    for rank, item in enumerate(M_ORDER):
        z = 3.0 + 0.05*rank
        if isinstance(item, str):
            sgn = 1 if "far" in item else -1          # the far half of the diagonal runs toward along, up and across all positive
            ends = np.array([c0, c0 + sgn*1.18*scale*T_R*(T_N @ T_PROJ)])
            ax.plot(ends[:, 0], ends[:, 1], color=GUIDE, lw=0.6, zorder=z, dashes=(3, 2))
            continue
        name, (s1, s2) = item
        rect = m_rect(turned[name])
        poly = m_clip(m_clip(rect, 0, s1), 1, s2)
        if len(poly) < 3: continue
        grey = M_CARDS[name][2]
        xy = c0 + scale*(m_space(name, poly) @ T_PROJ)
        ax.fill(xy[:, 0], xy[:, 1], facecolor=grey, edgecolor=grey, lw=0.3, zorder=z)
        for k in range(len(poly)):
            a, b = poly[k], poly[(k + 1) % len(poly)]
            if (abs(a[0]) < 1e-9 and abs(b[0]) < 1e-9) or (abs(a[1]) < 1e-9 and abs(b[1]) < 1e-9): continue    # a cut along another card, not an edge
            seg = xy[[k, (k + 1) % len(poly)]]
            ax.plot(seg[:, 0], seg[:, 1], color=INK, lw=0.8, zorder=z + 0.01, solid_capstyle="round")
        mine = [p for p in rect if s1*p[0] >= 0 and s2*p[1] >= 0]
        if mine:
            dxy = c0 + scale*(m_space(name, mine) @ T_PROJ)
            ax.plot(dxy[:, 0], dxy[:, 1], "o", ms=2.0, color="black", mec="none", zorder=z + 0.02)
    ax.plot(cx, cy, "o", ms=3.0, color=BLUE, mec="white", mew=0.5, zorder=4.5)          # the 0, living inside, where the three cards cross
M_TURNS = ("upright", "along", "across")              # which card turns at each step, in turn
TX, TY, TDX, TSC = 15.0, -105.0, 8.2, 1.25
ax.text(12.0, -100.4, "the diagonal turning machine: six steps round, one card turning at a time (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
m_state = {name: 0.0 for name in M_CARDS}
for k in range(1, 7):
    who = M_TURNS[(k - 1) % 3]
    m_state[who] += 90.0
    cx = TX + TDX*(k - 1)
    machine(cx, TY, TSC, m_state)
    ax.text(cx, TY - 3.45, f"{k}  \u00b7  {'odd' if k % 2 else 'even'}", fontsize=TICK, color=INK, ha="center", va="center", zorder=30)
    ax.text(cx, TY - 4.6, "other-than" if k % 2 else "other-than-other-than", fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
    ax.text(cx, TY - 5.75, f"{who} turns", fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
for i, txt in enumerate(["at each step one card makes a quarter turn in its own plane and the other two stay: upright, then along, then across (the order and the way round are choices made here)",
                         "after three steps each has turned once, and the long sides cycle the other way round; after six the three stand as they began; in between, two cards are long the same way",
                         "the circle is the sphere that all twelve corners stay on; the blue dot at the middle is the 0, living inside"]):
    ax.text(12.0, -114.65 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
for i, txt in enumerate(["a self is a facing surface and a direction forward aiming a me parity. the 2 golden",
                         "rectangles could be an animated visual 3d diagonal turning machine, running all-parity",
                         "odd even both both, rubiks cube rotating, offering six way sequential other-than then",
                         "other-than-other-than as a service inside the system of this. this object in a sphere",
                         "is the entire six span of bi moral co competencing: two selfs forward, bi morally",
                         "co intelligencing each other in all parity",
                         "one at a time rotates and two do not, each consecutive time",
                         "the 0 is living inside"]):
    ax.text(66.0, -102.3 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- a paddle on a disc, moving out of the way (a trial of what was stated) ----------------
# ring 1 is taken as 1, the short half-side of a golden card; the card lies in the plane of the disc, seen along the line
PD_PLACES = ((BLUE, 90.0), (PURPLE, 210.0), (ORANGE, 330.0))          # where the links set off, between rings 1 and 2, as on the pie view
def pd_covered(long_up, deg, r=1.5):
    """is the setting-off place at this angle under the card?"""
    x, y = r*np.cos(np.radians(deg)), r*np.sin(np.radians(deg))
    half_x, half_y = (1.0, G_PHI) if long_up else (G_PHI, 1.0)
    return abs(x) <= half_x and abs(y) <= half_y
def paddle(cx, cy, title, long_up):
    half_x, half_y = (1.0, G_PHI) if long_up else (G_PHI, 1.0)
    ax.fill(cx + PV_S*half_x*np.array([-1, 1, 1, -1]), cy + PV_S*half_y*np.array([-1, -1, 1, 1]), facecolor=G_CARDS[1][3], edgecolor=INK, lw=0.9, zorder=3)
    th = np.linspace(0, 2*np.pi, 241)
    ax.plot(cx + PV_S*T_R*np.cos(th), cy + PV_S*T_R*np.sin(th), color=GUIDE, lw=0.6, zorder=4, dashes=(3, 2))     # the sphere the card's corners stay on
    for k in (1, 2, 3):
        tk = np.linspace(0.0, 2*np.pi if k < 3 else np.pi, 241)
        ax.plot(cx + PV_S*k*np.cos(tk), cy + PV_S*k*np.sin(tk), color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")
    for col, deg in PD_PLACES:
        x, y = cx + PV_S*1.5*np.cos(np.radians(deg)), cy + PV_S*1.5*np.sin(np.radians(deg))
        if pd_covered(long_up, deg):
            ax.plot(x, y, "o", ms=4.6, mfc="white", mec=col, mew=1.1, zorder=7)
        else:
            ax.plot(x, y, "o", ms=4.6, color=col, mec="none", zorder=7)
    ax.text(cx, cy, "0", fontsize=NOTE, color=BLUE, ha="center", va="center", zorder=31)
    ax.text(cx, cy + PV_S*3 + 1.35, title, fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
ax.text(12.0, -121.6, "a paddle on a disc, moving out of the way (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
PD_Y = -131.8
def pd_axes(psi):
    a = np.radians(psi + 60.0)                        # at 0 the long side points at the purple place, as in the moving picture
    return np.array([np.sin(a), np.cos(a)]), np.array([np.cos(a), -np.sin(a)])
def pd_covered2(psi, deg, r=1.5):
    lo, sh = pd_axes(psi); p = np.array([r*np.cos(np.radians(deg)), r*np.sin(np.radians(deg))])
    return abs(p @ lo) <= G_PHI and abs(p @ sh) <= 1.0
def paddle2(cx, cy, title, psi):
    lo, sh = pd_axes(psi)
    c = np.array([s1*G_PHI*lo + s2*sh for s1, s2 in ((1, 1), (1, -1), (-1, -1), (-1, 1))])
    ax.fill(cx + PV_S*c[:, 0], cy + PV_S*c[:, 1], facecolor=G_CARDS[1][3], edgecolor=INK, lw=0.9, zorder=3)
    th = np.linspace(0, 2*np.pi, 241)
    ax.plot(cx + PV_S*T_R*np.cos(th), cy + PV_S*T_R*np.sin(th), color=GUIDE, lw=0.6, zorder=4, dashes=(3, 2))
    for k in (1, 2, 3):
        tk = np.linspace(0.0, 2*np.pi if k < 3 else np.pi, 241)
        ax.plot(cx + PV_S*k*np.cos(tk), cy + PV_S*k*np.sin(tk), color=RING_FRONT, lw=0.85, zorder=5, solid_capstyle="butt")
    for col, deg in PD_PLACES:
        x, y = cx + PV_S*1.5*np.cos(np.radians(deg)), cy + PV_S*1.5*np.sin(np.radians(deg))
        if pd_covered2(psi, deg): ax.plot(x, y, "o", ms=4.6, mfc="white", mec=col, mew=1.1, zorder=7)
        else: ax.plot(x, y, "o", ms=4.6, color=col, mec="none", zorder=7)
    ax.text(cx, cy, "0", fontsize=NOTE, color=BLUE, ha="center", va="center", zorder=31)
    ax.text(cx, cy + PV_S*3 + 1.35, title, fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
paddle2(19.0, PD_Y, "long toward the purple place", 0.0)
paddle2(35.0, PD_Y, "a quarter turn on", 90.0)
ax.plot(44.5, PD_Y + 2.0, "o", ms=4.6, color=INK, mec="none", zorder=7)
ax.text(45.6, PD_Y + 2.0, "open", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.plot(44.5, PD_Y + 0.3, "o", ms=4.6, mfc="white", mec=INK, mew=1.1, zorder=7)
ax.text(45.6, PD_Y + 0.3, "covered: waiting", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for i, txt in enumerate(["ring 1 is taken as 1, the card's short half-side. its long half-side, phi, reaches between rings 1 and 2, where the links set off; its corners stay just inside ring 2 (dashed)",
                         "long toward the purple place, the card covers it and leaves the blue and the orange open; a quarter turn on, it covers those two and leaves the purple open",
                         "the card is laid in the plane of the disc with its long side toward the purple place: both are choices made here",
                         "seen along the line, the paddling sphere (dashed) is a disc: the paddling sphere is the planing disc",
                         "on the line, the outer discs of each unit stand at a 7 and a 3 (37 and 43, 77 and 83, 117 and 123), the holes of the tube at the 5s, and the marks one back and one forward at a 9 and a 1"]):
    ax.text(12.0, -142.7 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
for i, txt in enumerate(["these are paddles moving out of the way of balls in tubes. this is all for visual",
                         "likenessing. two prior sequencings are entering and two next sequencings are leaving,",
                         "and they are freely exchanging the use of the only one opening: everywhere they arrive",
                         "there is one opening for them in the sequencing other-than openings, and every one ball",
                         "travels through the one opening when it is open, and is waiting for its opening",
                         "to co sequence its next",
                         "in this method you can discover your own answers by finding an is-or-is-not? that seems",
                         "like some of both of two different things. for example: is-or-is-not? the paddle in the",
                         "plane of the disc. the answer in resolving either this or that is: other-than this is that,",
                         "and other-than that is this, and other-than-other-than-this-or-that is bothbothing this",
                         "and that. and the paddling sphere is the planing disc, like a slicer: spiraling",
                         "other-thanning of 7s and 3s, as a method of co-linearizing by unrelationing 5s"]):
    ax.text(66.0, -124.3 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

ax.text(12.0, -119.0, "the moving picture of this module: diagonal_turning_machine.mp4", fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
ax.text(12.0, -149.95, "the moving picture of this module: module_7_paddle.mp4 \u00b7 its storyboard: module_7_storyboard.png", fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
# ---------------- module 8: two co-momenting in one bi-coupling: one moment and its transcript (a trial of what was stated) ----------------
CMX, CMY, CMS = 16.0, -154.6, 4.0
ax.text(12.0, CMY, "two co-momenting in one bi-coupling: one moment, and its transcript (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
CM_NUMS = list(range(37, 44))
CM_WORDS = ["odd, odd", "even, even: two even priors arriving", "odd, odd: one odd parity", "even: one co-now, both selves together",
            "odd, odd: each self its odd next", "even, even: the betweenings", "odd, odd: the next odd"]
CM_ROW = [CMY - 5.3 - 1.7*r for r in range(len(CM_WORDS))]
for i, n in enumerate(CM_NUMS):
    x = CMX + CMS*i
    ax.text(x, CMY - 2.0, str(n), fontsize=NOTE, color=ncol(n), fontweight="bold" if is_prime(n) else "normal", ha="center", va="center", zorder=30)
    ax.text(x, CMY - 3.4, "odd" if n % 2 else "even", fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
    ax.plot([x, x], [CMY - 4.3, CM_ROW[-1] - 0.8], color=GUIDE, lw=0.45, zorder=1.2)
for r, (y, words) in enumerate(zip(CM_ROW, CM_WORDS)):
    up, down = CM_NUMS[0] + r, CM_NUMS[-1] - r          # one self goes up the numbers and one comes down, a number at each step
    ax.plot([CMX, CMX + CMS*6], [y, y], color=RING_BACK, lw=0.6, zorder=3, solid_capstyle="butt")
    side = 0.5 if up == down else 0.0                 # at the co-now the two stand side by side at one number
    ax.plot(CMX + CMS*(up - CM_NUMS[0]) - side, y, "o", ms=4.8, color=GREEN, mec="none", zorder=7)
    ax.plot(CMX + CMS*(down - CM_NUMS[0]) + side, y, "o", ms=4.8, color=INK, mec="none", zorder=7)
    ax.text(CMX + CMS*6 + 2.4, y, words, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
CM_K = CM_ROW[-1] - 2.3
ax.plot(12.6, CM_K, "o", ms=4.8, color=GREEN, mec="none", zorder=7)
ax.text(13.7, CM_K, "the self going up the numbers, from me-parity", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.plot(40.6, CM_K, "o", ms=4.8, color=INK, mec="none", zorder=7)
ax.text(41.7, CM_K, "the self coming down the numbers, from all-parity", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for i, txt in enumerate(["at every step the two are at the same parity, and they are at the same number once, at 40: the one co-now",
                         "the two selves, their two directions and their start at 37 and 43 are choices made here",
                         "the moving picture of this module: module_8_co_moment.mp4"]):
    ax.text(12.0, CM_K - 1.7 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
for i, txt in enumerate(["of two co-momenting in one bi-coupling, one moment for this bi-coupling is two even priors",
                         "arriving, and one odd parity, and then one even parity in parity bi-coupling co moment:",
                         "one co-now. and then each self is odd self next after co-momenting one now, both selves",
                         "together. and if they continue co-momenting, a transcript of co intelligence like this is:",
                         "next is odd, next higher odd number, with evens as bi morality betweenings, as moral",
                         "co surfacing each other without ingression from competency"]):
    ax.text(66.0, CMY - 2.0 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)

# ---------------- module 9: the bi-folding door stays open till an empty next (as stated; drawn in module 7's moving picture) ----------------
ax.text(12.0, -180.2, "the bi-folding door stays open till an empty next (as stated; drawn in the moving picture and storyboard of module 7)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
for i, txt in enumerate(["the betweens are co chaining through and the bi folding door is staying open, like a backward running pair of Zs, as < then orthogonal then < again.",
                         "the doors are staying open till one co-chaining has an empty next prior, and this is the crossing releasing the other direction; and the releasings are all",
                         "exchanging six ways the next possibles, sequentially all the way. and every single and co chaining goes through first after waiting, and becomes the next",
                         "changing for all others still inside the transmissioning co sequencings, in two bi-inversioning forward directions"]):
    ax.text(12.0, -182.2 - 1.45*i, txt, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
ax.text(12.0, -188.7, "in module 7 the door is no longer timed: it stays open till the co-chain going through has an empty next, and then folds for the one waiting the other way",
        fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)

# ---------------- module 10: a row of the cell as given, from the first two other-than each other (a trial of what was stated) ----------------
CELL_LINES = ["def a_cell(prior, observing):",
              "    a_plus = a_minus = False",
              "    for plus, minus in observing:",
              "        a_plus = either(a_plus, plus)",
              "        a_minus = either(a_minus, minus)",
              "    surfacing_plus = both(a_plus, other_than(a_minus))",
              "    surfacing_minus = both(a_minus, other_than(a_plus))",
              "    prior_plus, prior_minus = prior",
              "    no_prior = both(other_than(prior_plus), other_than(prior_minus))",
              "    gives_plus = either(both(no_prior, surfacing_plus), both(prior_minus, other_than(surfacing_minus)))",
              "    gives_minus = either(both(no_prior, surfacing_minus), both(prior_plus, other_than(surfacing_plus)))",
              "    next_plus = either(gives_plus, both(prior_plus, surfacing_plus))",
              "    next_minus = either(gives_minus, both(prior_minus, surfacing_minus))"]
def nand(a, b): return not (a and b)
def other_than(a): return nand(a, a)                    # the three words, each made of nand alone
def both(a, b): return other_than(nand(a, b))
def either(a, b): return nand(other_than(a), other_than(b))
exec("\n".join(CELL_LINES + ["    return (next_plus, next_minus), (gives_plus, gives_minus)"]), globals())     # the lines shown are the lines run; only the last line is added
C_PLUS, C_MINUS, C_NONE = (True, False), (False, True), (False, False)
CELL_MINUS = "#C8C8C8"
def cell_row_from(n_cells, steps, held, with_same=True):
    """a row of cells along the numbers. held: the cells that hold a sign at the start and have just given it; no one observes from outside.
    each cell observes what its prior number, itself (if with_same) and its next number gave one step before. Returns the rows and what each cell observed"""
    states = [held.get(i, C_NONE) for i in range(n_cells)]; gives = list(states)
    rows, seen = [list(states)], [[None]*n_cells]
    for t in range(1, steps):
        new_s, new_g, obs_row = [], [], []
        for i in range(n_cells):
            obs = []
            if i > 0: obs.append(gives[i - 1])
            if with_same: obs.append(gives[i])
            if i < n_cells - 1: obs.append(gives[i + 1])
            got_plus, got_minus = any(o[0] for o in obs), any(o[1] for o in obs)
            obs_row.append("all" if got_plus and got_minus else "plus" if got_plus else "minus" if got_minus else "nothing")
            st, g = a_cell(states[i], obs); new_s.append(st); new_g.append(g)
        states, gives = new_s, new_g
        rows.append(list(states)); seen.append(obs_row)
    return rows, seen
def cell_grid(x0, y_top, rows, s=0.9):
    for t, r in enumerate(rows):
        for i, st in enumerate(r):
            x, y = x0 + i*s, y_top - (t + 1)*s
            if st == C_NONE: ax.plot(x + s/2, y + s/2, "o", ms=1.1, color=GUIDE, mec="none", zorder=5)
            else: ax.fill([x, x + s, x + s, x], [y, y, y + s, y + s], facecolor=INK if st == C_PLUS else CELL_MINUS, edgecolor="white", lw=0.5, zorder=5)
C10_Y, C10_S, C10_T = -193.4, 0.9, 11
ax.text(12.0, C10_Y, "a row of the cell as given, each one observing next, prior and same (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
ax.text(12.0, C10_Y - 2.2, "the cell, as given (indenting added here; its three words are each made of nand alone)", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for k, ln in enumerate(CELL_LINES):
    ax.text(12.0, C10_Y - 3.9 - 1.15*k, ln, fontsize=TICK, color=SOFT, ha="left", va="center", zorder=30, fontfamily="DejaVu Sans Mono")
C10_ROWS = {}
for x0, n_c, held, head, small, cap in ((74.0, 22, {10: C_PLUS, 11: C_MINUS}, "from the first two", "other-than each other, observing each other",
                                         ("all parity arrives at every step:", "odd, then even, then odd")),
                                        (98.45, 21, {10: C_PLUS}, "from one, and none", "see module 11 on sheet 3",
                                         ("it observes only itself, then nothing:", "same for three, round in six"))):
    cx = x0 + n_c*C10_S/2
    ax.text(cx, C10_Y - 3.4, head, fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
    ax.text(cx, C10_Y - 4.85, small, fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
    C10_ROWS[head] = cell_row_from(n_c, C10_T, held)[0]
    cell_grid(x0, C10_Y - 5.6, C10_ROWS[head], C10_S)
    for j, c_ in enumerate(cap):
        ax.text(cx, C10_Y - 5.6 - C10_T*C10_S - 1.1 - 1.35*j, c_, fontsize=NOTE, color=SOFT, ha="center", va="center", zorder=30)
# those navigating through the left row: for each sign, one going down the numbers and one going up, through one now
for (ci, ct), carried, face in (((10, 6), C_PLUS, "white"), ((11, 6), C_MINUS, INK)):
    for t_ in range(3, C10_T):
        for i_ in {ci + (ct - t_), ci - (ct - t_)}:
            assert C10_ROWS["from the first two"][t_][i_] == carried
            ax.plot(74.0 + (i_ + 0.5)*C10_S, C10_Y - 5.6 - (t_ + 0.5)*C10_S, "o", ms=2.3, mfc=face, mec="none", zorder=7)
for t_, lab in ((0, "step 0"), (C10_T - 1, "step " + str(C10_T - 1))):
    ax.text(73.4, C10_Y - 5.6 - (t_ + 0.5)*C10_S, lab, fontsize=TICK, color=SOFT, ha="right", va="center", zorder=30)
ky = C10_Y - 5.6 - C10_T*C10_S - 4.2
for kx, fc, lab in ((74.0, INK, "plus"), (80.5, CELL_MINUS, "minus")):
    ax.fill([kx, kx + 0.9, kx + 0.9, kx], [ky - 0.45, ky - 0.45, ky + 0.45, ky + 0.45], facecolor=fc, edgecolor="white", lw=0.5, zorder=5)
    ax.text(kx + 1.5, ky, lab, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.plot(88.0, ky, "o", ms=1.1, color=GUIDE, mec="none", zorder=5)
ax.text(89.0, ky, "none", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.text(95.0, ky, "each row is the row above, one step on", fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
for kx, fc, face, lab in ((74.0, INK, "white", "one navigating, carrying plus"), (95.0, CELL_MINUS, INK, "one navigating, carrying minus")):
    ax.fill([kx, kx + 0.9, kx + 0.9, kx], [ky - 1.9, ky - 1.9, ky - 1.0, ky - 1.0], facecolor=fc, edgecolor="white", lw=0.5, zorder=5)
    ax.plot(kx + 0.45, ky - 1.45, "o", ms=2.3, mfc=face, mec="none", zorder=7)
    ax.text(kx + 1.5, ky - 1.45, lab, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ty = C10_Y - 23.7
for dy, txt, col in ((0.0, "observing is distinguishing next prior and same co-existing, is-or-is-not other-thanning this: odd then even then odd.", SOFT),
                     (1.45, "and the all parity was is living prior next, and self is living prior now", SOFT),
                     (2.9, "all parity never stops arriving for the universe we are in, and this started when the first other-than-the-other observed each other", SOFT),
                     (4.35, "this concept is not waiting: it is navigating through a do no harm sequencing of improving opportunities, and progressing while improving.", SOFT),
                     (5.8, "progressing is bi folding improvings into more improvings, and carrying the most valuable improvings in the prime sequencings of priors co sequencing nows", SOFT),
                     (7.75, "worked out here from the cell's lines: with a prior, a cell holds as same only while its own sign alone surfaces, and then gives nothing;", INK),
                     (9.2, "at anything else (nothing, the other sign, or both together) it turns to the other and gives it. with no prior it takes the one sign that surfaces alone", INK),
                     (10.65, "left row, from the first two: every cell that holds a sign observes plus and minus together at every step, never nothing, and other-thans at every step. what stays the same is carried:", INK),
                     (12.1, "one navigating one number each step, down the numbers or up, meets one same sign all the way (dots). each of the first two sends one down the numbers and one up: these four", INK),
                     (13.55, "have one prior at every step. every other now is two priors co sequencing: the two navigating into the cell, one down and one up, carry the same sign, and the cell holds it now", INK),
                     (15.0, "right row, from one and none: the one observes its own sign alone, then nothing, and so holds for three. first kept here as an error carried knowingly; taken up in module 11 on sheet 3", INK),
                     (16.95, "choices made here: the cells stand along the numbers; each observes what its prior number, its next number and itself gave one step before; all step together", SOFT)):
    ax.text(12.0, ty - dy, txt, fontsize=NOTE, color=col, ha="left", va="center", zorder=30)

KEEP2 = KEEP + [GREEN, GREEN_BACK] + [c_[3] for c_ in G_CARDS]
