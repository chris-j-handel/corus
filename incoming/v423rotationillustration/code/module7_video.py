
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPolygon
M_PHI = (1 + 5**0.5)/2
M_TILT = np.radians(30.0)                                                  # the view used for the golden cards: seen a little from above,
M_AZ = np.arctan(np.tan(np.radians(37.0))/np.sin(M_TILT))                  # turned so that the line runs up and right
M_ALONG = np.array([np.cos(M_AZ), np.sin(M_AZ)*np.sin(M_TILT)])
M_UP = np.array([0.0, np.cos(M_TILT)])
M_ACROSS = np.array([np.sin(M_AZ), -np.cos(M_AZ)*np.sin(M_TILT)])
M_INK, M_SOFT, M_GUIDE, M_RING = "#262626", "#595959", "#9E9E9E", "#404040"
M_TUBES = {"blue": ((0.0, 1.5), "#0072B2", "#A9CFE6", 1),                 # where each tube passes the disc, seen along the line (across, up); colour; pale colour; +1 going up the numbers, -1 coming down
           "purple": ((1.5*np.cos(np.radians(210.0)), 1.5*np.sin(np.radians(210.0))), "#AA3377", "#E2B9CE", -1),
           "orange": ((1.5*np.cos(np.radians(330.0)), 1.5*np.sin(np.radians(330.0))), "#B85C00", "#E8C6A6", 1)}
M_W, M_H, M_FPS = 1280, 720, 30
M_C3, M_SC = np.array([385.0, 380.0]), 50.0
M_CI, M_SI = np.array([1010.0, 330.0]), 42.0
M_T = 7.4
MPT = 72.0/100.0
M_FRAMES = 660                                                             # 22 seconds
SLOT, BALL_R, BALL_V, GATE, TURN_F = 15, 0.22, 0.11, 0.6, 30               # pictures for one place in a chain; ball size; step for each picture; where a ball waits; pictures for a quarter turn
BALL_GAP = SLOT*BALL_V
def m_chain(lengths, gaps):
    out = []
    for c, g in zip(lengths, gaps): out += [1]*c + [0]*g
    return out
UP_CHAINS = m_chain([3, 1, 4, 2, 5, 1], [7, 11, 6, 10, 8, 12])                 # made up here: co-chains going up of these lengths, with these empty places between, round and round
DOWN_CHAINS = m_chain([2, 4, 1, 3, 2, 1], [7, 5, 10, 6, 9, 8])              # and coming down
def m_pt(t, xf, yf):
    t, xf, yf = np.broadcast_arrays(np.asarray(t, float), np.asarray(xf, float), np.asarray(yf, float))
    s = t[..., None]*M_ALONG + xf[..., None]*M_ACROSS + yf[..., None]*M_UP
    return np.stack([M_C3[0] + M_SC*s[..., 0], M_C3[1] - M_SC*s[..., 1]], axis=-1)
def m_axes(psi):
    """the long and short directions of the paddle (across, up); at 0 its long side points at the purple place"""
    a = np.radians(psi + 60.0)
    return np.array([np.sin(a), np.cos(a)]), np.array([np.cos(a), -np.sin(a)])
def m_covered(psi, xf, yf, grow=0.0):
    lo, sh = m_axes(psi)
    xf, yf = np.asarray(xf, float), np.asarray(yf, float)
    return (np.abs(xf*lo[0] + yf*lo[1]) <= M_PHI + grow) & (np.abs(xf*sh[0] + yf*sh[1]) <= 1.0 + grow)
def m_corners(psi):
    lo, sh = m_axes(psi)
    return np.array([s1*M_PHI*lo + s2*sh for s1, s2 in ((1, 1), (1, -1), (-1, -1), (-1, 1))])
