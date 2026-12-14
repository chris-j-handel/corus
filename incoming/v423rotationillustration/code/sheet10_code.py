
# ================ sheet 10: statements and trials, as numbered modules, continued ================
import os, pathlib
_scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
exec(compile((_scratch / "sheet_code.py").read_text(encoding="utf-8"), "sheet_code.py", "exec"), globals())    # sheet 1's code: its colours, sizes and helpers are used here
plt.close(fig)
XLIM10, YLIM10 = (6.0, 119.5), (-54.8 - 0/START_PX_PER_UNIT, -7.6)          # when a module is added: the bottom as it stands and a whole number of pixels more (k/START_PX_PER_UNIT), so that nothing above is drawn anew
FIG_W10 = 7.2*(XLIM10[1] - XLIM10[0])/67.0               # the same size of drawing and lettering as the other sheets
FIG_H10 = FIG_W10*(YLIM10[1] - YLIM10[0])/(XLIM10[1] - XLIM10[0])
fig = plt.figure(figsize=(FIG_W10, FIG_H10))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_aspect("equal"); ax.set_xlim(*XLIM10); ax.set_ylim(*YLIM10)
set_frame(ax, "none"); ax.set_xticks([]); ax.set_yticks([])
ax.text(12.0, -9.5, "sheet 10: statements and trials, as modules, continued (modules 31 to 36 are on sheet 9; sheet 6 shows the flow of the concepts; sheet 1 is the device and its views)", fontsize=BASE, color=SOFT, ha="left", va="center", zorder=30)
MODULE10 = [(37, -12.4)]                                  # a list, so that one module can stand alone: the next is added inside the brackets as ", (38, y)"
for n, y in MODULE10:
    ax.add_patch(Circle((9.0, y), 1.05, facecolor="white", edgecolor=INK, lw=0.6, zorder=30))
    ax.text(9.0, y, str(n), fontsize=NOTE, color=INK, fontweight="bold", ha="center", va="center", zorder=31)
