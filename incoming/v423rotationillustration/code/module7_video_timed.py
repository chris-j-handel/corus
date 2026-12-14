
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPolygon
M_PHI = (1 + 5**0.5)/2
M_E = np.array([np.cos(np.radians(37.0)), np.sin(np.radians(37.0))])       # the line runs up and right, as on the sheets
M_U = np.array([-M_E[1], M_E[0]])
M_TILT = np.radians(30.0)                                                  # the big view is the one used for the golden cards: seen a little from above,
M_AZ = np.arctan(np.tan(np.radians(37.0))/np.sin(M_TILT))                  # turned so that the line still runs up and right, and the three tubes stand apart
M_ALONG = np.array([np.cos(M_AZ), np.sin(M_AZ)*np.sin(M_TILT)])
M_UP = np.array([0.0, np.cos(M_TILT)])
M_ACROSS = np.array([np.sin(M_AZ), -np.cos(M_AZ)*np.sin(M_TILT)])
M_NEAR = np.array([-np.sin(M_AZ)*np.cos(M_TILT), np.sin(M_TILT), np.cos(M_AZ)*np.cos(M_TILT)])   # how far along, up and across each come toward the eye
M_INK, M_SOFT, M_GUIDE, M_RING = "#262626", "#595959", "#9E9E9E", "#404040"
M_TUBES = {"blue": ((0.0, 1.5), "#0072B2", "#A9CFE6"),                    # where each tube passes the disc, seen along the line (across, up); its colour; its pale colour
           "purple": ((1.5*np.cos(np.radians(210.0)), 1.5*np.sin(np.radians(210.0))), "#AA3377", "#E2B9CE"),
           "orange": ((1.5*np.cos(np.radians(330.0)), 1.5*np.sin(np.radians(330.0))), "#B85C00", "#E8C6A6")}
M_W, M_H, M_FPS = 1280, 720, 30
M_C3, M_SC = np.array([385.0, 380.0]), 50.0                                # the middle of the disc in the big view, and pixels for 1
M_CI, M_SI = np.array([1010.0, 330.0]), 42.0                               # the same for the small view along the line
M_T = 7.4                                                                  # the tubes are shown this far each side of the disc
MPT = 72.0/100.0
F_LEAD, F_TURN, F_HOLD, N_TURNS = 60, 36, 84, 4
M_FRAMES = F_LEAD + N_TURNS*(F_TURN + F_HOLD)
BALL_R, BALL_V, BALL_GAP, GATE = 0.22, 0.11, 1.7, -0.6
def m_pt(t, xf, yf):
    """a point of the device (along the line, across, up) in the big view"""
    t, xf, yf = np.broadcast_arrays(np.asarray(t, float), np.asarray(xf, float), np.asarray(yf, float))
    s = t[..., None]*M_ALONG + xf[..., None]*M_ACROSS + yf[..., None]*M_UP
    return np.stack([M_C3[0] + M_SC*s[..., 0], M_C3[1] - M_SC*s[..., 1]], axis=-1)
def m_axes(psi):
    """the long and short directions of the paddle (across, up) when it has turned psi degrees from long up"""
    c, s = np.cos(np.radians(psi)), np.sin(np.radians(psi))
    return np.array([s, c]), np.array([c, -s])
def m_covered(psi, xf, yf, grow=0.0):
    lo, sh = m_axes(psi)
    xf, yf = np.asarray(xf, float), np.asarray(yf, float)
    return (np.abs(xf*lo[0] + yf*lo[1]) <= M_PHI + grow) & (np.abs(xf*sh[0] + yf*sh[1]) <= 1.0 + grow)
def m_behind(psi, t, xf, yf):
    """is this point, beyond the disc, hidden behind the paddle from where the eye is?"""
    t = np.asarray(t, float)
    s = t/(-M_NEAR[0])                                                     # follow the line of sight from the point back to the plane of the disc
    return (t > 0) & m_covered(psi, xf + M_NEAR[2]*s, yf + M_NEAR[1]*s)
def m_corners(psi):
    lo, sh = m_axes(psi)
    return np.array([s1*M_PHI*lo + s2*sh for s1, s2 in ((1, 1), (1, -1), (-1, -1), (-1, 1))])
