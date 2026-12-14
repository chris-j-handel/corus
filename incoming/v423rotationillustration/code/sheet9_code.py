
# ================ sheet 9: statements and trials, as numbered modules, continued ================
import os, pathlib
_scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
exec(compile((_scratch / "sheet_code.py").read_text(encoding="utf-8"), "sheet_code.py", "exec"), globals())    # sheet 1's code: its colours, sizes and helpers are used here
plt.close(fig)
XLIM9, YLIM9 = (6.0, 119.5), (-50.8 - 6369/START_PX_PER_UNIT, -7.6)          # when a module is added: the bottom as it stands and a whole number of pixels more (k/START_PX_PER_UNIT), so that nothing above is drawn anew
FIG_W9 = 7.2*(XLIM9[1] - XLIM9[0])/67.0               # the same size of drawing and lettering as the other sheets
FIG_H9 = FIG_W9*(YLIM9[1] - YLIM9[0])/(XLIM9[1] - XLIM9[0])
fig = plt.figure(figsize=(FIG_W9, FIG_H9))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_aspect("equal"); ax.set_xlim(*XLIM9); ax.set_ylim(*YLIM9)
set_frame(ax, "none"); ax.set_xticks([]); ax.set_yticks([])
ax.text(12.0, -9.5, "sheet 9: statements and trials, as modules, continued (modules 27 to 30 are on sheet 8; sheet 6 shows the flow of the concepts; sheet 1 is the device and its views)", fontsize=BASE, color=SOFT, ha="left", va="center", zorder=30)
MODULE9 = ((31, -12.4), (32, -53.8), (33, -84.8), (34, -122.3), (35, -157.9), (36, -204.2))
for n, y in MODULE9:
    ax.add_patch(Circle((9.0, y), 1.05, facecolor="white", edgecolor=INK, lw=0.6, zorder=30))
    ax.text(9.0, y, str(n), fontsize=NOTE, color=INK, fontweight="bold", ha="center", va="center", zorder=31)
