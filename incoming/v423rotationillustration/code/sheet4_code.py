
# ================ sheet 4: statements and trials, as numbered modules, continued ================
import os, pathlib
_scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
exec(compile((_scratch / "sheet_code.py").read_text(encoding="utf-8"), "sheet_code.py", "exec"), globals())    # sheet 1's code: its colours, sizes and helpers are used here
plt.close(fig)
XLIM4, YLIM4 = (6.0, 119.5), (-187.2, -7.6)
FIG_W4 = 7.2*(XLIM4[1] - XLIM4[0])/67.0               # the same size of drawing and lettering as the other sheets
FIG_H4 = FIG_W4*(YLIM4[1] - YLIM4[0])/(XLIM4[1] - XLIM4[0])
fig = plt.figure(figsize=(FIG_W4, FIG_H4))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_aspect("equal"); ax.set_xlim(*XLIM4); ax.set_ylim(*YLIM4)
set_frame(ax, "none"); ax.set_xticks([]); ax.set_yticks([])
ax.text(12.0, -9.5, "sheet 4: statements and trials, as modules, continued (modules 11 to 15 are on sheet 3, 1 to 10 on sheet 2; sheet 1 is the device and its views)", fontsize=BASE, color=SOFT, ha="left", va="center", zorder=30)
MODULE4 = ((16, -12.4), (17, -62.0), (18, -107.5), (19, -148.2))
for n, y in MODULE4:
    ax.add_patch(Circle((9.0, y), 1.05, facecolor="white", edgecolor=INK, lw=0.6, zorder=30))
    ax.text(9.0, y, str(n), fontsize=NOTE, color=INK, fontweight="bold", ha="center", va="center", zorder=31)
BLACK_PLACE, PLAIN_PLACE = "#555555", "#EEEEEE"

# ---------------- module 16: the edges reading the binary surface like a player piano roll (the strips of module 14 on the table of module 15, as read) ----------------
M16_Y = -12.4
ax.text(12.0, M16_Y, "the edges reading the binary surface like a player piano roll: the two strips laid on the printed table, as read (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M16_TABLE = [[None, None, None, None, -1, 1, -1, 2, -1, 2, -1],          # eight rows of the printed table, top to bottom, as read for module 15; None where the photograph does not show a value
             [None, 1, 1, 0, 0, 0, 1, 0, 1, 1, 1],
             [-1, 2, -1, 1, -1, 1, 0, 2, -1, 1, -1],
             [1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0],
             [-1, 2, 0, 1, -1, 2, 0, 2, 0, 2, -1],
             [1, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1],
             [0, 2, -1, 2, 0, 2, 0, 1, 0, 1, -1],
             [1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 0]]
M16_ZERO = (3, 4)                                                         # the circled 0: fourth row, fifth place
def m16_mask(r, c):
    """module 15's reading: nothing laid on every other row; -1 and +1 in turn along the rows between"""
    return 0 if r % 2 == 1 else (-1 if c % 2 == 0 else 1)
M16_X0, M16_TOP, M16_S = 16.0, M16_Y - 4.6, 2.8
def m16_c(r, c): return np.array([M16_X0 + (c + 0.5)*M16_S, M16_TOP - (r + 0.5)*M16_S])
for r in range(8):
    for c in range(11):
        v = M16_TABLE[r][c]; m = m16_mask(r, c)
        x, y = M16_X0 + c*M16_S, M16_TOP - (r + 1)*M16_S
        fc = BLACK_PLACE if m < 0 else "white" if m > 0 else PLAIN_PLACE
        ax.fill([x, x + M16_S, x + M16_S, x], [y, y, y + M16_S, y + M16_S], facecolor=fc, edgecolor=GUIDE, lw=0.4, zorder=2)
        if v is not None:
            ax.text(x + M16_S/2, y + M16_S/2, str(v), fontsize=NOTE, color="white" if m < 0 else INK, ha="center", va="center", zorder=9)
zr, zc = M16_ZERO
ax.add_patch(Circle(tuple(m16_c(zr, zc)), 1.0, facecolor="none", edgecolor=INK, lw=0.9, zorder=9))
M16_LINES = {"the co-linear between, from above to below": [(r, zc) for r in range(8)],
             "one edge, from below left to above right": [(zr - k, zc + k) for k in range(-4, 4)],
             "the other edge, from below right to above left": [(zr - k, zc - k) for k in range(-4, 4)],
             "the line across, from left to right": [(zr, c) for c in range(11)]}
