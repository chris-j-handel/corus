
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
R_KS = list(range(-4, 4))                                                 # how far along its edge a self stands: 4 below the 0 up to 3 beyond it
def r_cell_a(k): return (R_ZERO[0] - k, R_ZERO[1] + k)                    # the edge aiming up and right
def r_cell_b(k): return (R_ZERO[0] - k, R_ZERO[1] - k)                    # the edge aiming up and left
R_HOLD, R_MOVE, R_END = 36, 33, 30
R_FRAMES = len(R_KS)*R_HOLD + (len(R_KS) - 1)*R_MOVE + R_END
def r_when(f):
    """how far along the edges the two are (from -4 to 3), the place last reached, and whether they are between places"""
    per = R_HOLD + R_MOVE; last = len(R_KS) - 1
    if f >= last*per + R_HOLD: return float(R_KS[-1]), last, False
    i, j = divmod(f, per)
    if j < R_HOLD: return float(R_KS[i]), i, False
    x = (j - R_HOLD + 1)/R_MOVE
    return R_KS[i] + x*x*(3 - 2*x), i, True
def r_kind(cell): return {0: "a plain place", 1: "a white place", -1: "a black place"}[r_mask(*cell)]
def r_val(cell):
    v = R_TABLE[cell[0]][cell[1]]
    return "." if v is None else str(v)
