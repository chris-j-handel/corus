
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patheffects as vpe
V_PHI = (1 + 5**0.5)/2
V_TILT = np.radians(30.0)
V_AZ = np.arctan(np.tan(np.radians(37.0))/np.sin(V_TILT))
V_PROJ = np.array([[np.cos(V_AZ), np.sin(V_AZ)*np.sin(V_TILT)], [0.0, np.cos(V_TILT)], [np.sin(V_AZ), -np.cos(V_AZ)*np.sin(V_TILT)]])   # along, up, across: the sheet's view
V_DIAG = np.ones(3)/3**0.5
V_R = (1 + V_PHI**2)**0.5
V_CARDS = {"upright": (1, 2, "#F2F2F2"), "along": (0, 1, "#D9D9D9"), "across": (2, 0, "#BFBFBF")}     # first and second direction of its own plane; its grey
V_ORDER = [("along", (1, -1)), ("across", (-1, 1)), ("across", (1, 1)), ("along", (1, 1)), "far",
           ("upright", (1, 1)), ("upright", (1, -1)), ("upright", (-1, 1)), ("upright", (-1, -1)), "near",
           ("along", (-1, -1)), ("across", (-1, -1)), ("across", (1, -1)), ("along", (-1, 1))]                 # far to near, fixed by the side the eye is on
V_TURNS = ("upright", "along", "across")
V_INK, V_SOFT, V_GUIDE, V_FAINT, V_BLUE = "#262626", "#595959", "#9E9E9E", "#BEBEBE", "#0072B2"
V_W, V_H, V_FPS = 1280, 720, 30
V_C, V_S = np.array([372.0, 364.0]), 150.0
F_START, F_MOVE, F_HOLD = 45, 42, 48                         # pictures: the opening still, each turn, each pause
V_FRAMES = F_START + 6*(F_MOVE + F_HOLD)
PT = 72.0/100.0                                              # points for one pixel
def v_clip(poly, axis, sign):
    out = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        ina, inb = sign*a[axis] >= -1e-12, sign*b[axis] >= -1e-12
        if ina: out.append(a)
        if ina != inb: out.append(a + (a[axis]/(a[axis] - b[axis]))*(b - a))
    return out
