
# ================ sheet 3: statements and trials, as numbered modules, continued ================
import os, pathlib
_scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
exec(compile((_scratch / "sheet_code.py").read_text(encoding="utf-8"), "sheet_code.py", "exec"), globals())    # sheet 1's code: its colours, sizes and helpers are used here
plt.close(fig)
XLIM3, YLIM3 = (6.0, 119.5), (-213.0, -7.6)
FIG_W3 = 7.2*(XLIM3[1] - XLIM3[0])/67.0               # the same size of drawing and lettering as sheets 1 and 2
FIG_H3 = FIG_W3*(YLIM3[1] - YLIM3[0])/(XLIM3[1] - XLIM3[0])
fig = plt.figure(figsize=(FIG_W3, FIG_H3))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_aspect("equal"); ax.set_xlim(*XLIM3); ax.set_ylim(*YLIM3)
set_frame(ax, "none"); ax.set_xticks([]); ax.set_yticks([])
ax.text(12.0, -9.5, "sheet 3: statements and trials, as modules, continued (modules 1 to 10 are on sheet 2; sheet 1 is the device and its views)", fontsize=BASE, color=SOFT, ha="left", va="center", zorder=30)
MODULE3 = ((11, -12.4), (12, -55.0), (13, -100.0), (14, -136.5), (15, -181.0))
for n, y in MODULE3:
    ax.add_patch(Circle((9.0, y), 1.05, facecolor="white", edgecolor=INK, lw=0.6, zorder=30))
    ax.text(9.0, y, str(n), fontsize=NOTE, color=INK, fontweight="bold", ha="center", va="center", zorder=31)
GREEN3, CELL_MINUS = "#009E73", "#C8C8C8"

# ---------------- module 11: self assembling -1 0 1 2 3, from one at 1 and none (a trial of what was stated) ----------------
CELL_LINES = ["def a_cell(prior, observing):",
              "    a_plus = a_minus = False",
              "    for plus, minus in observing:",
              "        a_plus = either(a_plus, plus)",
              "        a_minus = either(a_minus, minus)",
              "    surfacing_plus = both(a_plus, other_than(a_minus))",
              "    surfacing_minus = both(a_minus, other_than(a_plus))",
              "    prior_plus, prior_minus = prior",
              "    no_prior = both(other_than(prior_plus), other_than(prior_minus))",
              "    gives_plus = either(both(no_prior, surfacing_plus), both(prior_minus, other_than(surfacing_minus)))",
              "    gives_minus = either(both(no_prior, surfacing_minus), both(prior_plus, other_than(surfacing_plus)))",
              "    next_plus = either(gives_plus, both(prior_plus, surfacing_plus))",
              "    next_minus = either(gives_minus, both(prior_minus, surfacing_minus))"]
def nand(a, b): return not (a and b)
def other_than(a): return nand(a, a)                    # the three words, each made of nand alone
def both(a, b): return other_than(nand(a, b))
def either(a, b): return nand(other_than(a), other_than(b))
exec("\n".join(CELL_LINES + ["    return (next_plus, next_minus), (gives_plus, gives_minus)"]), globals())     # the lines shown are the lines run; only the last line is added
C_PLUS, C_MINUS, C_NONE = (True, False), (False, True), (False, False)
def row_of_cells(lo, hi, nows, held, with_same=True):
    """cells at the numbers lo..hi. held: the cells that hold a sign at the start and have just given it; no one observes from outside.
    each cell observes what its prior number, itself (if with_same) and its next number gave one now before; all are asked together. Returns what each holds and what each observed"""
    idx = list(range(lo, hi + 1)); states = [held.get(i, C_NONE) for i in idx]; gives = list(states)
    rows, seen = [dict(zip(idx, states))], [{}]
    for t in range(1, nows):
        new_s, new_g, ob = [], [], {}
        for k, i in enumerate(idx):
            obs = [gives[j] for j in ((k - 1, k, k + 1) if with_same else (k - 1, k + 1)) if 0 <= j < len(idx)]
            gp, gm = any(o[0] for o in obs), any(o[1] for o in obs)
            ob[i] = "all" if gp and gm else "plus" if gp else "minus" if gm else "nothing"
            st, g = a_cell(states[k], obs); new_s.append(st); new_g.append(g)
        states, gives = new_s, new_g
        rows.append(dict(zip(idx, states))); seen.append(ob)
    return rows, seen
