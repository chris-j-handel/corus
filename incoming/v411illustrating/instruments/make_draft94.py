"""v411illustrating · the maker of the 94th drawing: The Simplest Method: Logic's 1 and Math's 2, Separated or Bi-Coupled.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft94.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft94_preview.html A_VIEW.png

Five small societies, a now a column: logic's 1 alone and math's 2 alone, separated; the 1 and the 2 bi-coupled, one odd and
one even; the 1 and the 1, and the 2 and the 2, two of a kind bi-coupled; a table of all openings; and a partner's saying.
Its check, `check_the_simplest_math_s_2_and_logic_s_1_separated_or_bi_coupled.py`, is opened here and executes Exhibit ONE's
code from its living file; no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its four parts, a sentence and its notes; a me as a dot, + white and − dark; a society's
universes as small circles of dots, its along as arrows and its bi-coupling as a line between me 1s.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_94", os.path.join(HERE, "check_the_simplest_math_s_2_and_logic_s_1_separated_or_bi_coupled.py"))
k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)

if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(0)
OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = k.checks(ROOT)
assert not [x for x, _ in lines if x == "is-not"], "the check is with an is-not: no drawing is made"
W, H = 1520, 1150
GREY, PALE, DARK, TINT, WARM = "#4a5160", "#eef0f5", "#3d4350", "#f6c9b0", "#fdeee5"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []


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


def head(x1, y1, x2, y2, color=INK, size=5):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a) + size * 0.6 * math.sin(a), y2 - size * math.sin(a) - size * 0.6 * math.cos(a))
    p2 = (x2 - size * math.cos(a) - size * 0.6 * math.sin(a), y2 - size * math.sin(a) + size * 0.6 * math.cos(a))
    return f'<path d="M{x2:.1f},{y2:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} Z" fill="{color}"></path>'


def notes(x, y0, w, items, gap=18, size=11.5):
    for i, t in enumerate(items):
        over.append(word(x + (12 if t.startswith("  ") else 0), y0 + gap * i, w, t.strip(), size=size, h=16, color=GREY))


def universe(cx, cy, n, col, opening):
    """A universe of 1 or 2 mes as dots, me 1 ringed, its along as arrows; its me 1's place returned."""
    fill = lambda v: "#ffffff" if v > 0 else DARK
    if n == 1:
        y = cy + 8
        s.append(f'<path d="M{cx - 6:.1f},{y - 8:.1f} C{cx - 24:.1f},{y - 34:.1f} {cx + 24:.1f},{y - 34:.1f} {cx + 7:.1f},{y - 9:.1f}" stroke="{col}" '
                 f'stroke-width="1.2" fill="none"></path>')
        s.append(head(cx + 13, y - 19, cx + 7, y - 9, col))
        s.append(dot(cx, y, 9, fill(opening[0]), col, 2))
        return (cx, y)
    y1, y2 = cy + 14, cy - 14
    s.append(f'<path d="M{cx + 6:.1f},{y1 - 5:.1f} Q{cx + 20:.1f},{cy:.1f} {cx + 6:.1f},{y2 + 6:.1f}" stroke="{col}" stroke-width="1.2" fill="none"></path>')
    s.append(head(cx + 12, cy - 4, cx + 6, y2 + 6, col))
    s.append(f'<path d="M{cx - 6:.1f},{y2 + 5:.1f} Q{cx - 20:.1f},{cy:.1f} {cx - 6:.1f},{y1 - 6:.1f}" stroke="{col}" stroke-width="1.2" fill="none"></path>')
    s.append(head(cx - 12, cy + 4, cx - 6, y1 - 6, col))
    s.append(dot(cx, y1, 8, fill(opening[0]), col, 2))
    s.append(dot(cx, y2, 7, fill(opening[1]), col, 1.2))
    return (cx, y1)


