
# ================ sheet 7: statements and trials, as numbered modules, continued ================
import os, pathlib
_scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
exec(compile((_scratch / "sheet_code.py").read_text(encoding="utf-8"), "sheet_code.py", "exec"), globals())    # sheet 1's code: its colours, sizes and helpers are used here
plt.close(fig)
from matplotlib.patches import FancyBboxPatch, Ellipse
XLIM7, YLIM7 = (6.0, 119.5), (-171.8 - 1737/START_PX_PER_UNIT, -7.6)      # the bottom as it stood, -171.8, and a whole number of pixels more: nothing above is drawn anew
FIG_W7 = 7.2*(XLIM7[1] - XLIM7[0])/67.0               # the same size of drawing and lettering as the other sheets
FIG_H7 = FIG_W7*(YLIM7[1] - YLIM7[0])/(XLIM7[1] - XLIM7[0])
fig = plt.figure(figsize=(FIG_W7, FIG_H7))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_aspect("equal"); ax.set_xlim(*XLIM7); ax.set_ylim(*YLIM7)
set_frame(ax, "none"); ax.set_xticks([]); ax.set_yticks([])
ax.text(12.0, -9.5, "sheet 7: statements and trials, as modules, continued (modules 20 to 22 are on sheet 5; sheet 6 shows the flow of the concepts; sheet 1 is the device and its views)", fontsize=BASE, color=SOFT, ha="left", va="center", zorder=30)
MODULE7 = ((23, -12.4), (24, -68.4), (25, -145.2), (26, -174.9))
for n, y in MODULE7:
    ax.add_patch(Circle((9.0, y), 1.05, facecolor="white", edgecolor=INK, lw=0.6, zorder=30))
    ax.text(9.0, y, str(n), fontsize=NOTE, color=INK, fontweight="bold", ha="center", va="center", zorder=31)