def v_rect(turned):
    c, s = np.cos(np.radians(turned)), np.sin(np.radians(turned))
    return [np.array([sl*V_PHI*c - ss*s, sl*V_PHI*s + ss*c]) for sl, ss in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
def v_pix(name, pq):
    i1, i2, grey = V_CARDS[name]
    pq = np.asarray(pq, float).reshape(-1, 2); v = np.zeros((len(pq), 3)); v[:, i1] = pq[:, 0]; v[:, i2] = pq[:, 1]
    s = v @ V_PROJ
    return np.column_stack([V_C[0] + V_S*s[:, 0], V_C[1] - V_S*s[:, 1]])
def v_when(f):
    """for a picture: how far each card has turned, the step it is at or going to, whether it is pausing, and which card is turning"""
    turned = {n: 0.0 for n in V_CARDS}
    if f < F_START: return turned, 0, True, None
    k, into = divmod(f - F_START, F_MOVE + F_HOLD); k += 1
    for j in range(1, k): turned[V_TURNS[(j - 1) % 3]] += 90.0
    who = V_TURNS[(k - 1) % 3]
    if into < F_MOVE:
        x = (into + 1)/F_MOVE; turned[who] += 90.0*x*x*(3 - 2*x); return turned, k, x >= 1.0, who
    turned[who] += 90.0; return turned, k, True, who
class Film:
    def __init__(self):
        self.fig = plt.figure(figsize=(V_W/100, V_H/100), dpi=100)
        ax = self.ax = self.fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, V_W); ax.set_ylim(V_H, 0); ax.axis("off")
        t = lambda x, y, s, px, col=V_SOFT, bold=False, **kw: ax.text(x, y, s, fontsize=px*PT, color=col, fontweight="bold" if bold else "normal", ha="left", va="baseline", zorder=50, **kw)
        x0 = 772
        t(x0, 52, "the diagonal turning machine", 28, V_INK, True)
        t(x0, 88, "three golden cards inside their sphere:", 19)
        t(x0, 114, "one turns at a time, and two do not", 19)
        self.rows = []
        for row in range(1, 7):
            y = 190 + 54*(row - 1); odd = row % 2 == 1
            mark, = ax.plot(x0 + 5, y - 9, "o", ms=14*PT, mfc=V_INK, mec=V_INK, mew=2*PT, zorder=50)
            self.rows.append((mark, t(x0 + 28, y, str(row), 25), t(x0 + 62, y, "odd" if odd else "even", 21), t(x0 + 128, y, "other-than" if odd else "other-than-other-than", 21)))
        self.status = [t(x0, 556, "", 22), t(x0, 586, "", 22)]
        t(x0, 668, "a trial of what was stated; the order of the cards", 15)
        t(x0, 690, "and the way round each turns are choices made here", 15)
        self.readout = t(30, 44, "", 19)
        t(30, 676, "the blue 0 at the middle is living inside", 16)
        t(30, 700, "all twelve corners stay on one sphere", 16)
        th = np.linspace(0, 2*np.pi, 361)
        ax.plot(V_C[0] + V_S*V_R*np.cos(th), V_C[1] + V_S*V_R*np.sin(th), color=V_GUIDE, lw=2*PT, zorder=1)
        self.dyn = []
    def draw(self, turned, k, pausing, who):
        ax = self.ax
        for a in self.dyn: a.remove()
        dyn = self.dyn = []
        for rank, item in enumerate(V_ORDER):
            z = 3.0 + 0.05*rank
            if isinstance(item, str):
                sgn = 1 if item == "far" else -1
                tip = V_DIAG @ V_PROJ; end = V_C + sgn*1.2*V_S*V_R*np.array([tip[0], -tip[1]])
                dyn += ax.plot([V_C[0], end[0]], [V_C[1], end[1]], color=V_GUIDE, lw=2*PT, zorder=z, dashes=(7, 5))
                continue
            name, (s1, s2) = item
            rect = v_rect(turned[name]); poly = v_clip(v_clip(rect, 0, s1), 1, s2)
            if len(poly) < 3: continue
            grey = V_CARDS[name][2]; xy = v_pix(name, poly)
            dyn += ax.fill(xy[:, 0], xy[:, 1], facecolor=grey, edgecolor=grey, lw=0.6*PT, zorder=z)
            for j in range(len(poly)):
                a, b = poly[j], poly[(j + 1) % len(poly)]
                if (abs(a[0]) < 1e-9 and abs(b[0]) < 1e-9) or (abs(a[1]) < 1e-9 and abs(b[1]) < 1e-9): continue
                seg = xy[[j, (j + 1) % len(poly)]]
                dyn += ax.plot(seg[:, 0], seg[:, 1], color=V_INK, lw=3*PT, zorder=z + 0.01, solid_capstyle="round")
            mine = [p for p in rect if s1*p[0] >= 0 and s2*p[1] >= 0]
            if mine:
                d = v_pix(name, mine); dyn += ax.plot(d[:, 0], d[:, 1], "o", ms=10*PT, color="black", mec="none", zorder=z + 0.02)
        dyn += ax.plot(V_C[0], V_C[1], "o", ms=13*PT, color=V_BLUE, mec="white", mew=2*PT, zorder=6)          # the 0, living inside
        dyn.append(ax.text(V_C[0] + 13, V_C[1] - 11, "0", fontsize=21*PT, color=V_BLUE, fontweight="bold", ha="left", va="baseline", zorder=6.1,
                           path_effects=[vpe.withStroke(linewidth=4*PT, foreground="white")]))
        if k == 0:
            for name, (pq, dx, dy, ha) in {"upright": ((V_PHI, 0), 0, -22, "center"), "along": ((V_PHI, 1), 14, 4, "left"), "across": ((V_PHI, 1), 16, 6, "left")}.items():
                p = v_pix(name, [pq])[0]
                dyn.append(ax.text(p[0] + dx, p[1] + dy, name, fontsize=17*PT, color=V_SOFT, ha=ha, va="baseline", zorder=50))
        for row, (mark, t1, t2, t3) in enumerate(self.rows, start=1):
            here, coming = row == k and pausing, row == k and not pausing
            col = V_INK if (here or coming) else (V_SOFT if row < k else V_FAINT)
            mark.set_visible(here or coming); mark.set_markerfacecolor(V_INK if here else "white")
            for tx in (t1, t2, t3): tx.set_color(col); tx.set_fontweight("bold" if here else "normal")
        if k == 0: lines = ["as it began: the long sides cycle", "up, along, across"]
        elif not pausing: lines = [f"{who} is turning;", "the other two stay"]
        elif k == 3: lines = ["each card has turned once:", "the long sides cycle the other way round"]
        elif k == 6: lines = ["each card has turned twice:", "the three stand as they began"]
        else: lines = ["two cards are long the same way", ""]
        for tx, s in zip(self.status, lines): tx.set_text(s); tx.set_color(V_INK if pausing else V_SOFT)
        self.readout.set_text("     ".join(f"{n} {int(round(turned[n]))}°" for n in V_CARDS))
        self.fig.canvas.draw()
        return np.asarray(self.fig.canvas.buffer_rgba())[..., :3]