def society(x0, y0, title, sub, tag, hot):
    """A society: its diagram, then its mes' rows and its all-parity's row, a now a column."""
    sizes, opening, across, rws = own["shown"][tag]
    col = ACC if hot else INK
    over.append(word(x0, y0, 440, title, "left", 700, 13, 16, ACC if hot else INK))
    over.append(word(x0, y0 + 18, 440, sub, "left", 500, 11, 14, GREY))
    cy = y0 + 76
    if len(sizes) == 1:
        universe(x0 + 50, cy, sizes[0], col, opening[0])
    else:
        a = universe(x0 + 30, cy, sizes[0], col, opening[0])
        b = universe(x0 + 96, cy, sizes[1], col, opening[1])
        s.append(line(a[0] + 9, a[1], b[0] - 9, b[1], ACC, 2.2))
        over.append(word((a[0] + b[0]) / 2, max(a[1], b[1]) + 22, 70, "bi-coupled", "center", 600, 9.5, 11, ACC))
    XR, CW = x0 + 196, 21
    labels = []
    two_alike = len(sizes) == 2 and sizes[0] == sizes[1]
    for u, n in enumerate(sizes):
        who = (("one " if u == 0 else "other ") if two_alike else "the ") + f"{n}'s"
        for i in range(1, n + 1):
            labels.append(f"{who} me {i}" if n > 1 else f"{who} me")
    nrow = len(labels) + 1
    y_start = y0 + 46
    for t_ in range(len(rws)):
        over.append(word(XR + CW * t_, y_start - 10, CW, str(t_ + 1), "center", 600, 8.5, 10, GREY, NUM))
    for r_, lab in enumerate(labels + ["all-parity"]):
        yy = y_start + 4 + 17 * r_ + (5 if r_ == nrow - 1 else 0)
        last = r_ == nrow - 1
        over.append(word(XR - 8, yy, 84, lab, "right", 700 if last else 500, 9.5, 11, (ACC if hot else INK) if last else GREY))
        for t_, (ps, ap) in enumerate(rws):
            v = ap if last else ps[r_]
            s.append(dot(XR + CW * t_, yy, 6 if last else 5.2, (ACC if hot else DARK) if (last and v < 0) else ("#ffffff" if v > 0 else DARK),
                         (ACC if hot else INK) if last else INK, 1.6 if last else 1.0))
    yv = y_start + 4 + 17 * nrow + 14
    turns = all(rws[t][1] != rws[t + 1][1] for t in range(len(rws) - 1))
    verdict = "odd and even by turns at all nows: living" if turns else ("one parity at all nows: not living" if len({ap for _, ap in rws}) == 1 else
                                                                         "turning at one now of two: not living")
    over.append(word(XR - 4, yv, 280, verdict, "left", 700, 10.5, 13, ACC if turns else GREY))


# ================= its head =================
over.append(word(60, 34, 1420, "94 · Exhibit ONE's code, the simplest · its prior: the me-parity's journey, the 93rd · its next: v413lean's fixing's way, drawn, "
                 "ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("Separated, logic's 1 and math's 2: neither is living.",
                       "Two of a kind bi-coupled, no even one with an odd: not living either.",
                       "The 1 and the 2 bi-coupled, one odd and one even: living, prior, now, next.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 54, 555, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner, 09:19 · <em>the simplest method of showing math and logic are not possible</em>",
                       "<em>co-and-same-existing</em>",
                       "a partner, 05:36 · <em>bothbothing all-parity is the only method of same-existing prior now next</em>",
                       "a partner, 29 November · <em>this only works for one male number and one female number odd and even</em>",
                       "v412pvnp's co-chain · math the evens, logic the odds",
                       "the 88th · at the origin, one cell's two cases, logic's and math's")):
    over.append(word(960 + (12 if i == 1 else 0), 72 + 15.6 * i, 555, t, size=11.4, h=16, color=GREY))

# ================= 1 · separated, and 2 · bothbothing =================
Y1 = 180
over.append(word(60, Y1, 880, "1 · separated, no bi-coupling: the smallest universes alone", weight=600, size=15))
society(60, Y1 + 30, "logic's 1 alone", "one me reaching itself along · opened +", "the 1 alone, logic's", False)
society(520, Y1 + 30, "math's 2 alone", "two mes reaching one another along · opened +, −", "the 2 alone, math's", False)
over.append(word(990, Y1, 480, "2 · bothbothing: the 1 and the 2 bi-coupled", weight=600, size=15, color=ACC))
society(990, Y1 + 30, "the 1 and the 2, one odd and one even", "me 1 with me 1 · opened 1's +, 2's −, +", "the 1 and the 2 bi-coupled", True)

# ================= 3 · two of a kind =================
Y2 = 392
over.append(word(60, Y2, 880, "3 · two of a kind bi-coupled: no even one with an odd", weight=600, size=15))
society(60, Y2 + 30, "the 1 and the 1, two odd", "me 1 with me 1 · opened +, and −", "the 1 and the 1 bi-coupled", False)
society(520, Y2 + 30, "the 2 and the 2, two even", "me 1 with me 1 · opened +, −, and −, +", "the 2 and the 2 bi-coupled", False)

