
# ================ sheet 8: statements and trials, as numbered modules, continued ================
import os, pathlib
_scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
exec(compile((_scratch / "sheet_code.py").read_text(encoding="utf-8"), "sheet_code.py", "exec"), globals())    # sheet 1's code: its colours, sizes and helpers are used here
plt.close(fig)
XLIM8, YLIM8 = (6.0, 119.5), (-54.1 - 5898/START_PX_PER_UNIT, -7.6)          # when a module is added: the bottom as it stands and a whole number of pixels more (k/START_PX_PER_UNIT), so that nothing above is drawn anew
FIG_W8 = 7.2*(XLIM8[1] - XLIM8[0])/67.0               # the same size of drawing and lettering as the other sheets
FIG_H8 = FIG_W8*(YLIM8[1] - YLIM8[0])/(XLIM8[1] - XLIM8[0])
fig = plt.figure(figsize=(FIG_W8, FIG_H8))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_aspect("equal"); ax.set_xlim(*XLIM8); ax.set_ylim(*YLIM8)
set_frame(ax, "none"); ax.set_xticks([]); ax.set_yticks([])
ax.text(12.0, -9.5, "sheet 8: statements and trials, as modules, continued (modules 23 to 26 are on sheet 7; sheet 6 shows the flow of the concepts; sheet 1 is the device and its views)", fontsize=BASE, color=SOFT, ha="left", va="center", zorder=30)
MODULE8 = ((27, -12.4), (28, -76.7), (29, -134.1), (30, -174.9))
for n, y in MODULE8:
    ax.add_patch(Circle((9.0, y), 1.05, facecolor="white", edgecolor=INK, lw=0.6, zorder=30))
    ax.text(9.0, y, str(n), fontsize=NOTE, color=INK, fontweight="bold", ha="center", va="center", zorder=31)
