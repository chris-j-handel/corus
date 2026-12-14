
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle as RCircle
R_W, R_H, R_FPS = 1280, 720, 30
RPT = 72.0/100.0
R_INK, R_SOFT, R_GUIDE, R_BLACK, R_PLAIN = "#262626", "#595959", "#9E9E9E", "#555555", "#EEEEEE"
R_TABLE = [[None, None, None, None, -1, 1, -1, 2, -1, 2, -1],             # eight rows of the printed table, top to bottom, as read from the photograph (module 15)
           [None, 1, 1, 0, 0, 0, 1, 0, 1, 1, 1],
           [-1, 2, -1, 1, -1, 1, 0, 2, -1, 1, -1],
           [1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0],
           [-1, 2, 0, 1, -1, 2, 0, 2, 0, 2, -1],
           [1, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1],
           [0, 2, -1, 2, 0, 2, 0, 1, 0, 1, -1],
           [1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 0]]
R_ZERO = (3, 4)
def r_mask(r, c):
    """module 15's reading of the mask: nothing on every other row; -1 and +1 in turn along the rows between"""
    return 0 if r % 2 == 1 else (-1 if c % 2 == 0 else 1)
R_X0, R_TOP, R_S = 60.0, 128.0, 62.0
def r_c(r, c): return np.array([R_X0 + (c + 0.5)*R_S, R_TOP + (r + 0.5)*R_S])
S_STEPS = 14
def s_stairs(start, side):
    """the places a self stands on: up one row on every odd step, across one place to its own side on every even step"""
    cells, (r, c) = [start], start
    for j in range(1, S_STEPS + 1):
        if j % 2 == 1: r -= 1
        else: c += side
        cells.append((r, c))
    return cells
S_A, S_B = s_stairs((7, 0), +1), s_stairs((7, 8), -1)
S_HOLD, S_MOVE, S_END = 20, 16, 30
S_FRAMES = (S_STEPS + 1)*S_HOLD + S_STEPS*S_MOVE + S_END
def s_when(f):
    """how many steps are made (0 to 14, with the part of a step under way), the step last finished, and whether one is under way"""
    per = S_HOLD + S_MOVE
    if f >= S_STEPS*per + S_HOLD: return float(S_STEPS), S_STEPS, False
    j, i = divmod(f, per)
    if i < S_HOLD: return float(j), j, False
    x = (i - S_HOLD + 1)/S_MOVE
    return j + x*x*(3 - 2*x), j, True
def s_kind(cell): return {0: "a plain place", 1: "a white place: +1 laid on", -1: "a black place: -1 laid on"}[r_mask(*cell)]
def s_val(cell):
    v = R_TABLE[cell[0]][cell[1]]
    return "." if v is None else ("(0)" if cell == R_ZERO else str(v))