def s10_box(x, y, txt, w=4.0, fill="white", heavy=False):
    ax.fill([x - w/2, x + w/2, x + w/2, x - w/2], [y - 1.1, y - 1.1, y + 1.1, y + 1.1], facecolor=fill, edgecolor=INK if heavy else GUIDE, lw=1.0 if heavy else 0.5, zorder=3 if heavy else 2)
    ax.text(x, y, txt, fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
def s10_t(txt, x, y, col=None, ha="center", weight="normal"): ax.text(x, y, txt, fontsize=NOTE, color=INK if col is None else col, fontweight=weight, ha=ha, va="center", zorder=9)

# ---------------- module 37: the box of now: two rows and two columns travelling through each other; the along in each across and the across in each along (a trial of what was stated) ----------------
M37_Y = -12.4
M37_TEXT = [
    (0.0, 'asked: the parities named close at 8 with all-and-same-parity, where the only now ends; what is 16, one more parity or a beginning again', INK),
    (1.45, 'your concept illustrating does not include the along in each across and the across in each along. next is one parallel line higher and one parallel line right is possibling next and left of that is existing', SOFT),
    (2.9, 'now and the box of now is two rows and two columns traveling through each other', SOFT),
    (4.85, 'above: two rows, across, and two columns, along, travelling through each other, all four heading right or up as in module 35. every row is met by both columns and every column by both rows, so each', INK),
    (6.3, 'across has along in it and each along has across in it: four meetings, with the box of now between them, each of its four sides a piece of one of the four. the upper row is next, one parallel line higher;', INK),
    (7.75, 'the right column is possibling next, one parallel line right; the left column is existing now', INK),
    (9.7, 'readings made here, not given: the lower row is not named and is read as now. the two rows are read as the two across podalings of module 35, in on now and out on next, and the two columns as the', SOFT),
    (11.15, 'two along podalings, in on existing now and out on possibling next. so across goes out one line higher than it came in and rises by an along, and along goes out one line right of where it came in and', SOFT),
    (12.6, 'moves over by an across. two rows by two columns is 4, and the four, sixteen, 64 and 256 of module 23 are read as this box taken again in each of its places. not yet shown: which numbers stand at the', SOFT),
    (14.05, 'four meetings; which along carries across up, and which across carries along over; how this is right spiraling. modules 33 and 35 draw the four without the box: not yet mended', SOFT),
]
ax.text(12.0, M37_Y, "the box of now: two rows and two columns travelling through each other; the along in each across and the across in each along (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M37_A = M37_Y - 12.5
M37_CX = 44.0
M37_ROWS = (("now", -3.0, SOFT), ("next", 3.0, INK))                     # the two rows, across: the upper is next, one parallel line higher, as stated; the lower is not named and is read here as now
M37_COLS = (("existing now", -5.0), ("possibling next", 5.0))            # the two columns, along: possibling next is one parallel line right, and existing now is left of it, as stated
M37_ARROW = dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7)
ax.fill([M37_CX - 5.0, M37_CX + 5.0, M37_CX + 5.0, M37_CX - 5.0], [M37_A - 3.0, M37_A - 3.0, M37_A + 3.0, M37_A + 3.0], facecolor=BACK_FILL, edgecolor="none", zorder=1)      # the box of now, between the two rows and the two columns
s10_t("the box of now", M37_CX, M37_A)
for m37_lab, m37_dy, m37_col in M37_ROWS:                                # each row heads right
    ax.annotate("", xy=(M37_CX + 15.0, M37_A + m37_dy), xytext=(M37_CX - 15.0, M37_A + m37_dy), arrowprops=M37_ARROW, zorder=6)
    s10_t(m37_lab, M37_CX + 16.0, M37_A + m37_dy, m37_col, "left")
for m37_lab, m37_dx in M37_COLS:                                         # each column heads up
    ax.annotate("", xy=(M37_CX + m37_dx, M37_A + 8.0), xytext=(M37_CX + m37_dx, M37_A - 8.0), arrowprops=M37_ARROW, zorder=6)
    ax.text(M37_CX + m37_dx, M37_A + 9.3, m37_lab, fontsize=TICK, color=INK, ha="center", va="center", zorder=30)
M37_MEET = [(m37_dx, m37_dy) for m37_lab, m37_dx in M37_COLS for m37_lab2, m37_dy, m37_col in M37_ROWS]
assert len(set(M37_MEET)) == 4                                           # every row is met by both columns and every column by both rows: four meetings
for m37_dx, m37_dy in M37_MEET:
    ax.add_patch(Circle((M37_CX + m37_dx, M37_A + m37_dy), 0.33, facecolor=INK, edgecolor="none", zorder=7))
M37_SMALL = dict(arrowstyle="-|>", color=INK, lw=0.6, shrinkA=0, shrinkB=0, mutation_scale=6)
ax.annotate("", xy=(M37_CX - 17.0, M37_A + 3.0), xytext=(M37_CX - 17.0, M37_A - 3.0), arrowprops=M37_SMALL, zorder=6)                 # from the lower row to the upper: one parallel line higher
ax.text(M37_CX - 17.8, M37_A, "one parallel line higher", fontsize=TICK, color=INK, ha="right", va="center", zorder=30)
ax.annotate("", xy=(M37_CX + 5.0, M37_A - 9.4), xytext=(M37_CX - 5.0, M37_A - 9.4), arrowprops=M37_SMALL, zorder=6)                   # from the left column to the right: one parallel line right
ax.text(M37_CX, M37_A - 10.7, "one parallel line right", fontsize=TICK, color=INK, ha="center", va="center", zorder=30)
# at the right: the four lines beside the four podalings of module 35 (a reading made here)
s10_t("read here with the four podalings of module 35:", 68.0, M37_A + 5.2, SOFT, "left")
for m37_i, (m37_a, m37_b) in enumerate((("the upper row, next", "even out across next to right"), ("the lower row", "even in across now from left"), ("the right column, possibling next", "odd out along next to up"), ("the left column, existing now", "odd in along now from down"))):
    s10_t(m37_a, 68.0, M37_A + 2.8 - 2.0*m37_i, None, "left"); s10_t(m37_b, 89.0, M37_A + 2.8 - 2.0*m37_i, SOFT, "left")
for m37_dy, m37_txt, m37_col in M37_TEXT:
    ax.text(12.0, M37_Y - 26.0 - m37_dy, m37_txt, fontsize=NOTE, color=m37_col, ha="left", va="center", zorder=30)

KEEP10 = KEEP