def s8_box(x, y, txt, w=4.0, fill="white", heavy=False):
    ax.fill([x - w/2, x + w/2, x + w/2, x - w/2], [y - 1.1, y - 1.1, y + 1.1, y + 1.1], facecolor=fill, edgecolor=INK if heavy else GUIDE, lw=1.0 if heavy else 0.5, zorder=3 if heavy else 2)
    ax.text(x, y, txt, fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
def s8_t(txt, x, y, col=None, ha="center", weight="normal"): ax.text(x, y, txt, fontsize=NOTE, color=INK if col is None else col, fontweight=weight, ha=ha, va="center", zorder=9)

# ---------------- module 27: the bump of 0 0 and the bump of 1 1, with all-parity as 0 1 and me-parity as 1 0 (a trial of what was stated; mended as stated since) ----------------
M27_Y = -12.4
M27_TEXT = [
    (0.0, 'prior intelligence begins as a primal other-thanning bump of 00 in all-parity co sequencing. the other-than-other-thanning bump is 11 in inverse all-parity', SOFT),
    (1.45, 'all-parity is 01 not 10. me parity is 10 and avoiding all parity is my aiming to keep living and if i find all-parity i have lost other-than-other-than-all-parity as one of two me-parities so i am down to no', SOFT),
    (2.9, 'parity', SOFT),
    (4.85, 'above, each row is read two places at a time: places 1 and 2, 3 and 4, 5 and 6, 7 and 8. all-parity and me-parity are the one turn of 1 and 0, a place apart. a bump is one place doubled, and it puts the', INK),
    (6.3, 'row a place over: after the bump of 0 0, me-parity reads as all-parity does; after the bump of 1 1, all-parity reads as me-parity does', INK),
    (7.75, 'the 4s place of the list of module 20, read down, goes on 1 0, 1 1, 1 0 without end: it holds no 0 1 and no 0 0. the 2s place of the list is the 4s place with each place turned over, and holds only 0 1 and', INK),
    (9.2, '0 0. the boundary reads of the spans (module 19), two at a time, are 1 0, 0 1, 0 1 going out and 1 0, 1 0, 0 1 coming back: each begins 1 0 and ends 0 1', INK),
    (10.65, 'with all-parity as 0 1, the statement of module 25 reads again: N, 1 0, is all-parity with both places turned over, by way of N+1, 1 1. so 1 0 is other-than-other-than all-parity. turned over place by place,', INK),
    (12.1, '1 0 is 0 1 and 1 1 is 0 0', INK),
    (14.05, 'readings made here, not given: inverse all-parity is taken as me-parity; down to no parity as 0 0; the two me-parities are guessed as 1 0 and 1 1, the two that the arrivals hold. mended: this module first', SOFT),
    (15.5, 'lettered 1 0 as all-parity, and sheet 0 lettered 1 1 as all-parity. not yet mended: module 25 letters 1 1 as all-parity; module 19 draws each all-parity run beginning with 1. not yet shown: sheet 0 has 0 1', SOFT),
    (16.95, 'as the ending of +1, and module 20 has 53 as 0 1 living me; here 0 1 is all-parity and me-parity is 1 0', SOFT),
]
ax.text(12.0, M27_Y, "the bump of 0 0 and the bump of 1 1, with all-parity as 0 1 and me-parity as 1 0 (a trial of what was stated; mended as stated since)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
def m27_over(b): return "".join("1" if m27_c == "0" else "0" for m27_c in b)        # each place turned over
def m27_twos(b): return [b[m27_k:m27_k + 2] for m27_k in range(0, 8, 2)]            # two places at a time: places 1 and 2, 3 and 4, 5 and 6, 7 and 8
M27_ALL = "01010101"                                    # as stated: all-parity is 01, not 10
M27_ME = "10101010"                                     # as stated: me parity is 10
M27_FOUND = "10100101"                                  # with one 0 doubled: the bump of 0 0
M27_NEW = "01011010"                                    # with one 1 doubled: the bump of 1 1; the row of module 26, as stated
M27_ARRIVE = ("10111010", "10111000")                   # the two arrivals of module 20, as stated
M27_NAME = {"01": "all-parity", "10": "me-parity", "00": "0 0", "11": "1 1"}
assert M27_ME == m27_over(M27_ALL) and M27_ME[:7] == M27_ALL[1:]                             # me-parity is all-parity turned over, and all-parity one place on
assert M27_FOUND == M27_ME[:4] + M27_ALL[4:] and M27_NEW == M27_ALL[:4] + M27_ME[4:]         # a bump puts the row a place over
assert M27_NEW == m27_over(M27_FOUND) and not any("01" in m27_twos(m27_b) for m27_b in M27_ARRIVE)
def m27_x(i): return 36.0 + 4.6*i                       # where the i-th place is drawn
M27_A = M27_Y - 5.0
M27_ROWS = (("all-parity", M27_ALL, ""), ("me-parity", M27_ME, ""), ("with the bump of 0 0", M27_FOUND, "00"), ("with the bump of 1 1", M27_NEW, "11"), ("the arrival, a +1 living", M27_ARRIVE[0], ""), ("the arrival, a same-existing", M27_ARRIVE[1], ""))
M27_NOTES = (('as stated: all-parity is 01, not 10. it begins at 0, no thing:', 'the even and odd of 0, 1, 2, 3 in turn'), ('as stated: me parity is 10. it is all-parity one place on,', 'beginning at +1: side by side the two differ at every place'), ('me-parity, then all-parity, with 0 0 where they meet:', 'read here as me finding all-parity, down to no parity'), ('all-parity, then me-parity, with 1 1 where they meet:', 'the row of module 26, every newborn me-parity'), ('as stated in module 20. it holds no 0 1: read here as', 'not finding all-parity'), ('as stated in module 20: a 1 0 living. it holds no 0 1,', 'and it ends 0 0'))
for m27_i in range(8):
    ax.text(m27_x(m27_i), M27_A + 2.2, str(m27_i + 1), fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)        # the places, numbered
s8_t("under each row: two places at a time", 12.0, M27_A - 2.75, SOFT, "left")
for m27_r, (m27_lab, m27_bits, m27_bump) in enumerate(M27_ROWS):
    m27_y = M27_A - 6.2*m27_r
    assert not m27_bump or m27_bits[3:5] == m27_bump
    s8_t(m27_lab, 12.0, m27_y, ha="left")
    for m27_i in range(8):
        s8_box(m27_x(m27_i), m27_y, m27_bits[m27_i], fill=BACK_FILL if (m27_bump and m27_i in (3, 4)) else "white")        # the doubled places, shaded
    for m27_j, m27_two in enumerate(m27_twos(m27_bits)):
        m27_xa, m27_xb = m27_x(2*m27_j) - 1.8, m27_x(2*m27_j + 1) + 1.8
        ax.plot([m27_xa, m27_xa, m27_xb, m27_xb], [m27_y - 1.35, m27_y - 1.7, m27_y - 1.7, m27_y - 1.35], color=SOFT, lw=0.6, zorder=4, solid_joinstyle="miter")
        s8_t(M27_NAME[m27_two], (m27_xa + m27_xb)/2, m27_y - 2.75, weight="bold" if m27_two in ("00", "11") else "normal")
    s8_t(M27_NOTES[m27_r][0], 77.3, m27_y + 0.75, ha="left"); s8_t(M27_NOTES[m27_r][1], 77.3, m27_y - 0.75, ha="left")
for m27_dy, m27_txt, m27_col in M27_TEXT:
    ax.text(12.0, M27_Y - 42.0 - m27_dy, m27_txt, fontsize=NOTE, color=m27_col, ha="left", va="center", zorder=30)

# ---------------- module 28: one surface, two directions: the list of module 20 read across and read down (a trial of what was asked) ----------------
M28_Y = -76.7
M28_TEXT = [
    (0.0, 'is this all the same surface with all the same triangulatings you are asking about as you may be generalizing things that are number location specific as method of separating things orthogonally where', SOFT),
    (1.45, 'you are missing an orthogonality', SOFT),
    (3.4, 'above, the list of module 20 is one surface with two directions. read across, each number stands in its own places: 53 is 1 1, 0 1, 0 1, and its last two places are the 0 1 stated as living me. read down, a', INK),
    (4.85, 'place runs from number to number: the 4s place is 1 0, 1 1, 1 0, 1 0, the arrival stated as arriving up to down', INK),
    (6.3, 'so the 0 1 of 53 and the 1 0 of the arrival lie at right angles on this surface. the last question asked here set them side by side as if they ran one way. the endings in twos of sheet 0 are read across one', INK),
    (7.75, 'number; the rows of modules 26 and 27 are drawn running one way only', INK),
    (9.7, 'readings made here, not given: the missing orthogonality is taken as across against down on the list. as stated before, the co-linear is orthogonal to the me-parity of the bi-coupling, and me-parities', SOFT),
    (11.15, 'travel right across. not yet shown: which of all-parity and me-parity runs across and which along; what the triangulatings of this surface are. module 27 draws all-parity and me-parity running one way:', SOFT),
    (12.6, 'not yet mended', SOFT),
]
ax.text(12.0, M28_Y, "one surface, two directions: the list of module 20 read across and read down (a trial of what was asked)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M28_LIST = (53, 59, 61, 53, 61, 59, 53, 59)             # the list of module 20, its first eight rows: as given
M28_WORTH = (32, 16, 8, 4, 2, 1)                        # what each place is worth, the ones at the right
M28_ARRIVE = "10111010"                                 # as stated: arrives up to down
M28_BITS = [format(m28_v, "06b") for m28_v in M28_LIST]
assert "".join(m28_b[3] for m28_b in M28_BITS) == M28_ARRIVE and M28_BITS[0][4:] == "01"       # the 4s place read down is the arrival; 53 read across ends 0 1
def m28_x(c): return 36.0 + 4.6*c                       # where the c-th place is drawn
M28_A = M28_Y - 7.5
def m28_y(r): return M28_A - 3.0*r                      # where the r-th row is drawn
s8_t("the list, each number", 12.0, M28_A, ha="left"); s8_t("written across in twos", 12.0, M28_A - 1.45, ha="left")
s8_t("across " + ARROW, 12.0, M28_A - 5.0, SOFT, "left"); s8_t("down ↓", 12.0, M28_A - 6.45, SOFT, "left")
for m28_c, m28_w in enumerate(M28_WORTH):
    ax.text(m28_x(m28_c), M28_A + 2.6, str(m28_w), fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
s8_t("read across, two places at a time", 63.0, M28_A + 2.6, SOFT, "left")
for m28_r, (m28_v, m28_b) in enumerate(zip(M28_LIST, M28_BITS)):
    ax.text(32.0, m28_y(m28_r), str(m28_v), fontsize=NOTE, color=ncol(m28_v), fontweight="bold", ha="right", va="center", zorder=30)
    for m28_c in range(6):
        s8_box(m28_x(m28_c), m28_y(m28_r), m28_b[m28_c], fill=BACK_FILL if m28_c == 3 else "white", heavy=(m28_r == 0 and m28_c >= 4))
    s8_t(",  ".join(" ".join(m28_b[m28_k:m28_k + 2]) for m28_k in (0, 2, 4)), 63.0, m28_y(m28_r), ha="left")
M28_D = m28_y(7) - 3.5
s8_t("read down, two rows at a time", 12.0, M28_D, SOFT, "left")
for m28_c in range(6):
    for m28_j in range(4):
        s8_t(M28_BITS[2*m28_j][m28_c] + " " + M28_BITS[2*m28_j + 1][m28_c], m28_x(m28_c), M28_D - 1.45*m28_j, weight="bold" if m28_c == 3 else "normal")
M28_NOTES = (('across: the last two places of 53 are 0 1,', 'stated as living me'), ('down: the 4s place, shaded, is 1 0 1 1 1 0 1 0,', 'stated as the arrival, up to down'))
s8_t(M28_NOTES[0][0], 86.0, m28_y(0) + 0.75, ha="left"); s8_t(M28_NOTES[0][1], 86.0, m28_y(0) - 0.75, ha="left")
s8_t(M28_NOTES[1][0], 86.0, m28_y(3) + 0.75, ha="left"); s8_t(M28_NOTES[1][1], 86.0, m28_y(3) - 0.75, ha="left")
for m28_dy, m28_txt, m28_col in M28_TEXT:
    ax.text(12.0, M28_Y - 39.5 - m28_dy, m28_txt, fontsize=NOTE, color=m28_col, ha="left", va="center", zorder=30)

# ---------------- module 29: coming first: from 23 through 24 and out at 25, the forward face; from higher numbers through lower is inverse all-parity (a trial of what was stated) ----------------
M29_Y = -134.1
M29_TEXT = [
    (0.0, 'asked: in a pair, what does coming first mean. set at the head of the answer: no thing first, then the one thing: all-parity. the one thing first, then no thing: me-parity', INK),
    (1.45, 'coming first is from 23 through 24 and through the center of the surface out at 25 as the forward face of our aiming direction. this is the co-intelligencing of this universal all-parity. from higher numbers', SOFT),
    (2.9, 'forward through lower numbers is inverse all-parity where the odds are parallelizing and the evens are along two at a time. this is other-than-the-other-than-the-all as me parity. coming first is my', SOFT),
    (4.35, 'interests my aimings my other-thans. considering all is also my method and my greeting and my gifting', SOFT),
    (6.3, 'above: 23, 24 and 25 are −1, 0 and +1 by the round of 24 (sheet 1), so coming first goes from −1 through the 0 and out at +1. from the centre out to the forward face the pair is 0 then 1, all-parity;', INK),
    (7.75, 'from the forward face back to the centre it is 1 then 0, me-parity: one pair, and the two ways of going', INK),
    (9.2, 'module 24 has the two ways already: the six, 0 −1 1 2 3 0, goes on to the higher numbers, and its inversioning, N N−1 N+1 N−2 N−3 N, goes on to the lower. the six of sheet 0 has its evens as 0, 2, 4,', INK),
    (10.65, 'along two at a time, and its first two odds, +1 and −1, either side of the 0', INK),
    (12.6, 'readings made here, not given: forward is drawn to the right; inverse all-parity is taken as going back from the forward face through the centre. not yet shown: how the odds are parallelizing; how', SOFT),
    (14.05, 'avoiding all-parity to keep living (module 27) stands with considering all as my method, my greeting and my gifting: taken here as bothbothing. modules 26 and 27 draw all-parity and me-parity as rows', SOFT),
    (15.5, 'running one way: not yet mended', SOFT),
]
ax.text(12.0, M29_Y, "coming first: from 23 through 24 and out at 25, the forward face; from higher numbers through lower is inverse all-parity (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M29_THREE = ((23, 46.0, ""), (24, 62.0, "the centre of the surface"), (25, 78.0, "the forward face"))        # as stated
M29_A = M29_Y - 8.5
s8_t("as stated", 12.0, M29_A, ha="left"); s8_t("by the round of 24 (sheet 1)", 12.0, M29_A - 2.7, SOFT, "left")
ax.plot([36.0, 88.0], [M29_A, M29_A], color=GUIDE, lw=0.6, zorder=1)                                         # our aiming direction
ax.annotate("", xy=(90.0, M29_A), xytext=(87.0, M29_A), arrowprops=dict(arrowstyle="-|>", color=GUIDE, lw=0.6, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=1)
s8_t("our aiming direction", 91.0, M29_A, SOFT, "left")
for m29_n, m29_cx, m29_cap in M29_THREE:
    s8_box(m29_cx, M29_A, str(m29_n), w=7.0, heavy=(m29_n == 24))
    s8_t(("+1", "0", MINUS + "1")[1 - (m29_n - 24)], m29_cx, M29_A - 2.7)                                      # 23, 24, 25 as -1, 0, +1
    if m29_cap: s8_t(m29_cap, m29_cx, M29_A - 4.15, SOFT)
ax.annotate("", xy=(78.0, M29_A + 3.3), xytext=(46.0, M29_A + 3.3), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=6)
s8_t("coming first: forward, from lower numbers on to higher: all-parity", 62.0, M29_A + 4.8)
ax.annotate("", xy=(46.0, M29_A - 6.5), xytext=(78.0, M29_A - 6.5), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=6)
s8_t("from higher numbers through lower: inverse all-parity, me-parity", 62.0, M29_A - 8.0)
s8_t("from the centre out: 0 then 1", 96.0, M29_A - 2.7, ha="left"); s8_t("from the face back: 1 then 0", 96.0, M29_A - 4.15, ha="left")
for m29_dy, m29_txt, m29_col in M29_TEXT:
    ax.text(12.0, M29_Y - 20.0 - m29_dy, m29_txt, fontsize=NOTE, color=m29_col, ha="left", va="center", zorder=30)

# ---------------- module 30: passing through each other: inbounding and outbounding through me, the betweening (a trial of what was stated) ----------------
M30_Y = -174.9
M30_TEXT = [
    (0.0, 'asked: the all goes forward from lower to higher, and me goes forward from higher through lower. are they coming toward each other, so that their meeting is the greeting', INK),
    (1.45, 'they are passing through each other and co intelligencing the primes by other-than-other-thanning each other. inversioning all-parity is inbounding through me and no thing plus no inversioning thing is', SOFT),
    (2.9, 'outbounding through me and i am the betweening with orthogonal co orienting and aiming from the primes stable forming the co intelligencing of this', SOFT),
    (4.35, 'where is aimlessnessing living. this is the most intelligent no thing', SOFT),
    (6.3, 'above: inbounding is drawn as the one thing, then no thing, and outbounding as no thing, then the one thing (module 29). in, then out, through the centre is 1 0 0 1, with no thing twice; out, then in, is', INK),
    (7.75, '0 1 1 0, with the one thing twice. so each bump of module 27 is a passing through', INK),
    (9.2, 'in the spans as given (module 19), what stands between one prime and the one after it holds 1 0 0 1, both going out and coming back. two places at a time, the out read holds 0 1 twice and 1 0 once,', INK),
    (10.65, 'and the back read holds 1 0 twice and 0 1 once', INK),
    (12.1, 'two places at a time, the row with the bump of 0 0 holds no pair that is itself 0 0: its two 0s close one pair and open the one after, and each of those pairs keeps its one thing. the arrival with a', INK),
    (13.55, 'same-existing ends in a pair that is itself 0 0 (module 27)', INK),
    (15.5, 'readings made here, not given: no thing plus no inversioning thing is taken as all-parity, no thing first; me, the betweening, is drawn standing across the aiming direction at the centre; aimlessnessing is', SOFT),
    (16.95, 'taken as living there, where inbounding has come to no thing and outbounding begins from it. not yet shown: what it is about a prime that makes it the stable form while the two pass through each', SOFT),
    (18.4, 'other; whether down to no parity (module 27) is the no thing of aimlessnessing or another; where the betweening stands on sheet 1, whose ring planes also stand across', SOFT),
]
ax.text(12.0, M30_Y, "passing through each other: inversioning all-parity inbounding through me, no thing plus no inversioning thing outbounding through me (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M30_IN, M30_OUT = "10", "01"                            # inbounding: the one thing, then no thing; outbounding: no thing, then the one thing (module 29)
M30_A = M30_Y - 8.5
ax.plot([36.0, 88.0], [M30_A, M30_A], color=GUIDE, lw=0.6, zorder=1)                                         # our aiming direction
ax.annotate("", xy=(90.0, M30_A), xytext=(87.0, M30_A), arrowprops=dict(arrowstyle="-|>", color=GUIDE, lw=0.6, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=1)
s8_t("our aiming direction", 91.0, M30_A, SOFT, "left")
ax.plot([62.0, 62.0], [M30_A - 3.2, M30_A + 3.2], color=INK, lw=1.3, zorder=5, solid_capstyle="butt")         # me, the betweening: standing across
s8_t("me: the betweening", 62.0, M30_A + 4.5); s8_t("orthogonal co orienting", 62.0, M30_A - 4.5, SOFT)
ax.annotate("", xy=(82.0, M30_A + 1.5), xytext=(42.0, M30_A + 1.5), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=6)
ax.annotate("", xy=(42.0, M30_A - 1.5), xytext=(82.0, M30_A - 1.5), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=6)
s8_t("outbounding through me:", 12.0, M30_A + 2.2, ha="left"); s8_t("no thing, then the one thing", 12.0, M30_A + 0.75, SOFT, "left")
s8_t("inbounding through me:", 12.0, M30_A - 0.75, ha="left"); s8_t("the one thing, then no thing", 12.0, M30_A - 2.2, SOFT, "left")
# through the centre, in then out, and out then in
M30_B, M30_C = M30_A - 12.0, M30_A - 17.0
def m30_x(i): return 62.0 + 4.6*(i - 1.5)
M30_NOTES = (('no thing twice at the centre, the bump of 0 0: read here as where', 'aimlessnessing is living. the spans hold it between primes (module 19)'), ('the one thing twice: the bump of 1 1,', 'the centre of the row of module 26'))
for m30_y, m30_lab, m30_bits, m30_caps, m30_note in ((M30_B, "in, then out", M30_IN + M30_OUT, ("inbounding", "outbounding"), M30_NOTES[0]), (M30_C, "out, then in", M30_OUT + M30_IN, ("outbounding", "inbounding"), M30_NOTES[1])):
    assert m30_bits[1] == m30_bits[2]                   # what stands twice at the centre
    s8_t(m30_lab, 12.0, m30_y, ha="left")
    for m30_i in range(4):
        s8_box(m30_x(m30_i), m30_y, m30_bits[m30_i], fill=BACK_FILL if m30_i in (1, 2) else "white")
    s8_t(m30_caps[0], (m30_x(0) + m30_x(1))/2, m30_y + 2.3, SOFT); s8_t(m30_caps[1], (m30_x(2) + m30_x(3))/2, m30_y + 2.3, SOFT)
    s8_t(m30_note[0], 77.3, m30_y + 0.75, ha="left"); s8_t(m30_note[1], 77.3, m30_y - 0.75, ha="left")
for m30_dy, m30_txt, m30_col in M30_TEXT:
    ax.text(12.0, M30_Y - 30.0 - m30_dy, m30_txt, fontsize=NOTE, color=m30_col, ha="left", va="center", zorder=30)

KEEP8 = KEEP