def m_run():
    """every picture's state: how far the paddle has turned, whether it is pausing, and where every ball is"""
    def psi_at(f):
        if f < F_LEAD: return 0.0, True
        k, into = divmod(f - F_LEAD, F_TURN + F_HOLD)
        if into < F_TURN:
            x = (into + 1)/F_TURN; return 90.0*k + 90.0*x*x*(3 - 2*x), x >= 1.0
        return 90.0*(k + 1), True
    balls = {n: [] for n in M_TUBES}
    states = []
    for f in range(-260, M_FRAMES):                                        # the tubes fill before the first picture
        psi, pausing = psi_at(max(f, 0))
        for name, ((xf, yf), col, pale) in M_TUBES.items():
            may = pausing and not bool(m_covered(psi, xf, yf, grow=BALL_R + 0.03))
            row, ahead = balls[name], None
            for i in range(len(row)):
                new = row[i] + BALL_V
                if row[i] < GATE <= new and not may: new = GATE - 1e-6
                if ahead is not None: new = min(new, ahead - BALL_GAP)
                row[i] = max(row[i], new); ahead = row[i]
            row[:] = [p for p in row if p <= M_T]
            if not row or row[-1] >= -M_T + BALL_GAP: row.append(-M_T)
        if f >= 0: states.append((psi, pausing, {n: list(r) for n, r in balls.items()}))
    return states
