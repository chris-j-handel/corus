
# ================ sheet 5: statements and trials, as numbered modules, continued ================
import os, pathlib
_scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
exec(compile((_scratch / "sheet_code.py").read_text(encoding="utf-8"), "sheet_code.py", "exec"), globals())    # sheet 1's code: its colours, sizes and helpers are used here
plt.close(fig)
from matplotlib.patches import FancyBboxPatch, Ellipse
XLIM5, YLIM5 = (6.0, 119.5), (-197.9, -7.6)
FIG_W5 = 7.2*(XLIM5[1] - XLIM5[0])/67.0               # the same size of drawing and lettering as the other sheets
FIG_H5 = FIG_W5*(YLIM5[1] - YLIM5[0])/(XLIM5[1] - XLIM5[0])
fig = plt.figure(figsize=(FIG_W5, FIG_H5))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_aspect("equal"); ax.set_xlim(*XLIM5); ax.set_ylim(*YLIM5)
set_frame(ax, "none"); ax.set_xticks([]); ax.set_yticks([])
ax.text(12.0, -9.5, "sheet 5: statements and trials, as modules, continued (modules 1 to 10: sheet 2; 11 to 15: sheet 3; 16 to 19: sheet 4; 23 on: sheet 7 on; sheet 1 is the device and its views)", fontsize=BASE, color=SOFT, ha="left", va="center", zorder=30)
MODULE5 = ((20, -12.4), (21, -118.3), (22, -152.0))
for n, y in MODULE5:
    ax.add_patch(Circle((9.0, y), 1.05, facecolor="white", edgecolor=INK, lw=0.6, zorder=30))
    ax.text(9.0, y, str(n), fontsize=NOTE, color=INK, fontweight="bold", ha="center", va="center", zorder=31)