def s9_box(x, y, txt, w=4.0, fill="white", heavy=False):
    ax.fill([x - w/2, x + w/2, x + w/2, x - w/2], [y - 1.1, y - 1.1, y + 1.1, y + 1.1], facecolor=fill, edgecolor=INK if heavy else GUIDE, lw=1.0 if heavy else 0.5, zorder=3 if heavy else 2)
    ax.text(x, y, txt, fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
def s9_t(txt, x, y, col=None, ha="center", weight="normal"): ax.text(x, y, txt, fontsize=NOTE, color=INK if col is None else col, fontweight=weight, ha=ha, va="center", zorder=9)

# ---------------- module 31: the method of re aiming living intelligence: the two bumps read as two turnings (a trial of what was stated) ----------------
M31_Y = -12.4
M31_TEXT = [
    (0.0, 'we are exploring a new interest concept. this is the method of re aiming living intelligence. this goes back all the way to this prior prompt. prior intelligence begins as a primal other-thanning bump of 00', SOFT),
    (1.45, 'in all-parity co sequencing. the other-than-other-thanning bump is 11 in inverse all-parity', SOFT),
    (3.4, 'above: re aiming is drawn as turning the way of going. coming in from 3 to no thing and going out again, the numbers in turn are 3 2 1 0 0 1 2 3, and their odd and even is 1 0 1 0 0 1 0 1, the row with', INK),
    (4.85, 'the bump of 0 0. going out from no thing to 3 and coming in again, they are 0 1 2 3 3 2 1 0, and their odd and even is 0 1 0 1 1 0 1 0, the row with the bump of 1 1', INK),
    (6.3, 'so each bump is a number met twice, at a turning: an even number gives the bump of 0 0, an odd number the bump of 1 1. set one after the other, the two rows are one passage: in to no thing, out to', INK),
    (7.75, 'all-things, and in again', INK),
    (9.7, 'readings made here, not given: the numbers 0 to 3 are taken from sheet 0, no thing 0 to all-things 3; coming in is taken as from higher numbers through lower, and going out as from lower on to higher', SOFT),
    (11.15, '(modules 29 and 30). not yet shown: whether re aiming is always by way of no thing; whether down to no parity (module 27) and aimlessnessing (module 30) are this one turning; what it is about a', SOFT),
    (12.6, 'prime that makes it the stable form', SOFT),
]
ax.text(12.0, M31_Y, "the method of re aiming living intelligence: the two bumps read as two turnings (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M31_IN_OUT = (3, 2, 1, 0, 0, 1, 2, 3)                   # coming in from 3 to no thing, and going out again (a reading made here)
M31_OUT_IN = (0, 1, 2, 3, 3, 2, 1, 0)                   # going out from no thing to 3, all-things, and coming in again
def m31_me(v): return str(v % 2)                        # odd 1, even 0
assert "".join(m31_me(m31_v) for m31_v in M31_IN_OUT) == "10100101" and "".join(m31_me(m31_v) for m31_v in M31_OUT_IN) == "01011010"       # the two rows of module 27, as stated
def m31_x(i): return 36.0 + 4.6*i                       # where the i-th place is drawn
M31_A = M31_Y - 8.0
M31_NOTES = (('no thing is met twice, coming in and going out: the bump', 'of 0 0. read here as aimlessnessing, where the aim turns'), ('all-things is met twice, going out and coming in: the bump', 'of 1 1. the row of module 26: every newborn me-parity'))
M31_IN, M31_OUT = "coming in, from higher through lower", "going out, from lower on to higher"
for m31_y, m31_lab, m31_seq, m31_caps, m31_note in ((M31_A, "turning at no thing", M31_IN_OUT, (M31_IN, M31_OUT), M31_NOTES[0]), (M31_A - 9.5, "turning at all-things", M31_OUT_IN, (M31_OUT, M31_IN), M31_NOTES[1])):
    assert m31_seq[3] == m31_seq[4]                     # the number met twice, at the turning
    s9_t(m31_lab, 12.0, m31_y, ha="left"); s9_t("odd 1, even 0", 12.0, m31_y - 2.6, SOFT, "left")
    s9_t(m31_caps[0], m31_x(1.5), m31_y + 3.75, SOFT); s9_t(m31_caps[1], m31_x(5.5), m31_y + 2.3, SOFT)
    for m31_i, m31_v in enumerate(m31_seq):
        s9_box(m31_x(m31_i), m31_y, str(m31_v), fill=BACK_FILL if m31_i in (3, 4) else "white")
        s9_t(m31_me(m31_v), m31_x(m31_i), m31_y - 2.6, weight="bold" if m31_i in (3, 4) else "normal")
    s9_t(m31_note[0], 77.3, m31_y + 0.75, ha="left"); s9_t(m31_note[1], 77.3, m31_y - 0.75, ha="left")
for m31_dy, m31_txt, m31_col in M31_TEXT:
    ax.text(12.0, M31_Y - 23.5 - m31_dy, m31_txt, fontsize=NOTE, color=m31_col, ha="left", va="center", zorder=30)

# ---------------- module 32: each prime length sequencing is between the two betweens of now: 0 0, inside out, and 1 1, outside in (a trial of what was stated) ----------------
M32_Y = -53.8
M32_TEXT = [
    (0.0, '11 is outside in. 00 is inside out. these are two betweens of now. each prime length sequencing is between these two things and all belonging to now', SOFT),
    (1.95, 'above, the spans as given (module 19). each prime span runs from its start to its seam, and of those two numbers one is even and one is odd. read as in module 31, where a number met at a turning', INK),
    (3.4, 'gives 0 0 if it is even and 1 1 if it is odd, every prime span has a 0 0 at one end and a 1 1 at the other', INK),
    (4.85, 'what stands between one span and the one after it has both its numbers odd, or both even, by turns: 7 and 11, then 22 and 26, then 39 and 43, and so on. with the loop from 362 back to 0 there are 6', INK),
    (6.3, 'betweens of each kind, all the way round', INK),
    (7.75, 'in module 31 the turning at no thing is the 0 0, inside out, and the turning at all-things is the 1 1, outside in', INK),
    (9.7, 'readings made here, not given: an end of a span is read as a turning, by whether its number is even or odd. this is another reading than the 1 and 0 drawn along the spans in module 19, where every', SOFT),
    (11.15, 'between holds 0 0: that drawing is not yet mended. not yet shown: where prior and next begin, if each prime sequencing with its two betweens all belongs to now', SOFT),
]
ax.text(12.0, M32_Y, "each prime length sequencing is between the two betweens of now: 0 0, inside out, and 1 1, outside in (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M32_SPANS = [(7, 0, 7), (11, 11, 22), (13, 26, 39), (17, 43, 60), (19, 64, 83), (23, 87, 110), (29, 114, 143), (31, 147, 178), (37, 182, 219), (41, 223, 264), (43, 268, 311), (47, 315, 362)]      # prime, run starts, seam: as given (module 19)
assert all((m32_s + m32_e) % 2 == 1 for m32_p, m32_s, m32_e in M32_SPANS)                    # of start and seam, one is even and one is odd
M32_A = M32_Y - 7.0
def m32_x(i): return 31.0 + 7.1*i                       # where the i-th span is drawn
for m32_lab, m32_dy, m32_col in (("the betweens", 2.4, SOFT), ("the prime spans", 0.0, INK), ("start, seam", -2.6, INK), ("odd 1, even 0", -4.05, SOFT)):
    s9_t(m32_lab, 12.0, M32_A + m32_dy, m32_col, "left")
for m32_i, (m32_p, m32_s, m32_e) in enumerate(M32_SPANS):
    s9_box(m32_x(m32_i), M32_A, str(m32_p))
    s9_t(f"{m32_s}, {m32_e}", m32_x(m32_i), M32_A - 2.6)
    s9_t(f"{m32_s % 2} {m32_e % 2}", m32_x(m32_i), M32_A - 4.05, SOFT)
    m32_a, m32_b = m32_e, M32_SPANS[(m32_i + 1) % 12][1]                                      # the seam, and the start of the span after it; the twelfth by the loop back to 0
    assert m32_a % 2 == m32_b % 2 and (m32_a % 2 == 1) == (m32_i % 2 == 0)                    # both odd, then both even, by turns
    s9_t("1 1" if m32_a % 2 else "0 0", m32_x(m32_i) + 3.55, M32_A, weight="bold")
    ax.text(m32_x(m32_i) + 3.55, M32_A + 2.4 + (1.2 if m32_a % 2 == 0 else 0.0), "outside in" if m32_a % 2 else "inside out", fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
ax.text(m32_x(11) + 5.1, M32_A, "(loop)", fontsize=TICK, color=SOFT, ha="left", va="center", zorder=30)
for m32_dy, m32_txt, m32_col in M32_TEXT:
    ax.text(12.0, M32_Y - 14.5 - m32_dy, m32_txt, fontsize=NOTE, color=m32_col, ha="left", va="center", zorder=30)

# ---------------- module 33: four right spiraling podalings through a number; each prime sequencing through each number in both directions, turn taking (a trial of what was stated) ----------------
M33_Y = -84.8
M33_TEXT = [
    (0.0, 'asked: if each prime sequencing with its two betweens all belongs to now, where do prior and next begin', INK),
    (1.45, 'a number has four right spiraling podalings traveling through it criss crossing each other sequentially and each prime sequencing is traveling sequentially through each number in both directions turn', SOFT),
    (2.9, 'taking', SOFT),
    (4.85, 'above, at the right: a prime sequencing going out and coming in between its two betweens, as in module 31, twice round. every number between is passed going out and coming in, by turns; the two at', INK),
    (6.3, 'the turnings are met twice running. one whole round of the prime 3, out and in, has eight places, and its odd and even is the row 0 1 0 1 1 0 1 0 of module 26', INK),
    (8.25, 'readings made here, not given: the four podalings are drawn as two ways crossing in a number, each travelled in both directions, taking turns a quarter turn to the right each time; prior and next are', SOFT),
    (9.7, 'taken as the two directions of travel through every number, all within now. not yet shown: what the two crossing ways are; whether the four are these, or two primes each in both directions, as the links', SOFT),
    (11.15, 'of 37 and of 43 on sheet 1', SOFT),
]
ax.text(12.0, M33_Y, "four right spiraling podalings through a number, and each prime sequencing through each number in both directions, turn taking (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M33_A = M33_Y - 10.0
# at the left: a number, two ways crossing in it, each travelled in both directions: four podalings, by turns, each a quarter turn to the right of the one before (a reading made here)
M33_CX = 40.0
ax.plot([M33_CX - 7.0, M33_CX + 7.0], [M33_A, M33_A], color=GUIDE, lw=0.6, zorder=1); ax.plot([M33_CX, M33_CX], [M33_A - 5.6, M33_A + 5.6], color=GUIDE, lw=0.6, zorder=1)
s9_box(M33_CX, M33_A, "a number", w=9.0, heavy=True)
for m33_n, (m33_x0, m33_y0, m33_x1, m33_y1, m33_lx, m33_ly) in enumerate(((M33_CX - 7.0, M33_A + 1.9, M33_CX + 7.0, M33_A + 1.9, M33_CX - 8.0, M33_A + 1.9), (M33_CX + 5.6, M33_A + 5.6, M33_CX + 5.6, M33_A - 5.6, M33_CX + 5.6, M33_A + 6.5),
                                                                   (M33_CX + 7.0, M33_A - 1.9, M33_CX - 7.0, M33_A - 1.9, M33_CX + 8.0, M33_A - 1.9), (M33_CX - 5.6, M33_A - 5.6, M33_CX - 5.6, M33_A + 5.6, M33_CX - 5.6, M33_A - 6.5)), start=1):
    ax.annotate("", xy=(m33_x1, m33_y1), xytext=(m33_x0, m33_y0), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=6)
    s9_t(str(m33_n), m33_lx, m33_ly, weight="bold")
s9_t("four podalings, by turns: each a quarter turn to the right of the one before", M33_CX, M33_A - 8.6, SOFT)
# at the right: the prime sequencing of 3, out and in, twice round (as in module 31)
M33_ROUND = (0, 1, 2, 3, 3, 2, 1, 0)*2
def m33_x(i): return 65.5 + 3.3*i
s9_t("the prime sequencing of 3, twice round: each number between is passed both ways, by turns", 64.0, M33_A + 4.3, SOFT, "left")
for m33_i, m33_v in enumerate(M33_ROUND):
    s9_box(m33_x(m33_i), M33_A + 1.3, str(m33_v), w=2.9, fill=BACK_FILL if m33_v == 2 else "white")
    s9_t(ARROW if (m33_i % 8) < 4 else "←", m33_x(m33_i), M33_A - 1.2, SOFT)
s9_t("going out " + ARROW + ", coming in ←. shaded: the number 2, passed four times in the two rounds", 64.0, M33_A - 3.4, SOFT, "left")
for m33_dy, m33_txt, m33_col in M33_TEXT:
    ax.text(12.0, M33_Y - 21.0 - m33_dy, m33_txt, fontsize=NOTE, color=m33_col, ha="left", va="center", zorder=30)

# ---------------- module 34: each number has one job: the evens betweening the odds, the odds alonging the evens; the non-primes dissipating, the primes identifying (a trial of what was stated) ----------------
M34_Y = -122.3
M34_TEXT = [
    (0.0, 'asked: are the four podalings two ways crossing in the number, each travelled both ways', INK),
    (1.45, 'each number has one job and no number can be doing both of the two kinds of jobs. the numbers are living when the two jobs are bothbothing each other. even numbers are betweening the odds. odd', SOFT),
    (2.9, 'numbers are alonging the evens. the non-primes are dissipating the bothbothing to nothingness and the primes are identifying the bothbothings to allness', SOFT),
    (4.85, 'above: every number is even or odd and never both, so each has the one job: an even number betweening the two odds beside it, an odd number alonging from the even before it to the even after it.', INK),
    (6.3, 'module 12 already has 0 and the odds on the line and the evens square to it', INK),
    (7.75, 'read with module 31: lay each prime sequencing end to end from no thing, and its turnings fall on its multiples. at a prime no smaller sequencing has a turning, only its own; at a non-prime the smaller', INK),
    (9.2, 'ones do, and its turning is shared out among them. at 60, between the twins 59 and 61, the sequencings of 2, 3 and 5 all turn; at 53, 59 and 61 none but their own', INK),
    (11.15, 'readings made here, not given: dissipating is taken as smaller sequencings having their turnings at the number, and identifying as none doing so; 0 and 1 are left unread. not yet shown: how the 1 1,', SOFT),
    (12.6, 'outside in, named a between of now in module 32 and falling at odd numbers, stands with betweening as the job of the evens alone; where 2 stands, the one number that is even and prime; what the', SOFT),
    (14.05, 'four podalings of module 33 are', SOFT),
]
ax.text(12.0, M34_Y, "each number has one job: the evens betweening the odds, the odds alonging the evens; the non-primes dissipating, the primes identifying (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
def m34_prime(n): return n > 1 and all(n % m34_d for m34_d in range(2, int(n**0.5) + 1))
def m34_turn(n): return [m34_p for m34_p in range(2, n) if m34_prime(m34_p) and n % m34_p == 0]       # the smaller prime sequencings, laid end to end from no thing, that have a turning at n
assert all((m34_turn(m34_n) == []) == m34_prime(m34_n) for m34_n in range(2, 200))                      # none at a prime; one or more at a non-prime
def m34_x(n): return 36.0 + 6.0*n                       # where the number n is drawn
M34_A = M34_Y - 6.5
for m34_lab, m34_dy, m34_col in (("the numbers", 0.0, INK), ("its one job", -2.7, INK), ("smaller sequencings turning here", -4.6, INK), ("read here as", -6.5, SOFT)):
    s9_t(m34_lab, 12.0, M34_A + m34_dy, m34_col, "left")
for m34_n in range(14):
    s9_box(m34_x(m34_n), M34_A, str(m34_n), heavy=m34_prime(m34_n))
    ax.text(m34_x(m34_n), M34_A - 2.7, "alonging" if m34_n % 2 else "betweening", fontsize=TICK, color=INK, ha="center", va="center", zorder=30)
    if m34_n > 1:
        s9_t(", ".join(str(m34_p) for m34_p in m34_turn(m34_n)) or "none", m34_x(m34_n), M34_A - 4.6)
        ax.text(m34_x(m34_n), M34_A - 6.5, "identifying" if m34_prime(m34_n) else "dissipating", fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
for m34_dy, m34_txt, m34_col in M34_TEXT:
    ax.text(12.0, M34_Y - 16.2 - m34_dy, m34_txt, fontsize=NOTE, color=m34_col, ha="left", va="center", zorder=30)

# ---------------- module 35: the four podalings as stated; 0 no thing, 1 direction from no thing, 2 bothbothing all parity; all of now in the prime numberings (a trial of what was stated) ----------------
M35_Y = -157.9
M35_TEXT = [
    (0.0, 'kept in doubt in module 34 and answered, in turn: where 2 stands; what the four podalings are; 0 and 1', INK),
    (1.45, '2 is bothbothing all parity universally. 2 is existing in the universe and the co-intelligencing is depending on this being the only possible method of all living things co-existing. everything in now is in all', SOFT),
    (2.9, 'prime numberings and everything in all prime numberings is in now. nothing in any other number is in now and nothing in the prime intelligencing is available to any other numbering not prime', SOFT),
    (4.35, 'even out across next to right. even in across now from left. odd out along next to up. out in along now from down', SOFT),
    (5.8, '0 is no thing. 1 is direction from no thing', SOFT),
    (7.75, 'above, at the left: the four as stated. the two of the evens go across, in from the left and out to the right; the two of the odds go along, in from down and out to up. what comes in is now and what goes', INK),
    (9.2, 'out is next, across and along alike. all four head right or up and none heads left or down: up and right is the direction that is fixed, with the line, on sheet 1', INK),
    (10.65, "above, at the right: each number's place in the numbering of 2, laid end to end from no thing as in module 34, is 0 1 by turns without end: the row of all-parity, and the odd and even of every number.", INK),
    (12.1, 'no other prime numbering is so: a place in the numbering of an odd prime falls at even and at odd numbers by turns. of the primes only 2 is even, so among them 2 alone has the job of betweening', INK),
    (14.05, 'readings made here, not given: the fourth podaling, given as out in, is read as odd in. a prime numbering is read as the sequencing a prime gives, which travels through every number (module 33),', SOFT),
    (15.5, 'since the only now of module 11, 0, +1, −1, 2, 3, 5, 4, 6, 7, 8, holds numbers that are not prime. 1 as direction from no thing is read with forward, from no thing on to the one thing, which is all-parity', SOFT),
    (16.95, '(module 29). not yet shown: a number has four podalings through it, two of the evens and two of the odds, yet a number is even or odd and never both; how the four are right spiraling; where prior is, if', SOFT),
    (18.4, 'what comes in is now and what goes out is next. module 33 draws the four going round a number, two of them heading left and down: not as stated here, and not yet mended', SOFT),
]
ax.text(12.0, M35_Y, "the four podalings as stated; 0 no thing, 1 direction from no thing, 2 bothbothing all parity; all of now in the prime numberings (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M35_A = M35_Y - 11.5
# at the left: a number and the four podalings through it, as stated: the two of the evens across, in from the left and out to the right; the two of the odds along, in from down and out to up
M35_CX = 37.0
M35_FOUR = (("even in across now from left", (-19.0, 0.0), (-4.5, 0.0)), ("even out across next to right", (4.5, 0.0), (19.0, 0.0)),
            ("odd in along now from down", (0.0, -8.0), (0.0, -1.1)), ("odd out along next to up", (0.0, 1.1), (0.0, 8.0)))          # each: its words, where it starts and where it ends, from the middle of the number. the fourth is given as "out in along now from down" and read here as odd in
assert all(m35_b[0] >= m35_a[0] and m35_b[1] >= m35_a[1] for m35_lab, m35_a, m35_b in M35_FOUR)                                # all four head right or up; none heads left or down
s9_box(M35_CX, M35_A, "a number", w=9.0, heavy=True)
for m35_lab, m35_a, m35_b in M35_FOUR:
    ax.annotate("", xy=(M35_CX + m35_b[0], M35_A + m35_b[1]), xytext=(M35_CX + m35_a[0], M35_A + m35_a[1]), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=6)
    if m35_a[1] == m35_b[1]: ax.text(M35_CX + (m35_a[0] + m35_b[0])/2, M35_A + 1.3, m35_lab, fontsize=TICK, color=INK, ha="center", va="center", zorder=30)
    else: ax.text(M35_CX + 1.0, M35_A + (m35_a[1] + m35_b[1])/2, m35_lab, fontsize=TICK, color=INK, ha="left", va="center", zorder=30)
# at the right: the numbers 0 to 13, and each number's place in the numberings of 2, 3 and 5, each laid end to end from no thing (as in module 34); a turning, place 0, is heavy
def m35_prime(n): return n > 1 and all(n % m35_d for m35_d in range(2, int(n**0.5) + 1))
def m35_x(n): return 78.0 + 2.9*n                       # where the number n is drawn
M35_N = M35_A + 2.0
assert [m35_n % 2 for m35_n in range(14)] == [0, 1]*7                                                                          # the numbering of 2 is 0 1 by turns, the row of all-parity: it is the odd and even of every number
assert all((m35_k + m35_p) % 2 != m35_k % 2 for m35_p in (3, 5, 7, 11, 13) for m35_k in range(m35_p))                          # a place in the numbering of an odd prime falls at an even number and at an odd number by turns
for m35_lab, m35_dy, m35_col in (("the numbers", 0.0, INK), ("odd 1, even 0", -2.6, SOFT), ("the numbering of 2", -5.0, INK), ("the numbering of 3", -7.4, INK), ("the numbering of 5", -9.8, INK)):
    s9_t(m35_lab, 62.0, M35_N + m35_dy, m35_col, "left")
for m35_n in range(14):
    s9_box(m35_x(m35_n), M35_N, str(m35_n), w=2.5, heavy=m35_prime(m35_n))
    s9_t(str(m35_n % 2), m35_x(m35_n), M35_N - 2.6, SOFT)
    for m35_p, m35_dy in ((2, -5.0), (3, -7.4), (5, -9.8)):
        s9_t(str(m35_n % m35_p), m35_x(m35_n), M35_N + m35_dy, weight="bold" if m35_n % m35_p == 0 else "normal")
for m35_n, m35_lab, m35_up in ((0, "no thing", 4.9), (1, "direction from no thing", 3.5), (2, "bothbothing all parity universally", 2.1)):      # 0, 1 and 2, as stated
    ax.plot([m35_x(m35_n), m35_x(m35_n), m35_x(m35_n) + 0.4], [M35_N + 1.1, M35_N + m35_up, M35_N + m35_up], color=INK, lw=0.5, zorder=4)
    ax.text(m35_x(m35_n) + 0.6, M35_N + m35_up, m35_lab, fontsize=TICK, color=INK, ha="left", va="center", zorder=30)
for m35_dy, m35_txt, m35_col in M35_TEXT:
    ax.text(12.0, M35_Y - 22.6 - m35_dy, m35_txt, fontsize=NOTE, color=m35_col, ha="left", va="center", zorder=30)

# ---------------- module 36: the evens as parities: 0 no-parity, 2 all-parity, 4 same-parity, 6 bothbothing other-than-all-and-same-parity, 8 all-and-same-parity (a trial of what was stated) ----------------
M36_Y = -204.2
M36_TEXT = [
    (0.0, 'asked: a number has four podalings through it, two of the evens and two of the odds; when the number is odd, what is even in the two across podalings travelling through it', INK),
    (1.45, '0 is no-parity and 2 is all-parity and 4 is same-parity and 6 is bothbothing other-than-all-and-same-parity and 8 is all-and-same-parity', SOFT),
    (3.4, 'above, the evens shaded: the evens named are the evens of the only now of module 11, which runs 0, +1, −1, 2, 3, 5, 4, 6, 7, 8. in twos, 2, 4 and 8 each fill one place alone, each one place over from', INK),
    (4.85, 'the one before; 6 fills the place of 4 and the place of 2 both, and is one eight less one two (module 24), as ten is one eight and one two (module 20). every odd number, in twos, is the even before it', INK),
    (6.3, 'with the 1s place filled: 1 is 0 so filled, 3 is 2, 5 is 4, 7 is 6', INK),
    (7.75, 'with 2 as N, 1 and N is 3 and 1 less N is −1; in twos the 3 and the −1 end alike, 1 1. the numbering of an even number keeps odd and even at every number, for every even from 2 to 400; the', INK),
    (9.2, 'numbering of an odd number turns them over at every round (module 35)', INK),
    (11.15, 'readings made here, not given: what is even in an odd number is read as its parity, the even before it, and the odd number as alonging that even by 1, the direction from no thing (modules 34 and 35);', SOFT),
    (12.6, 'so through an odd number the across podalings come in from the even before it and go out to the even after it. 6 is read both ways: all-parity and same-parity held as two, and all-and-same-parity less', SOFT),
    (14.05, 'all-parity. the bi-inversionings of all-parity from +1, as 3 and −1 (module 25), are read as +1 with all-parity taken forward and back. prior is read as not a podaling: none of the four heads back, and −1', SOFT),
    (15.5, 'was given as seen facing back (module 11). not yet shown: whether the parities end at 8, where the only now ends, or go on to 16; why the only now has 5 before 4; how the four are right spiraling', SOFT),
]
ax.text(12.0, M36_Y, "the evens as parities: 0 no-parity, 2 all-parity, 4 same-parity, 6 bothbothing other-than-all-and-same-parity, 8 all-and-same-parity (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M36_A = M36_Y - 3.6
def m36_x(n): return 34.0 + 9.6*n                       # where the number n is drawn
M36_STATED = {0: ("no-parity",), 1: ("direction from no thing",), 2: ("all-parity",), 4: ("same-parity",), 6: ("bothbothing", "other-than-all-and-same-parity"), 8: ("all-and-same-parity",)}      # as stated; the 1 as stated in module 35
M36_SIX = {0: "no thing", 1: "other-than no thing", 2: "other-than 1 thing", 3: "all-things", 4: "same thing"}                        # the six of sheet 0, as stated there
assert [m36_n for m36_n in (0, 1, -1, 2, 3, 5, 4, 6, 7, 8) if m36_n % 2 == 0] == [m36_n for m36_n in sorted(M36_STATED) if m36_n % 2 == 0]     # the evens named are the evens of the only now of module 11
assert all(bin(m36_n).count("1") == 1 for m36_n in (2, 4, 8)) and 6 == 4 | 2 and 6 == 8 - 2                                          # in twos 2, 4 and 8 each fill one place; 6 fills the place of 4 and of 2, and is one eight less one two
assert all(m36_n == (m36_n - 1) | 1 for m36_n in (1, 3, 5, 7))                                                                        # an odd number is the even before it with the 1s place filled
for m36_lab, m36_dy, m36_col in (("the numbers", 0.0, INK), ("as stated", -2.5, INK), ("in the six of sheet 0", -5.4, SOFT), ("in twos: 8s 4s 2s 1s", -7.6, INK)):
    s9_t(m36_lab, 12.0, M36_A + m36_dy, m36_col, "left")
for m36_n in range(9):
    s9_box(m36_x(m36_n), M36_A, str(m36_n), fill=BACK_FILL if m36_n % 2 == 0 else "white")                                           # the evens shaded
    for m36_i, m36_lab in enumerate(M36_STATED.get(m36_n, ())):
        ax.text(m36_x(m36_n), M36_A - (2.5 if len(M36_STATED[m36_n]) == 1 else 2.2) - 1.1*m36_i, m36_lab, fontsize=TICK, color=INK, ha="center", va="center", zorder=30)
    if m36_n in M36_SIX: ax.text(m36_x(m36_n), M36_A - 5.4, M36_SIX[m36_n], fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
    s9_t(" ".join(format(m36_n, "04b")), m36_x(m36_n), M36_A - 7.6)
for m36_dy, m36_txt, m36_col in M36_TEXT:
    ax.text(12.0, M36_Y - 14.0 - m36_dy, m36_txt, fontsize=NOTE, color=m36_col, ha="left", va="center", zorder=30)

KEEP9 = KEEP
