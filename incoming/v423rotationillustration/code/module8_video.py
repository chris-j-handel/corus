
import numpy as np
import matplotlib.pyplot as plt
Q_E = np.array([np.cos(np.radians(37.0)), np.sin(np.radians(37.0))])       # the line runs up and right, as on the sheets
Q_U = np.array([-Q_E[1], Q_E[0]])
Q_INK, Q_SOFT, Q_GUIDE, Q_FAINT, Q_BLUE, Q_GREEN = "#262626", "#595959", "#9E9E9E", "#BEBEBE", "#0072B2", "#009E73"
Q_W, Q_H, Q_FPS = 1280, 720, 30
Q_C, Q_STEP = np.array([372.0, 372.0]), 80.0                               # where 40 sits, and pixels for one numbering along the line
QPT = 72.0/100.0
Q_LEAD, Q_MOVE, Q_HOLD = 45, 27, 39
Q_FRAMES = Q_LEAD + 6*(Q_MOVE + Q_HOLD)
Q_ROWS = [("odd, odd", "two selves, each at an odd", ""), ("even, even", "two even priors arriving", ""), ("odd, odd", "one odd parity", ""),
          ("even", "one even parity: one co-now,", "both selves together"), ("odd, odd", "each self is its odd next", ""),
          ("even, even", "evens: the betweenings", ""), ("odd, odd", "the next odd, and on", "")]
def q_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))
def q_pt(n, off=0.0):
    s = (np.asarray(n, float) - 40.0)[..., None]*Q_STEP*Q_E + np.asarray(off, float)[..., None]*Q_U
    return np.stack([Q_C[0] + s[..., 0], Q_C[1] - s[..., 1]], axis=-1)
def q_when(f):
    """for a picture: where the self going up is, the step it is at or going to, and whether it is pausing"""
    if f < Q_LEAD: return 37.0, 0, True
    k, into = divmod(f - Q_LEAD, Q_MOVE + Q_HOLD); k += 1
    if into < Q_MOVE:
        x = (into + 1)/Q_MOVE; return 36.0 + k + x*x*(3 - 2*x), k, x >= 1.0
    return 37.0 + k, k, True
class Film8:
    def __init__(self):
        self.fig = plt.figure(figsize=(Q_W/100, Q_H/100), dpi=100)
        ax = self.ax = self.fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, Q_W); ax.set_ylim(Q_H, 0); ax.axis("off")
        def t(x, y, s, px, col=Q_SOFT, bold=False, ha="left", va="baseline", **kw):
            return ax.text(x, y, s, fontsize=px*QPT, color=col, fontweight="bold" if bold else "normal", fontfamily="DejaVu Sans", ha=ha, va=va, zorder=50, **kw)
        x0 = 772
        t(x0, 52, "two co-momenting", 28, Q_INK, True)
        t(x0, 88, "in one bi-coupling: one moment, and on", 19)
        ends = q_pt(np.array([36.45, 43.55]))
        ax.plot(ends[:, 0], ends[:, 1], color="black", lw=4.2*QPT, solid_capstyle="butt", zorder=2); ax.plot(ends[:, 0], ends[:, 1], color="white", lw=1.6*QPT, solid_capstyle="butt", zorder=2.05)
        for n in range(37, 44):
            p = q_pt(n); ax.plot(p[0], p[1], "o", ms=9*QPT, color="black", mec="none", zorder=3)
            a, b = q_pt(n, 44.0), q_pt(n, -44.0); ax.plot([a[0], b[0]], [a[1], b[1]], color=Q_GUIDE, lw=1.2*QPT, zorder=1)
            p = q_pt(n, -72.0); t(p[0], p[1], str(n), 21, Q_BLUE if q_prime(n) else Q_INK, q_prime(n), ha="center", va="center")
            p = q_pt(n, -104.0); t(p[0], p[1], "odd" if n % 2 else "even", 15, ha="center", va="center")
        t(30, 676, "green goes up the numbers, from me-parity; dark comes down, from all-parity", 16)
        t(30, 700, "at every step the two are at the same parity", 16)
        t(x0, 646, "a trial of what was stated: the two selves, their", 15)
        t(x0, 668, "two directions and their start at 37 and 43 are", 15)
        t(x0, 690, "choices made here", 15)
        A = dict(animated=True)
        self.order = []
        add = lambda a: (self.order.append(a), a)[1]
        th = np.linspace(0, 2*np.pi, 121); c = q_pt(40.0)
        self.conow = add(ax.plot(c[0] + 52*np.cos(th), c[1] + 52*np.sin(th), color=Q_BLUE, lw=2*QPT, dashes=(5, 4), zorder=4, **A)[0])
        self.conow_t = add(t(c[0] - 70, c[1] - 62, "one co-now", 17, Q_BLUE, ha="right", va="center", **A))
        self.up = add(ax.plot([], [], "o", ms=30*QPT, color=Q_GREEN, mec=Q_INK, mew=1.5*QPT, zorder=5, **A)[0])
        self.down = add(ax.plot([], [], "o", ms=30*QPT, color=Q_INK, mec=Q_INK, mew=1.5*QPT, zorder=5, **A)[0])
        self.rows = []
        for r, (par, w1, w2) in enumerate(Q_ROWS):
            y = 162 + 46*r
            mark = add(ax.plot(x0 + 5, y - 8, "o", ms=13*QPT, mfc=Q_INK, mec=Q_INK, mew=2*QPT, zorder=50, **A)[0])
            self.rows.append((mark, add(t(x0 + 28, y, f"{37 + r} and {43 - r}", 21, **A)), add(t(x0 + 170, y, par, 21, **A))))
        self.status = [add(t(x0, 540, "", 21, Q_INK, **A)), add(t(x0, 570, "", 21, Q_INK, **A))]
        self.fig.canvas.draw()
        self.bg = self.fig.canvas.copy_from_bbox(self.fig.bbox)
    def set(self, up, k, pausing):
        down = 80.0 - up
        p = q_pt(up, 27.0); self.up.set_data([p[0]], [p[1]])
        p = q_pt(down, -27.0); self.down.set_data([p[0]], [p[1]])
        together = pausing and k == 3
        self.conow.set_visible(together); self.conow_t.set_visible(together)
        for r, (mark, t1, t2) in enumerate(self.rows):
            here, coming = r == k and pausing, r == k and not pausing
            col = Q_INK if (here or coming) else (Q_SOFT if r < k else Q_FAINT)
            mark.set_visible(here or coming); mark.set_markerfacecolor(Q_INK if here else "white")
            for tx in (t1, t2): tx.set_color(col); tx.set_fontweight("bold" if here else "normal")
        lines = Q_ROWS[k][1:] if pausing else ("each self steps one numbering on", "")
        for tx, s in zip(self.status, lines): tx.set_text(s); tx.set_color(Q_INK if pausing else Q_SOFT)
    def draw(self, up, k, pausing):
        self.set(up, k, pausing)
        self.fig.canvas.restore_region(self.bg)
        for a in self.order: self.ax.draw_artist(a)
        return np.asarray(self.fig.canvas.buffer_rgba())[..., :3]
