"""v411illustrating · the maker of the 82nd drawing: The Other-Than-the-Other Bi-Coupling, One Odd and One Even Number.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft82.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft82_preview.html A_VIEW.png

The one me is all-parity: the 5 and the 4 alone, a moment a row, the 5's one me its all-parity and the 4's all-parity
given. Bi-coupled, me 1 with me 1: the 5 and the 4, the 5 and the 7, and the 4 and the 6, their all-parities and the
pair's a moment a circle; any two natural numbers 1 to 12, the pair's all-parity at the two as a triangle; the two
dots on the torusing surface, alone and at the two. Its check,
`check_the_other_than_the_other_bi_coupling_one_odd_and_one_even_number.py`, is opened here and executes Exhibit ONE's
code from its living file; no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its four parts and a list; dark − and pale +; the one me accent-edged; a circle an
all-parity, dark −, white +; the triangle's accent cells one odd and one even; the dots' grids grey alone and the accent
at the two.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_82", os.path.join(HERE, "check_the_other_than_the_other_bi_coupling_one_odd_and_one_even_number.py"))
k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)

if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(0)
OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = k.checks(ROOT)
assert not [x for x, _ in lines if x == "is-not"], "the check is with an is-not: no drawing is made"
W, H = 1520, 1150
GREY, PALE, DARK, TINT, WARM, COOL = "#4a5160", "#eef0f5", "#5b6272", "#f6c9b0", "#fdeee5", "#e6ebf3"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
ALONE, STRIPS, TRI, DOTS, TALLY, LOCS, GIVEN = own["alone"], own["strips"], own["tri"], own["dots"], own["tally"], own["locs"], own["even_given"]
WAYS = k.THREE_WAYS


def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')


def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"{d}></rect>'


def line(x1, y1, x2, y2, color=INK, sw=1, op=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" fill="none"{d}></path>'


def dot(x, y, r, fill, stroke, sw=1.4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"></circle>'


def notes(x, y0, w, items, gap=18):
    for i, t in enumerate(items):
        over.append(word(x + (12 if t.startswith("  ") else 0), y0 + gap * i, w, t.strip(), size=11.5, h=16, color=GREY))


# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "82 · Exhibit ONE's code, the other-than-the-other bi-coupling · its prior: the 0 to 128 spiral squeezing, the 81st · "
                 "its next: one odd and one even with their betweens in a round, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("The one me is all-parity: alone, an odd universe's one me is its all-parity.",
                       "One odd and one even bi-coupling: one inverting, one given, the pair one me.",
                       "Two odd or two even: both inverting or both given, the pair's all-parity given.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 62, 550, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner's saying · the one me is all-parity; a male number and a female",
                       "Exhibit ONE · 1-2, bi-momentarying: 1-now-existing, odd; 2-now-possibling, even",
                       "v408primes · either parent can be odd: odd offers bi-coupling, even accepts",
                       "the 78th · two dots on a torusing surface · the 81st · the two by the crossing")):
    over.append(word(960, 82 + 16.6 * i, 550, t, size=11.8, h=16, color=GREY))

# ================= 1 · the one me is all-parity: the 5 and the 4 alone =================
Y1 = 196
over.append(word(60, Y1, 640, "1 · the one me is all-parity: the 5 and the 4 alone", weight=600, size=15))
over.append(word(60, Y1 + 22, 640, "a row a moment, 1 to 12 · dark −, pale + · its one me accent-edged · a circle its all-parity", size=12, color=GREY))
RW, RH = 24, 21
GY1 = Y1 + 62
X5, X4 = 104, 318
for x0, n in ((X5, 5), (X4, 4)):
    over.append(word(x0 + RW * n / 2, GY1 - 12, 120, f"the {n}", "center", 600, 11.5, 14, INK))
    over.append(word(x0 + RW * n + 20, GY1 - 12, 60, "all", "center", 600, 10, 12, GREY))
for j in range(k.ROWS):
    y = GY1 + RH * j
    over.append(word(X5 - 8, y + RH / 2 - 1, 24, str(j + 1), "right", 400, 9.5, 12, GREY, NUM))
    for x0, n in ((X5, 5), (X4, 4)):
        ps, at, whole = ALONE[n][j]
        for i in range(n):
            s.append(box(x0 + RW * i, y, RW - 2, RH - 2, DARK if ps[i] < 0 else PALE, INK, 0, 0))
        if at:
            s.append(box(x0 + RW * (at - 1) - 1, y - 1, RW, RH, "none", ACC, 2.2, 1))
        cx = x0 + RW * n + 20
        s.append(dot(cx, y + (RH - 2) / 2, 7.5, INK if whole < 0 else "#ffffff", INK, 1.3))
NX = 500
notes(NX, GY1 + 6, 200, ("the 5, odd:", "  its one me its all-parity", "  at all moments: one me's", "  four, −, +, + and −", "",
                         "the 4, even:", "  its all-parity given, −;", "  its one me other-than it", "  at two moments of four", "",
                         "at all openings of 1 to 16:", "  odd its one me, even given"), 19)

# ================= 2 · bi-coupled: the all-parities, a moment a circle =================
X2 = 740
over.append(word(X2, Y1, 770, "2 · bi-coupled, me 1 with me 1: the all-parities, a moment a circle", weight=600, size=15))
over.append(word(X2, Y1 + 22, 770, "one − at me 1 apiece, moments 1 to the two and 4 on · the one's, the other's and the pair's · dark −, white +", size=12, color=GREY))
CX0, CS = 858, 22
y = Y1 + 58
for (lo, hi), kd in WAYS:
    st, m = STRIPS[(lo, hi)]
    over.append(word(X2, y, 400, f"the {lo} and the {hi}: {kd}", "left", 600, 12, 16, ACC if kd == "one odd and one even" else INK))
    xm = CX0 + CS * (m - 1)
    s.append(line(xm - CS / 2, y + 10, xm - CS / 2, y + 74, ACC, 1.3, 0.9, "4 3"))
    over.append(word(xm - CS / 2 + 4, y, 160, f"the two at {m} →", "left", 600, 11, 14, ACC))
    for r_, (lab, f) in enumerate(((f"the {lo}", lambda x: x[0]), (f"the {hi}", lambda x: x[1]), ("the pair", lambda x: x[0] * x[1]))):
        yy = y + 22 + 18 * r_
        over.append(word(X2, yy, 100, lab, "left", 600 if r_ == 2 else 400, 11, 14, INK if r_ < 2 else GREY))
        for t_, x_ in enumerate(st):
            v = f(x_)
            hot = r_ == 2 and kd == "one odd and one even" and t_ + 1 >= m
            s.append(dot(CX0 + CS * t_, yy, 6.5, (ACC if hot else INK) if v < 0 else "#ffffff", ACC if hot else INK, 1.2))
    y += 90
notes(X2, y - 8, 770, ("● at the two: one odd and one even, the odd's inverting and the even's given, the pair inverting as one me",
                       "● two odd both inverting, and two even both given: the pair given"))
for t_ in range(0, 28, 4):
    over.append(word(CX0 + CS * t_, Y1 + 46, 30, str(t_ + 1), "center", 400, 9.5, 12, GREY, NUM))

# ================= 3 · any two natural numbers: the pair's all-parity at the two =================
Y3 = 566
over.append(word(60, Y3, 440, "3 · any two natural numbers: the pair at the two", weight=600, size=15))
over.append(word(60, Y3 + 22, 440, f"1 to 12, all {sum(TALLY.values())} pairs, {sum(LOCS.values()):,} locations · ± inverting, + or − given", size=12, color=GREY))
GX, GY, CW, CH = 92, Y3 + 62, 35, 20
for hi in range(2, 13):
    over.append(word(GX + CW * (hi - 2) + (CW - 2) / 2, GY - 11, CW, str(hi), "center", 600, 10.5, 12, GREY, NUM))
for lo in range(1, 12):
    over.append(word(GX - 8, GY + CH * (lo - 1) + (CH - 2) / 2, 24, str(lo), "right", 600, 10.5, 12, GREY, NUM))
    for hi in range(lo + 1, 13):
        v = TRI[(lo, hi)]
        oe = (lo + hi) % 2 == 1
        x, yy = GX + CW * (hi - 2), GY + CH * (lo - 1)
        s.append(box(x, yy, CW - 2, CH - 2, ACC if oe else (WARM if lo % 2 else COOL), ACC if oe else INK, 1, 0.9 if oe else 0.15))
        over.append(word(x + (CW - 2) / 2, yy + (CH - 2) / 2, CW, v, "center", 700, 11.5, 13, "#ffffff" if oe else INK))
YN3 = GY + CH * 11 + 20
notes(60, YN3, 440, (f"● one odd and one even, {TALLY['one odd and one even']} pairs: ±, the pair one me at the two",
                     f"● two odd, warm, {TALLY['two odd']}: + at sums of four times a number, − two more",
                     f"● two even, cool, {TALLY['two even']}: given"))

# ================= 4 · the two dots on the torusing surface =================
X4P = 540
over.append(word(X4P, Y3, 460, "4 · the two dots on a torusing surface", weight=600, size=15))
over.append(word(X4P, Y3 + 22, 460, "the 74th's circle by its circle, the 78th's · grey alone, the accent at the two", size=12, color=GREY))
DG = 22
for j, ((lo, hi), kd) in enumerate(WAYS):
    alone, two, m = DOTS[(lo, hi)]
    gx, gy = X4P + 10 + 150 * j, Y3 + 78
    over.append(word(gx + 2 * DG, gy - 14, 140, f"the {lo} and the {hi}", "center", 600, 11.5, 14, ACC if kd == "one odd and one even" else INK))
    for a in range(4):
        for b in range(4):
            s.append(box(gx + DG * b, gy + DG * a, DG - 2, DG - 2, PALE, INK, 1, 0.12))
    for a, b in alone:
        s.append(dot(gx + DG * b + (DG - 2) / 2, gy + DG * a + (DG - 2) / 2, 5.5, GREY, GREY, 1))
    for a, b in two:
        s.append(dot(gx + DG * b + (DG - 2) / 2, gy + DG * a + (DG - 2) / 2, 7.5, "none", ACC, 2.2))
    over.append(word(gx + 2 * DG, gy + 4 * DG + 12, 140, f"a row the {lo}'s point", "center", 400, 10, 12, GREY))
    over.append(word(gx + 2 * DG, gy + 4 * DG + 26, 140, f"a column the {hi}'s", "center", 400, 10, 12, GREY))
    over.append(word(gx + 2 * DG, gy + 4 * DG + 46, 140, {"one odd and one even": "a line of the 5's circle", "two odd": "the 78th's straight line",
                                                          "two even": "one point"}[kd], "center", 600, 11, 14, ACC if kd == "one odd and one even" else INK))
notes(X4P, Y3 + 268, 460, ("● one odd and one even: the odd's dot round its circle, the even's",
                           "  at one point, other-than-the-other; at the two, two points",
                           "● the 4's point at the two other-than its point alone: its given",
                           "  all-parity, +, from the bi-coupling"))

# ================= found =================
XF = 1030
over.append(word(XF, Y3, 480, "found, and what this drawing leaves", weight=600, size=15))
evens = sorted(GIVEN)
join = lambda ns_: ", ".join(f"the {n}" for n in ns_[:-1]) + f" and the {ns_[-1]}"
found = (("the even's given, from the bi-coupling", f"at the two: {join([n for n in evens if GIVEN[n] < 0])}'s −, its opening's;",
          f"{join([n for n in evens if GIVEN[n] > 0])}'s +, other-than its opening's"),
         ("the two comes at all three", "the 81st's explaining at all 2,717 locations: the other-than-",
          "the-other at the all-parities, not at the two's coming"),
         ("Exhibit ONE's 1 and 2, bi-momentarying", "1-now-existing, odd, an entry; 2-now-possibling, even,",
          "others' parities: its own bi-coupling of an odd name and an even"),
         (f"drawn in none of the {own['boards']} ahead", "the words of the set's artboards ahead of this one draw",
          "the other-than-the-other bi-coupling in none"))
for i, (hd, l1, l2) in enumerate(found):
    yy = Y3 + 42 + 62 * i
    s.append(dot(XF + 5, yy, 4.5, "none", INK, 1.6))
    over.append(word(XF + 16, yy, 470, hd, size=12.3, weight=600, h=16))
    over.append(word(XF + 16, yy + 17, 470, l1, size=11, h=14, color=GREY))
    over.append(word(XF + 16, yy + 32, 470, l2, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">The Other-Than-the-Other Bi-Coupling: One Odd and One Even Number</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Resolved by Exhibit ONE\'s Own Code: the One Me Is All-Parity; a Male Number and a Female, the Pair One Me at the Two</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "Alone, an odd universe's one me, other-than all its others, is its all-parity at all moments; an even universe's all-parity is given.<br>"
           "Bi-coupled, me 1 with me 1, any two natural numbers come to the two; at it an odd's all-parity inverts at all moments and an even's is given.<br>"
           "One odd and one even are other-than-the-other: one inverting, one given, and the pair's all-parity inverting as one me at the two.<br>"
           "Two odd invert together, in phase or podal, and two even are both given: the pair's all-parity given at the two.</div>")
ARIA = ("Four parts and a list. Two blocks of twelve rows of cells with an accent-edged cell a row and a column of circles. Nine strips of "
        "circles in three groups with an accent dashed mark. A triangle of signs, its checkerboard cells in the accent. Three four by four grids "
        "with grey dots and hollow accent circles.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("The Other-Than-the-Other Bi-Coupling: One Odd and One Even Number", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft82.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft82_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft82_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
