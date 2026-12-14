
import numpy as np
import matplotlib.pyplot as plt
P_W, P_H, P_FPS = 1280, 720, 30
PPT = 72.0/100.0
P_INK, P_SOFT, P_GUIDE = "#262626", "#595959", "#9E9E9E"
P_T, P_AZ = np.radians(30.0), np.arctan(np.tan(np.radians(37.0))/np.sin(np.radians(30.0)))       # the view used for the golden cards and for modules 12 and 13: the line runs up and right
P_ALONG = np.array([np.cos(P_AZ), np.sin(P_AZ)*np.sin(P_T)]); P_ACROSS = np.array([np.sin(P_AZ), -np.cos(P_AZ)*np.sin(P_T)])
P_E, P_D, P_R = 40, 110.0, 120.0                         # the even of the unit; one number along the line and how far off it an even stands, in picture points
P_C = np.array([400.0, 385.0])
P_SIDE = {2: 1.0, 4: -1.0, 6: 1.0, 8: -1.0}             # module 12: 0 and the odds on the line; the evens take the two sides across in turn
def p_place(n): return (n % 10) if n % 10 != 9 else -1
def p_side(n): return P_SIDE.get(p_place(n), 0.0)
def p_model(num):
    """(along, across) of a self at a number that may lie between two whole numbers: straight from one number's place to the next"""
    lo = int(np.floor(num)); f = num - lo
    a0, a1 = np.array([lo - P_E, p_side(lo)]), np.array([lo + 1 - P_E, p_side(lo + 1)])
    return a0 + f*(a1 - a0)
def p_xy(al, ac):
    v = al*P_D*P_ALONG + ac*P_R*P_ACROSS
    return P_C + np.array([v[0], -v[1]])
P_HOLD, P_MOVE, P_END = 36, 33, 30
P_FRAMES = 6*(P_HOLD + P_MOVE) + P_HOLD + P_END          # 16 seconds
def p_when(f):
    """how far the two have gone (0 to 6), the step last reached, and whether they are between steps"""
    per = P_HOLD + P_MOVE
    if f >= 6*per + P_HOLD: return 6.0, 6, False
    k, i = divmod(f, per)
    if i < P_HOLD: return float(k), k, False
    x = (i - P_HOLD + 1)/P_MOVE
    return k + x*x*(3 - 2*x), k, True
def p_words(k):
    a_n, b_n = 37 + k, 43 - k
    if a_n == b_n: return f"{a_n} and {b_n}", "co-zeroing", "here me now", "co-zeroing"
    if p_side(a_n) == 0.0 and p_side(b_n) == 0.0: return f"{a_n} and {b_n}", "both on the line", "linear", "linear"
    return f"{a_n} and {b_n}", "both square to the line", "parallel", "parallel"
