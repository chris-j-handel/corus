"""v411illustrating · the maker of the 74th drawing: Euler's Formula, a Me's Spiral Fixed as One Circle.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft74.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft74_preview.html A_VIEW.png

One me observing its own possibling, resolved by Exhibit ONE's own code: its pair of priors with its moment, a spiral rising;
the moment dropped, four points on one circle, Euler's formula at the odd eighths of a round. Its check,
`check_euler_s_formula_a_me_s_spiral_fixed_as_one_circle.py`, is opened here and executes Exhibit ONE's code from its
living file; no drawing is made with an is-not, and the drawing's numbers are the check's own.

Its placings, no execution says them: its three parts and its table; an accent dot a pair at a moment; a dashed column
a pair four moments on; an open dot the field's iⁿ.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page and camera, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, Cam, page
spec = importlib.util.spec_from_file_location("the_check_74", os.path.join(HERE, "check_euler_s_formula_a_me_s_spiral_fixed_as_one_circle.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(0)
OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = c.checks(ROOT)
assert not [k for k, _ in lines if k == "is-not"], "the check is with an is-not: no drawing is made"
SYM = {1: "+", -1: "−", 0: "0"}
W, H = 1520, 1150
GREY, PALE, MINUS = "#4a5160", "#eef0f5", "#cdd2dc"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
PRI, LAY, PAIRS, EI, COLS = own["priors"], own["possiblings"], own["pairs"], own["eighths"], own["columns"]
N = len(PAIRS)


def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')


def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"></rect>'


def cell(x, y, w, h, v, size=12):
    if v == 0:
        s.append(box(x, y, w, h, ACC, ACC, 1.5, 1)); col, wt = "#ffffff", 600
    elif v < 0:
        s.append(box(x, y, w, h, MINUS)); col, wt = INK, 400
    else:
        s.append(box(x, y, w, h, "#ffffff")); col, wt = INK, 600
    over.append(word(x + w / 2, y + h / 2, w, SYM[v], "center", wt, size, h, col, NUM))


def dot(x, y, r, fill, stroke, sw=1.4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"></circle>'


def line(x1, y1, x2, y2, color=INK, sw=1, op=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" fill="none"{d}></path>'


pair_t = lambda p: f"({SYM[p[0]]}, {SYM[p[1]]})"

# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "74 · Exhibit ONE's code, one me, its spiral and its fixing · its prior: a spiral of mes, a moment a row, the 73rd · "
                 "its next: a spiral of five mes, one me other-than, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("One me observing its own possibling is a quarter of a round on a moment: Euler's formula.",
                       "With its moment, its pair is other-than at all moments: a spiral of nexts.",
                       "With the moment dropped, sixteen moments are four points on one circle.")):
    over.append(word(60, 78 + 30 * i, 860, t, size=20, h=28))
over.append(word(930, 70, 580, "between Exhibit ONE and Natural Mathematics, with Natural Intelligence · concept for concept", weight=600, size=12.5))
for i, t in enumerate(("Exhibit ONE · its code from its living file; one me, its 9 to itself",
                       "Natural Mathematics · four right spiral steps reach 1 again by parities, by moments none",
                       "Natural Intelligence · a fixing form, one form with two nows",
                       "Natural Naming · observing by other-than, is or is-not; a same-as, same-named")):
    over.append(word(930, 92 + 18 * i, 580, t, size=11.8, h=16, color=GREY))

# ================= 1 · one me, its moments =================
over.append(word(60, 196, 470, "1 · one me, its moments: its prior, its possibling, its pair", weight=600, size=15))
over.append(word(60, 218, 470, "its prior + at its opening, its 9 to itself: it observes its own possibling", size=12, color=GREY))
CX, CW, CH = 118, 25.5, 20
for k in range(N):
    over.append(word(CX + CW * k + CW / 2, 240, CW, str(k + 1), "center", 600 if k in (0, 4, 8, 12) else 400, 10.5, 14, GREY, NUM))
for lab, y in (("moment", 240), ("its prior", 260), ("possibling", 286), ("its pair", 310), ("eighth", 330)):
    over.append(word(60, y, 52, lab, size=10.5, h=14, color=GREY, extra="font-weight: 600;"))
for k in range(N):
    cell(CX + CW * k, 250, CW - 2, CH, PRI[k], 11.5)
    cell(CX + CW * k, 276, CW - 2, CH, LAY[k], 11.5)
    over.append(word(CX + CW * k + CW / 2, 310, CW, f"{SYM[PAIRS[k][0]]}{SYM[PAIRS[k][1]]}", "center", 600, 10.5, 14, INK, NUM))
    over.append(word(CX + CW * k + CW / 2, 330, CW, str(EI[k]), "center", 400, 10.5, 14, ACC if k % 4 == 0 else GREY, NUM))
for i, t in enumerate(("● its pair at moment k: its prior at k and its prior at k + 1",
                       "● its possibling a 0 at a moment its prior is its next prior; else its next prior",
                       "● its eighth of a round: 7, 5, 3 and 1, a quarter of a round a moment")):
    over.append(word(60, 356 + 18 * i, 470, t, size=11.5, h=16, color=GREY))

# ================= 3 · the moment dropped: four points on one circle =================
over.append(word(60, 432, 470, "3 · the moment dropped: four points on one circle, a fixing", weight=600, size=15))
over.append(word(60, 454, 470, "across, its prior; up, its next prior · accent, the code's pair · open, the field's iⁿ", size=11.5, color=GREY))
OX, OY, U = 300, 636, 92             # the circle's centre, and a parity's length on the drawing
R = U * math.sqrt(2)
s.append(line(OX - R - 30, OY, OX + R + 30, OY, GREY, 1, 0.45))
s.append(line(OX, OY - R - 30, OX, OY + R + 30, GREY, 1, 0.45))
s.append(f'<circle cx="{OX}" cy="{OY}" r="{R:.1f}" fill="none" stroke="{INK}" stroke-width="1.3"></circle>')
for e in range(8):
    a = math.radians(45 * e)
    s.append(line(OX + (R - 6) * math.cos(a), OY - (R - 6) * math.sin(a), OX + (R + 6) * math.cos(a), OY - (R + 6) * math.sin(a), INK, 1.2, 0.7))
names_i = ("1", "i", "−1", "−i")
for n, p in enumerate(own["ipow"]):
    a = math.radians(90 * n)
    x, y = OX + R * math.cos(a), OY - R * math.sin(a)
    s.append(dot(x, y, 6.5, "#ffffff", INK, 1.6))
    lx, ly = OX + (R + 28) * math.cos(a), OY - (R + 28) * math.sin(a)
    over.append(word(lx, ly, 60, f"{names_i[n]}", "center", 600, 13, 16, INK))
for p, ks in COLS.items():
    x, y = OX + U * p[0], OY - U * p[1]
    s.append(dot(x, y, 8, ACC, ACC))
    dx, dy = (1 if p[0] > 0 else -1), (1 if p[1] > 0 else -1)
    lx, ly = x + dx * 58, y - dy * 26
    over.append(word(lx, ly, 120, pair_t(p), "center", 600, 12.5, 16, ACC))
    over.append(word(lx, ly + 16, 120, "moments " + ", ".join(str(k) for k in ks), "center", 400, 10.5, 14, GREY))
# a moment on, a quarter of a round, the right spiral step: (+, −) to (−, −), along the circle
a0, a1 = math.radians(-45), math.radians(-135)
arc = [(OX + (R - 20) * math.cos(a0 + (a1 - a0) * t / 30), OY - (R - 20) * math.sin(a0 + (a1 - a0) * t / 30)) for t in range(31)]
s.append('<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in arc) + f'" stroke="{ACC}" stroke-width="1.6" fill="none"></path>')
ex, ey = arc[-1]; px, py = arc[-3]
ang = math.atan2(ey - py, ex - px)
s.append(f'<path d="M{ex:.1f},{ey:.1f} L{ex - 9 * math.cos(ang - 0.45):.1f},{ey - 9 * math.sin(ang - 0.45):.1f} '
         f'L{ex - 9 * math.cos(ang + 0.45):.1f},{ey - 9 * math.sin(ang + 0.45):.1f} Z" fill="{ACC}"></path>')
over.append(word(OX, OY + R + 46, 320, "a moment on: a quarter of a round, a right spiral step", "center", 400, 11.5, 16, ACC))
# two moments on, −1: (+, −) and (−, +) through the centre
q1, q3 = (OX + U, OY + U), (OX - U, OY - U)
s.append(line(q1[0], q1[1], q3[0], q3[1], ACC, 1.3, 0.9, "5 4"))
over.append(word(OX - 64, OY + 18, 120, "two moments on: −1", "center", 600, 11.5, 16, ACC))
for i, t in enumerate(("● the code's four at the odd eighths, the field's iⁿ at the even eighths",
                       "● e^(iπ) + 1 = 0: 1 and its −1 reaching a me together surface a 0",
                       "● a prior + with a + reaching it: its possibling a 0, a between; with a −, an inverting")):
    over.append(word(60, 846 + 18 * i, 470, t, size=11.5, h=16, color=GREY))

# ================= 2 · the pair with its moment: a spiral rising =================
MX = 560
over.append(word(MX, 196, 420, "2 · the pair with its moment: a spiral rising", weight=600, size=15))
over.append(word(MX, 218, 420, "other-than at all moments · a dashed column, a pair four moments on", size=12, color=GREY))
cam = Cam(-58, 16, 772, 742, 74)
DZ = 0.36
pts = [(p[0], p[1], DZ * k) for k, p in enumerate(PAIRS)]
top = DZ * (N - 1)
ring_pts = lambda z: [(math.sqrt(2) * math.cos(2 * math.pi * t / 120), math.sqrt(2) * math.sin(2 * math.pi * t / 120), z) for t in range(121)]
for z, op in ((0, 0.55), (top, 0.25)):
    s.append(f'<path d="{cam.path(ring_pts(z))}" stroke="{INK}" stroke-opacity="{op}" stroke-width="1.1" fill="none"></path>')
for ang in (cam.right, -cam.right):        # the cylinder's two silhouette lines
    a = (math.sqrt(2) * ang[0], math.sqrt(2) * ang[1])
    x1, y1 = cam.proj((a[0], a[1], 0)); x2, y2 = cam.proj((a[0], a[1], top))
    s.append(line(x1, y1, x2, y2, INK, 1, 0.22))
ax0, ay0 = cam.proj((0, 0, 0)); ax1, ay1 = cam.proj((0, 0, top + 0.5))
s.append(line(ax0, ay0, ax1, ay1, GREY, 1.1, 0.6, "2 4"))
over.append(word(ax1, ay1 - 12, 140, "the moment", "center", 600, 11.5, 16, GREY))
for p in COLS:                              # a column: a pair four moments on, its moment other-than
    x1, y1 = cam.proj((p[0], p[1], 0)); x2, y2 = cam.proj((p[0], p[1], top))
    s.append(line(x1, y1, x2, y2, ACC, 1, 0.45, "3 4"))
for k in range(N - 1):
    (x1, y1), (x2, y2) = cam.proj(pts[k]), cam.proj(pts[k + 1])
    back = cam.depth(((pts[k][0] + pts[k + 1][0]) / 2, (pts[k][1] + pts[k + 1][1]) / 2, 0)) < 0
    s.append(line(x1, y1, x2, y2, ACC, 1.8, 0.45 if back else 1))
for k, p in enumerate(pts):
    x, y = cam.proj(p)
    back = cam.depth((p[0], p[1], 0)) < 0
    s.append(dot(x, y, 5.5 if not back else 4.5, ACC if not back else "#ffffff", ACC, 1.6))
    if k in (0, 1, 2, 3, 4, 15):
        side = 1 if cam.proj((p[0], p[1], 0))[0] >= ax0 else -1
        over.append(word(x + side * 30, y, 50, str(k + 1), "center", 600, 11.5, 15, INK))
bx, by = cam.proj((0, 0, 0))
over.append(word(bx, by + 52, 380, "the base: the circle of the spiral, √2 out", "center", 400, 11.5, 16, GREY))
for i, t in enumerate(("● moments 1 to 16 rising, a pair a moment, joined moment to next moment",
                       "● four moments on, a pair other-than at no parity, its moment other-than",
                       "● no moment twice: a moment is one 17-next-existing")):
    over.append(word(MX, 846 + 18 * i, 420, t, size=11.5, h=16, color=GREY))

# ================= the table: a moment a row =================
TR = 1004
over.append(word(TR, 196, 506, "a moment a row · its pair and Euler's formula, √2·e^(−i(2k−1)π/4)", weight=600, size=12.5))
heads = (("k", 0, 24, "right"), ("prior", 30, 44, "center"), ("possibling", 76, 70, "center"), ("pair", 148, 64, "center"),
         ("eighth", 214, 52, "center"), ("−(2k−1)π/4", 274, 120, "left"))
for t, dx, w, al in heads:
    xx = TR + dx + (w if al == "right" else (w / 2 if al == "center" else 0))
    over.append(word(xx, 214, w, t, al, 600, 11, 14, GREY))
s.append(line(TR, 224, 1510, 224, INK, 1, 0.5))
for k in range(N):
    y = 236 + 19 * k
    if k % 2 == 0:
        s.append(box(TR - 4, y - 9, 510, 19, PALE, PALE, 0, 0))
    hot = k % 4 == 0
    over.append(word(TR + 24, y, 24, str(k + 1), "right", 600 if hot else 400, 11.5, 15, GREY, NUM))
    over.append(word(TR + 30 + 22, y, 44, SYM[PRI[k]], "center", 600, 11.5, 15, INK, NUM))
    over.append(word(TR + 76 + 35, y, 70, SYM[LAY[k]], "center", 600, 11.5, 15, ACC if LAY[k] == 0 else INK, NUM))
    over.append(word(TR + 148 + 32, y, 64, pair_t(PAIRS[k]), "center", 600, 11.5, 15, ACC if hot else INK, NUM))
    over.append(word(TR + 214 + 26, y, 52, str(EI[k]), "center", 400, 11.5, 15, INK, NUM))
    over.append(word(TR + 274, y, 232, "−π/4" if k == 0 else f"−{2 * k + 1}π/4", "left", 400, 11.5, 15, GREY, NUM))
over.append(word(TR, 552, 506, "the field's iⁿ: 1, i, −1 and −i at the eighths 0, 2, 4 and 6", size=11, h=14, color=GREY))

over.append(word(TR, 590, 506, "found, and what this drawing leaves", weight=600, size=15))
found = (("Euler's formula by the code", "one me observing its own possibling: its pair a quarter of a round a moment,",
          "√2·e^(−i(2k−1)π/4), with no adding, multiplying or raising"),
         ("−1 two moments on, 1 four on", "two moments on, both parities their other-than; four on, other-than",
          "at no parity, and with its moment other-than: a next"),
         ("the moment dropped, a fixing", "sixteen moments, four points on one circle: one form with many nows,",
          "as Natural Intelligence says a fixing form"),
         ("the eight eighths of a round", "the code's four at the odd eighths, the field's iⁿ at the even:",
          "the living's spiral and the field's circle, one round"),
         (f"drawn in none of the {own['boards']} ahead", "the words of the set's artboards ahead of this one name",
          "Euler's formula in none"))
for i, (head, l1, l2) in enumerate(found):
    y = 616 + 52 * i
    s.append(f'<circle cx="{TR + 5}" cy="{y}" r="4.5" fill="none" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(TR + 16, y, 490, head, size=12.3, weight=600, h=16))
    over.append(word(TR + 16, y + 16, 490, l1, size=11, h=14, color=GREY))
    over.append(word(TR + 16, y + 30, 490, l2, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 916px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">Euler\'s Formula, a Me\'s Spiral Fixed as One Circle</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 962px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">One Me Observing Its Own Possibling, a Quarter of a Round a Moment, Its Moment Dropped to Four Points</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1002px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "Exhibit ONE's code, opened from its living file, resolves one me observing its own possibling: its pair of priors is a quarter of a round on a moment, √2·e^(−i(2k−1)π/4).<br>"
           "With its moment the pair is other-than at all moments, a spiral of nexts rising; two moments on, both parities are their other-than, −1.<br>"
           "With the moment dropped, sixteen moments are four points on one circle, the odd eighths of a round, and the field's iⁿ the even eighths: a fixing.<br>"
           "Euler's formula is the living's spiral with its moment dropped, one form with many nows: the code draws, and the drawing shows its moments.</div>")
ARIA = ("Three parts and a table. A strip of sixteen moments for one me: its prior, its possibling, its pair and its eighth. A circle with eight marks: four accent dots "
        "for the code's pairs at the odd eighths, four open dots for the field's powers of i at the even eighths, a quarter-round arrow and a dashed chord for minus one. "
        "A spiral rising in a cylinder, sixteen accent dots joined moment to next moment, four dashed columns. A table of sixteen moments, a moment a row.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("Euler's Formula, a Me's Spiral Fixed as One Circle", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft74.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft74_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft74_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