class Film7:
    def __init__(self):
        self.fig = plt.figure(figsize=(M_W/100, M_H/100), dpi=100)
        ax = self.ax = self.fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, M_W); ax.set_ylim(M_H, 0); ax.axis("off")
        def t(x, y, s, px, col=M_SOFT, bold=False, ha="left", **kw):
            return ax.text(x, y, s, fontsize=px*MPT, color=col, fontweight="bold" if bold else "normal", fontfamily="DejaVu Sans", ha=ha, va="baseline", zorder=50, **kw)
        x0 = 772
        t(x0, 52, "a paddle on a disc", 28, M_INK, True)
        t(x0, 88, "moving out of the way of balls in tubes", 19)
        t(M_CI[0], 186, "seen along the line", 16, ha="center")
        ax.plot(x0 + 40, 474, "o", ms=13*MPT, color=M_INK, mec="none", zorder=50); t(x0 + 56, 480, "open", 16)
        ax.plot(x0 + 150, 474, "o", ms=13*MPT, mfc="white", mec=M_INK, mew=2*MPT, zorder=50); t(x0 + 166, 480, "covered: waiting", 16)
        t(x0, 646, "a trial of what was stated: the paddle is laid in", 15)
        t(x0, 668, "the plane of the disc, and ring 1 is taken as its", 15)
        t(x0, 690, "short half-side", 15)
        p = m_pt(-M_T, 0, 0); t(p[0] - 34, p[1] + 58, "entering", 16, ha="center")
        p = m_pt(M_T, 0, 0); t(p[0] + 62, p[1] - 6, "leaving", 16, ha="left")
        t(30, 676, "the tubes run where the links set off, between rings 1 and 2", 16)
        t(30, 700, "a ball goes through when its place is open, and waits when it is covered", 16)
        # everything in the two views is drawn again for each picture, in this order: far things, the paddle, the rings, near things
        A = dict(animated=True)
        self.order = []
        add = lambda a: (self.order.append(a), a)[1]
        tf = np.linspace(0.0, M_T, 150); tn = np.linspace(-M_T, 0.0, 3)
        self.tf = tf
        self.far_line = [add(ax.plot([], [], color="black", lw=4.2*MPT, solid_capstyle="butt", zorder=1, **A)[0]), add(ax.plot([], [], color="white", lw=1.6*MPT, solid_capstyle="butt", zorder=1.05, **A)[0])]
        self.far_tube = {n: add(ax.plot([], [], color=pale, lw=7*MPT, solid_capstyle="butt", zorder=1.1, **A)[0]) for n, (pq, col, pale) in M_TUBES.items()}
        self.far_ball = {n: add(ax.plot([], [], "o", ms=2*BALL_R*M_SC*MPT, color=col, mec=M_INK, mew=1.5*MPT, zorder=1.5, **A)[0]) for n, (pq, col, pale) in M_TUBES.items()}
        self.plate = add(MPolygon(np.zeros((4, 2)), closed=True, facecolor="#DFDFDF", edgecolor=M_INK, lw=3*MPT, joinstyle="miter", zorder=2, **A)); ax.add_patch(self.plate)
        th = np.linspace(0, 2*np.pi, 181)
        for k in (1, 2):
            xy = m_pt(0.0, k*np.cos(th), k*np.sin(th)); add(ax.plot(xy[:, 0], xy[:, 1], color=M_RING, lw=2.2*MPT, zorder=3, **A)[0])
        xy = m_pt(0.0, (1 + M_PHI**2)**0.5*np.cos(th), (1 + M_PHI**2)**0.5*np.sin(th)); add(ax.plot(xy[:, 0], xy[:, 1], color=M_GUIDE, lw=1.5*MPT, dashes=(5, 4), zorder=3.1, **A)[0])
        xy = m_pt(tn, 0.0, 0.0)
        add(ax.plot(xy[:, 0], xy[:, 1], color="black", lw=4.2*MPT, solid_capstyle="butt", zorder=4, **A)[0]); add(ax.plot(xy[:, 0], xy[:, 1], color="white", lw=1.6*MPT, solid_capstyle="butt", zorder=4.05, **A)[0])
        for n, ((xf, yf), col, pale) in M_TUBES.items():
            xy = m_pt(tn, xf, yf); add(ax.plot(xy[:, 0], xy[:, 1], color=pale, lw=7*MPT, solid_capstyle="butt", zorder=4.1, **A)[0])
        self.near_ball = {n: add(ax.plot([], [], "o", ms=2*BALL_R*M_SC*MPT, color=col, mec=M_INK, mew=1.5*MPT, zorder=4.5, **A)[0]) for n, (pq, col, pale) in M_TUBES.items()}
        # the small view along the line
        self.iplate = add(MPolygon(np.zeros((4, 2)), closed=True, facecolor="#DFDFDF", edgecolor=M_INK, lw=2.4*MPT, joinstyle="miter", zorder=2, **A)); ax.add_patch(self.iplate)
        for k in (1, 2, 3):
            tk = np.linspace(0.0, 2*np.pi if k < 3 else np.pi, 181)
            add(ax.plot(M_CI[0] + M_SI*k*np.cos(tk), M_CI[1] - M_SI*k*np.sin(tk), color=M_RING, lw=2.0*MPT, zorder=3, **A)[0])
        self.idot = {}
        for n, ((xf, yf), col, pale) in M_TUBES.items():
            x, y = M_CI[0] + M_SI*xf, M_CI[1] - M_SI*yf
            self.idot[n] = (add(ax.plot(x, y, "o", ms=13*MPT, color=col, mec="none", zorder=5, **A)[0]), add(ax.plot(x, y, "o", ms=13*MPT, mfc="white", mec=col, mew=2.6*MPT, zorder=5, **A)[0]))
        add(t(M_CI[0], M_CI[1] + 7, "0", 20, "#0072B2", ha="center", **A))
        self.status = [add(t(x0, 540, "", 21, M_INK, **A)), add(t(x0, 570, "", 21, M_INK, **A))]
        self.readout = add(t(30, 44, "", 19, **A))
        self.fig.canvas.draw()
        self.bg = self.fig.canvas.copy_from_bbox(self.fig.bbox)
    def set(self, psi, pausing, balls):
        tf = self.tf
        hid = m_behind(psi, tf, 0.0, 0.0); xy = m_pt(tf, 0.0, 0.0); xy[hid] = np.nan
        for a in self.far_line: a.set_data(xy[:, 0], xy[:, 1])
        for n, ((xf, yf), col, pale) in M_TUBES.items():
            hid = m_behind(psi, tf, xf, yf); xy = m_pt(tf, xf, yf); xy[hid] = np.nan
            self.far_tube[n].set_data(xy[:, 0], xy[:, 1])
            pos = np.array(balls[n], float)
            far = pos[(pos > 0) & ~m_behind(psi, pos, xf, yf)]; near = pos[pos <= 0]
            xy = m_pt(far, xf, yf).reshape(-1, 2); self.far_ball[n].set_data(xy[:, 0], xy[:, 1])
            xy = m_pt(near, xf, yf).reshape(-1, 2); self.near_ball[n].set_data(xy[:, 0], xy[:, 1])
            cov = bool(m_covered(psi, xf, yf))
            self.idot[n][0].set_visible(not cov); self.idot[n][1].set_visible(cov)
        c = m_corners(psi)
        self.plate.set_xy(m_pt(0.0, c[:, 0], c[:, 1]))
        self.iplate.set_xy(np.column_stack([M_CI[0] + M_SI*c[:, 0], M_CI[1] - M_SI*c[:, 1]]))
        if not pausing: lines = ["the paddle is turning a quarter turn;", "every ball waits its place"]
        elif round(psi/90.0) % 2 == 0: lines = ["long up: purple and orange go through;", "blue is waiting"]
        else: lines = ["long across: blue goes through;", "purple and orange are waiting"]
        for tx, s in zip(self.status, lines): tx.set_text(s); tx.set_color(M_INK if pausing else M_SOFT)
        self.readout.set_text(f"the paddle has turned {int(round(psi))}°")
    def draw(self, psi, pausing, balls):
        self.set(psi, pausing, balls)
        self.fig.canvas.restore_region(self.bg)
        for a in self.order: self.ax.draw_artist(a)
        return np.asarray(self.fig.canvas.buffer_rgba())[..., :3]