# ---------------- module 23: six cycling, flipper flipper flipper, living at every odd number; and 4xing (a trial of what was stated) ----------------
M23_Y = -12.4
M23_TEXT = [
    (0.0, 'six cycling is the flipper flipper flipper passaging device for living +1s. this six cycling is living at every odd number. it is living inside four and eight and sixteen and 64 and 256 and 2048, and 4xing the', SOFT),
    (1.45, 'natural torusing surface into more granular pixelatings, like zooming in and out, as the aiming is to separate two other thans in the focal length of interest', SOFT),
    (3.4, 'above: the odd numbers from 1 to 63, each lettered with how it stands by sixes: one more than a six, midway between two sixes, or one less. the three come in turn at every odd number. every prime', INK),
    (4.85, 'above 3 stands at one more or one less, never midway (checked to 2048). twins are always the one less and the one more round one six: 5 7, 11 13, 17 19, 29 31, 41 43, 59 61. a single is a prime', INK),
    (6.3, 'whose partner across the six is no prime: 23, 37, 47, 53', INK),
    (7.75, 'on sheet 1 the three units carry the three in turn: 37 and 43 are one more, 77 and 83 one less, 117 and 123 midway. the powers of two read −2 and +2 by sixes, in turn; the unit planes 40, 80 and 160', INK),
    (9.2, 'read −2, +2, −2, and 120 reads 0', INK),
    (10.65, 'below: 4xing drawn as one square cut four times finer, again and again: 4, 16, 64, 256. of the numbers named, 8 and 2048 are doublings between these (8 is twice 4; 2048 is twice 1024)', INK),
    (12.6, 'a reading made here: the three flippers are taken as the three ways an odd number stands by sixes. what each flipper does to a living +1 passing, and which two other-thans the aiming separates, is', SOFT),
    (14.05, 'not yet shown', SOFT),
]
ax.text(12.0, M23_Y, "six cycling, flipper flipper flipper, living at every odd number; and 4xing the surface (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
def m23_x(n): return 30.0 + 2.75*(n - 1)/2            # where the odd number n is drawn
M23_A = M23_Y - 7.6
for m23_lab, m23_dy in (("by sixes", 2.3), ("the odd numbers", 0.0), ("the sixes between", -2.5), ("the powers of two", -4.7), ("these by sixes", -6.2)):
    ax.text(12.0, M23_A + m23_dy, m23_lab, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for m23_n in range(1, 64, 2):                          # each odd number: midway between two sixes is toned; one more and one less are white
    m23_r = m23_n % 6
    ax.fill([m23_x(m23_n) - 1.15, m23_x(m23_n) + 1.15, m23_x(m23_n) + 1.15, m23_x(m23_n) - 1.15], [M23_A - 1.1, M23_A - 1.1, M23_A + 1.1, M23_A + 1.1], facecolor=BACK_FILL if m23_r == 3 else "white", edgecolor=GUIDE, lw=0.5, zorder=2)
    ax.text(m23_x(m23_n), M23_A, str(m23_n), fontsize=TICK, color=ncol(m23_n), fontweight="bold" if is_prime(m23_n) else "normal", ha="center", va="center", zorder=9)
    ax.text(m23_x(m23_n), M23_A + 2.3, {1: "+1", 3: "3", 5: MINUS + "1"}[m23_r], fontsize=TICK, color=SOFT, ha="center", va="center", zorder=9)
for m23_s in range(6, 64, 6):                          # each six stands between its one less and its one more
    ax.plot([m23_x(m23_s)]*2, [M23_A - 1.6, M23_A + 1.6], color=INK, lw=0.9, zorder=4, solid_capstyle="butt")
    ax.text(m23_x(m23_s), M23_A - 2.5, str(m23_s), fontsize=TICK, color=INK, ha="center", va="center", zorder=9)
for m23_p in (4, 8, 16, 32, 64):
    ax.plot(m23_x(m23_p), M23_A - 3.7, "^", ms=3.4, color=INK, mec="none", zorder=5)
    ax.text(m23_x(m23_p), M23_A - 4.7, str(m23_p), fontsize=TICK, color=INK, ha="center", va="center", zorder=9)
    ax.text(m23_x(m23_p), M23_A - 6.2, {2: "+2", 4: MINUS + "2"}[m23_p % 6], fontsize=TICK, color=SOFT, ha="center", va="center", zorder=9)
# below: 4xing, as one square cut four times finer, again and again
M23_B = M23_Y - 19.0
ax.text(12.0, M23_B - 4.6, "4xing: one square,", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.text(12.0, M23_B - 6.05, "cut finer", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for m23_j, m23_g in enumerate((2, 4, 8, 16)):
    m23_sx = 32.0 + 17.0*m23_j
    for m23_k in range(1, m23_g):
        ax.plot([m23_sx + 11.0*m23_k/m23_g]*2, [M23_B - 11.0, M23_B], color=GUIDE, lw=0.3, zorder=2)
        ax.plot([m23_sx, m23_sx + 11.0], [M23_B - 11.0*m23_k/m23_g]*2, color=GUIDE, lw=0.3, zorder=2)
    ax.plot([m23_sx, m23_sx + 11.0, m23_sx + 11.0, m23_sx, m23_sx], [M23_B - 11.0, M23_B - 11.0, M23_B, M23_B, M23_B - 11.0], color=INK, lw=0.7, zorder=4, solid_joinstyle="miter")
    ax.text(m23_sx + 5.5, M23_B - 12.3, str(m23_g*m23_g), fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
    if m23_j < 3:
        ax.annotate("", xy=(m23_sx + 15.6, M23_B - 5.5), xytext=(m23_sx + 12.4, M23_B - 5.5), arrowprops=dict(arrowstyle="-|>", color=GUIDE, lw=0.7, shrinkA=0, shrinkB=0, mutation_scale=6), zorder=6)
        ax.text(m23_sx + 14.0, M23_B - 4.3, "×4", fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
for m23_dy, m23_txt, m23_col in M23_TEXT:
    ax.text(12.0, M23_Y - 36.5 - m23_dy, m23_txt, fontsize=NOTE, color=m23_col, ha="left", va="center", zorder=30)

# ---------------- module 24: 0 -1 1 2 3 0 is six, five where there is a same-existing, and its inversioning at N: N as 2, and N as 0 next (a trial of what was stated) ----------------
M24_Y = -68.4
M24_TEXT = [
    (0.0, '0 −1 1 2 3 0 is six when there is a +1 living 10111010 and five where there is a same-existing a 1 0 living 10111000. all this is the inversioning of this at N N−1 N+1 N−2 N−3 N where there is a −1', SOFT),
    (1.45, 'living in the 3333s', SOFT),
    (2.9, 'N is 2', SOFT),
    (4.35, 'N is 0 next. try this', SOFT),
    (6.3, 'above, as stated: the six in turn, and its inversioning at N in turn; under them the same with N as 2, and with N as 0 next: 0 −1 1 −2 −3 0. with N as 0 the first three places and the last are the very', INK),
    (7.75, 'places of the six, in the same turn; only the 2 and the 3 are turned over, to −2 and −3', INK),
    (9.2, 'so the six and its inversioning at 0 go through the places −3 to 3, with the one 0 at the centre. both go first to −1 and then to +1; then the six goes on above +1, and its inversioning goes on below −1.', INK),
    (10.65, 'with N as 2 the round goes through the same places as the six: turning over at 2 keeps +1 where it is, the 0 and the 2 change places, and so do the −1 and the 3', INK),
    (12.1, 'written in twos in eight places, −1 is 1 1 1 1 1 1 1 1, which in fours is 3 3 3 3; −2 is 3 3 3 2 and −3 is 3 3 3 1. so the places below the 0 are the ones written with 3 3 3: taken here as the 3333s, where a', INK),
    (13.55, '−1 is living', INK),
    (15.0, 'with the 0 at eight, lettered same-existing now, the places are 5 to 11. the six comes to ten and then to eleven; its inversioning at 0 comes to six and then to five. ten is one eight and one two, as stated', INK),
    (16.45, 'in module 20, and six is one eight less one two', INK),
    (18.4, 'readings made here, not given: N is 0 next is taken as N being 0, tried next after 2. six and five were read here at first as how many turns a round has, though numbers are locations and not counts', SOFT),
    (19.85, '(sheet 1): they are also shown as places, where the inversioning comes to with the 0 at eight. as stated since, at first contact (sheet 0): is the offered six a living thing or a report from some observer of', SOFT),
    (21.3, 'some other thing. another reading, not drawn: N as the next 0 after the 0; with the 0s at four and eight it gives the same round at eight, 8 7 9 6 5 8. not yet shown: what a 1 0 living is; where the 0 and', SOFT),
    (22.75, 'N stand on the line of sheet 1', SOFT),
]
ax.text(12.0, M24_Y, "0 " + MINUS + "1 1 2 3 0 is six, five where there is a same-existing, and the inversioning of this at N: N as 2, and N as 0 next (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
def m24_box(x, y, txt, w, fill="white", heavy=False):
    ax.fill([x - w/2, x + w/2, x + w/2, x - w/2], [y - 1.1, y - 1.1, y + 1.1, y + 1.1], facecolor=fill, edgecolor=INK if heavy else GUIDE, lw=1.0 if heavy else 0.5, zorder=3 if heavy else 2)
    ax.text(x, y, txt, fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
def m24_s(v): return (MINUS + str(-v)) if v < 0 else str(v)           # a number as lettered
def m24_p(v): return "+1" if v == 1 else m24_s(v)
def m24_t(txt, x, y, col=None, ha="center"): ax.text(x, y, txt, fontsize=NOTE, color=INK if col is None else col, ha=ha, va="center", zorder=9)
M24_SIX = (0, -1, 1, 2, 3, 0)                                          # as stated, in turn
M24_AT_2 = tuple(2 + m24_v for m24_v in (0, -1, 1, -2, -3, 0))         # its inversioning at N, as stated, in turn, with N as 2
M24_AT_0 = tuple(0 + m24_v for m24_v in (0, -1, 1, -2, -3, 0))         # and with N as 0, next
M24_A = M24_Y - 5.0
for m24_lab, m24_dy in (("as stated, in turn", 0.0), ("its inversioning at N", -4.0), ("with N as 2", -8.0), ("with N as 0, next", -12.0)):
    m24_t(m24_lab, 12.0, M24_A + m24_dy, ha="left")
for m24_i in range(6):
    m24_box(36.0 + 4.6*m24_i, M24_A, m24_s(M24_SIX[m24_i]), 4.0)
    m24_box(36.0 + 4.6*m24_i, M24_A - 4.0, ("N", "N" + MINUS + "1", "N+1", "N" + MINUS + "2", "N" + MINUS + "3", "N")[m24_i], 4.0)
    m24_box(36.0 + 4.6*m24_i, M24_A - 8.0, m24_s(M24_AT_2[m24_i]), 4.0)
    m24_box(36.0 + 4.6*m24_i, M24_A - 12.0, m24_s(M24_AT_0[m24_i]), 4.0)
for m24_txt, m24_dy in (("six, when there is a +1 living: 1 0 1 1 1 0 1 0", 0.75), ("five, where there is a same-existing, a 1 0 living: 1 0 1 1 1 0 0 0", -0.75), ("where there is a " + MINUS + "1 living in the 3333s", -4.0),
                        ("N is 2: the places of the six", -8.0), ("N is 0 next: only the 2 and the 3 are turned over", -12.0)):
    m24_t(m24_txt, 64.5, M24_A + m24_dy, ha="left")
# the places -3 to 3, with the one 0 at the centre: when each round comes to each, how each is written, and the same with the 0 at eight
M24_B = M24_Y - 24.8
M24_PLACES = (-3, -2, -1, 0, 1, 2, 3)
M24_ORD = ("1st", "2nd", "3rd", "4th", "5th", "6th")
def m24_x(i): return 41.0 + 11.5*i                     # where the i-th of the places is drawn
def m24_comes(seq, v): return ", ".join(M24_ORD[m24_k] for m24_k in range(6) if seq[m24_k] == v)
m24_t("the places, with the one 0 at the centre", 12.0, M24_B + 3.3, SOFT, "left")
for m24_lab, m24_dy in (("the places", 0.0), ("comes, in the six", -2.7), ("comes, with N as 2", -4.8), ("comes, with N as 0", -6.9), ("in twos, eight places", -9.6), ("the same in fours", -11.7), ("with the 0 at eight", -14.4), ("in twos", -16.5), ("lettered before", -18.6)):
    m24_t(m24_lab, 12.0, M24_B + m24_dy, ha="left")
for m24_i, m24_v in enumerate(M24_PLACES):
    m24_box(m24_x(m24_i), M24_B, m24_p(m24_v), 5.0, heavy=(m24_v == 0))
    m24_t(m24_comes(M24_SIX, m24_v), m24_x(m24_i), M24_B - 2.7)
    m24_t(m24_comes(M24_AT_2, m24_v), m24_x(m24_i), M24_B - 4.8)
    m24_t(m24_comes(M24_AT_0, m24_v), m24_x(m24_i), M24_B - 6.9)
    m24_t(format(m24_v % 256, "08b"), m24_x(m24_i), M24_B - 9.6, SOFT)
    m24_t(" ".join(str(((m24_v % 256) >> m24_sh) & 3) for m24_sh in (6, 4, 2, 0)), m24_x(m24_i), M24_B - 11.7, SOFT)
    m24_t(str(8 + m24_v), m24_x(m24_i), M24_B - 14.4)
    m24_t(format(8 + m24_v, "04b"), m24_x(m24_i), M24_B - 16.5, SOFT)
for m24_v, m24_lab, m24_dy in ((0, "same-existing now", -18.6), (1, "next-co-discovering", -20.3), (2, "one eight and one two", -18.6)):
    m24_t(m24_lab, m24_x(m24_v + 3), M24_B + m24_dy, SOFT)
for m24_dy, m24_txt, m24_col in M24_TEXT:
    ax.text(12.0, M24_Y - 48.5 - m24_dy, m24_txt, fontsize=NOTE, color=m24_col, ha="left", va="center", zorder=30)

# ---------------- module 25: N is 2, bi-inversionings of all-parity, from N+1 as 3 (a trial of what was stated) ----------------
M25_Y = -145.2
M25_TEXT = [
    (0.0, 'N is 2 bi-inversionings of all-parity from N+1 as 3 −1 from N +1', SOFT),
    (1.95, 'with N as 2, N+1 is 3 and N−1 is +1. in twos 3 is 1 1, both places 1: all-parity; and −1 ends the same way (module 21). module 11 letters −1 as all-parity backwards', INK),
    (3.4, 'above: all-parity with one place turned over is 1 0, which is 2, N, or 0 1, which is +1; with both places turned over it is 0 0, the 0. one less each time, the four come in turn: 3, N, +1, 0', INK),
    (4.85, 'the two arrivals of module 20 end at N, 1 0, and at the 0, 0 0. with both places turned over these are 0 1 and 1 1: +1, and all-parity', INK),
    (6.8, 'readings made here, not given: bi-inversionings is taken as the two places of all-parity, each turned over or not; and the statement is read as all-parity standing at N+1, as 3 and as −1, with N one', SOFT),
    (8.25, 'below it and +1 one below N. not yet shown: where N as 0 next stands', SOFT),
]
ax.text(12.0, M25_Y, "N is 2: bi-inversionings of all-parity, from N+1 as 3, " + MINUS + "1 from N, +1 (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
# all-parity, 1 1, with neither place, one place or both places turned over; one less each time
M25_A = M25_Y - 7.5
M25_TURN = {"neither place": 0, "the 1s place": 1, "the 2s place": 2, "both places": 3}
M25_FOUR = ((3, "neither place", "3, and " + MINUS + "1", "all-parity: N+1"), (2, "the 1s place", "2", "N"), (1, "the 2s place", "+1", "N" + MINUS + "1"), (0, "both places", "0", "the one 0"))
for m25_lab, m25_dy in (("of all-parity, turned over", 3.0), ("in twos, two places", 0.0), ("which is", -2.8), ("with N as 2", -4.9)):
    m24_t(m25_lab, 12.0, M25_A + m25_dy, ha="left")
for m25_i, (m25_v, m25_turn, m25_is, m25_n) in enumerate(M25_FOUR):
    m25_x = 44.0 + 19.0*m25_i
    assert m25_v == 3 ^ M25_TURN[m25_turn] == 3 - m25_i             # all-parity with those places turned over; and one less each time
    m24_t(m25_turn, m25_x, M25_A + 3.0, SOFT)
    m24_box(m25_x, M25_A, " ".join(format(m25_v, "02b")), 6.0, heavy=(m25_v == 3))
    m24_t(m25_is, m25_x, M25_A - 2.8)
    m24_t(m25_n, m25_x, M25_A - 4.9)
    if m25_i < 3:
        ax.annotate("", xy=(m25_x + 14.6, M25_A), xytext=(m25_x + 4.4, M25_A), arrowprops=dict(arrowstyle="-|>", color=GUIDE, lw=0.7, shrinkA=0, shrinkB=0, mutation_scale=6), zorder=6)
        ax.text(m25_x + 9.5, M25_A + 1.0, "one less", fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
for m25_dy, m25_txt, m25_col in M25_TEXT:
    ax.text(12.0, M25_Y - 16.0 - m25_dy, m25_txt, fontsize=NOTE, color=m25_col, ha="left", va="center", zorder=30)

# ---------------- module 26: every newborn me-parity is a 0 1 0 1 1 0 1 0 beginning: explored as not long enough, as too long, and place by place (a trial of what was stated) ----------------
M26_Y = -174.9
M26_TEXT = [
    (0.0, 'every newborn me-parity is a 01011010 beginning. explore this as not long enough or too long or digitally possibly not correct. the first of this is the beginning of all intelligence. first needed is no thing', SOFT),
    (1.45, '0. distracting things prevent the beginning of this with no thing. the notion that no thing is not value is the greatest incompetencing in the universe. the most valuable thing for intelligence is the', SOFT),
    (2.9, 'orienting thing of no thing as an all-parity beginning in co sequencing with your universe of aiming interest in co linearizing orthogonal to me parities of many one things from as other-thans no thing.', SOFT),
    (4.35, 'the other-than-other-thans of these me parity things are their directions away from no thing. starting with no thing is the most intelligent thing', SOFT),
    (6.3, 'above, the row is read as me-parity in turn, odd 1 and even 0. no thing, then conceived at 23 24 25, then born at −1 0 +1 2, fits all eight: the row is 0, then 1 0 1 twice, then 0. places 2 to 5 are 1 0 1 1,', INK),
    (7.75, 'stated on sheet 1 as the origin of all +1 selfs: here they are conceived, 1 0 1, meeting the first of born. the two 1s side by side are 25 and −1', INK),
    (9.2, 'the arrival (module 20) also holds 1 0 1 twice and ends in 0: it has a 1 between the two, where the row has a 0 in front. both end 1 0 1 0, ten, one eight and one two', INK),
    (11.15, 'readings made here, not given: me-parity is taken as odd or even, the 1s place, of each number in turn, as the arrival is the 4s place of the list read down. read so, the row cannot tell the two fits apart,', SOFT),
    (12.6, 'nor the 4 from the 0. not yet shown: what the eight places are places of; whether the eighth is the 2 of born, or no thing again', SOFT),
]
ax.text(12.0, M26_Y, "every newborn me-parity is a 0 1 0 1 1 0 1 0 beginning: explored as not long enough, as too long, and place by place (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M26_ROW = "01011010"                                        # as stated
M26_BORN = (0, 23, 24, 25, -1, 0, 1, 2, 3)                  # no thing; conceived at 23 24 25; born at -1 0 +1 2 3 (module 21, as stated)
M26_SIX = (0, 1, -1, 2, 3, 4)                               # the six, in turn (sheet 0, as stated)
M26_ARRIVE = "10111010"                                     # the arrival with a +1 living (module 20, as stated)
M26_OUT, M26_BACK = "100101", "101001"                      # the boundary reads of the spans (module 19, as given)
M26_OVER = "".join("1" if m26_c == "0" else "0" for m26_c in M26_ROW)       # the row with each place turned over
def m26_x(i): return 36.0 + 4.6*i                           # where the i-th place is drawn
def m26_me(v): return str(v % 2)                            # odd 1, even 0
assert "".join(m26_me(m26_v) for m26_v in M26_BORN[:8]) == M26_ROW          # no thing, conceived, born as far as the 2: all eight places
assert "".join(m26_me(m26_v) for m26_v in M26_SIX) == M26_ROW[2:]           # the six in turn: the last six places
assert M26_OVER[:6] == M26_BACK and M26_OVER[2:] == M26_OUT                 # turned over: back, then out, sharing their middle four places
def m26_dashed(x, y, txt):                                  # a place that is not in the row as stated
    ax.fill([x - 2.0, x + 2.0, x + 2.0, x - 2.0], [y - 1.1, y - 1.1, y + 1.1, y + 1.1], facecolor="white", edgecolor=GUIDE, lw=0.5, linestyle=(0, (2.5, 2.0)), zorder=2)
    ax.text(x, y, txt, fontsize=NOTE, color=SOFT, ha="center", va="center", zorder=9)
M26_A = M26_Y - 5.5
M26_B, M26_C, M26_D, M26_E = M26_A - 6.2, M26_A - 10.4, M26_A - 15.2, M26_A - 20.8
for m26_lab, m26_y in (("as stated", M26_A), ("no thing, conceived, born", M26_B), ("the six, in turn", M26_C), ("the arrival, +1 living", M26_D), ("each place turned over", M26_E)):
    m24_t(m26_lab, 12.0, m26_y, ha="left")
for m26_i in range(9):
    ax.text(m26_x(m26_i), M26_A + 2.2, str(m26_i + 1), fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)         # the places, numbered
for m26_i in range(8):
    m24_box(m26_x(m26_i), M26_A, M26_ROW[m26_i], 4.0, heavy=(m26_i == 0))
    m24_box(m26_x(m26_i), M26_B, m24_p(M26_BORN[m26_i]) if abs(M26_BORN[m26_i]) == 1 else str(M26_BORN[m26_i]), 4.0, heavy=(m26_i == 0))
    m24_box(m26_x(m26_i), M26_D, M26_ARRIVE[m26_i], 4.0, fill=(BACK_FILL if M26_ARRIVE[m26_i] != M26_ROW[m26_i] else "white"))
    m24_box(m26_x(m26_i), M26_E, M26_OVER[m26_i], 4.0)
m26_dashed(m26_x(8), M26_A, m26_me(M26_BORN[8])); m26_dashed(m26_x(8), M26_B, str(M26_BORN[8]))
for m26_lab, m26_cx in (("no thing", m26_x(0)), ("conceived", m26_x(2)), ("born", m26_x(6))):
    m24_t(m26_lab, m26_cx, M26_B + 2.3, SOFT)
for m26_i, m26_v in enumerate(M26_SIX):
    m24_box(m26_x(m26_i + 2), M26_C, m24_p(m26_v) if abs(m26_v) == 1 else str(m26_v), 4.0, heavy=(m26_i == 0))
for m26_a, m26_b, m26_side, m26_lab in ((0, 5, 1.0, "back"), (2, 7, -1.0, "out")):                  # the two boundary reads, each over its six places
    m26_by = M26_E + 1.75*m26_side
    ax.plot([m26_x(m26_a) - 2.0, m26_x(m26_a) - 2.0, m26_x(m26_b) + 2.0, m26_x(m26_b) + 2.0], [m26_by - 0.45*m26_side, m26_by, m26_by, m26_by - 0.45*m26_side], color=SOFT, lw=0.6, zorder=4, solid_joinstyle="miter")
    m24_t(m26_lab + " " + " ".join(M26_BACK if m26_lab == "back" else M26_OUT), (m26_x(m26_a) + m26_x(m26_b))/2, m26_by + 1.0*m26_side, SOFT)
M26_NOTES = (('begins with 0: no thing first. reads alike from either end;', 'the second four is the first four, each place turned over'), ('odd 1, even 0, of each in turn: fits all 8 places. not long', 'enough by one, if born runs on to its 3: a ninth place, 1'), ('fits the last 6 places. too long by two, if the row is the six', 'alone. the 4 and the 0 are both even: written alike here'), ('place by place: the last 5 places agree; the first 3 are', 'each turned over (shaded)'), ('its first 6 places are the back read, and its last 6 the out', 'read, of the spans (module 19)'))
for m26_y, m26_pair in zip((M26_A, M26_B, M26_C, M26_D, M26_E), M26_NOTES):
    m24_t(m26_pair[0], 77.3, m26_y + 0.75, ha="left"); m24_t(m26_pair[1], 77.3, m26_y - 0.75, ha="left")
for m26_dy, m26_txt, m26_col in M26_TEXT:
    ax.text(12.0, M26_Y - 32.5 - m26_dy, m26_txt, fontsize=NOTE, color=m26_col, ha="left", va="center", zorder=30)

KEEP7 = KEEP