def m_run(n_frames=M_FRAMES, pre=2520):
    """every picture's state. Nothing in the door is timed: it folds only when the co-chain going through has an empty next and one is waiting the other way."""
    balls = {n: [] for n in M_TUBES}
    psi = base = 0.0; turning = 0; open_for = "up"
    states, folds = [], []
    ups = [n for n, v in M_TUBES.items() if v[3] > 0]; downs = [n for n, v in M_TUBES.items() if v[3] < 0]
    for f in range(-pre, n_frames):
        g = f + pre
        if g % SLOT == 0:                                                  # the co-chains arrive with their gaps
            s = g//SLOT
            if UP_CHAINS[s % len(UP_CHAINS)]:
                for n in ups:
                    if not balls[n] or min(balls[n]) >= -M_T + BALL_GAP - 1e-9: balls[n].append(-M_T)
            if DOWN_CHAINS[s % len(DOWN_CHAINS)]:
                for n in downs:
                    if not balls[n] or max(balls[n]) <= M_T - BALL_GAP + 1e-9: balls[n].append(M_T)
        may_up, may_down = open_for == "up" and not turning, open_for == "down" and not turning
        for n in ups:
            ahead, new = None, []
            for p in sorted(balls[n], reverse=True):
                q = p + BALL_V
                if p < -GATE <= q and not may_up: q = -GATE - 1e-6         # wait before the disc
                if ahead is not None: q = min(q, ahead - BALL_GAP)
                q = max(p, q); new.append(q); ahead = q
            balls[n] = [q for q in new if q <= M_T]
        for n in downs:
            ahead, new = None, []
            for p in sorted(balls[n]):
                q = p - BALL_V
                if p > GATE >= q and not may_down: q = GATE + 1e-6
                if ahead is not None: q = max(q, ahead + BALL_GAP)
                q = min(p, q); new.append(q); ahead = q
            balls[n] = [q for q in new if q >= -M_T]
        if turning:
            turning += 1; x = turning/TURN_F; psi = base + 90.0*x*x*(3 - 2*x)
            if turning >= TURN_F:
                turning = 0; base += 90.0; psi = base; open_for = "down" if open_for == "up" else "up"
        else:
            if open_for == "up":
                next_empty = not any(-GATE - 0.5 < p <= 0.9 for n in ups for p in balls[n])
                waiting = any(abs(p - GATE) < 0.02 for n in downs for p in balls[n])
            else:
                next_empty = not any(-0.9 <= p < GATE + 0.5 for n in downs for p in balls[n])
                waiting = any(abs(p + GATE) < 0.02 for n in ups for p in balls[n])
            if next_empty and waiting:
                turning = 1; psi = base + 90.0*(1/TURN_F)**2*(3 - 2/TURN_F)
                if f >= 0: folds.append(f)
        if f >= 0: states.append((psi, bool(turning), {n: list(r) for n, r in balls.items()}, open_for))
    first = 180.0*np.floor(states[0][0]/180.0)                              # the paddle looks the same after half a turn, so the turn is read from the first picture
    states = [(p - first, t_, b, o) for p, t_, b, o in states]
    return states, folds
