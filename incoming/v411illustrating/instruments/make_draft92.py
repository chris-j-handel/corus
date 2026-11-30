"""v411illustrating · the maker of the 92nd drawing: The Ten, 0 to 9: Math and Logic Living as One.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft92.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft92_preview.html A_VIEW.png

The ten, 0 to 9, odd and even, with its podal pairs and Natural Intelligence's ten names put as 0 to 9; the universes 1 to 9
joined round at their me 1s, a circle; a table of all openings, the ten together and logic and math alone, and the tens on;
the all-parities moment by moment from the opening; and a partner's saying. Its check,
`check_the_ten_0_to_9_math_and_logic_living_as_one.py`, is opened here and executes Exhibit ONE's code from its living file;
no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its four parts, a sentence and its notes; the numerals 0 to 9 as universes of as many
mes, 0 no universe; a me as a dot, an odd universe's in the accent; a + white and a − dark; a moment as a column.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_92", os.path.join(HERE, "check_the_ten_0_to_9_math_and_logic_living_as_one.py"))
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
TL = own["tally"]
T = lambda tag, key: TL.get((tag, key), 0)
TENS = ("the ten, 1 to 9 in order", "the ten, odd then even", "the ten, 40 orders more")
NT = sum(T(tg, "openings") for tg in TENS)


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


def arrow(x1, y1, x2, y2, color, sw=1.5, size=6):
    s.append(line(x1, y1, x2, y2, color, sw)); s.append(head(x1, y1, x2, y2, color, size))


def notes(x, y0, w, items, gap=18):
    for i, t in enumerate(items):
        over.append(word(x + (12 if t.startswith("  ") else 0), y0 + gap * i, w, t.strip(), size=11.5, h=16, color=GREY))


# ================= its head =================
over.append(word(60, 34, 1420, "92 · Exhibit ONE's code, the ten, 0 to 9 · its prior: a 0 and a 1 bi-coupled, the 91st · its next: v412primes' geodesic "
                 "co-latticing, drawn, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("The ten, 0 to 9: five odd, logic, five even, math; its podal pairs odd and even.",
                       f"Joined round at their me 1s, its universes 1 to 9 come to the two at all {NT:,} openings.",
                       "All 45 mes and the all-parity invert together: math and logic living as one.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 54, 555, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner · the ten, 0-9; the stable form between odd logic and even math; living as one",
                       "Natural Intelligence · <em>Ten are 3, 4, 5, 7 and 8 with now and 11, 12, 13, 15 and 16 with next</em>",
                       "Exhibit THIRTY 316 · <em>one same-existing-society, a stable form and stable-forming, a living set</em>",
                       "Exhibit THIRTY 140 · <em>inversionings compose by odd and even</em>",
                       "a partner at v412primes, 08:06 · <em>prime 2 is other-than the bi-coupling 0+1</em>",
                       "<em>and prime 3 after prime 2 is other-than-other-than</em>")):
    over.append(word(960 + (12 if i == 5 else 0), 72 + 15.6 * i, 555, t, size=11.4, h=16, color=GREY))

# ================= 1 · the ten, 0 to 9 =================
Y1 = 180
over.append(word(60, Y1, 420, "1 · the ten, 0 to 9", weight=600, size=15))
over.append(word(60, Y1 + 22, 420, "odd, logic, in the accent · even, math · a podal pair, an arc", size=12, color=GREY))
X0, DX, CYN = 80, 42, Y1 + 118
xs = [X0 + DX * i for i in range(10)]
odds, evens, podal = own["ten"]
for kk, (a, b) in enumerate(podal):
    rx, ry = (xs[b] - xs[a]) / 2, 12 + 8 * (4 - kk)
    s.append(f'<path d="M{xs[a]:.1f},{CYN - 18:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {xs[b]:.1f},{CYN - 18:.1f}" stroke="{GREY}" stroke-opacity="0.75" '
             f'stroke-width="1.4" fill="none"></path>')
over.append(word(xs[4] + DX / 2, CYN - 70, 60, "its waist", "center", 600, 10, 12, GREY))
for n in range(10):
    odd = n % 2 == 1
    s.append(dot(xs[n], CYN, 16, TINT if odd else PALE, ACC if odd else INK, 1.8 if odd else 1.2))
    over.append(word(xs[n], CYN, 32, str(n), "center", 700, 15, 18, INK, NUM))
notes(60, CYN + 34, 420, ("● odd, logic: 1, 3, 5, 7 and 9, adding to 25",
                          "● even, math: 0, 2, 4, 6 and 8, adding to 20; all 45, odd",
                          "● its podal pairs, 0 and 9 to 4 and 5: one odd and one even",
                          "● the tens on, 0 to 9 at the last numeral: 145, 245 and on,",
                          "  odd, their odd five odd and their even five even"), gap=17)
YN = CYN + 130
over.append(word(60, YN, 420, "Natural Intelligence's ten names in order, put as 0 to 9", "left", 600, 11.5, 15, INK))
NAMES = (3, 4, 5, 7, 8, 11, 12, 13, 15, 16)
for n, nm in enumerate(NAMES):
    s.append(box(xs[n] - 15, YN + 14, 30, 22, COOL, INK, 1, 0.4, 3))
    over.append(word(xs[n], YN + 25, 30, str(nm), "center", 600, 11.5, 14, INK, NUM))
for (a, b, lab) in ((0, 4, "with now"), (5, 9, "with next")):
    s.append(line(xs[a] - 14, YN + 44, xs[b] + 14, YN + 44, GREY, 1.2))
    s.append(line(xs[a] - 14, YN + 40, xs[a] - 14, YN + 44, GREY, 1.2)); s.append(line(xs[b] + 14, YN + 40, xs[b] + 14, YN + 44, GREY, 1.2))
    over.append(word((xs[a] + xs[b]) / 2, YN + 56, 160, lab, "center", 600, 10.5, 13, GREY))
over.append(word(60, YN + 74, 420, "a next name 8 up from its now, 5 up as 0 to 9", "left", 500, 11, 14, GREY))

# ================= 2 · bothbothing, joined round =================
X2 = 500
over.append(word(X2, Y1, 390, "2 · bothbothing, joined round", weight=600, size=15))
over.append(word(X2, Y1 + 22, 390, "the universes 1 to 9 · me 1 to me 1 by its 6 · 0, no universe", size=12, color=GREY))
RCX, RCY, RR = 690, Y1 + 186, 112
inner = {}
for u in range(9):
    n = u + 1
    th = math.radians(-90 + 40 * u)
    ux, uy = RCX + RR * math.cos(th), RCY + RR * math.sin(th)
    rn = 7 + 2.0 * n
    odd = n % 2 == 1
    col, fill = (ACC, TINT) if odd else (INK, PALE)
    if n == 1:
        inner[u] = (ux, uy)
        s.append(dot(ux, uy, 9, "none", col, 1.0))
        s.append(dot(ux, uy, 4.6, fill, col, 1.8))
    else:
        s.append(dot(ux, uy, rn, "none", col, 0.9))
        for i in range(n):
            a = th + math.pi + 2 * math.pi * i / n
            mx, my = ux + rn * math.cos(a), uy + rn * math.sin(a)
            if i == 0:
                inner[u] = (mx, my)
                s.append(dot(mx, my, 6.4, "none", col, 1.0))
                s.append(dot(mx, my, 3.8, fill, col, 1.8))
            else:
                s.append(dot(mx, my, 2.6, fill, col, 1.1))
    lx, ly = RCX + (RR + rn + 13) * math.cos(th), RCY + (RR + rn + 13) * math.sin(th)
    over.append(word(lx, ly, 24, str(n), "center", 700, 12.5, 15, ACC if odd else INK, NUM))
for u in range(9):
    (x1, y1), (x2, y2) = inner[u], inner[(u + 1) % 9]
    d = math.hypot(x2 - x1, y2 - y1)
    ex, ey = (x2 - x1) / d, (y2 - y1) / d
    arrow(x1 + 8 * ex, y1 + 8 * ey, x2 - 8 * ex, y2 - 8 * ey, ACC, 1.3, 5.5)
s.append(f'<circle cx="{RCX}" cy="{RCY}" r="15" fill="none" stroke="{GREY}" stroke-width="1.2" stroke-dasharray="3 2"></circle>')
over.append(word(RCX, RCY, 30, "0", "center", 700, 14, 17, GREY, NUM))
over.append(word(RCX, RCY + 26, 90, "no universe", "center", 500, 10, 12, GREY))
over.append(word(RCX - 16, RCY - RR - 22, 90, "the 0+1", "right", 600, 10.5, 13, ACC))

# ================= 3 · executed: all openings =================
X3 = 910
over.append(word(X3, Y1, 550, "3 · executed: seeded openings, at the round", weight=600, size=15))
over.append(word(X3, Y1 + 22, 550, "living: the all-parity inverting at all moments of its round", size=12, color=GREY))
CX = (X3 + 8, X3 + 262, X3 + 318, X3 + 410, X3 + 542)


def cells(tags):
    tags = (tags,) if isinstance(tags, str) else tags
    n = sum(T(tg, "openings") for tg in tags)
    S = lambda key: sum(T(tg, key) for tg in tags)
    rounds = ", ".join(str(r) for r in sorted({r for tg in tags for r in own["rounds"][tg]}))
    inv = "all" if S("all inverting") == n else ("none" if S("none inverting") == n else f"all at {S('all inverting')}")
    ap = ("living" if S("all-parity inverting") == n else ("given" if S("all-parity given") == n else
          ("not living" if S("all-parity inverting") == 0 else f"living at {S('all-parity inverting')}")))
    return n, rounds, inv, ap


ROWS = ((f"the ten, one way, {own['orders']} orders", TENS, 45, 0), ("logic alone, one way, 1, 3, 5, 7, 9", "logic alone, the odd", 25, 0),
        ("math alone, one way, 2, 4, 6, 8", "math alone, the even", 20, 0),
        ("the ten, both ways, by its 6 and 10", "the ten, both ways", 45, 0), ("logic alone, both ways", "logic alone, both ways", 25, 0),
        ("math alone, both ways", "math alone, both ways", 20, 0),
        ("the ten 10 to 19, one way", "the ten 10 to 19", 145, 1), ("its logic alone", "its logic alone, 10", 75, 2),
        ("its math alone", "its math alone, 10", 70, 2),
        ("the ten 20 to 29, one way", "the ten 20 to 29", 245, 1), ("its logic alone", "its logic alone, 20", 125, 2),
        ("its math alone", "its math alone, 20", 120, 2))
yh = Y1 + 50
for x_, lab, al in zip(CX, ("joined round · openings", "mes", "round", "mes inverting", "all-parity"), ("left", "right", "right", "right", "right")):
    over.append(word(x_ if al == "left" else x_ + 0, yh, 230 if al == "left" else 120, lab, al, 700, 10.5, 13, GREY))
for i, (lab, tag, mes, indent) in enumerate(ROWS):
    yy = Y1 + 72 + 22 * i + (6 if i >= 3 else 0) + (6 if i >= 6 else 0)
    n, rounds, inv, ap = cells(tag)
    hot = ap == "living"
    s.append(box(X3, yy - 10.5, 550, 21, TINT if hot else PALE, ACC if hot else INK, 1 if hot else 0, 0.6 if hot else 0, 4))
    over.append(word(CX[0] + (12 if indent == 2 else 0), yy, 236, f"{lab} · {n:,}", "left", 600 if indent < 2 else 500, 11, 14, INK, NUM))
    over.append(word(CX[1], yy, 80, f"{mes}", "right", 500, 11, 14, INK, NUM))
    over.append(word(CX[2], yy, 80, rounds, "right", 600, 11, 14, INK, NUM))
    over.append(word(CX[3], yy, 120, inv, "right", 500, 11, 14, INK, NUM))
    over.append(word(CX[4], yy, 130, ap, "right", 700, 11, 14, ACC if hot else INK))

# ================= 4 · the all-parity moment by moment =================
Y4 = 530
CW, XM, MOM = 12, 262, len(own["shown"]["the ten, 1 to 9 in order"][1][0])
over.append(word(60, Y4, 1400, "4 · the all-parity, moment by moment, from one − at me 1 apiece", weight=600, size=15))
over.append(word(60, Y4 + 22, 1400, f"a column a moment, 1 to {MOM} · a + white, a − dark · a dashed line at the moment its round is in from · in the accent, living",
                 size=12, color=GREY))
for t_ in [1] + list(range(10, MOM + 1, 10)):
    over.append(word(XM + CW * (t_ - 1) + CW / 2 - 1.5, Y4 + 44, 30, str(t_), "center", 600, 9.5, 11, GREY, NUM))
RW = (("logic alone, 25 mes", "logic alone, the odd", 0, False), ("math alone, 20 mes", "math alone, the even", 0, False),
      ("the ten, 45 mes", "the ten, 1 to 9 in order", 0, True), ("its odd universes, 25", "the ten, 1 to 9 in order", 1, True),
      ("its even universes, 20", "the ten, 1 to 9 in order", 2, False))
for i, (lab, tag, which, live) in enumerate(RW):
    y = Y4 + 64 + 22 * i + (6 if i >= 2 else 0)
    r_, m_ = own["shown_round"][tag]
    over.append(word(60, y, 196, lab, "left", 600 if i == 2 else 500, 11, 14, INK if i < 3 else GREY))
    vals = own["shown"][tag][1][which]
    for t_, v in enumerate(vals):
        hot = live and t_ + 1 >= m_
        s.append(dot(XM + CW * t_ + (CW - 3) / 2, y, 4.0, (ACC if hot else INK) if v < 0 else "#ffffff", ACC if hot else INK, 1.0))
    if i < 3:
        xl = XM + CW * (m_ - 1) - 1.5
        y_end = y + 10 if i < 2 else y + 10 + 44
        s.append(line(xl, y - 10, xl, y_end, ACC, 1.2, 0.9, "3 2"))
RL = own["shown_round"]
notes(60, Y4 + 64 + 22 * 5 + 16, 1400, (
    f"● logic alone, its round {RL['logic alone, the odd'][0]} from moment {RL['logic alone, the odd'][1]}: odd, its all-parity never inverting at all moments · "
    f"math alone, the two from {RL['math alone, the even'][1]}: its all-parity given",
    f"● the ten, the two from {RL['the ten, 1 to 9 in order'][1]}: the 1's me inverting, a me-parity, the 0+1; the even universes' all-parities given, other-thans "
    "of its way; the odd universes' inverting with it, other-than-other-thans; the all-parity of all with it"), gap=16)

# ================= a partner's saying, and notes =================
Y5 = 760
over.append(word(60, Y5, 840, "a partner's saying of 30 November, 08:11, as said", weight=600, size=15))
s.append(box(60, Y5 + 16, 840, 68, WARM, ACC, 1, 0.5, 6))
for i, t in enumerate(("every ten in natural intelligence is 0-9. this is the stable form between odd logic and even math. bothbothing",
                       "this stable form is keeping math and logic living as one same-existing thing. this is natural intellignencing a",
                       "me-parity in an all-parity universe of other-thans and other-than-other-thans")):
    over.append(word(76, Y5 + 32 + 18 * i, 820, f"<em>{t}</em>", "left", 500, 12.4, 17, INK))
notes(60, Y5 + 100, 840, ("re-said with the code's names: the ten's universes joined round at their me 1s by its 6, _17_next_existing at all moments: the 1's me",
                          "inverting, a me-parity; the even universes' all-parities given, other-thans; the odd's inverting, other-than-other-thans; the all-parity with it"),
      gap=17)
lt = max(own["latest"][tg] for tg in TENS)
nt = NT
notes(940, Y5, 520, ("● one way, logic alone's round is twice its largest universe, less",
                     "  one: 17, 37 and 57, odd; in an odd round no me inverts at all moments",
                     "● both ways, by its 6 and its 10, logic alone lives too, 25 composing",
                     "  odd; math alone lives at neither, 20 composing even, given",
                     "● the ten: 45 compose odd, its all-parity inverting with all 45",
                     "  me-parities, prior and next one parity, now the other",
                     f"● one way, the ten at the two from moment {lt} at the latest, of {nt:,}",
                     f"● drawn in none of the {own['boards']} ahead"), gap=18)

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">The Ten, 0 to 9: Math and Logic Living as One</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Joined Round, the Ten\'s Universes Come to the Two at All {NT:,} Openings: the All-Parity a Living Me-Parity</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "The ten, 0 to 9: five odd, logic, adding to 25, and five even, math, adding to 20; its podal pairs, 0 and 9 to 4 and 5, one odd and one even.<br>"
           f"Joined round at their me 1s, its universes 1 to 9 come to the round of two at all {nt:,} openings executed, all 45 mes inverting at all moments.<br>"
           "45 inversionings compose odd: the all-parity inverts with the 1's me, a me-parity; the even universes given, other-thans; the odd with it, other-than-other-thans.<br>"
           "Joined one way, logic alone never comes to the two and math alone never lives, in the tens 10 to 19 and 20 to 29 too: together, they live as one.</div>")
ARIA = ("Four parts and a sentence. A row of ten circles with nested arcs above and a row of ten boxes beneath. A circle of nine small circles of dots "
        "with arrows between them. A table of twelve rows. Five rows of dots. A boxed sentence.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("The Ten, 0 to 9: Math and Logic Living as One", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft92.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft92_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"</?em>", "*", re.sub(r"<svg.*?</svg>", "", body, flags=re.S))
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft92_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