def m16_draw(cells, kind):
    """a line through the centres of the cells, broken at each cell so that its value stays clear"""
    pts = [m16_c(r, c) for r, c in cells]
    for p, q in zip(pts, pts[1:]):
        d = (q - p)/np.linalg.norm(q - p); a, b = p + 0.92*d, q - 0.92*d
        if kind == "co": ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=2.6, solid_capstyle="butt", zorder=6); ax.plot([a[0], b[0]], [a[1], b[1]], color="white", lw=1.0, solid_capstyle="butt", zorder=6.1)
        elif kind == "edge": ax.plot([a[0], b[0]], [a[1], b[1]], color=INK, lw=1.7, solid_capstyle="butt", zorder=6)
        else: ax.plot([a[0], b[0]], [a[1], b[1]], color=SOFT, lw=0.8, solid_capstyle="butt", zorder=6)
for (name, cells), kind in zip(M16_LINES.items(), ("co", "edge", "edge", "across")):
    m16_draw(cells, kind)
def m16_kinds(cells):
    ks = ["black" if m16_mask(r, c) < 0 else "white" if m16_mask(r, c) > 0 else "plain" for r, c in cells]
    order = [k for i, k in enumerate(ks) if i == 0 or k != ks[i - 1]]
    kinds = sorted(set(ks), key=ks.index)
    return ks, (kinds[0] + " places only") if len(kinds) == 1 else (" and ".join(kinds) + " places in turn")