class Film7:
    def __init__(self):
        self.fig = plt.figure(figsize=(M_W/100, M_H/100), dpi=100)
        ax = self.ax = self.fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, M_W); ax.set_ylim(M_H, 0); ax.axis("off")
        def t(x, y, s, px, col=M_SOFT, bold=False, ha="left", **kw):
            return ax.text(x, y, s, fontsize=px*MPT, color=col, fontweight="bold" if bold else "normal", fontfamily="DejaVu Sans", ha=ha, va="baseline", zorder=50, **kw)
        x0 = 772
        t(x0, 52, "a paddle on a disc", 28, M_INK, True)
        t(x0, 88, "a door that stays open till the co-chain", 19)
        t(x0, 114, "going through has an empty next", 19)
        t(M_CI[0], 186, "seen along the line", 16, ha="center")
        ax.plot(x0 + 40, 474, "o", ms=13*MPT, color=M_INK, mec="none", zorder=50); t(x0 + 56, 480, "open", 16)
        ax.plot(x0 + 150, 474, "o", ms=13*MPT, mfc="white", mec=M_INK, mew=2*MPT, zorder=50); t(x0 + 166, 480, "covered: waiting", 16)
        t(x0, 646, "a trial of what was stated: the paddle lies in the", 15)
        t(x0, 668, "plane of the disc; the chains and their gaps are", 15)
        t(x0, 690, "made up here; the door is not timed", 15)
        p = m_pt(-M_T, 0, 0); t(p[0] - 34, p[1] + 58, "going up", 16, ha="center")
        p = m_pt(M_T, 0, 0); t(p[0] + 62, p[1] - 6, "coming down", 16, ha="left")
        t(30, 676, "blue and orange go up the numbers; purple comes down", 16)
        t(30, 700, "the door folds only at an empty next, when one is waiting the other way", 16)
        A = dict(animated=True)
        self.order = []
        add = lambda a: (self.order.append(a), a)[1]
        tfar = np.linspace(0.0, M_T, 3); tnear = np.linspace(-M_T, 0.0, 3)
        xy = m_pt(tfar, 0.0, 0.0)                                           # far things first; they are seen dimly through the paddle
        add(ax.plot(xy[:, 0], xy[:, 1], color="black", lw=4.2*MPT, solid_capstyle="butt", zorder=1, **A)[0]); add(ax.plot(xy[:, 0], xy[:, 1], color="white", lw=1.6*MPT, solid_capstyle="butt", zorder=1.05, **A)[0])
        for n, ((xf, yf), col, pale, d) in M_TUBES.items():
            xy = m_pt(tfar, xf, yf); add(ax.plot(xy[:, 0], xy[:, 1], color=pale, lw=7*MPT, solid_capstyle="butt", zorder=1.1, **A)[0])
        self.far_ball = {n: add(ax.plot([], [], "o", ms=2*BALL_R*M_SC*MPT, color=col, mec=M_INK, mew=1.5*MPT, zorder=1.5, **A)[0]) for n, (pq, col, pale, d) in M_TUBES.items()}
        self.plate = add(MPolygon(np.zeros((4, 2)), closed=True, facecolor=(0.875, 0.875, 0.875, 0.8), edgecolor=M_INK, lw=3*MPT, joinstyle="miter", zorder=2, **A)); ax.add_patch(self.plate)
        th = np.linspace(0, 2*np.pi, 181)
        for k in (1, 2):
            xy = m_pt(0.0, k*np.cos(th), k*np.sin(th)); add(ax.plot(xy[:, 0], xy[:, 1], color=M_RING, lw=2.2*MPT, zorder=3, **A)[0])
        xy = m_pt(0.0, (1 + M_PHI**2)**0.5*np.cos(th), (1 + M_PHI**2)**0.5*np.sin(th)); add(ax.plot(xy[:, 0], xy[:, 1], color=M_GUIDE, lw=1.5*MPT, dashes=(5, 4), zorder=3.1, **A)[0])
        xy = m_pt(tnear, 0.0, 0.0)
        add(ax.plot(xy[:, 0], xy[:, 1], color="black", lw=4.2*MPT, solid_capstyle="butt", zorder=4, **A)[0]); add(ax.plot(xy[:, 0], xy[:, 1], color="white", lw=1.6*MPT, solid_capstyle="butt", zorder=4.05, **A)[0])
        for n, ((xf, yf), col, pale, d) in M_TUBES.items():
            xy = m_pt(tnear, xf, yf); add(ax.plot(xy[:, 0], xy[:, 1], color=pale, lw=7*MPT, solid_capstyle="butt", zorder=4.1, **A)[0])
        self.near_ball = {n: add(ax.plot([], [], "o", ms=2*BALL_R*M_SC*MPT, color=col, mec=M_INK, mew=1.5*MPT, zorder=4.5, **A)[0]) for n, (pq, col, pale, d) in M_TUBES.items()}
        self.iplate = add(MPolygon(np.zeros((4, 2)), closed=True, facecolor="#DFDFDF", edgecolor=M_INK, lw=2.4*MPT, joinstyle="miter", zorder=2, **A)); ax.add_patch(self.iplate)
        for k in (1, 2, 3):
            tk = np.linspace(0.0, 2*np.pi if k < 3 else np.pi, 181)
            add(ax.plot(M_CI[0] + M_SI*k*np.cos(tk), M_CI[1] - M_SI*k*np.sin(tk), color=M_RING, lw=2.0*MPT, zorder=3, **A)[0])
        self.idot = {}
        for n, ((xf, yf), col, pale, d) in M_TUBES.items():
            x, y = M_CI[0] + M_SI*xf, M_CI[1] - M_SI*yf
            self.idot[n] = (add(ax.plot(x, y, "o", ms=13*MPT, color=col, mec="none", zorder=5, **A)[0]), add(ax.plot(x, y, "o", ms=13*MPT, mfc="white", mec=col, mew=2.6*MPT, zorder=5, **A)[0]))
        add(t(M_CI[0], M_CI[1] + 7, "0", 20, "#0072B2", ha="center", **A))
        self.status = [add(t(x0, 540, "", 21, M_INK, **A)), add(t(x0, 570, "", 21, M_INK, **A))]
        self.readout = add(t(30, 44, "", 19, **A))
        self.fig.canvas.draw()
        self.bg = self.fig.canvas.copy_from_bbox(self.fig.bbox)
    def set(self, psi, turning, balls, open_for):
        for n, ((xf, yf), col, pale, d) in M_TUBES.items():
            pos = np.array(balls[n], float)
            xy = m_pt(pos[pos > 0], xf, yf).reshape(-1, 2); self.far_ball[n].set_data(xy[:, 0], xy[:, 1])
            xy = m_pt(pos[pos <= 0], xf, yf).reshape(-1, 2); self.near_ball[n].set_data(xy[:, 0], xy[:, 1])
            cov = bool(m_covered(psi, xf, yf))
            self.idot[n][0].set_visible(not cov); self.idot[n][1].set_visible(cov)
        c = m_corners(psi)
        self.plate.set_xy(m_pt(0.0, c[:, 0], c[:, 1]))
        self.iplate.set_xy(np.column_stack([M_CI[0] + M_SI*c[:, 0], M_CI[1] - M_SI*c[:, 1]]))
        if turning: lines = ["an empty next: the door folds", "and releases the other direction"]
        elif open_for == "up": lines = ["open for going up: blue and orange", "co-chain through; purple waits"]
        else: lines = ["open for coming down: purple", "co-chains through; blue, orange wait"]
        for tx, s in zip(self.status, lines): tx.set_text(s); tx.set_color(M_SOFT if turning else M_INK)
        self.readout.set_text(f"the paddle has turned {int(round(psi))}°")
    def draw(self, psi, turning, balls, open_for):
        self.set(psi, turning, balls, open_for)
        self.fig.canvas.restore_region(self.bg)
        for a in self.order: self.ax.draw_artist(a)
        return np.asarray(self.fig.canvas.buffer_rgba())[..., :3]