I_C, I_R = np.array([1010.0, 290.0]), 95.0
class Film13:
    def __init__(self):
        self.fig = plt.figure(figsize=(P_W/100, P_H/100), dpi=100)
        ax = self.ax = self.fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, P_W); ax.set_ylim(P_H, 0); ax.axis("off")
        def t(x, y, s, px, col=P_SOFT, bold=False, ha="left", **kw):
            return ax.text(x, y, s, fontsize=px*PPT, color=col, fontweight="bold" if bold else "normal", fontfamily="DejaVu Sans", ha=ha, va="baseline", zorder=50, **kw)
        t(60, 52, "podalings: turn taking through the six", 28, P_INK, True)
        t(60, 88, "two selves through one unit, on the line and square to it", 19)
        e0, e1 = p_xy(-3.7, 0), p_xy(3.7, 0)
        ax.plot([e0[0], e1[0]], [e0[1], e1[1]], color="black", lw=5.0*PPT, solid_capstyle="butt", zorder=3)
        ax.plot([e0[0], e1[0]], [e0[1], e1[1]], color="white", lw=1.8*PPT, solid_capstyle="butt", zorder=3.1)
        t(e1[0] + 10, e1[1] - 6, "the line", 16)
        path = np.array([p_xy(*p_model(float(n))) for n in range(37, 44)])
        ax.plot(path[:, 0], path[:, 1], color=P_GUIDE, lw=1.4*PPT, zorder=2.5)
        below = 32*np.array([np.sin(np.radians(37.0)), np.cos(np.radians(37.0))])
        for n in range(37, 44):
            q = p_xy(*p_model(float(n)))
            if p_side(n) != 0.0:
                foot = p_xy(n - P_E, 0.0)
                ax.plot([q[0], foot[0]], [q[1], foot[1]], color=P_GUIDE, lw=1.2*PPT, dashes=(4, 3), zorder=2)
                out = (q - foot)/np.linalg.norm(q - foot)
                t(q[0] + 30*out[0], q[1] + 30*out[1] + 6, str(n), 17, P_INK, ha="center")
            else:
                t(q[0] + below[0], q[1] + below[1] + 6, str(n), 17, P_INK, ha="center")
            ax.plot(q[0], q[1], "o", ms=6*PPT, color=P_SOFT, mec="none", zorder=4)
        th = np.linspace(0, 2*np.pi, 181)
        ax.plot(I_C[0] + I_R*np.cos(th), I_C[1] + I_R*np.sin(th), color=P_GUIDE, lw=1.3*PPT, dashes=(5, 4), zorder=2)
        ax.plot([I_C[0] - I_R, I_C[0] + I_R], [I_C[1], I_C[1]], color=P_GUIDE, lw=1.0*PPT, zorder=1.5)
        for sgn in (-1, 0, 1):
            ax.plot(I_C[0] + sgn*I_R, I_C[1], "o", ms=6*PPT, color=P_SOFT, mec="none", zorder=4)
        t(I_C[0], I_C[1] - I_R - 26, "seen along the line", 16, ha="center")
        t(I_C[0] - I_R - 16, I_C[1] + 6, "38", 17, P_INK, ha="right"); t(I_C[0] + I_R + 16, I_C[1] + 6, "42", 17, P_INK, ha="left")
        t(I_C[0], I_C[1] + 44, "the line", 14, ha="center")
        ax.plot(72, 594, "o", ms=13*PPT, color=P_INK, mec="none", zorder=50); t(92, 600, "one self, going up the numbers from 37", 16)
        ax.plot(470, 594, "o", ms=22*PPT, mfc="white", mec=P_INK, mew=2.4*PPT, zorder=50); t(494, 600, "the other, coming down from 43", 16)
        self.slots = [60 + 150*k for k in range(7)]
        for k in range(7): t(self.slots[k], 648, p_words(k)[3], 17, P_GUIDE)
        t(60, 696, "a trial of what was stated: the six is drawn as the unit 37 to 43; which side 38 and 42 stand is a choice", 15)
        A = dict(animated=True)
        self.order = []
        add = lambda a: (self.order.append(a), a)[1]
        self.mb = add(ax.plot([], [], "o", ms=22*PPT, mfc="white", mec=P_INK, mew=2.4*PPT, zorder=7, **A)[0])
        self.ma = add(ax.plot([], [], "o", ms=13*PPT, color=P_INK, mec="none", zorder=8, **A)[0])
        self.ib = add(ax.plot([], [], "o", ms=22*PPT, mfc="white", mec=P_INK, mew=2.4*PPT, zorder=7, **A)[0])
        self.ia = add(ax.plot([], [], "o", ms=13*PPT, color=P_INK, mec="none", zorder=8, **A)[0])
        self.status = [add(t(860, 470, "", 30, P_INK, True, **A)), add(t(860, 508, "", 21, P_INK, **A)), add(t(860, 540, "", 21, P_SOFT, **A))]
        self.now = add(t(60, 648, "", 17, P_INK, **A))                 # the turn now reached: the same word in ink, with a bar under it
        self.bar = add(ax.plot([], [], color=P_INK, lw=2.2*PPT, solid_capstyle="butt", zorder=50, **A)[0])
        self.fig.canvas.draw()
        self.bg = self.fig.canvas.copy_from_bbox(self.fig.bbox)
    def set(self, f):
        s, k, moving = p_when(f)
        a, b = p_model(37.0 + s), p_model(43.0 - s)
        qa, qb = p_xy(*a), p_xy(*b)
        self.ma.set_data([qa[0]], [qa[1]]); self.mb.set_data([qb[0]], [qb[1]])
        self.ia.set_data([I_C[0] + I_R*a[1]], [I_C[1]]); self.ib.set_data([I_C[0] + I_R*b[1]], [I_C[1]])
        w = p_words(k)
        for tx, s_, col in zip(self.status, w[:3], (P_INK, P_INK, P_SOFT)):
            tx.set_text(s_); tx.set_color(P_GUIDE if moving else col)
        self.now.set_text("" if moving else w[3]); self.now.set_x(self.slots[k])
        self.bar.set_data(([], []) if moving else ([self.slots[k], self.slots[k] + 9.6*len(w[3])], [658, 658]))
    def draw(self, f):
        self.set(f)
        self.fig.canvas.restore_region(self.bg)
        for a in self.order: self.ax.draw_artist(a)
        return np.asarray(self.fig.canvas.buffer_rgba())[..., :3]