R_WHERE = {-4: "four below the 0", -3: "three below the 0", -2: "two below the 0", -1: "one below the 0", 0: "crossing at the 0", 1: "one beyond the 0", 2: "two beyond the 0", 3: "three beyond the 0"}
class Film16:
    def __init__(self):
        self.fig = plt.figure(figsize=(R_W/100, R_H/100), dpi=100)
        ax = self.ax = self.fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, R_W); ax.set_ylim(R_H, 0); ax.axis("off")
        def t(x, y, s, px, col=R_SOFT, bold=False, ha="left", **kw):
            return ax.text(x, y, s, fontsize=px*RPT, color=col, fontweight="bold" if bold else "normal", fontfamily=kw.pop("family", "DejaVu Sans"), ha=ha, va="baseline", zorder=kw.pop("zorder", 50), **kw)
        t(60, 52, "the edges reading the binary surface", 28, R_INK, True)
        t(60, 88, "two selves come up two edges square to each other, and cross at the 0", 19)
        for r in range(8):
            for c in range(11):
                m = r_mask(r, c); x, y = R_X0 + c*R_S, R_TOP + r*R_S
                ax.fill([x, x + R_S, x + R_S, x], [y, y, y + R_S, y + R_S], facecolor=R_BLACK if m < 0 else "white" if m > 0 else R_PLAIN, edgecolor=R_GUIDE, lw=0.8*RPT, zorder=2)
                v = R_TABLE[r][c]
                if v is not None: t(x + R_S/2, y + R_S/2 + 7, str(v), 20, "white" if m < 0 else R_INK, ha="center", zorder=9)
        def broken(cells, kind):
            pts = [r_c(r, c) for r, c in cells]
            for p, q in zip(pts, pts[1:]):
                d = (q - p)/np.linalg.norm(q - p); a, b = p + 21*d, q - 21*d
                if kind == "co": ax.plot([a[0], b[0]], [a[1], b[1]], color="black", lw=5*RPT, solid_capstyle="butt", zorder=6); ax.plot([a[0], b[0]], [a[1], b[1]], color="white", lw=1.8*RPT, solid_capstyle="butt", zorder=6.1)
                elif kind == "edge": ax.plot([a[0], b[0]], [a[1], b[1]], color=R_INK, lw=3.0*RPT, solid_capstyle="butt", zorder=6)
                else: ax.plot([a[0], b[0]], [a[1], b[1]], color=R_SOFT, lw=1.3*RPT, solid_capstyle="butt", zorder=6)
        broken([(r, R_ZERO[1]) for r in range(8)], "co")
        broken([r_cell_a(k) for k in R_KS], "edge"); broken([r_cell_b(k) for k in R_KS], "edge")
        broken([(R_ZERO[0], c) for c in range(11)], "across")
        t(R_X0 + (R_ZERO[1] + 0.5)*R_S, R_TOP - 10, "the co-linear between", 15, ha="center")
        x0 = 790
        ax.add_patch(RCircle((x0 + 14, 150), 12, facecolor="none", edgecolor=R_INK, lw=3.2*RPT, zorder=50)); t(x0 + 36, 156, "one self, on the edge aiming up and right", 16, R_INK)
        ax.add_patch(RCircle((x0 + 14, 290), 15, facecolor="none", edgecolor=R_INK, lw=1.6*RPT, zorder=50)); t(x0 + 36, 296, "the other, on the edge aiming up and left", 16, R_INK)
        t(x0, 186, "it has read", 15); t(x0, 326, "it has read", 15)
        t(60, 668, "dark: -1 laid on.   white: +1 laid on.   pale: nothing laid on, the binary alone", 15)
        t(60, 696, "a trial of what was stated: the table and its mask are as read from one photograph; that the selves move along the edges is a choice", 15)
        A = dict(animated=True)
        self.order = []
        add = lambda a: (self.order.append(a), a)[1]
        self.rb = add(RCircle((0, 0), 28, facecolor="none", edgecolor=R_INK, lw=1.8*RPT, zorder=11, **A)); ax.add_patch(self.rb)
        self.ra = add(RCircle((0, 0), 22, facecolor="none", edgecolor=R_INK, lw=3.4*RPT, zorder=12, **A)); ax.add_patch(self.ra)
        self.read_a = add(t(x0, 218, "", 21, R_INK, family="DejaVu Sans Mono", **A)); self.kind_a = add(t(x0, 246, "", 16, R_SOFT, **A))
        self.read_b = add(t(x0, 358, "", 21, R_INK, family="DejaVu Sans Mono", **A)); self.kind_b = add(t(x0, 386, "", 16, R_SOFT, **A))
        self.status = [add(t(x0, 470, "", 28, R_INK, True, **A)), add(t(x0, 506, "", 19, R_INK, **A)), add(t(x0, 536, "", 19, R_SOFT, **A))]
        self.fig.canvas.draw()
        self.bg = self.fig.canvas.copy_from_bbox(self.fig.bbox)
    def set(self, f):
        s, i, moving = r_when(f)
        zc = r_c(*R_ZERO); step = R_S*np.array([1.0, -1.0])
        pa, pb = zc + s*step, zc + s*step*np.array([-1.0, 1.0])
        self.ra.center = tuple(pa); self.rb.center = tuple(pb)
        def so_far(cell_of):
            out = []
            for j, k in enumerate(R_KS):
                v = r_val(cell_of(k)); v = "(" + v + ")" if k == 0 else " " + v + " "
                out.append(v if j <= i else " . ")
            return "".join(out)
        self.read_a.set_text(so_far(r_cell_a)); self.read_b.set_text(so_far(r_cell_b))
        k = R_KS[i]
        self.kind_a.set_text("" if moving else "now on " + r_kind(r_cell_a(k))); self.kind_b.set_text("" if moving else "now on " + r_kind(r_cell_b(k)))
        lines = [R_WHERE[k], "co-zeroing: here me now" if k == 0 else "the two stand level, one on each side", "" if k <= 0 else "the sides are exchanged"]
        for tx, s_, col in zip(self.status, lines, (R_INK, R_INK, R_SOFT)):
            tx.set_text(s_); tx.set_color(R_GUIDE if moving else col)
    def draw(self, f):
        self.set(f)
        self.fig.canvas.restore_region(self.bg)
        for a in self.order: self.ax.draw_artist(a)
        return np.asarray(self.fig.canvas.buffer_rgba())[..., :3]