bx, by = 54.0, M16_TOP - 1.2
for i, ((name, cells), kind) in enumerate(zip(M16_LINES.items(), ("co", "edge", "edge", "across"))):
    y = by - 5.3*i
    if kind == "co": ax.plot([bx, bx + 3.0], [y, y], color="black", lw=2.6, solid_capstyle="butt", zorder=6); ax.plot([bx, bx + 3.0], [y, y], color="white", lw=1.0, solid_capstyle="butt", zorder=6.1)
    elif kind == "edge": ax.plot([bx, bx + 3.0], [y, y], color=INK, lw=1.7, solid_capstyle="butt", zorder=6)
    else: ax.plot([bx, bx + 3.0], [y, y], color=SOFT, lw=0.8, solid_capstyle="butt", zorder=6)
    ax.text(bx + 4.2, y, name, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
    vals = ["(" + str(M16_TABLE[r][c]) + ")" if (r, c) == M16_ZERO else ("." if M16_TABLE[r][c] is None else str(M16_TABLE[r][c])) for r, c in cells]
    ax.text(bx + 4.2, y - 1.55, "   ".join(vals), fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
    ax.text(bx + 4.2, y - 3.0, "it meets " + m16_kinds(cells)[1], fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
ky = M16_TOP - 8*M16_S - 2.0
for kx, fc, tc, lab in ((16.0, BLACK_PLACE, "white", "a black place: -1 laid on"), (44.0, "white", INK, "a white place: +1 laid on"), (72.0, PLAIN_PLACE, INK, "a plain place: nothing laid on, the binary alone")):
    ax.fill([kx, kx + 1.6, kx + 1.6, kx], [ky - 0.8, ky - 0.8, ky + 0.8, ky + 0.8], facecolor=fc, edgecolor=GUIDE, lw=0.4, zorder=2)
    ax.text(kx + 2.4, ky, lab, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ty = ky - 3.0
for dy, txt, col in ((0.0, "the co spiraling sequencings of alternating next priors, if keeping the two strips orthogonal to each other, and this co-linear between is orthogonal to the me parity of the bi coupling.", SOFT),
                     (1.45, "the co linear runs vertical up and down the numbers, and the primes are stable forming the co-spiralings. this is the corner of a cube concept, where three orthogonals are meeting", SOFT),
                     (2.9, "and two are meeting, and the third is rigid, and the fourth is relaxed same existing. the edges are reading the binary surface like a player piano roll,", SOFT),
                     (4.35, "and the surface is all-parity inversioning the betweens", SOFT),
                     (6.3, "the two strips of module 14 laid on the table of module 15, crossing at the circled 0. as read, the co-linear between them meets black and plain places in turn,", INK),
                     (7.75, "each edge meets white and plain places in turn, and the line across meets plain places only. so no edge through the 0 meets a black place, and the co-linear meets no white one", INK),
                     (9.2, "the -1 stand on the line up and down the numbers and the +1 on the two edges. the mask lies on every other row: as read, the surface lays all-parity on the rows between", INK),
                     (11.15, "read from one photograph of part of the table: a value may be misread, and the mask is module 15's reading, not the lines that print the table. the cube's rigid third and relaxed fourth are not drawn", SOFT),
                     (13.1, "climbed as stairs, up on the odd steps and across on the even, each self also meets a black place in every four steps, and the two share the 0 and the -1 above it", INK),
                     (14.55, "the moving picture of this module shows the stairs: module_16_edges_reading.mp4", INK)):
    ax.text(12.0, ty - dy, txt, fontsize=NOTE, color=col, ha="left", va="center", zorder=30)
# ---------------- module 17: a base ten number written as a binary surface, ones at the bottom right, scaling to the left, row upon row (a trial of what was stated) ----------------
M17_Y = -62.0
ax.text(12.0, M17_Y, "writing a base ten number as a binary surface: ones at the bottom right, scaling to the left, row upon row (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
def write_number(n, width):
    """the binary surface of a number, rows from the top: the ones at the bottom right, each place to the left worth twice the one before; a row full, the writing goes on in the row above, again from the right"""
    bits = [int(b) for b in bin(n)[2:][::-1]]                 # the ones place first
    n_rows = -(-len(bits)//width)
    grid = [[0]*width for _ in range(n_rows)]
    for i, b in enumerate(bits): grid[n_rows - 1 - i//width][width - 1 - i % width] = b
    return grid
def place_worth(n_rows, width):
    return [[2**((n_rows - 1 - r)*width + (width - 1 - c)) for c in range(width)] for r in range(n_rows)]
def between_mask(n_rows, width):
    """all-parity on the rows between: the bottom row plain, the next one between, in turn; on a row between, black (-1) above the ones place and white (+1) next to it, in turn"""
    return [[0 if (n_rows - 1 - r) % 2 == 0 else (-1 if (width - 1 - c) % 2 == 0 else 1) for c in range(width)] for r in range(n_rows)]
def m17_grid(x0, top, cw, ch, words, grounds=None, size=None, colours=None):
    for r, row in enumerate(words):
        for c, w_ in enumerate(row):
            x, y = x0 + c*cw, top - (r + 1)*ch
            g = 0 if grounds is None else grounds[r][c]
            ax.fill([x, x + cw, x + cw, x], [y, y, y + ch, y + ch], facecolor=BLACK_PLACE if g < 0 else "white" if g > 0 else PLAIN_PLACE, edgecolor=GUIDE, lw=0.4, zorder=2)
            col = "white" if g < 0 else (INK if colours is None else colours[r][c])
            ax.text(x + cw/2, y + ch/2, str(w_), fontsize=NOTE if size is None else size, color=col, ha="center", va="center", zorder=9)
M17_N1, M17_W1 = 12345, 5
M17_N2, M17_W2 = 12345678901234567890123456, 11
G1 = write_number(M17_N1, M17_W1); W1 = place_worth(len(G1), M17_W1); K1 = between_mask(len(G1), M17_W1)
G2 = write_number(M17_N2, M17_W2); K2 = between_mask(len(G2), M17_W2)
T1 = [[b + k for b, k in zip(br, kr)] for br, kr in zip(G1, K1)]; T2 = [[b + k for b, k in zip(br, kr)] for br, kr in zip(G2, K2)]
M17_TOP = M17_Y - 5.0
for x0, head in ((14.0, "what each place is worth"), (38.0, str(M17_N1) + " written"), (59.0, "all-parity on the row between")):
    ax.text(x0, M17_Y - 3.3, head, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
m17_grid(14.0, M17_TOP, 3.4, 2.8, W1, size=TICK)
m17_grid(38.0, M17_TOP, 2.8, 2.8, G1, colours=[[INK if b else GUIDE for b in row] for row in G1])
m17_grid(59.0, M17_TOP, 2.8, 2.8, T1, grounds=K1)
parts = [w_ for wr, gr in zip(W1, G1) for w_, b in zip(wr, gr) if b]
ax.text(14.0, M17_TOP - 3*2.8 - 1.7, str(M17_N1) + " = " + " + ".join(str(p) for p in sorted(parts, reverse=True)), fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.text(14.0, M17_TOP - 3*2.8 - 3.3, "the ones are at the bottom right; each place to the left is worth twice the one before;", fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
ax.text(14.0, M17_TOP - 3*2.8 - 4.75, "a row full, the writing goes on in the row above, again from the right", fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
ax.text(82.0, M17_Y - 3.3, "a longer number, eleven wide, with all-parity on the rows between", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
m17_grid(82.0, M17_TOP, 2.6, 2.6, T2, grounds=K2)
ax.text(82.0, M17_TOP - len(T2)*2.6 - 1.6, str(M17_N2), fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
def seen_zeros(table, mask):
    """places where a 0 on a plain row has -1 above and below and 1 on its two sides"""
    out = []
    for r in range(1, len(table) - 1):
        for c in range(1, len(table[0]) - 1):
            if mask[r][c] == 0 and table[r][c] == 0 and table[r - 1][c] == -1 and table[r + 1][c] == -1 and table[r][c - 1] == 1 and table[r][c + 1] == 1: out.append((r, c))
    return out
M17_SEEN = seen_zeros(T2, K2)
for r, c in M17_SEEN:
    ax.add_patch(Circle((82.0 + (c + 0.5)*2.6, M17_TOP - (r + 0.5)*2.6), 0.95, facecolor="none", edgecolor=INK, lw=0.9, zorder=10))
ty = M17_Y - 31.0
seen_words = ("no place" if not M17_SEEN else "one place (circled)" if len(M17_SEEN) == 1 else "these places (circled)")
for dy, txt, col in ((0.0, "likely the method is: the bottom right cell is 1 or 0. the bottom second from right is 1, number 2, or 0. like base ten writing from ones to the left, scaling the base", SOFT),
                     (1.95, "drawn here: the bottom right place is worth 1, the next to its left 2, then 4, 8 and so on, each place twice the one before it; a row full, the writing goes on in the row above, again from the right", INK),
                     (3.4, "read back from the surface, place by place, each of the two numbers comes out again whole. with all-parity laid on the rows between, as module 15 reads the printed table,", INK),
                     (4.85, "the longer surface shows " + seen_words + " where a 0 has -1 above and below and 1 on its two sides, as the circled 0 of the printed table has", INK),
                     (6.8, "choices made here: the two numbers; the widths, five and eleven; that a new row starts again at the right; that the bottom row is plain and the next one between;", SOFT),
                     (8.25, "and that on a row between the black stands above the ones place. which number, and how wide, the printed table is, is not known here", SOFT)):
    ax.text(12.0, ty - dy, txt, fontsize=NOTE, color=col, ha="left", va="center", zorder=30)

# ---------------- module 18: how the single and the twin connect: every link of sheet 1 is a 37 or a 43 (worked out from sheet 1 as it stands) ----------------
M18_Y = -107.5
M18_TEXT = [
    (0.0, 'how do single and twin primes connect in our illustrating. is there never two singles and or two twins and all the singles are in bi coupling with a twin and not both', SOFT),
    (1.95, "as drawn on sheet 1, the links are the connecting. every purple link is a 37, a single prime; every blue and every orange link is a 43, a twin prime, and its twin 41 is no link (the two numbers of a link's", INK),
    (3.4, 'name differ by 37 or by 43)', INK),
    (4.85, 'never two singles: no two 37s meet at any plane. every single with a twin, at both its ends: each 37 meets a blue 43 at one end and an orange 43 at the other. never two twins: all but once. two 43s', INK),
    (6.3, 'meet at 80 only, where 37 → 80 arrives and 80 → 123 leaves; at 40, 77 and 117 a 43 stands alone', INK),
    (8.25, 'on the ring planes, up and right, it is otherwise. twins stand together there: 3 with 5 and 7 at 37 and 43, and 13 with 17 at 77 and 83. of a twin pair only one stands: 13 without 11, 17 without 19. the', INK),
    (9.7, 'single 23 stands at 117, 120 and 123 with no other prime up and right; the single 2 stands beside 3 and 5 at 0 and 160', INK),
    (11.65, 'worked out from the links and the round pictures of sheet 1 as they stand; nothing is added to them. what bi coupling asks of a single and a twin, beyond meeting at a plane, is not yet shown', SOFT),
]
ax.text(12.0, M18_Y, "how the single and the twin connect: every link of sheet 1 is a 37 or a 43 (worked out from sheet 1 as it stands)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
def m18_x(t): return 28.0 + 0.52*t
M18_LINKS = []                                         # each link of sheet 1: from, to (as it is named), what the two numbers differ by, its colour
for m18_cn in CONNECTORS:
    m18_a, m18_b = (int(m18_v) for m18_v in m18_cn["name"].split(" " + ARROW + " "))
    M18_LINKS.append((m18_a, m18_b, abs(m18_b - m18_a), m18_cn["color"]))
assert all(m18_l[2] == (37 if m18_l[3] == PURPLE else 43) for m18_l in M18_LINKS)
M18_MEET = {m18_c: [(m18_l[2], m18_l[3]) for m18_col in (BLUE, ORANGE, PURPLE) for m18_l in M18_LINKS if m18_l[3] == m18_col and m18_c in m18_l[:2]] for m18_c in RING_SETS}
assert all(sum(1 for m18_e in m18_v if m18_e[0] == 37) <= 1 for m18_v in M18_MEET.values())                                   # no two 37s meet
assert [m18_c for m18_c, m18_v in M18_MEET.items() if sum(1 for m18_e in m18_v if m18_e[0] == 43) >= 2] == [80]               # two 43s meet at 80 only
for m18_c in RING_SETS:                                # the ring planes, set out along one line; the middle plane of a unit is lettered a little higher
    ax.plot([m18_x(m18_c)]*2, [M18_Y - 4.9, M18_Y - 15.0], color=GUIDE, lw=0.4, zorder=1)
    ax.text(m18_x(m18_c), M18_Y - 4.0 + (1.15 if m18_c in (40, 80, 120) else 0.0), str(m18_c), fontsize=TICK, color=ncol(m18_c), fontweight="bold" if is_prime(m18_c) else "normal", ha="center", va="center", zorder=30)
M18_ROW = {BLUE: (-6.8, -8.0), ORANGE: (-10.2, -11.4), PURPLE: (-13.6, -13.6)}
m18_seen = {BLUE: [], ORANGE: [], PURPLE: []}
for m18_a, m18_b, m18_d, m18_col in M18_LINKS:        # each link as an arrow from its first number to its second, on the row of its colour
    m18_lo, m18_hi = min(m18_a, m18_b), max(m18_a, m18_b)
    m18_k = 1 if any(m18_s[0] < m18_hi and m18_lo < m18_s[1] for m18_s in m18_seen[m18_col]) else 0
    m18_seen[m18_col].append((m18_lo, m18_hi))
    m18_y = M18_Y + M18_ROW[m18_col][m18_k]
    ax.annotate("", xy=(m18_x(m18_b), m18_y), xytext=(m18_x(m18_a), m18_y), arrowprops=dict(arrowstyle="-|>", color=m18_col, lw=1.5, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=4)
    ax.plot(m18_x(m18_a), m18_y, "o", ms=3.2, color=m18_col, mec="none", zorder=5)
for m18_col, m18_dy, m18_lab in ((BLUE, -7.4, "blue: 43, a twin"), (ORANGE, -10.8, "orange: 43, a twin"), (PURPLE, -13.6, "purple: 37, a single")):
    ax.text(12.0, M18_Y + m18_dy, m18_lab, fontsize=NOTE, color=m18_col, ha="left", va="center", zorder=30)
ax.text(12.0, M18_Y - 17.0, "at each plane,", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.text(12.0, M18_Y - 18.45, "the links that meet", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for m18_c, m18_list in M18_MEET.items():
    for m18_j, (m18_d, m18_col) in enumerate(m18_list):
        ax.text(m18_x(m18_c), M18_Y - 17.0 - 1.25*m18_j, str(m18_d), fontsize=TICK, color=m18_col, ha="center", va="center", zorder=30)
m18_bx = m18_x(80)                                    # a box round the one plane where two 43s meet
ax.plot([m18_bx - 0.8, m18_bx + 0.8, m18_bx + 0.8, m18_bx - 0.8, m18_bx - 0.8], [M18_Y - 16.25, M18_Y - 16.25, M18_Y - 20.25, M18_Y - 20.25, M18_Y - 16.25], color=INK, lw=0.7, zorder=3, solid_joinstyle="miter")
for m18_dy, m18_txt, m18_col in M18_TEXT:
    ax.text(12.0, M18_Y - 23.5 - m18_dy, m18_txt, fontsize=NOTE, color=m18_col, ha="left", va="center", zorder=30)

# ---------------- module 19: the spans: the all-parity runs between the markers (the table is as given; the reading of 1 and 0 is made here) ----------------
M19_Y = -148.2
M19_TEXT = [
    (0.0, 'the spans. the all-parity runs between the markers, in order. boundary read at every seam: out 100101, back 101001; at the twelfth: (loop), back 101001. the span lengths are the primes 7, 11, 13, 17,', SOFT),
    (1.45, '19, 23, 29, 31, 37, 41, 43, 47, in order', SOFT),
    (3.4, "checked: every seam is its run's start and its prime together; every next run starts 4 on from the seam, so each marker has four places. the twelve primes are every prime from 7 to 47, none left out.", INK),
    (4.85, 'the last seam, 362, is the twelve primes and the eleven markers together. 100101 read backwards is 101001', INK),
    (6.3, 'three of these numbers are ring planes of sheet 1: 0, where the first run starts; 43, where the fourth starts; and 83, the seam of the fifth. and if the diamonds of sheet 1 go on as the first three do, they', INK),
    (7.75, 'close at 25, 41, 61, 85 and so on up to 313: every marker from the second on holds one of these numbers', INK),
    (9.7, 'a reading made here, not given: all-parity is drawn as 1 and 0 in turn, and the six of a boundary read are taken as the last place of a run, the four of the marker, and the first place of the next run. so', SOFT),
    (11.15, 'read, the whole strip is 1 and 0 in turn, with one 0 doubled at each marker. as numbers in twos, 100101 is 37 and 101001 is 41: only a noticing. where this strip lies in the device is not yet shown', SOFT),
]
M19_SPANS = [(7, 0, 7), (11, 11, 22), (13, 26, 39), (17, 43, 60), (19, 64, 83), (23, 87, 110), (29, 114, 143), (31, 147, 178), (37, 182, 219), (41, 223, 264), (43, 268, 311), (47, 315, 362)]      # prime, run starts, seam: as given
M19_OUT, M19_BACK = "100101", "101001"                 # the boundary read, out and back: as given
assert all(m19_l[1] + m19_l[0] == m19_l[2] for m19_l in M19_SPANS) and all(M19_SPANS[m19_i + 1][1] == M19_SPANS[m19_i][2] + 4 for m19_i in range(11)) and M19_OUT[::-1] == M19_BACK
M19_CLOSE = [2*m19_n*(m19_n + 1) + 1 for m19_n in range(1, 13)]       # 5, 13, 25, 41, ...: where the diamonds of sheet 1 close, if they go on as the first three do
M19_BITS = {}                                          # a reading made here: a run is 1 and 0 in turn, beginning and ending in 1; a marker, going out, is 0 0 1 0
for m19_i, (m19_p, m19_s, m19_e) in enumerate(M19_SPANS):
    for m19_k in range(m19_p):
        M19_BITS[m19_s + m19_k] = 1 - m19_k % 2
    if m19_i < 11:
        for m19_k, m19_b in enumerate((0, 0, 1, 0)):
            M19_BITS[m19_e + m19_k] = m19_b
assert all("".join(str(M19_BITS[m19_l[2] - 1 + m19_k]) for m19_k in range(6)) == M19_OUT for m19_l in M19_SPANS[:11])
ax.text(12.0, M19_Y, "the spans: the all-parity runs between the markers, in order (the table as given, drawn as one strip)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
def m19_x(p): return 26.0 + 0.24*p
for m19_lab, m19_dy, m19_col in (("the primes", 4.6, INK), ("the strip", 6.5, INK), ("seam", 9.0, INK), ("run starts", 10.5, INK), ("a diamond closes", 12.0, SOFT)):
    ax.text(12.0, M19_Y - m19_dy, m19_lab, fontsize=NOTE, color=m19_col, ha="left", va="center", zorder=30)
m19_box = lambda m19_a, m19_b: ([m19_x(m19_a), m19_x(m19_b), m19_x(m19_b), m19_x(m19_a)], [M19_Y - 7.3, M19_Y - 7.3, M19_Y - 5.7, M19_Y - 5.7])
for m19_i, (m19_p, m19_s, m19_e) in enumerate(M19_SPANS):
    ax.fill(*m19_box(m19_s, m19_e), facecolor="white", edgecolor=INK, lw=0.6, zorder=3)                       # a run: white
    ax.text((m19_x(m19_s) + m19_x(m19_e))/2, M19_Y - 4.6, str(m19_p), fontsize=TICK, color=ncol(m19_p), fontweight="bold", ha="center", va="center", zorder=30)
    for m19_v, m19_dy, m19_sh in ((m19_e, 9.0, -0.3), (m19_s, 10.5, 0.3)):
        ax.plot([m19_x(m19_v)]*2, [M19_Y - 7.3, M19_Y - 7.9], color=INK, lw=0.5, zorder=1)
        ax.text(m19_x(m19_v) + m19_sh, M19_Y - m19_dy, str(m19_v), fontsize=TICK, color=ncol(m19_v), fontweight="bold" if is_prime(m19_v) else "normal", ha="center", va="center", zorder=30)
    if m19_i < 11:
        ax.fill(*m19_box(m19_e, M19_SPANS[m19_i + 1][1]), facecolor=BLACK_PLACE, edgecolor=INK, lw=0.4, zorder=3)   # a marker: dark, four places
ax.text(m19_x(362) + 0.8, M19_Y - 6.5, "(loop)", fontsize=TICK, color=SOFT, ha="left", va="center", zorder=30)
for m19_c in M19_CLOSE:
    ax.plot(m19_x(m19_c + 0.5), M19_Y - 6.5, "D", ms=2.8, mfc="white", mec=INK, mew=0.6, zorder=6)
    ax.text(m19_x(m19_c + 0.5), M19_Y - 12.0, str(m19_c), fontsize=TICK, color=ncol(m19_c), fontweight="bold" if is_prime(m19_c) else "normal", ha="center", va="center", zorder=30)
# one marker, enlarged: the first, with its seam at 7
ax.text(12.0, M19_Y - 17.8, "one marker, enlarged", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.text(12.0, M19_Y - 19.25, "(the first: its seam at 7)", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for m19_j, m19_q in enumerate(range(3, 15)):
    m19_cx, m19_mk = 40.0 + 2.2*m19_j, 7 <= m19_q <= 10
    ax.fill([m19_cx, m19_cx + 2.2, m19_cx + 2.2, m19_cx], [M19_Y - 19.6, M19_Y - 19.6, M19_Y - 17.4, M19_Y - 17.4], facecolor=BLACK_PLACE if m19_mk else PLAIN_PLACE, edgecolor=GUIDE, lw=0.4, zorder=2)
    ax.text(m19_cx + 1.1, M19_Y - 18.5, str(M19_BITS[m19_q]), fontsize=NOTE, color="white" if m19_mk else INK, ha="center", va="center", zorder=9)
    ax.text(m19_cx + 1.1, M19_Y - 20.6, str(m19_q), fontsize=TICK, color=ncol(m19_q), fontweight="bold" if is_prime(m19_q) else "normal", ha="center", va="center", zorder=30)
ax.plot([46.6, 59.8, 59.8, 46.6, 46.6], [M19_Y - 19.6, M19_Y - 19.6, M19_Y - 17.4, M19_Y - 17.4, M19_Y - 19.6], color=INK, lw=1.0, zorder=10, solid_joinstyle="miter")
for m19_cx, m19_cap in ((44.4, "the first run"), (53.2, "the marker"), (62.0, "the second run")):
    ax.text(m19_cx, M19_Y - 15.0, m19_cap, fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
ax.annotate("", xy=(59.6, M19_Y - 16.3), xytext=(46.8, M19_Y - 16.3), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=6)
ax.annotate("", xy=(46.8, M19_Y - 22.0), xytext=(59.6, M19_Y - 22.0), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=6)
for m19_dy, m19_word, m19_read in ((16.3, "out", M19_OUT), (22.0, "back", M19_BACK)):
    ax.text(46.0, M19_Y - m19_dy, m19_word, fontsize=NOTE, color=INK, ha="right", va="center", zorder=30)
    ax.text(60.4, M19_Y - m19_dy, m19_read, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
for m19_dy, m19_txt, m19_col in M19_TEXT:
    ax.text(12.0, M19_Y - 25.5 - m19_dy, m19_txt, fontsize=NOTE, color=m19_col, ha="left", va="center", zorder=30)

KEEP4 = KEEP + [BLACK_PLACE, PLAIN_PLACE]