# ---------------- module 20: a living +1 passing through 53 to 61: a pair of 59 61 flappers and a single me (two photographs, redrawn as read) ----------------
M20_Y = -12.4
M20_TEXT = [
    (0.0, 'this is how a living +1 can pass through 53 to 61 and leave as a same or next +1. this device is a pair of 59 61 flappers and a single me and an all spin universe of odd even odd', SOFT),
    (1.45, 'me is living at 53 in this device and me +1 is living right of 0 and 0 is bi even. me is (plus, one, odd, right). this is a triple as 1 only exists with all parity or 0 0 0 or all where 0 is bi other than all. this is', SOFT),
    (2.9, 'the bi tri volution stable form atom of living in this universal all parity', SOFT),
    (4.35, '53 is still living as 01 and the geodesic traveling through is not changing 01 living me. it is advancing over 59 to 61 as a skip to the next universe, rather than same existing me when nothing arrives', SOFT),
    (5.8, 'living and traveling through as opportunity to change or other-than opportunity to change. and this is just the ending of the prime co-chaining crossing the other orthogonal prior to me in the crossing', SOFT),
    (7.25, 'next', SOFT),
    (8.7, '+1 is a traveling geodesic just rising from 51 to 53 and me is 000111 living at 53. the +1 can go through the left pair of 00s or the right pair of 0s, so just left of center or just right of center for the three', SOFT),
    (10.15, '0s left of the three 111s living and same existing at 53, and this is how the geodesics migrate to all parity', SOFT),
    (11.6, 'the geodesic me arrives as a sequential prior and arrives up to down as 10111000 or 10111010, and the tail of this is the second other-than where geodesic me passes left or right', SOFT),
    (13.05, "1000 is same-existing now. both the geodesic and 53 travel through each other as same existing each's", SOFT),
    (14.5, 'ten is 1010. this is one eight and one two', SOFT),
    (16.45, 'as read from the two photographs: 53, the single me, stands on the main spin axis with 0 at its left and 1 at its right. each flapper is the twins 59 and 61 on a spin axis of its own; the left one is lettered', INK),
    (17.9, '0 0 and the right one 1 1. read across as lettered, the nest is 0 0 0, me, 1 1 1: three 0s at the left of me and three 1s at its right, with 0 written at the upper left and all 1 1 1 at the upper right', INK),
    (19.35, 'in the list the twins come between the 53s in turn, as 59 61 and then as 61 59. the hand marks, read from the photograph enlarged: a band runs down the 8s and 4s places. twin joins the last two', INK),
    (20.8, 'places of a 59 to the 8s and 4s places of the 61 beside it: both are 1 1. pair joins the last two places of a 61 to the 8s and 4s places of the 53 after it: both are 0 1. open is written at every 53, and at', INK),
    (22.25, 'each 61 that follows a 53', INK),
    (23.7, 'the 4s place of the list, read from the top down through its first eight rows, is 1 0 1 1 1 0 1 0, as stated. the other arrival, 1 0 1 1 1 0 0 0, differs from it in one place only, the seventh, and the seventh', INK),
    (25.15, 'row is 53. rows 5 to 9 of the list are 61 59 53 59 61, the nest read down: so the seventh row is the 53 at the centre of the nest, where me is living', INK),
    (26.6, 'ten is one eight and one two, as stated: the last four places of an arrival are worth 8, 4, 2 and 1, down rows 5 to 8. the eight stands at row 5, the 61 that begins the nest, and the two at row 7, the 53 at', INK),
    (28.05, 'its centre. so 1 0 1 0 is 1 0 0 0 with the one two more, and that two is the one place where the arrivals differ, where the geodesic and 53 travel through each other', INK),
    (29.5, "1 0 0 0 is 8 in twos, and same existing already stands at 8 on three sheets: sheet 1 letters 8 as now-same-existing, among the file's names; the only now of module 11 runs 0, +1, −1, 2, 3, 5, 4, 6, 7, 8,", INK),
    (30.95, 'same existing; and module 22 has 4×8 as same existing', INK),
    (32.4, 'checked: 53 is a single prime; 59 and 61 are twins. written in twos, 53 and 61 both end 0 1, and 59 ends 1 1. from 53 to 61 one place only changes, the 8s, so the 0 1 is not changed; 59 and 61 differ in', INK),
    (33.85, 'two places, the 4s and the 2s, and 53 and 59 in three', INK),
    (35.3, '51, 52 and 53 end 1 1, 0 0 and 0 1 in twos, as 23, 24 and 25 do: so rising from 51 to 53 passes −1, 0, +1, read as in module 21. 51 is 110011, which reads the same both ways', INK),
    (36.75, 'of any twin pair one ends 0 1 and the other 1 1. on the ring planes of sheet 1 the twins that stand, 13 and 17, are the ones that end 0 1, and the ones left out, 11 and 19, end 1 1. the link 43 goes the', INK),
    (38.2, 'other way: it ends 1 1, and its twin 41, which is no link, ends 0 1', INK),
    (39.65, 'read backwards in twos, as the boundary reads of module 19 are read out and back: 43 is 53 and 47 is 61, the last two primes of the spans; 37 is 41, 23 is 29, and 11 is 13. 7, 17 and 31 read the same', INK),
    (41.1, 'both ways. 19 and 59 read back as 25 and 55, which are no primes', INK),
    (43.05, 'redrawn from two photographs: grey is as printed there, ink is as added by hand. the band and the rings in the list are redrawn as read from the photograph enlarged; two small marks above the', SOFT),
    (44.5, 'flappers are not read. added here, at the right of the list: the two arrivals, what their last four places are worth, and the bracket of the nest. a reading made here, not given: at the seventh row 53 and', SOFT),
    (45.95, 'the geodesic travel through each other and each stays as it is, 53 with its 1 in the 4s place and the geodesic with its 0; so the list does not change when the arrival is 1 0 1 1 1 0 0 0. not yet shown:', SOFT),
    (47.4, 'what flaps; what odd even odd names; what the next universe is; and which crossing the prime co-chaining ends at. six is stated since: module 24, on sheet 7', SOFT),
]
ax.text(12.0, M20_Y, "a living +1 passing through 53 to 61: a pair of 59 61 flappers and a single me (two photographs, redrawn as read)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
# the first photograph: the nest as printed (grey), with what was added by hand (ink)
M20_CY = M20_Y - 22.0
for m20_x0, m20_x1, m20_h in ((13.0, 63.0, 8.2), (22.5, 53.5, 5.6), (33.3, 42.7, 2.3)):        # the three printed boxes: the pair of 61s, the pair of 59s, the 53
    ax.add_patch(FancyBboxPatch((m20_x0, M20_CY - m20_h), m20_x1 - m20_x0, 2*m20_h, boxstyle="round,pad=0,rounding_size=1.2", facecolor="none", edgecolor=GUIDE, lw=0.6, zorder=2))
for m20_x, m20_n in ((18.5, 61), (26.0, 59), (50.0, 59), (57.5, 61)):
    ax.text(m20_x, M20_CY + 0.7, str(m20_n), fontsize=NOTE, color=SOFT, ha="center", va="center", zorder=9)
ax.text(38.0, M20_CY, "53", fontsize=NOTE, color=SOFT, ha="center", va="center", zorder=9)
ax.text(13.0, M20_CY - 10.6, "53 living between a pair of 59s, inside a pair of 61s — the nest 61 ( 59 ( 53 ) 59 ) 61", fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
for m20_x0, m20_x1, m20_ax, m20_v in ((15.0, 29.5, 22.25, "0"), (46.5, 61.0, 53.75, "1")):      # the two flappers, each with a spin axis of its own
    ax.plot([m20_x0, m20_x1, m20_x1, m20_x0, m20_x0], [M20_CY - 3.6, M20_CY - 3.6, M20_CY + 3.8, M20_CY + 3.8, M20_CY - 3.6], color=INK, lw=0.9, zorder=4, solid_joinstyle="miter")
    ax.plot([m20_ax, m20_ax], [M20_CY - 5.0, M20_CY + 5.8], color=INK, lw=0.9, zorder=4, solid_capstyle="butt")
    ax.text(m20_ax + 0.85, M20_CY + 0.1, "spin axis", fontsize=TICK, color=INK, rotation=90, ha="center", va="center", zorder=9)
    for m20_x in (m20_x0 + 3.5, m20_x1 - 3.5):
        ax.text(m20_x, M20_CY - 1.9, m20_v, fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
ax.plot([38.0, 38.0], [M20_CY + 2.3, M20_CY + 13.6], color=INK, lw=0.9, zorder=4, solid_capstyle="butt")       # the main spin axis, through the 53
ax.plot([38.0, 38.0], [M20_CY - 4.6, M20_CY - 9.4], color=INK, lw=0.9, zorder=4, solid_capstyle="butt")
ax.text(38.9, M20_CY + 10.6, "spin axis", fontsize=NOTE, color=INK, rotation=90, ha="center", va="center", zorder=9)
ax.text(35.2, M20_CY, "0", fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
ax.text(40.8, M20_CY, "1", fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
ax.text(38.0, M20_CY - 3.5, "me", fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
ax.text(14.0, M20_CY + 10.2, "0", fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
ax.add_patch(Ellipse((57.0, M20_CY + 10.2), 9.4, 2.5, facecolor="none", edgecolor=INK, lw=0.9, zorder=4))
ax.text(57.0, M20_CY + 10.2, "all 1 1 1", fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
# the nest read across, as lettered by hand: 0 0 0, me, 1 1 1
M20_ACROSS = (("61", "0"), ("59", "0"), ("", "0"), ("53", "me"), ("", "1"), ("59", "1"), ("61", "1"))
ax.text(13.0, M20_Y - 38.6, "across the nest, as lettered:", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for m20_j, (m20_top, m20_val) in enumerate(M20_ACROSS):
    m20_x = 31.0 + 2.6*m20_j
    ax.fill([m20_x, m20_x + 2.6, m20_x + 2.6, m20_x], [M20_Y - 39.7, M20_Y - 39.7, M20_Y - 37.5, M20_Y - 37.5], facecolor="white", edgecolor=INK if m20_val == "me" else GUIDE, lw=0.9 if m20_val == "me" else 0.5, zorder=3 if m20_val == "me" else 2)
    ax.text(m20_x + 1.3, M20_Y - 38.6, m20_val, fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
    if m20_top:
        ax.text(m20_x + 1.3, M20_Y - 36.5, m20_top, fontsize=TICK, color=SOFT, ha="center", va="center", zorder=9)
# the two ways through, as stated: between the left pair of 0s, or between the right pair
for m20_gx in (31.0 + 2.6, 31.0 + 2*2.6):
    ax.annotate("", xy=(m20_gx, M20_Y - 39.9), xytext=(m20_gx, M20_Y - 41.7), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=6)
ax.text(31.0 + 1.5*2.6, M20_Y - 42.7, "+1 can go through here, or here", fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
# travelling through, as stated: from 53 over 59 to 61; the 0 1 of me is not changed
M20_GEO = ((53, 40.0), (59, 56.0), (61, 72.0))
M20_GY = M20_Y - 47.0
ax.text(13.0, M20_GY, "travelling through, as stated:", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for m20_n, m20_x in M20_GEO:
    m20_bits = format(m20_n, "06b"); m20_me = m20_bits[-2:] == "01"
    ax.text(m20_x - 1.6, M20_GY, str(m20_n), fontsize=NOTE, color=SOFT, ha="right", va="center", zorder=9)
    for m20_j, m20_b in enumerate(m20_bits):
        ax.text(m20_x + 1.0*m20_j, M20_GY, m20_b, fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
    ax.plot([m20_x + 3.45, m20_x + 5.55, m20_x + 5.55, m20_x + 3.45, m20_x + 3.45], [M20_GY - 0.9, M20_GY - 0.9, M20_GY + 0.9, M20_GY + 0.9, M20_GY - 0.9], color=INK if m20_me else GUIDE, lw=0.9 if m20_me else 0.5, zorder=4, solid_joinstyle="miter")    # the last two places
    if m20_me:
        ax.text(m20_x + 4.5, M20_GY - 2.0, "me", fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
        ax.add_patch(Ellipse((m20_x + 2.0, M20_GY), 0.95, 1.3, facecolor="none", edgecolor=INK, lw=0.6, zorder=8))       # the 8s place: the one place that changes from 53 to 61
ax.annotate("", xy=(76.5, M20_GY + 1.0), xytext=(44.5, M20_GY + 1.0), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7, connectionstyle="arc3,rad=-0.19"), zorder=6)
ax.text(60.5, M20_GY + 5.0, "over 59 to 61: the 0 1 is not changed", fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
# the second photograph: the list as printed (grey), with open, twin and pair as added by hand (ink)
M20_LIST = [53, 59, 61, 53, 61, 59, 53, 59, 61, 53, 61, 59, 53, 59, 61, 53]
M20_OPEN = (0, 3, 4, 6, 9, 10, 12, 15)                 # the rows beside which open is written
M20_X0 = 78.0
def m20_row_y(i): return M20_Y - 5.0 - 1.55*i
for m20_i, m20_n in enumerate(M20_LIST):
    m20_y = m20_row_y(m20_i)
    ax.text(M20_X0 - 2.0, m20_y, "+", fontsize=NOTE, color=SOFT, ha="center", va="center", zorder=9)
    for m20_j, m20_b in enumerate(format(m20_n, "08b")):
        ax.text(M20_X0 + 1.0*m20_j, m20_y, m20_b, fontsize=NOTE, color=SOFT, ha="center", va="center", zorder=9)
    ax.text(M20_X0 + 10.6, m20_y, str(m20_n), fontsize=NOTE, color=SOFT, ha="center", va="center", zorder=9)
    if m20_i in M20_OPEN:
        ax.text(M20_X0 + 13.4, m20_y, "open", fontsize=NOTE, color=INK, ha="left", va="center", zorder=9)
for m20_i in range(15):
    m20_a, m20_b = M20_LIST[m20_i], M20_LIST[m20_i + 1]
    m20_word = "twin" if {m20_a, m20_b} == {59, 61} else ("pair" if (m20_a, m20_b) == (61, 53) else None)
    if m20_word is None:
        continue
    m20_ya, m20_yb = m20_row_y(m20_i), m20_row_y(m20_i + 1)
    ax.plot([M20_X0 - 3.0, M20_X0 - 3.5, M20_X0 - 3.5, M20_X0 - 3.0], [m20_ya, m20_ya, m20_yb, m20_yb], color=INK, lw=0.7, zorder=4, solid_joinstyle="miter")
    ax.text(M20_X0 - 4.0, (m20_ya + m20_yb)/2, m20_word, fontsize=NOTE, color=INK, ha="right", va="center", zorder=9)
    m20_last, m20_mid = (m20_i, m20_i + 1) if m20_a in (59, 61) and (m20_word == "pair" or m20_a == 59) else (m20_i + 1, m20_i)      # the row whose last two places are ringed, and the row whose 8s and 4s places are ringed
    ax.add_patch(Ellipse((M20_X0 + 6.5, m20_row_y(m20_last)), 1.95, 1.3, facecolor="none", edgecolor=INK, lw=0.6, zorder=8))
    ax.add_patch(Ellipse((M20_X0 + 4.5, m20_row_y(m20_mid)), 1.95, 1.3, facecolor="none", edgecolor=INK, lw=0.6, zorder=8))
M20_BAND = (M20_X0 + 3.5, M20_X0 + 5.5)               # the band drawn by hand down the list: either side of the 8s and 4s places
for m20_bx in M20_BAND:
    ax.plot([m20_bx, m20_bx], [m20_row_y(15) - 0.8, m20_row_y(0) + 0.8], color=INK, lw=0.5, zorder=4, solid_capstyle="butt")
ax.annotate("", xy=(M20_X0 + 5.0, m20_row_y(0) + 0.9), xytext=(M20_X0 + 5.0, m20_row_y(0) + 2.6), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=6)
M20_ENDS = ('ends 1 0 0 0: same-existing now', 'ends 1 0 1 0: one eight and one two', 'boxed: the last four places', 'ringed: not as in the list')
ax.text(M20_X0 + 6.0, m20_row_y(15) - 2.1, "the 4s place, read from the top down: " + " ".join(format(m20_n, "08b")[5] for m20_n in M20_LIST[:8]), fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
M20_TAIL = (4, 7)                                     # the last four of the first eight rows: the tail of the arrival
M20_ARRIVE = (("10111000", M20_X0 + 19.5, ("arrives", "as")), ("10111010", M20_X0 + 23.5, ("or", "as")))      # the two arrivals as stated, set beside the first eight rows of the list
for m20_bits, m20_ax, m20_head in M20_ARRIVE:
    ax.text(m20_ax, m20_row_y(0) + 2.9, m20_head[0], fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
    ax.text(m20_ax, m20_row_y(0) + 1.55, m20_head[1], fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
    for m20_i, m20_b in enumerate(m20_bits):
        ax.text(m20_ax, m20_row_y(m20_i), m20_b, fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
        if m20_b != format(M20_LIST[m20_i], "08b")[5]:           # ringed where the arrival is not as the list's own 4s place
            ax.add_patch(Circle((m20_ax, m20_row_y(m20_i)), 0.6, facecolor="none", edgecolor=INK, lw=0.6, zorder=8))
    ax.plot([m20_ax - 0.85, m20_ax + 0.85, m20_ax + 0.85, m20_ax - 0.85, m20_ax - 0.85], [m20_row_y(M20_TAIL[1]) - 0.75, m20_row_y(M20_TAIL[1]) - 0.75, m20_row_y(M20_TAIL[0]) + 0.75, m20_row_y(M20_TAIL[0]) + 0.75, m20_row_y(M20_TAIL[1]) - 0.75], color=INK, lw=0.9, zorder=9, solid_joinstyle="miter")
M20_WORTH = (8, 4, 2, 1)                              # what the last four places of an arrival are worth, read down
ax.text(M20_X0 + 24.75, m20_row_y(M20_TAIL[0] - 1), "worth", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for m20_i, m20_w in enumerate(M20_WORTH):
    ax.text(M20_X0 + 25.7, m20_row_y(M20_TAIL[0] + m20_i), str(m20_w), fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
m20_nx = M20_X0 + 27.6                                 # rows 5 to 9: the nest, read down
ax.plot([m20_nx - 0.5, m20_nx, m20_nx, m20_nx - 0.5], [m20_row_y(4), m20_row_y(4), m20_row_y(8), m20_row_y(8)], color=INK, lw=0.7, zorder=4, solid_joinstyle="miter")
ax.text(m20_nx + 0.8, m20_row_y(6) + 0.75, "the nest:", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.text(m20_nx + 0.8, m20_row_y(6) - 0.75, " ".join(str(m20_n) for m20_n in M20_LIST[4:9]), fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for m20_i, m20_txt in enumerate(M20_ENDS):
    ax.text(M20_X0 + 18.4, m20_row_y(10 + m20_i), m20_txt, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for m20_dy, m20_txt, m20_col in M20_TEXT:
    ax.text(12.0, M20_Y - 53.0 - m20_dy, m20_txt, fontsize=NOTE, color=m20_col, ha="left", va="center", zorder=30)

# ---------------- module 21: +1 conceived at 23 24 25 and born at -1 0 +1 2 3 (a trial of what was stated) ----------------
M21_Y = -118.3
M21_TEXT = [
    (0.0, '+1 is conceived at 23 24 25 and born at −1 0 +1 2 3, starting the new living in the new now', SOFT),
    (1.95, 'as stated before: −1 is at 23, 0 at 24, and 1 at the front face of me at 25 (sheet 1, the band of diamonds). the five −1 0 1 2 3 are the self assembling five of module 11 (sheet 3). and there is only one 0', INK),
    (3.4, 'checked: in twos 23, 24 and 25 end 1 1, 0 0 and 0 1. 24 is six fours, so 23 is one less than a four and 25 is one more: read so, the last two places say −1, 0, +1, as stated. 25 ends 0 1, as the living me', INK),
    (4.85, 'of module 20 does. in three places, 23 ends 1 1 1 and 24 ends 0 0 0', INK),
    (6.3, 'in the new now 2 ends 1 0, and 3 ends 1 1 as 23 does: so the five are the four endings in turn, come back to the first', INK),
    (8.25, 'a reading made here, not given: the last two places in twos taken as −1, 0, +1 and 2, with −1 given the ending of 23. on the line of sheet 1 the walk, as guessed again, puts the 2 and the 3 of the new', SOFT),
    (9.7, 'now at 37 and 40', SOFT),
]
ax.text(12.0, M21_Y, "+1 conceived at 23 24 25 and born at " + MINUS + "1 0 +1 2 3: the new living in the new now (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
for m21_lab, m21_dy in (("conceived at", 5.0), ("in twos", 6.9), ("born at: the new now", 12.0), ("its last two places", 14.4)):
    ax.text(13.0, M21_Y - m21_dy, m21_lab, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
M21_BORN = ((-1, 40.0), (0, 48.0), (1, 56.0), (2, 64.0), (3, 72.0))       # the born five, and where each is drawn
for m21_n, m21_cx in ((23, 40.0), (24, 48.0), (25, 56.0)):               # the three it is conceived at, each above the one stated for it
    ax.text(m21_cx, M21_Y - 5.0, str(m21_n), fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
    for m21_j, m21_b in enumerate(format(m21_n, "05b")):
        ax.text(m21_cx + 0.9*(m21_j - 2), M21_Y - 6.9, m21_b, fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
    ax.plot([m21_cx + 0.45, m21_cx + 2.25, m21_cx + 2.25, m21_cx + 0.45, m21_cx + 0.45], [M21_Y - 7.75, M21_Y - 7.75, M21_Y - 6.05, M21_Y - 6.05, M21_Y - 7.75], color=INK, lw=0.7, zorder=4, solid_joinstyle="miter")
    ax.annotate("", xy=(m21_cx, M21_Y - 10.6), xytext=(m21_cx, M21_Y - 8.3), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=6)
for m21_n, m21_cx in M21_BORN:
    ax.fill([m21_cx - 1.6, m21_cx + 1.6, m21_cx + 1.6, m21_cx - 1.6], [M21_Y - 13.2, M21_Y - 13.2, M21_Y - 10.8, M21_Y - 10.8], facecolor="white", edgecolor=INK, lw=0.8, zorder=3)
    ax.text(m21_cx, M21_Y - 12.0, (MINUS + "1") if m21_n < 0 else ("+1" if m21_n == 1 else str(m21_n)), fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
    ax.text(m21_cx, M21_Y - 14.4, " ".join(format(m21_n % 4, "02b")), fontsize=NOTE, color=SOFT, ha="center", va="center", zorder=9)
for m21_dy, m21_txt, m21_col in M21_TEXT:
    ax.text(12.0, M21_Y - 18.5 - m21_dy, m21_txt, fontsize=NOTE, color=m21_col, ha="left", va="center", zorder=30)

# ---------------- module 22: three systems, 4x6, 4x8 and 4x10, explored as separate runnings in the device (a trial of what was stated) ----------------
M22_Y = -152.0
M22_TEXT = [
    (0.0, '4x6 alternating with 4x10 is same existing 4x8 strips of surface. 4x6 and 4x10 are not strips. each is a different aspect of the geometrical sequential logic. treat them as three systems and explore them', SOFT),
    (1.45, 'as separate runnings in the device', SOFT),
    (3.4, 'explored here: three runnings from the one 0 along the line of sheet 1, by sixes, by eights and by tens; every fourth landing is drawn taller, at the 24s, the 32s and the 40s. the eights and the tens land', INK),
    (4.85, 'together at 40, 80, 120 and 160, the unit planes, and nowhere else. the sixes and the eights land together every 24, the sixes and the tens every 30, and all three only at 120', INK),
    (6.3, 'under each ring plane: how far it stands from the nearest landing of each running. by eights and by tens every unit reads the same, −3 0 +3: in tens these are the 7 and the 3 of each unit. by sixes the', INK),
    (7.75, 'three units differ: 40 reads +1 −2 +1, 80 reads −1 +2 −1, and 120 reads 3 0 3', INK),
    (9.2, 'a 4×6 and a 4×10 together are 64, the same as two 4×8; 64 is where six places in twos are full', INK),
    (11.15, 'taking 4×6, 4×8 and 4×10 as four sixes, four eights and four tens is a choice made here. this module first drew 4×6 and 4×10 as strips, beside a table of 21 by 21: both pictures are taken off, since', SOFT),
    (12.6, 'they are not strips. what the 4 is, and what each running carries, is not yet shown', SOFT),
    (14.55, 'stated since, in module 20: 1000 is same-existing now, and ten is 1010, one eight and one two', SOFT),
]
ax.text(12.0, M22_Y, "three systems, 4×6, 4×8 and 4×10, explored as separate runnings in the device (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
def m22_x(t): return 34.0 + 0.48*t
M22_RUN = ((6, -8.4, "by sixes: four make 24"), (8, -11.6, "by eights: four make 32"), (10, -14.8, "by tens: four make 40"))
for m22_c in RING_SETS:                                # the ring planes of sheet 1, set out along one line
    ax.plot([m22_x(m22_c)]*2, [M22_Y - 5.4, M22_Y - 22.6], color=GUIDE, lw=0.4, zorder=1)
    ax.text(m22_x(m22_c), M22_Y - 4.5 + (1.15 if m22_c in (40, 80, 120) else 0.0), str(m22_c), fontsize=TICK, color=ncol(m22_c), fontweight="bold" if is_prime(m22_c) else "normal", ha="center", va="center", zorder=30)
for m22_k, m22_dy, m22_lab in M22_RUN:                 # each running: a landing at every step from the one 0, every fourth drawn taller
    m22_y = M22_Y + m22_dy
    ax.text(12.0, m22_y + 0.4, m22_lab, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
    ax.plot([m22_x(0), m22_x(160)], [m22_y, m22_y], color=INK, lw=0.6, zorder=3, solid_capstyle="butt")
    for m22_t in range(0, 161, m22_k):
        ax.plot([m22_x(m22_t)]*2, [m22_y, m22_y + (1.15 if m22_t % (4*m22_k) == 0 else 0.55)], color=INK, lw=0.7, zorder=4, solid_capstyle="butt")
        m22_with = [m22_j for m22_j in (6, 8, 10) if m22_j != m22_k and m22_t % m22_j == 0]
        if m22_t > 0 and m22_with:                     # a landing shared with one other running: a ring; shared by all three: a filled dot
            ax.plot(m22_x(m22_t), m22_y - 0.8, "o", ms=3.2, mfc=INK if len(m22_with) == 2 else "white", mec=INK, mew=0.6, zorder=6)
def m22_off(t, k):
    """how far t stands from the nearest landing of the running by k: on it 0, after it +, before it -, and midway between two the plain number"""
    r = t % k
    return "0" if r == 0 else (str(r) if 2*r == k else ("+" + str(r) if 2*r < k else MINUS + str(k - r)))
for m22_j, (m22_k, m22_lab) in enumerate(((6, "from the nearest six"), (8, "from the nearest eight"), (10, "from the nearest ten"))):
    m22_y = M22_Y - 18.2 - 1.5*m22_j
    ax.text(12.0, m22_y, m22_lab, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
    for m22_c in RING_SETS:
        ax.text(m22_x(m22_c), m22_y, m22_off(m22_c, m22_k), fontsize=TICK, color=INK, ha="center", va="center", zorder=30, bbox=dict(boxstyle="square,pad=0.08", fc="white", ec="none"))
ax.text(12.0, M22_Y - 23.6, "as lettered on sheet 1", fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
for m22_c, m22_word in ((40, "me"), (80, "bi-coupling"), (120, "all-parity")):
    ax.text(m22_x(m22_c), M22_Y - 23.6, m22_word, fontsize=NOTE, color=SOFT, ha="center", va="center", zorder=30)
ax.plot(12.6, M22_Y - 25.7, "o", ms=3.2, mfc="white", mec=INK, mew=0.6, zorder=6)
ax.text(13.6, M22_Y - 25.7, "a landing shared with one other running", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.plot(38.6, M22_Y - 25.7, "o", ms=3.2, mfc=INK, mec=INK, mew=0.6, zorder=6)
ax.text(39.6, M22_Y - 25.7, "shared by all three", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for m22_dy, m22_txt, m22_col in M22_TEXT:
    ax.text(12.0, M22_Y - 29.0 - m22_dy, m22_txt, fontsize=NOTE, color=m22_col, ha="left", va="center", zorder=30)

KEEP5 = KEEP