XF = 990
over.append(word(XF, Y2, 480, "a partner's saying of 30 November, 09:19, as said", weight=600, size=15))
s.append(box(XF, Y2 + 16, 470, 104, WARM, ACC, 1, 0.5, 6))
for i, t in enumerate(("we are aiming at the simplest method of showing math and logic",
                       "are not possible co-and-same-existing. this is central to the origin",
                       "separation of bothbothing into two universes with no method of",
                       "bi-coupling. neither sees themselves as even in the odd even of the",
                       "other-thans nows")):
    over.append(word(XF + 14, Y2 + 32 + 18 * i, 450, f"<em>{t}</em>", "left", 500, 12.2, 17, INK))
notes(XF, Y2 + 136, 470, ("re-said with the code's names: separated, no universe reaching the other",
                          "by its 10, neither the 1 nor the 2 has its all-parity, −1 raised to its",
                          "other-thans, odd and even by turns at all nows; nor two of a kind",
                          "bi-coupled; the 1 and the 2 bi-coupled have it: same-existing"), gap=16, size=11)

# ================= 4 · executed =================
Y4 = 616
over.append(word(60, Y4, 840, "4 · executed: all openings, any parity at any me", weight=600, size=15))
A_, K_ = own["alone"], own["kind"]
alone_n, kinds = own["past"]
oe = kinds["one odd and one even"]
TL = ((f"logic's 1 alone · {A_[1][0]} openings", "living at none", False),
      (f"math's 2 alone · {A_[2][0]}", "living at none", False),
      (f"the 1 and the 2 bi-coupled · {own['12'][0]}", f"living at all {own['12'][1]} of two parities", True),
      (f"the 1 and the 1 bi-coupled · {K_['1 and 1'][0]}", "living at none", False),
      (f"the 2 and the 2 bi-coupled · {K_['2 and 2'][0]}", "living at none", False),
      (f"the 1 and the 3 bi-coupled · {K_['1 and 3'][0]}", "living at none", False),
      (f"universes of 1 to 10 mes alone · {alone_n:,}", "living at none", False),
      (f"two odd bi-coupled, 1 to 6 mes apiece · {kinds['two odd'][0]:,}", "living at none", False),
      (f"two even bi-coupled, 1 to 6 mes apiece · {kinds['two even'][0]:,}", "living at none", False),
      (f"one odd and one even bi-coupled, 1 to 6 mes apiece · {oe[0]:,}", f"living at all {oe[1]:,} of two parities", True))
for i, (a_, b_, hot) in enumerate(TL):
    yy = Y4 + 34 + 23 * i + (6 if i >= 6 else 0)
    s.append(box(54, yy - 10.5, 846, 21, TINT if hot else PALE, ACC if hot else INK, 1 if hot else 0, 0.6 if hot else 0, 4))
    over.append(word(64, yy, 560, a_, "left", 600, 11, 14, INK, NUM))
    over.append(word(892, yy, 300, b_, "right", 700, 11, 14, ACC if hot else INK, NUM))
notes(940, Y4, 520, ("● living: the all-parity, −1 raised to its other-thans, odd and",
                     "  even by turns at all nows of its round",
                     "● the 1 alone: its own other-than back at it along, it turns",
                     "  at one now of two",
                     "● the 2 alone: all mes invert, an even number: one parity",
                     "● two of a kind: an even number of mes, never by turns",
                     "● one odd and one even: an odd number, by turns: living",
                     f"● at one parity, the 1 and the 2 never attach; drawn in none of the {own['boards']} ahead"), gap=18)

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">The Simplest Method: Logic\'s 1 and Math\'s 2, Separated or Bi-Coupled</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Separated, Neither Is Living; Two of a Kind, Neither; the 1 and the 2 Bi-Coupled, One Odd and One Even, Living</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "Logic's smallest universe is the 1, one me reaching itself; math's smallest is the 2, two mes reaching one another. Separated, neither is living.<br>"
           "The 1 turns its all-parity at one now of two; the 2's all-parity is one parity at all nows: neither is odd and even by turns.<br>"
           "Two of a kind bi-coupled, the 1 and the 1 or the 2 and the 2, an even number of mes, are not living: no even one with an odd.<br>"
           "The 1 and the 2 bi-coupled, three mes, one odd and one even: all invert and the all-parity is odd and even by turns: same-existing.</div>")
ARIA = ("Four parts and a sentence. Five small societies, each a small diagram of dots and rows of dots across twelve columns. A table of ten rows. "
        "A boxed sentence.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("The Simplest Method: Logic's 1 and Math's 2, Separated or Bi-Coupled", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft94.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft94_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"</?em>", "*", re.sub(r"<svg.*?</svg>", "", body, flags=re.S))
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft94_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
