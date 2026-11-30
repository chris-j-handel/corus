"""v411illustrating · the maker of the 86th drawing: A New Me 17, Other-Thans at 7 and at 15, One Odd and One Even.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft86.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft86_preview.html A_VIEW.png

A me's now at 7 and at 15 in Exhibit ONE's code, as small figures with the code's lines; the bi-coupling mes
of the 5 and the 4, the 5 and the 7, and the 4 and the 6 at the two, and the pair's me-now a moment; the pairs of 1 to
12 by their bi-coupling mes' other-thans as a triangle; and a partner's re-saying of 18:10 with its words in the code. Its check,
`check_a_new_me_17_other_thans_at_7_and_15_one_odd_and_one_even.py`, is opened here and executes Exhibit ONE's code
from its living file; no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its three parts, a sentence and a list; a me as a square, dark −, pale +;
other-thans at 7 in the accent, at 15 in grey; a circle a parity, dark −, white +.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_86", os.path.join(HERE, "check_a_new_me_17_other_thans_at_7_and_15_one_odd_and_one_even.py"))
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
MONO = "font-family: ui-monospace, SFMono-Regular, Menlo, monospace;"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
BY_PAIR, PAIRS = own["by_pair"], own["pairs"]


def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')


def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35, rx=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"></rect>'


def line(x1, y1, x2, y2, color=INK, sw=1, op=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" fill="none"{d}></path>'


def dot(x, y, r, fill, stroke, sw=1.2):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"></circle>'


def head(x1, y1, x2, y2, color=INK, size=6):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a) + size * 0.6 * math.sin(a), y2 - size * math.sin(a) - size * 0.6 * math.cos(a))
    p2 = (x2 - size * math.cos(a) - size * 0.6 * math.sin(a), y2 - size * math.sin(a) + size * 0.6 * math.cos(a))
    return f'<path d="M{x2:.1f},{y2:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} Z" fill="{color}"></path>'


def arrow(x1, y1, x2, y2, color, sw=1.5):
    s.append(line(x1, y1, x2, y2, color, sw)); s.append(head(x1, y1, x2, y2, color))


def notes(x, y0, w, items, gap=18):
    for i, t in enumerate(items):
        over.append(word(x + (12 if t.startswith("  ") else 0), y0 + gap * i, w, t.strip(), size=11.5, h=16, color=GREY))


# ================= its head =================
over.append(word(60, 34, 1420, "86 · Exhibit ONE's code, a new me 17 · its prior: co-co-tri and tri-co-co, the 85th · its next: what in the openings "
                 "lines the me-nows up, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("At a me's now the code has other-thans at 7 or at 15: the me inverts, its next new.",
                       "One odd and one even: the odd's bi-coupling me has them at 7, the even's at 15.",
                       "Together a new me 17 a moment; two odd have them at 7 alone, two even at 15: none.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 62, 550, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner's sayings · the odd and the even, other-thans at 7 and 15, observing now and next",
                       "Exhibit ONE · 7-now-observing and 15-next-observing, its two tri names",
                       "Exhibit ONE · 10-next-co-possibling, me 1 to me 1 across; 17-next-existing",
                       "the 82nd and the 83rd · one odd and one even, a me-now at the two")):
    over.append(word(960, 82 + 16.6 * i, 550, t, size=11.8, h=16, color=GREY))

# ================= 1 · a me's now at 7 and at 15 =================
Y1 = 196
over.append(word(60, Y1, 470, "1 · a me's now at 7 and at 15, in Exhibit ONE's code", weight=600, size=15))
over.append(word(60, Y1 + 22, 470, "the parities reaching a me, and its prior · dark −, pale +", size=12, color=GREY))
over.append(word(60, Y1 + 50, 470, "(_15 > 0) != (_7 > 0): at 7, parting, a 0", "left", 500, 11, 15, INK, MONO))
over.append(word(60, Y1 + 68, 470, "_15 != 0 and (_15 > 0) == (_7 > 0): at 15, or its prior", "left", 500, 11, 15, INK, MONO))
FIG = ((60, "at 7", ACC, [1, -1], 1, "a + and a − parting: a 0, it inverts"),
       (215, "at 15", GREY, [-1], 1, "one, other-than its prior: it inverts"),
       (370, "staying", GREY, [1], 1, "its prior's parity: it stays, a 0"))
for x0, lab, col, ins, prior, txt in FIG:
    cx, cy = x0 + 62, Y1 + 160
    over.append(word(cx, Y1 + 90, 140, lab, "center", 700, 13, 16, col))
    s.append(box(cx - 18, cy - 18, 36, 36, PALE if prior > 0 else DARK, col, 2 if lab != "staying" else 1, 0.9))
    over.append(word(cx, cy, 36, "me", "center", 600, 10.5, 13, INK if prior > 0 else "#ffffff"))
    for j, v in enumerate(ins):
        sx = cx - 50 + 100 * j if len(ins) == 2 else cx
        sy = cy - 46
        s.append(dot(sx, sy, 8, INK if v < 0 else "#ffffff", INK, 1.2))
        over.append(word(sx, sy, 20, "−" if v < 0 else "+", "center", 700, 11, 13, "#ffffff" if v < 0 else INK))
        arrow(sx + (12 if len(ins) == 2 and j == 0 else (-12 if len(ins) == 2 else 0)) * 0.6, sy + 9, cx + (-10 if len(ins) == 2 and j == 0 else (10 if len(ins) == 2 else 0)), cy - 20, col)
    over.append(word(cx, cy + 34, 150, txt.split(": ")[0] + ":", "center", 500, 10.5, 13, GREY))
    over.append(word(cx, cy + 49, 150, txt.split(": ")[1], "center", 600, 10.5, 13, col if lab != "staying" else GREY))
notes(60, Y1 + 236, 470, ("● executed at all 177,744 me-nows of the pairs 1 to 8: at 7 or",
                          "  at 15 the code inverts the me; at its prior's parity it stays"))

# ================= 2 · at the two: the bi-coupling mes =================
X2 = 560
over.append(word(X2, Y1, 950, "2 · at the two: the bi-coupling mes, and the pair's me-now a moment", weight=600, size=15))
over.append(word(X2, Y1 + 22, 950, "one − at me 1 apiece · a cell a me at the two, dark −, pale + · the bi-coupling me 1 with its other-thans", size=12, color=GREY))
CW = 18
for c_, ((lo, hi), kd) in enumerate(k.THREE):
    at_two, strip, m = PAIRS[(lo, hi)]
    x0 = X2 + 320 * c_
    hot = kd == "one odd and one even"
    over.append(word(x0, Y1 + 52, 300, f"the {lo} and the {hi}: {kd}", "left", 700, 12, 15, ACC if hot else INK))
    for r_, (tag, n) in enumerate((("A", lo), ("B", hi))):
        ps, which, got = at_two[tag]
        y = Y1 + 76 + 54 * r_
        over.append(word(x0, y + 9, 50, f"the {n}", "left", 600, 11, 14, INK))
        for i, v in enumerate(ps):
            s.append(box(x0 + 48 + CW * i, y, CW - 2, 18, DARK if v < 0 else PALE, ACC if i == 0 else INK, 2 if i == 0 else 0, 0.9 if i == 0 else 0))
        mc = ACC if which == "7" else GREY
        s.append(box(x0 + 48 + CW * n + 10, y - 1, 74, 20, TINT if which == "7" else COOL, mc, 1, 0.8, 4))
        over.append(word(x0 + 48 + CW * n + 47, y + 9, 74, f"me 1 at {which}", "center", 700, 10.5, 13, INK))
        reach = " and ".join("+" if v > 0 else "−" for v in got)
        over.append(word(x0 + 48, y + 30, 270, f"reaching it: {reach}" + (", parting" if which == "7" else ", other-than its prior"), "left", 400, 10, 12, GREY))
    ys = Y1 + 206
    over.append(word(x0, ys, 100, "the pair", "left", 600, 10.5, 13, INK))
    seg = strip[m - 5:m + 4]
    for t, v in enumerate(seg):
        s.append(dot(x0 + 62 + 15 * t, ys, 5.2, (ACC if hot and t >= 4 else INK) if v < 0 else "#ffffff", ACC if hot and t >= 4 else INK, 1.1))
    s.append(line(x0 + 62 + 15 * 3.5, ys - 10, x0 + 62 + 15 * 3.5, ys + 10, ACC, 1.2, 0.9, "3 2"))
    over.append(word(x0, ys + 20, 300, f"the two at {m} · " + ("a new me-now a moment" if hot else "given, no new me"), "left", 600, 10.5, 13, ACC if hot else GREY))

# ================= 3 · any two natural numbers =================
Y3 = 566
over.append(word(60, Y3, 470, "3 · any two, 1 to 12: the bi-coupling mes at 7 and 15", weight=600, size=15))
over.append(word(60, Y3 + 22, 470, "at the two, from all locations · a cell its two bi-coupling mes' other-thans", size=12, color=GREY))
GX, GY, CWT, CH = 92, Y3 + 62, 35, 20
for hi in range(2, 13):
    over.append(word(GX + CWT * (hi - 2) + (CWT - 2) / 2, GY - 11, CWT, str(hi), "center", 600, 10.5, 12, GREY, NUM))
for lo in range(1, 12):
    over.append(word(GX - 8, GY + CH * (lo - 1) + (CH - 2) / 2, 24, str(lo), "right", 600, 10.5, 12, GREY, NUM))
    for hi in range(lo + 1, 13):
        cell = BY_PAIR[(lo, hi)]
        kinds = sorted(x.split()[1] for x in cell)
        oe = kinds == ["15", "7"]
        lab = "7·15" if oe else ("7·7" if kinds == ["7", "7"] else "15·15")
        x, yy = GX + CWT * (hi - 2), GY + CH * (lo - 1)
        s.append(box(x, yy, CWT - 2, CH - 2, ACC if oe else (WARM if lab == "7·7" else COOL), ACC if oe else INK, 1, 0.9 if oe else 0.15))
        over.append(word(x + (CWT - 2) / 2, yy + (CH - 2) / 2, CWT, lab, "center", 700, 9.2, 12, "#ffffff" if oe else INK))
notes(60, GY + CH * 11 + 20, 470, ("● 7·15, the accent: one odd and one even, a new me 17 a moment",
                                    "● 7·7, warm: two odd · 15·15, cool: two even · no new me"))

# ================= the saying re-said, and found =================
XF = 620
over.append(word(XF, Y3, 890, "a partner's re-saying of 18:10, v410euler's proposal, as said, and its words in Exhibit ONE's code", weight=600, size=15))
s.append(box(XF, Y3 + 18, 880, 96, WARM, ACC, 1, 0.5, 6))
for i, t in enumerate(("bi-coupling interest sharing is co-possibling a new-co-me-now-next. the odd and the even need a co-possibling",
                       "of other-thans at 7 and 15, observing now and next, for a new me 17.")):
    over.append(word(XF + 16, Y3 + 36 + 20 * i, 860, f"<em>{t}</em>", "left", 600, 13, 17, INK))
over.append(word(XF + 16, Y3 + 82, 860, "co-possibling: _10_next_co_possibling, across at (me, 10) · observing now and next: "
                 "_7_now_observing, _15_next_observing", "left", 400, 10.6, 14, GREY, MONO))
over.append(word(XF + 16, Y3 + 100, 860, "Exhibit ONE's own: <em>Bi-coupling across, self 1 of each spiral sharing across with 10-next-co-possibling "
                 "to self 1 of the other</em>", "left", 400, 11.2, 14, GREY))
over.append(word(XF, Y3 + 136, 890, "found, and what this drawing leaves", weight=600, size=15))
AH = own["ahead"]
found = (("rigor: a partner's re-saying is in the code's own names", "co-possibling, other-thans at 7 and 15, observing now and next: at all 66 pairs of 1 to 12 from all locations, at the two"),
         ("the need is at the two", f"coming to it, the pair's all-parity inverts at {AH[(False, True)]:,} moments with other cells, and is given at {AH[(True, False)]:,} with 7 and 15"),
         ("the new me 17 is the pair's me-now", "at one odd and one even it inverts at all moments of the two; two in a row, at the higher's me 1"),
         (f"drawn in none of the {own['boards']} ahead", "other-thans at 7 and at 15, a new me 17, in none"))
for i, (hd, l1) in enumerate(found):
    yy = Y3 + 166 + 42 * i
    s.append(dot(XF + 5, yy, 4.5, "none", INK, 1.6))
    over.append(word(XF + 16, yy, 870, hd, size=12.3, weight=600, h=16))
    over.append(word(XF + 16, yy + 17, 870, l1, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A New Me 17: Other-Thans at 7 and at 15, One Odd and One Even</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Co-Possibling, Observing Now and Next: the Odd\'s Bi-Coupling Me at 7, the Even\'s at 15; Two Odd or Two Even, No New Me</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "In Exhibit ONE's code a me's now has other-thans at 7, the parities reaching it parting, or at 15, one surfacing parity other-than its prior: at either the me inverts.<br>"
           "At the two, one odd and one even: the odd's bi-coupling me has them at 7, its own along and the other's across, and the even's at 15.<br>"
           "Together they co-possible a new me-now at 17 a moment, the pair's all-parity inverting; at two in a row, at the higher's me 1.<br>"
           "Two odd have them at 7 alone and two even at 15 alone: the pair's all-parity given, no new me.</div>")
ARIA = ("Three parts, a sentence and a list. Three small figures of a me with arrows. Three pairs of rows of cells with a badge at me 1 and a strip of "
        "circles. A triangle of labels, its checkerboard cells in the accent. A boxed sentence.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("A New Me 17: Other-Thans at 7 and at 15, One Odd and One Even", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft86.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft86_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"</?em>", "*", re.sub(r"<svg.*?</svg>", "", body, flags=re.S))
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft86_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