class Film16s:
    def __init__(self):
        self.fig = plt.figure(figsize=(R_W/100, R_H/100), dpi=100)
        ax = self.ax = self.fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, R_W); ax.set_ylim(R_H, 0); ax.axis("off")
        def t(x, y, s, px, col=R_SOFT, bold=False, ha="left", **kw):
            return ax.text(x, y, s, fontsize=px*RPT, color=col, fontweight="bold" if bold else "normal", fontfamily=kw.pop("family", "DejaVu Sans"), ha=ha, va="baseline", zorder=kw.pop("zorder", 50), **kw)
        t(60, 52, "the edges as stairs on the binary surface", 28, R_INK, True)
        t(60, 88, "up on the odd steps, across on the even: two selves climb, and meet at the 0", 19)
        for r in range(8):
            for c in range(11):
                m = r_mask(r, c); x, y = R_X0 + c*R_S, R_TOP + r*R_S
                ax.fill([x, x + R_S, x + R_S, x], [y, y, y + R_S, y + R_S], facecolor=R_BLACK if m < 0 else "white" if m > 0 else R_PLAIN, edgecolor=R_GUIDE, lw=0.8*RPT, zorder=2)
                v = R_TABLE[r][c]
                if v is not None: t(x + R_S/2, y + R_S/2 + 7, str(v), 20, "white" if m < 0 else R_INK, ha="center", zorder=9)
        def broken(cells, lw, col, under=None):
            pts = [r_c(r, c) for r, c in cells]
            for p, q in zip(pts, pts[1:]):
                d = (q - p)/np.linalg.norm(q - p); a, b = p + 21*d, q - 21*d
                if under: ax.plot([a[0], b[0]], [a[1], b[1]], color=under, lw=(lw + 2.4)*RPT, solid_capstyle="butt", zorder=5.9)
                ax.plot([a[0], b[0]], [a[1], b[1]], color=col, lw=lw*RPT, solid_capstyle="butt", zorder=6)
        broken([(R_ZERO[0], c) for c in range(11)], 1.3, R_SOFT)
        broken(S_A, 3.2, R_INK, under="white"); broken(S_B, 3.2, R_INK, under="white")
        x0 = 790
        ax.add_patch(RCircle((x0 + 14, 150), 12, facecolor="none", edgecolor=R_INK, lw=3.2*RPT, zorder=50)); t(x0 + 36, 156, "one self, going across to the right", 16, R_INK)
        ax.add_patch(RCircle((x0 + 14, 290), 15, facecolor="none", edgecolor=R_INK, lw=1.6*RPT, zorder=50)); t(x0 + 36, 296, "the other, going across to the left", 16, R_INK)
        t(x0, 186, "it has read", 15); t(x0, 326, "it has read", 15)
        t(60, 668, "dark: -1 laid on.   white: +1 laid on.   pale: nothing laid on, the binary alone", 15)
        t(60, 696, "a trial of what was stated: the table and its mask are as read from one photograph; that the first step is up is a choice", 15)
        A = dict(animated=True)
        self.order = []
        add = lambda a: (self.order.append(a), a)[1]
        self.rb0 = add(RCircle((0, 0), 28, facecolor="none", edgecolor="white", lw=4.6*RPT, zorder=10.9, **A)); ax.add_patch(self.rb0)
        self.rb = add(RCircle((0, 0), 28, facecolor="none", edgecolor=R_INK, lw=1.8*RPT, zorder=11, **A)); ax.add_patch(self.rb)
        self.ra0 = add(RCircle((0, 0), 22, facecolor="none", edgecolor="white", lw=6.0*RPT, zorder=11.9, **A)); ax.add_patch(self.ra0)
        self.ra = add(RCircle((0, 0), 22, facecolor="none", edgecolor=R_INK, lw=3.4*RPT, zorder=12, **A)); ax.add_patch(self.ra)
        self.read_a = add(t(x0, 216, "", 17, R_INK, family="DejaVu Sans Mono", **A)); self.kind_a = add(t(x0, 244, "", 16, R_SOFT, **A))
        self.read_b = add(t(x0, 356, "", 17, R_INK, family="DejaVu Sans Mono", **A)); self.kind_b = add(t(x0, 384, "", 16, R_SOFT, **A))
        self.status = [add(t(x0, 470, "", 28, R_INK, True, **A)), add(t(x0, 506, "", 19, R_INK, **A)), add(t(x0, 536, "", 19, R_SOFT, **A))]
        self.fig.canvas.draw()
        self.bg = self.fig.canvas.copy_from_bbox(self.fig.bbox)
    def set(self, f):
        s, j, moving = s_when(f)
        k = min(int(np.floor(s)), S_STEPS - 1); x = s - k
        pa = r_c(*S_A[k]) + x*(r_c(*S_A[k + 1]) - r_c(*S_A[k])); pb = r_c(*S_B[k]) + x*(r_c(*S_B[k + 1]) - r_c(*S_B[k]))
        for ring, p in ((self.ra, pa), (self.ra0, pa), (self.rb, pb), (self.rb0, pb)): ring.center = tuple(p)
        so_far = lambda cells: " ".join(s_val(c) if i <= j else "." for i, c in enumerate(cells))
        self.read_a.set_text(so_far(S_A)); self.read_b.set_text(so_far(S_B))
        self.kind_a.set_text("" if moving else "now on " + s_kind(S_A[j])); self.kind_b.set_text("" if moving else "now on " + s_kind(S_B[j]))
        nxt = j + 1 if moving else j
        head = "the start" if nxt == 0 else ("an odd step: up" if nxt % 2 == 1 else "an even step: across")
        if S_A[j] == S_B[j]: second = "both stand on the 0" if S_A[j] == R_ZERO else "both stand on the -1 above it"
        else: second = "the two stand level, one on each side"
        third = "the sides are exchanged" if S_A[j][1] > S_B[j][1] else ""
        for tx, s_, col in zip(self.status, (head, second, third), (R_INK, R_INK, R_SOFT)):
            tx.set_text(s_); tx.set_color(col)
        if moving: self.status[1].set_color(R_GUIDE)
    def draw(self, f):
        self.set(f)
        self.fig.canvas.restore_region(self.bg)
        for a in self.order: self.ax.draw_artist(a)
        return np.asarray(self.fig.canvas.buffer_rgba())[..., :3]