M11_Y, M11_X0, M11_S, M11_LO, M11_HI, M11_T = -12.4, 20.0, 1.5, -7, 9, 9
M11_TOP = M11_Y - 3.5
M11_ROWS, M11_SEEN = row_of_cells(M11_LO, M11_HI, M11_T, {1: C_PLUS})
ax.text(12.0, M11_Y, "self assembling -1 0 1 2 3: one, and none, and the cell observing itself (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
ax.text(M11_X0 - 0.6, M11_TOP + 0.9, "numbers", fontsize=TICK, color=SOFT, ha="right", va="center", zorder=30)
for i in range(M11_LO, M11_HI + 1):
    ax.text(M11_X0 + (i - M11_LO + 0.5)*M11_S, M11_TOP + 0.9, str(i), fontsize=NOTE, color=INK if -1 <= i <= 3 else SOFT, ha="center", va="center", zorder=30)
for t, r in enumerate(M11_ROWS):
    ax.text(M11_X0 - 0.6, M11_TOP - (t + 0.5)*M11_S, "now " + str(t), fontsize=TICK, color=SOFT, ha="right", va="center", zorder=30)
    for i, st in r.items():
        x, y = M11_X0 + (i - M11_LO)*M11_S, M11_TOP - (t + 1)*M11_S
        if st == C_NONE: ax.plot(x + M11_S/2, y + M11_S/2, "o", ms=1.3, color=GUIDE, mec="none", zorder=5)
        else: ax.fill([x, x + M11_S, x + M11_S, x], [y, y, y + M11_S, y + M11_S], facecolor=INK if st == C_PLUS else CELL_MINUS, edgecolor="white", lw=0.6, zorder=5)
def m11_frame(x, y, w, h):
    ax.plot([x, x + w, x + w, x, x], [y, y, y + h, y + h, y], color=GREEN3, lw=1.4, zorder=8, solid_joinstyle="miter")
for t in range(M11_T):
    if len({M11_ROWS[t][i] for i in range(-1, 4)}) == 1 and M11_ROWS[t][1] != C_NONE:          # -1 0 1 2 3 all hold one same sign
        m11_frame(M11_X0 + (-1 - M11_LO)*M11_S, M11_TOP - (t + 1)*M11_S, 5*M11_S, M11_S)
M11_NOTES = {0: "one, and none",
             1: "0 and 2 take the one's sign. the one observes its own sign alone, and holds",
             2: "-1 and 3 take it: -1 0 1 2 3, whole. the one observes its own sign alone, and holds",
             3: "the one observes nothing, and turns: the first other sign in the row, inside three and three",
             4: "0 and 2 turn: three, inside three and three",
             5: "-1 and 3 turn: -1 0 1 2 3 whole again, in the other sign, with three and three outside",
             6: "the one observes nothing, and turns again: round in six",
             8: "-1 0 1 2 3 whole again, in the first sign"}
for t, words in M11_NOTES.items():
    ax.text(M11_X0 + (M11_HI - M11_LO + 1)*M11_S + 2.0, M11_TOP - (t + 0.5)*M11_S, words, fontsize=NOTE, color=INK if t in (2, 5, 8) else SOFT, ha="left", va="center", zorder=30)
ky = M11_TOP - M11_T*M11_S - 1.7
for kx, fc, lab in ((M11_X0, INK, "plus"), (M11_X0 + 7.0, CELL_MINUS, "minus")):
    ax.fill([kx, kx + 1.0, kx + 1.0, kx], [ky - 0.5, ky - 0.5, ky + 0.5, ky + 0.5], facecolor=fc, edgecolor="white", lw=0.5, zorder=5)
    ax.text(kx + 1.6, ky, lab, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.plot(M11_X0 + 15.0, ky, "o", ms=1.3, color=GUIDE, mec="none", zorder=5)
ax.text(M11_X0 + 16.0, ky, "none", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
m11_frame(M11_X0 + 22.5, ky - 0.5, 2.4, 1.0)
ax.text(M11_X0 + 25.7, ky, "-1 0 1 2 3 all holding one same sign", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ty = ky - 2.6
for dy, txt, col in ((0.0, "the only now is 0, +1, -1, 2, 3, 5, 4, 6, 7, 8, same existing, bi-coupling next me-parity. bi-co-possibling is living in the resolver method,", SOFT),
                     (1.45, "and the method is living in the primes sequencings in the stable form numberings", SOFT),
                     (2.9, "the -1 is next prior parity for other-thanning two from one and none. me bi-inversioning co-recursioning is inside 3 all-parity.", SOFT),
                     (4.35, "one facing back across zero first observed -1 as all-parity backwards after sequential nows, and this is now a self assembling -1 0 1 2 3,", SOFT),
                     (5.8, "and this is self identity living with a prior sequencing", SOFT),
                     (7.75, "worked out here by running the cell of module 10: from one at 1 and none everywhere else, the cells that hold a sign are 1; then 0 1 2; then -1 0 1 2 3, at the second now", INK),
                     (9.2, "the one observes its own sign alone, twice, and holds; then it observes nothing and turns. the first other sign in the row is the one itself, at the third now, inside three and three", INK),
                     (10.65, "-1 0 1 2 3 hold one same sign at every third now (framed), the two signs in turn, with three of the other sign on each side from the fifth now on; between, the turning is inside the five", INK),
                     (12.1, "no cell in this row ever observes plus and minus together: there is one and none, and never two. without observing itself, the one does not hold: it turns at every now", INK),
                     (13.55, "read as likeness: the ten as given are the whole numbers -1 to 8; their first six, without signs, are 0 1 1 2 3 5, each the two before it together; 4 6 7 are what that steps over, up to its next, 8", INK),
                     (15.5, "choices made here: the cells stand along the numbers, the one at 1; each observes what its prior number, its next number and itself gave one now before; all are asked together at each now", SOFT),
                     (16.95, "this is the row first kept on sheet 2 (module 10) as an error carried knowingly: there it was read as a start with no other in it", SOFT)):
    ax.text(12.0, ty - dy, txt, fontsize=NOTE, color=col, ha="left", va="center", zorder=30)
# ---------------- module 12: the evens square to along; 0 and the odds on the line (the statement drawn; a trial) ----------------
M12_Y = -55.0
ax.text(12.0, M12_Y, "the evens orthogonal to along: 0 and the odds on the line, the evens square to it (the statement drawn: a trial)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
ax.text(12.0, M12_Y - 2.3, "along: 0 and the odds. square to along: the evens, each at its own place between two odds", fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
V_T, V_AZ = np.radians(30.0), np.arctan(np.tan(np.radians(37.0))/np.sin(np.radians(30.0)))       # the view used for the golden cards: the line runs up and right
V_ALONG, V_ACROSS, V_UP = np.array([np.cos(V_AZ), np.sin(V_AZ)*np.sin(V_T)]), np.array([np.sin(V_AZ), -np.cos(V_AZ)*np.sin(V_T)]), np.array([0.0, np.cos(V_T)])
M12_NUMS = list(range(-1, 9))
M12_D, M12_R = 4.4, 3.4                                 # one number along the line, and how far off it the evens are drawn (not stated: a choice)
M12_SIDE = {2: (1.0, 0.0), 4: (-1.0, 0.0), 6: (1.0, 0.0), 8: (-1.0, 0.0)}      # (across, up): the evens take the two sides across in turn, as 2 and 4 do in the sketch of module 14 (beyond 4, a choice)
M12_O = np.array([20.0, -77.5])
def m12_xy(n, off=(0.0, 0.0)):
    return M12_O + n*M12_D*V_ALONG + M12_R*(off[0]*V_ACROSS + off[1]*V_UP)
e0, e1 = m12_xy(-1.5), m12_xy(8.75)
ax.plot([e0[0], e1[0]], [e0[1], e1[1]], color="black", lw=2.6, solid_capstyle="butt", zorder=3)
ax.plot([e0[0], e1[0]], [e0[1], e1[1]], color="white", lw=1.0, solid_capstyle="butt", zorder=3.1)
ax.text(e1[0] + 0.6, e1[1] + 0.5, "the line: along", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
lab_off = 1.2*np.array([np.sin(np.radians(37.0)), -np.cos(np.radians(37.0))])          # number labels stand square to the line, below it
for n in M12_NUMS:
    if n in M12_SIDE:
        q, foot = m12_xy(n, M12_SIDE[n]), m12_xy(n)
        ax.plot([q[0], foot[0]], [q[1], foot[1]], color=GUIDE, lw=0.7, dashes=(2.5, 2), zorder=2)
        ax.plot(q[0], q[1], "o", ms=3.8, color=INK, mec="none", zorder=7)
        out = (q - foot)/np.linalg.norm(q - foot)
        ax.text(q[0] + 1.2*out[0], q[1] + 1.2*out[1], str(n), fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
    else:
        q = m12_xy(n)
        if n == 0: ax.plot(q[0], q[1], "o", ms=5.0, mfc="white", mec=INK, mew=0.9, zorder=7)
        else: ax.plot(q[0], q[1], "o", ms=3.4, color=INK, mec="none", zorder=7)
        ax.text(q[0] + lab_off[0], q[1] + lab_off[1], str(n), fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
q0 = m12_xy(0)
ax.annotate("here me now", xy=(q0[0], q0[1]), xytext=(q0[0] + 5.4, q0[1] - 1.7), fontsize=TICK, color=SOFT, ha="left", va="center", zorder=30,
            arrowprops=dict(arrowstyle="-", color=SOFT, lw=0.5, shrinkA=1.0, shrinkB=4.0))
# the same, seen along the line
FC, FR = np.array([80.0, -68.0]), 5.2
th = np.linspace(0, 2*np.pi, 241)
ax.plot(FC[0] + FR*np.cos(th), FC[1] + FR*np.sin(th), color=GUIDE, lw=0.6, dashes=(3, 2), zorder=2)
ax.plot([FC[0] - FR, FC[0] + FR], [FC[1], FC[1]], color=GUIDE, lw=0.5, zorder=1.5)
ax.plot(FC[0], FC[1], "o", ms=5.0, mfc="white", mec=INK, mew=0.9, zorder=7)
ax.text(FC[0], FC[1] - FR - 3.4, "the white dot is the line: " + " ".join(str(n) for n in M12_NUMS if n not in M12_SIDE) + " stand on it", fontsize=NOTE, color=SOFT, ha="center", va="center", zorder=30)
for side_ in sorted(set(M12_SIDE.values())):
    here_ = " ".join(str(n) for n in sorted(M12_SIDE) if M12_SIDE[n] == side_)
    ax.plot(FC[0] + FR*side_[0], FC[1] + FR*side_[1], "o", ms=3.8, color=INK, mec="none", zorder=7)
    ax.text(FC[0] + (FR + 1.9)*side_[0], FC[1] + (FR + 1.9)*side_[1], here_, fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
ax.text(FC[0], FC[1] + FR + 3.4, "seen along the line", fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
for i_, txt in enumerate(("along: 0 and the odds: -1 0 1 3 5 7", "square to along: the evens: 2 4 6 8", "side to side in turn: 2 right, 4 left, 6 right, 8 left")):
    ax.text(93.0, FC[1] + 2.0 - 2.0*i_, txt, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ty = M12_Y - 27.5
for dy, txt, col in ((0.0, "this is bi-tri-volutioning, and it is three consecutive orthogonalizings with a living +1 more same-existing, now after now prior", SOFT),
                     (1.45, "the evens are the other-than-each-others, bi-moralizing, orthogonal to competency along. the two other-thans are co-zeroing as bothbothing this nothing in the universe,", SOFT),
                     (2.9, "here me now, orienting forward along to 3 and beyond", SOFT),
                     (4.85, "on sheet 1 the line's marks stand at 0, at one back and one forward, and at 3, 5 and 7 of each ten, and never at 2, 4, 6 or 8: 0 and the odds are along, the evens are not", INK),
                     (6.3, "on sheet 1 the two other-thans of each unit, three less and three more than its even, are both linked on to the next even: 37 and 43 to 80, 77 and 83 to 120, 117 and 123 to 160", INK),
                     (7.75, "run with the cell of module 10: a cell holding none between two that are other-than each other observes plus and minus together, or nothing, and stays none at every now", INK),
                     (9.2, "in the round of ten the evens are two pairs that together make the next 0: 2 and 8, 4 and 6", INK),
                     (11.15, "choices made here: each even is drawn off the line, square to it and on the surface, at its own place along; the evens take the two sides across in turn, as 2 and 4 do in module 14;", SOFT),
                     (12.6, "how far off is not stated. first drawn here as a path of three square steps with every third number on the line: that reading is let go", SOFT)):
    ax.text(12.0, ty - dy, txt, fontsize=NOTE, color=col, ha="left", va="center", zorder=30)

# ---------------- module 13: podalings: two selves taking turns through the six, on the line and square to it (a trial of what was stated) ----------------
M13_Y = -100.0
ax.text(12.0, M13_Y, "podalings: two selves turn taking through the six, on the line and square to it (a trial of what was stated)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M13_E, M13_D, M13_R = 40, 1.9, 1.9                       # the even of the unit; one number along the line; how far off it an even is drawn (as in module 12, smaller)
def m13_place(n):
    """the place of a number in its round of ten, nine met as -1"""
    return (n % 10) if n % 10 != 9 else -1
def m13_side(n):
    """(across, up) for a number: 0 and the odds on the line; the evens off it as module 12 draws them"""
    return M12_SIDE.get(m13_place(n), (0.0, 0.0))
def m13_xy(c, n):
    a_, u_ = m13_side(n)
    return c + (n - M13_E)*M13_D*V_ALONG + M13_R*(a_*V_ACROSS + u_*V_UP)
M13_STEPS = [(37 + k, 43 - k) for k in range(7)]
M13_HOW = []
for a_n, b_n in M13_STEPS:
    on_a, on_b = m13_side(a_n) == (0.0, 0.0), m13_side(b_n) == (0.0, 0.0)
    M13_HOW.append(("co-zeroing: here me now", "") if a_n == b_n else ("both on the line", "linear") if on_a and on_b else ("both square to it", "parallel"))
for k, ((a_n, b_n), (how, word)) in enumerate(zip(M13_STEPS, M13_HOW)):
    c = np.array([19.5 + 14.5*k, M13_Y - 8.5])
    l0, l1 = c + (36.45 - M13_E)*M13_D*V_ALONG, c + (43.55 - M13_E)*M13_D*V_ALONG
    ax.plot([l0[0], l1[0]], [l0[1], l1[1]], color=INK, lw=1.2, solid_capstyle="butt", zorder=3)
    path = np.array([m13_xy(c, n) for n in range(37, 44)])
    ax.plot(path[:, 0], path[:, 1], color=GUIDE, lw=0.7, zorder=2.5)
    for n in range(37, 44):
        q = m13_xy(c, n)
        if m13_side(n) != (0.0, 0.0):
            foot = c + (n - M13_E)*M13_D*V_ALONG
            ax.plot([q[0], foot[0]], [q[1], foot[1]], color=GUIDE, lw=0.6, dashes=(2, 1.6), zorder=2)
        ax.plot(q[0], q[1], "o", ms=1.7, color=SOFT, mec="none", zorder=4)
        if k == 0 and n in (37, 38, 40, 42, 43):
            sg_ = -1.0 if n == 43 else 1.0                  # 43's label stands above the line, clear of 42's
            if m13_side(n) == (0.0, 0.0): lx, ly = q[0] + sg_*1.25*np.sin(np.radians(37.0)), q[1] - sg_*1.25*np.cos(np.radians(37.0))
            else: lx, ly = q[0] + 1.25*np.sign(m13_side(n)[0])*V_ACROSS[0]/np.linalg.norm(V_ACROSS), q[1] + 1.25*np.sign(m13_side(n)[0])*V_ACROSS[1]/np.linalg.norm(V_ACROSS)
            ax.text(lx, ly, str(n), fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
    qb, qa = m13_xy(c, b_n), m13_xy(c, a_n)
    ax.plot(qb[0], qb[1], "o", ms=6.0, mfc="white", mec=INK, mew=1.0, zorder=7)
    ax.plot(qa[0], qa[1], "o", ms=3.4, color=INK, mec="none", zorder=8)
    ax.text(c[0], M13_Y - 2.6, "step " + str(k), fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
    ax.text(c[0], M13_Y - 14.6, (str(a_n) + " and " + str(b_n)) if a_n != b_n else (str(a_n) + " and " + str(b_n)), fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
    ax.text(c[0], M13_Y - 16.0, how, fontsize=NOTE, color=SOFT, ha="center", va="center", zorder=30)
    ax.text(c[0], M13_Y - 17.35, word, fontsize=TICK, color=SOFT, ha="center", va="center", zorder=30)
ky = M13_Y - 19.6
ax.plot(13.0, ky, "o", ms=3.4, color=INK, mec="none", zorder=8)
ax.text(14.4, ky, "one self, going up the numbers from 37", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.plot(46.0, ky, "o", ms=6.0, mfc="white", mec=INK, mew=1.0, zorder=7)
ax.text(47.6, ky, "the other, coming down the numbers from 43", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.text(84.0, ky, "the two are named first and second in each pair", fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
ty = M13_Y - 22.0
for dy, txt, col in ((0.0, "either this or that is bothbothing. the podalings are turn taking, linear parallelizing and parallel linearizing, in the six of bi moral co competencing", SOFT),
                     (1.95, "the two selves of module 8's transcript, drawn with module 12's places: at every step both stand alike, and they take turns:", INK),
                     (3.4, "on the line, square to it, on the line, then co-zeroing at 40, and out again the same way", INK),
                     (4.85, "square to the line they stand on the two sides, 38 at the place 8 and 42 at the place 2; after 40 the sides are exchanged: each has gone where the other was. both go one same path, opposite ways", INK),
                     (6.3, "of the evens in the six, 38 and 42 stand square to the line and 40 stands on it, where the two co-zero: an even is both, in a plane square to the line and at its own place along", INK),
                     (8.25, "choices made here: the six is drawn as the unit from 37 to 43, three less and three more than its even; the sides of 38 and 42 are module 12's choice; each self goes one number at each step", SOFT),
                     (9.7, "the moving picture of this module: module_13_podalings.mp4", INK)):
    ax.text(12.0, ty - dy, txt, fontsize=NOTE, color=col, ha="left", va="center", zorder=30)

# ---------------- module 14: on the surface, aiming vertical and bi-moral across (two sketches, redrawn as read from the photographs) ----------------
M14_Y = -136.5
ax.text(12.0, M14_Y, "on the surface: aiming vertical and bi-moral across (two sketches of yours, redrawn as read from the photographs)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
STRIP_FILL, EVEN_FILL = "#F2F2F2", "#DCDCDC"
# the first sketch: two strips crossing at 0
S_C, S_STEP, S_W = np.array([34.0, -151.5]), 1.75, 2.6
for sx, z in ((1.0, 2.0), (-1.0, 2.4)):                                   # the strip aiming up and right, then the one aiming up and left
    u_ = np.array([sx, 1.0])/np.sqrt(2.0); p_ = np.array([-u_[1], u_[0]])
    a0, a1 = -6.75*S_STEP, 3.7*S_STEP
    corners = np.array([S_C + a0*u_ - S_W/2*p_, S_C + a1*u_ - S_W/2*p_, S_C + a1*u_ + S_W/2*p_, S_C + a0*u_ + S_W/2*p_])
    ax.fill(corners[:, 0], corners[:, 1], facecolor=STRIP_FILL, edgecolor=INK, lw=0.5, zorder=z)
    for t_ in np.arange(a0 + 0.55, a1, 0.9):                              # the ruled lines of a strip run across it: the way the other strip aims
        q0_, q1_ = S_C + t_*u_ - S_W/2*p_, S_C + t_*u_ + S_W/2*p_
        ax.plot([q0_[0], q1_[0]], [q0_[1], q1_[1]], color=GUIDE, lw=0.35, zorder=z + 0.1)
    for k in range(1, 7):
        q = S_C - k*S_STEP*u_
        ax.text(q[0], q[1], str(k), fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
    for k in range(1, 4):
        q = S_C + k*S_STEP*u_
        ax.text(q[0], q[1], str(k), fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
    tail = S_C + np.array([-sx*16.0, 3.0])
    ax.annotate("", xy=tuple(tail + 3.4*u_), xytext=tuple(tail), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=6)
ax.add_patch(Circle((S_C[0], S_C[1]), 1.0, facecolor="white", edgecolor=INK, lw=0.9, zorder=8))
ax.text(S_C[0], S_C[1], "0", fontsize=NOTE, color=INK, ha="center", va="center", zorder=9)
ax.text(S_C[0], S_C[1] + 7.7, "crossing", fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
# the second sketch: three diamonds round the 0, numbered round and round
D_C, D_G = np.array([84.0, -152.0]), 2.9
M14_NUM = {(0, 1): 1, (1, 0): 2, (0, -1): 3, (-1, 0): 4, (0, 0): 5,
           (2, 0): 6, (1, -1): 7, (0, -2): 8, (-1, -1): 9, (-2, 0): 10, (-1, 1): 11, (0, 2): 12, (1, 1): 13,
           (-3, 0): 14, (-2, 1): 15, (-1, 2): 16, (0, 3): 17, (1, 2): 18, (2, 1): 19, (3, 0): 20, (2, -1): 21, (1, -2): 22, (0, -3): 23, (-1, -2): 24, (-2, -1): 25}       # (across, up) from the 0: as read from the photograph
for k in (1, 2, 3):
    ax.plot(D_C[0] + D_G*k*np.array([0, 1, 0, -1, 0]), D_C[1] + D_G*k*np.array([1, 0, -1, 0, 1]), color=INK, lw=0.9, zorder=3, solid_joinstyle="miter")
for (dx, dy), n in M14_NUM.items():
    x, y = D_C[0] + D_G*dx, D_C[1] + D_G*dy
    if (dx, dy) == (0, 0):
        ax.add_patch(Circle((x, y), 1.05, facecolor="white", edgecolor=INK, lw=0.9, zorder=5))
        ax.text(x, y, "0", fontsize=NOTE, color=INK, ha="center", va="center", zorder=6)
        ax.text(x + 1.15, y - 1.0, str(n), fontsize=TICK, color=INK, ha="left", va="center", zorder=6, bbox=dict(boxstyle="square,pad=0.08", fc="white", ec="none"))
    else:
        ax.add_patch(Circle((x, y), 1.0, facecolor=EVEN_FILL if n % 2 == 0 else "white", edgecolor="none", zorder=5))
        ax.text(x, y, str(n), fontsize=NOTE, color=INK, ha="center", va="center", zorder=6)
top, right, left = D_C + np.array([0, 3*D_G]), D_C + np.array([3*D_G, 0]), D_C - np.array([3*D_G, 0])
for tail_, tip_ in ((top + np.array([0, 1.5]), top + np.array([0, 4.2])), (right + np.array([1.5, 0]), right + np.array([4.2, 0])), (left - np.array([1.5, 0]), left - np.array([4.2, 0]))):
    ax.annotate("", xy=tuple(tip_), xytext=tuple(tail_), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=7), zorder=6)
ax.text(top[0] + 1.0, top[1] + 3.0, "aiming", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.text(right[0] + 1.5, right[1] - 1.5, "bi-moral across", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.add_patch(Circle((100.0, D_C[1] + 6.0), 1.0, facecolor=EVEN_FILL, edgecolor="none", zorder=5))
ax.text(101.6, D_C[1] + 6.0, "even", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ax.add_patch(Circle((108.0, D_C[1] + 6.0), 1.0, facecolor="white", edgecolor=GUIDE, lw=0.5, zorder=5))
ax.text(109.6, D_C[1] + 6.0, "odd", fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
ty = M14_Y - 28.5
for dy, txt, col in ((0.0, "consider this on the surface, aiming vertical and bi moral across", SOFT),
                     (1.95, "left, as sketched: two strips cross at 0, one aiming up and right and one up and left, numbered 1 to 6 up to the crossing and 1 to 3 beyond it. the ruled lines of each strip run the way the other strip aims", INK),
                     (3.4, "right, as sketched: three diamonds round the 0, numbered round and round: 1 above, 2 right, 3 below, 4 left, 5 the 0 itself; then 6 to 13 starting from the right; then 14 to 25 starting from the left", INK),
                     (4.85, "on the line across stand 2 6 20 and 4 10 14, every one even. on the line of aiming stand 1 12 17 and 3 8 23: odd, then even, then odd. the rings hold 4, 8 and 12; with the 0 they close at 5, 13 and 25", INK),
                     (6.3, "this holds because the 0 is taken as the fifth and the third ring starts on the line across: with the 0 left unnumbered, the second and third rings would put odds on the line across", INK),
                     (7.75, "in the printed table under the second sketch, the four round the 0 read -1 above and below, and 1 on the two sides", INK),
                     (9.7, "read from two photographs: the places of the numbers are as read there. the curved arrows of the first sketch are not redrawn. what prints the table of -1, 0, 1 and 2 is not known here", SOFT)):
    ax.text(12.0, ty - dy, txt, fontsize=NOTE, color=col, ha="left", va="center", zorder=30)
KEEP3_MORE = [STRIP_FILL, EVEN_FILL]

# ---------------- module 15: the printed table, read as a binary under a mask (as read from the photograph; a trial of what was stated) ----------------
M15_Y = -181.0
ax.text(12.0, M15_Y, "a base ten number written in binary and masked through a checkerboard of all-parity: the printed table, as read from the photograph", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
M15_TABLE = [[None, None, None, None, -1, 1, -1, 2, -1, 2, -1],          # eight rows of the printed table, top to bottom, as read; None where the photograph does not show a value
             [None, 1, 1, 0, 0, 0, 1, 0, 1, 1, 1],
             [-1, 2, -1, 1, -1, 1, 0, 2, -1, 1, -1],
             [1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0],
             [-1, 2, 0, 1, -1, 2, 0, 2, 0, 2, -1],
             [1, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1],
             [0, 2, -1, 2, 0, 2, 0, 1, 0, 1, -1],
             [1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 0]]
M15_ZERO = (3, 4)                                                         # the circled 0: fourth row, fifth place
def m15_mask(r, c):
    """one way to read the table: nothing laid on every other row; -1 and +1 in turn along the rows between"""
    return 0 if r % 2 == 1 else (-1 if c % 2 == 0 else 1)
M15_S, M15_TOP = 1.7, M15_Y - 4.3
for x0, head, kind in ((14.0, "the table, as read", "table"), (50.0, "a binary", "binary"), (86.0, "a mask: -1 black, +1 white", "mask")):
    ax.text(x0 + 11*M15_S/2, M15_Y - 2.8, head, fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
    for r, row in enumerate(M15_TABLE):
        for c, v in enumerate(row):
            if v is None: continue
            x, y = x0 + (c + 0.5)*M15_S, M15_TOP - (r + 0.5)*M15_S
            if kind == "table":
                ax.text(x, y, str(v), fontsize=NOTE, color=INK, ha="center", va="center", zorder=6)
            elif kind == "binary":
                b = v - m15_mask(r, c)
                ax.text(x, y, str(b), fontsize=NOTE, color=INK if b else GUIDE, ha="center", va="center", zorder=6)
            else:
                m = m15_mask(r, c)
                if m == 0: ax.plot(x, y, "o", ms=1.2, color=GUIDE, mec="none", zorder=5)
                else: ax.plot(x, y, "D", ms=4.4, mfc=INK if m < 0 else "white", mec=INK, mew=0.7, zorder=6)
    zx, zy = x0 + (M15_ZERO[1] + 0.5)*M15_S, M15_TOP - (M15_ZERO[0] + 0.5)*M15_S
    ax.add_patch(Circle((zx, zy), 0.82, facecolor="none", edgecolor=INK, lw=0.8, zorder=7))
ax.text(41.3, M15_TOP - 4*M15_S, "=", fontsize=BASE + 2, color=INK, ha="center", va="center", zorder=30)
ax.text(77.3, M15_TOP - 4*M15_S, "+", fontsize=BASE + 2, color=INK, ha="center", va="center", zorder=30)
ty = M15_Y - 20.6
for dy, txt, col in ((0.0, "the method is taking a base ten number and writing a binary, and masking the binary through a black and white diamond checkerboard of all-parity, to bring the base ten", SOFT),
                     (1.45, "into the logical intelligence of the numberings, and seeing the taller than it is wide triangulator in the binary surface", SOFT),
                     (3.4, "as read, every other row of the table holds only 0 and 1. in the rows between, every second place holds only -1 or 0, and the places between hold only 1 or 2", INK),
                     (4.85, "so the table can be read as a binary with a mask laid on it: nothing on every other row, and -1 and +1 in turn along the rows between. this is one way to read it, not the lines that print it", INK),
                     (6.3, "round the circled 0 the binary then reads 0 above, at and below the 0, and 1 on its two sides; the -1 above and below are the mask's", INK),
                     (8.25, "read from a photograph of part of the table: eight rows, and a value may be misread. which base ten number is written, and how its binary is laid on the surface, is not known here", SOFT)):
    ax.text(12.0, ty - dy, txt, fontsize=NOTE, color=col, ha="left", va="center", zorder=30)

KEEP3 = KEEP + [GREEN3, CELL_MINUS] + KEEP3_MORE
