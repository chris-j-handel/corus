"""v411illustrating · the maker of the 79th drawing: Three Zeros Emanating Prime Universes, Bi-Coupling in a Round.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft79.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft79_preview.html A_VIEW.png

The 3, the 5 and the 7, three zeros emanating prime universes: the between surface of their mes, 105 locations, a cell
the moment of the two; their three nows alone and bi-coupling in a round; three circles of mes in a round, me 1 across
by 10 and by 6; and all 35 threes of odd newborns to 19. Its check,
`check_three_zeros_emanating_prime_universes_bi_coupling_in_a_round.py`, is opened here and executes Exhibit ONE's code
from its living file; no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its four parts; five panels of three by seven cells, a panel the 5's spacing, a row
the 3's and a column the 7's; an accent cell the line of one spacing for all three; a warm cell a smaller universe's
spacing the least, a cool cell the 7's; a white cell a +, a grey cell a −; a tint the moments of the two.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_79", os.path.join(HERE, "check_three_zeros_emanating_prime_universes_bi_coupling_in_a_round.py"))
k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)

if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(0)
OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = k.checks(ROOT)
assert not [x for x, _ in lines if x == "is-not"], "the check is with an is-not: no drawing is made"
W, H = 1520, 1150
GREY, PALE, MINUS, TINT, WARM, COOL = "#4a5160", "#eef0f5", "#cdd2dc", "#fbe3d6", "#fdeee5", "#e6ebf3"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
GRID, LINE, M1, TABLE, MORE = own["grid"], own["line"], own["from"], own["table"], own["more"]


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


def head(x1, y1, x2, y2, color=INK, size=6.5):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a) + size * 0.6 * math.sin(a), y2 - size * math.sin(a) - size * 0.6 * math.cos(a))
    p2 = (x2 - size * math.cos(a) - size * 0.6 * math.sin(a), y2 - size * math.sin(a) + size * 0.6 * math.cos(a))
    return f'<path d="M{x2:.1f},{y2:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} Z" fill="{color}"></path>'


# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "79 · Exhibit ONE's code, three prime universes in a round · its prior: the universal all-parity, two nows co-sequencing, the 78th · "
                 "its next: rounds of more prime universes, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("The 3, the 5 and the 7: three zeros emanating prime universes.",
                       "Alone their nows, between priors and nexts, co-sequence a quarter a moment, in phase.",
                       f"Bi-coupling in a round, from all {len(GRID)} locations they come to the two: −1 a moment, all three.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 62, 550, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner's is · two zeros emanating prime universes, the 77th and the 78th",
                       "Exhibit ONE · across with 6-now-co-possibling and 10-next-co-possibling",
                       "the 77th · two universes from all locations, the moment by the spacings",
                       "the 78th · the universal all-parity, two nows co-sequencing",
                       "v410primes' asking · 3 by 5 by 7, 105")):
    over.append(word(960, 82 + 16.6 * i, 550, t, size=11.8, h=16, color=GREY))

# ================= 1 · the between surface of three: 105 locations =================
over.append(word(60, 196, 940, f"1 · the between surface of the 3's, the 5's and the 7's mes: {len(GRID)} locations", weight=600, size=15))
over.append(word(60, 218, 940, "a panel the 5's spacing, a row the 3's, a column the 7's: moves along from its other-than me to me 1 · a cell, the moment of the two",
                 size=12, color=GREY))
PX, PY, CW, CH, GAP = 84, 268, 23, 22, 24
for b in range(5):
    x0 = PX + b * (7 * CW + GAP)
    over.append(word(x0, PY - 26, 7 * CW, f"the 5's at {b}", "left", 600, 11, 14, ACC if b < 3 else GREY))
    for t in range(7):
        over.append(word(x0 + CW * t + (CW - 2) / 2, PY - 9, CW, str(t), "center", 500, 8.5, 10, GREY, NUM))
    for a in range(3):
        for t in range(7):
            sp = (a, b, t)
            m = GRID[sp]
            on_line = a == b == t
            least_small = min(a, b)
            if on_line:
                fill, stroke, op = ACC, ACC, 0.9
            elif t <= least_small:
                fill, stroke, op = COOL, INK, 0.18
            else:
                fill, stroke, op = WARM, INK, 0.18
            odd_one = (not on_line) and t > least_small and least_small == 0 and t == 6
            s.append(box(x0 + CW * t, PY + CH * a, CW - 2, CH - 2, fill, stroke, 1, op, "3 2" if odd_one else ""))
            over.append(word(x0 + CW * t + (CW - 2) / 2, PY + CH * a + (CH - 2) / 2, CW, str(m), "center", 700 if on_line else 500, 10.5, 13,
                             "#ffffff" if on_line else INK, NUM))
for a in range(3):
    over.append(word(PX - 8, PY + CH * a + CH / 2 - 1, 20, str(a), "right", 600, 10.5, 13, GREY, NUM))
over.append(word(60, PY - 9, 22, "3's", "left", 600, 9.5, 12, GREY))
over.append(word(PX + 7 * CW * 5 + GAP * 4 + 4, PY - 9, 60, "the 7's", "left", 600, 10, 12, GREY))
YN1 = PY + 3 * CH + 18
for i, t in enumerate((f"● the line of one spacing for all three, accent: {', '.join(str(x) for x in LINE)}, odd and the latest, twice the 3 and the 7 less 1 and twice the spacing",
                       "● warm: a smaller universe's spacing the least, the 7's larger: twice 7 and twice that spacing · cool: the 7's the least: twice 7, less 2, and twice its own",
                       "● dashed: a smaller one's at me 1 and the 7's at its me 2, twice 7 less 4 · from all 105, the two; no me a fixed origin")):
    over.append(word(60, YN1 + 18 * i, 940, t, size=11.5, h=16, color=GREY))

# ================= 2 · the three nows =================
Y2 = YN1 + 18 * 3 + 26
over.append(word(60, Y2, 470, "2 · the three nows, a moment a cell", weight=600, size=15))
over.append(word(60, Y2 + 22, 470, "from spacings 0, 0 and 0 · a white cell a +, a grey cell a −", size=12, color=GREY))
SX, SC = 140, 13
for blk, (title_, rows, tint_from) in enumerate((("alone, side by side", own["alone"], None),
                                                 ("bi-coupling in a round", own["round"], M1))):
    by = Y2 + 52 + blk * 84
    over.append(word(60, by - 14, 400, title_, "left", 600, 11.5, 14, ACC if blk else INK))
    for kk, row in enumerate(rows):
        if tint_from and kk + 1 >= tint_from:
            s.append(box(SX + SC * kk, by - 4, SC, 3 * (SC + 3) + 4, TINT, TINT, 0, 0))
        if (kk + 1) % 4 == 3 or (tint_from and kk + 1 == tint_from):
            over.append(word(SX + SC * kk + SC / 2, by - 13 if not blk else by - 13, 24, str(kk + 1), "center", 600, 8.5, 10,
                             ACC if tint_from and kk + 1 == tint_from else GREY, NUM))
        for r_, v in enumerate(row):
            s.append(box(SX + SC * kk, by + (SC + 3) * r_, SC - 1, SC, MINUS if v < 0 else "#ffffff", INK, 0.6, 0.35))
    for r_, lab in enumerate(("the 3's now", "the 5's now", "the 7's now")):
        over.append(word(SX - 6, by + (SC + 3) * r_ + SC / 2, 76, lab, "right", 600, 9.5, 12, GREY))
YN2 = Y2 + 52 + 2 * 84 - 8
for i, t in enumerate(("● alone: one me's four, all three, a quarter of a round a moment",
                       f"● in a round: from moment {M1}, the two, all three inverting a moment",
                       "● the 3 and the 5 in phase, the 7 podal to them: the sums 8 and 10")):
    over.append(word(60, YN2 + 18 * i, 470, t, size=11.5, h=16, color=GREY))

# ================= 3 · three circles of mes in a round =================
MX = 560
over.append(word(MX, Y2, 430, "3 · in a round: me 1 across by 10 and by 6", weight=600, size=15))
over.append(word(MX, Y2 + 22, 430, "solid by 10, to the next · dashed by 6, to the prior", size=12, color=GREY))
CXY = {3: (770, Y2 + 96), 5: (660, Y2 + 222), 7: (880, Y2 + 222)}
RAD = {3: 26, 5: 32, 7: 38}
me1 = {}
cx0 = sum(x for x, _ in CXY.values()) / 3
cy0 = sum(y for _, y in CXY.values()) / 3
for n, (cx, cy) in CXY.items():
    rr = RAD[n]
    s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr}" fill="none" stroke="{GREY}" stroke-opacity="0.55" stroke-width="1.2"></circle>')
    a0 = math.atan2(-(cy0 - cy), cx0 - cx)
    for i in range(n):
        ang = a0 - 2 * math.pi * i / n
        x, y = cx + rr * math.cos(ang), cy - rr * math.sin(ang)
        if i == 0:
            me1[n] = (x, y)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{MINUS if i == 0 else "#ffffff"}" stroke="{ACC if i == 0 else INK}" '
                 f'stroke-opacity="{1 if i == 0 else 0.45}" stroke-width="{2 if i == 0 else 1}"></circle>')
    lx = cx + (0 if n == 3 else (-rr - 30 if n == 5 else rr + 30))
    ly = cy - rr - 16 if n == 3 else cy
    over.append(word(lx, ly, 60, f"the {n}", "center", 600, 11.5, 14, GREY))
order = [3, 5, 7]
for i, n in enumerate(order):
    nx = order[(i + 1) % 3]
    (x1, y1), (x2, y2) = me1[n], me1[nx]
    a = math.atan2(y2 - y1, x2 - x1)
    off = 4
    xa, ya = x1 + 10 * math.cos(a) - off * math.sin(a), y1 + 10 * math.sin(a) + off * math.cos(a)
    xb, yb = x2 - 12 * math.cos(a) - off * math.sin(a), y2 - 12 * math.sin(a) + off * math.cos(a)
    s.append(line(xa, ya, xb, yb, ACC, 1.7)); s.append(head(xa, ya, xb, yb, ACC))
    xa2, ya2 = x2 - 10 * math.cos(a) + off * math.sin(a), y2 - 10 * math.sin(a) - off * math.cos(a)
    xb2, yb2 = x1 + 12 * math.cos(a) + off * math.sin(a), y1 + 12 * math.sin(a) - off * math.cos(a)
    s.append(line(xa2, ya2, xb2, yb2, ACC, 1.4, 0.9, "4 3")); s.append(head(xa2, ya2, xb2, yb2, ACC))
YN3 = Y2 + 290
for i, t in enumerate(("● all three pairs bi-couple, me 1 with me 1, Exhibit ONE's two names across",
                       "● me 1, grey with an accent edge, the opening's one −")):
    over.append(word(MX, YN3 + 18 * i, 430, t, size=11.5, h=16, color=GREY))

# ================= 4 · all 35 threes =================
TR = 1004
over.append(word(TR, 196 + 168, 506, f"4 · all {len(TABLE)} threes of odd newborns 3 to 19 in a round", weight=600, size=12.5))
Y4 = 196 + 168
over.append(word(TR, Y4 + 18, 506, "one − at me 1 apiece · the two from twice the smallest and the largest, less 1", size=11.5, color=GREY))
for t, x, w in (("three", TR, 110), ("the two from", TR + 116, 90), ("its nows", TR + 212, 54), ("the outer two's", TR + 268, 120)):
    over.append(word(x, Y4 + 38, w, t, size=11, h=14, color=GREY, extra="font-weight: 600;"))
s.append(line(TR, Y4 + 48, 1510, Y4 + 48, INK, 1, 0.5))
show = [(3, 5, 7), (3, 5, 11), (3, 7, 11), (5, 7, 11), (3, 5, 13), (3, 7, 13), (5, 7, 13), (7, 11, 13), (3, 13, 19), (13, 17, 19)]
for i, tri in enumerate(show):
    y = Y4 + 60 + 19 * i
    m, at = TABLE[tri]
    if i % 2 == 0:
        s.append(box(TR - 4, y - 9, 510, 19, PALE, PALE, 0, 0))
    over.append(word(TR, y, 110, f"{tri[0]}, {tri[1]} and {tri[2]}", "left", 600 if tri == (3, 5, 7) else 500, 11.5, 15, ACC if tri == (3, 5, 7) else INK, NUM))
    over.append(word(TR + 116, y, 90, f"moment {m}", "left", 600, 11.5, 15, ACC, NUM))
    for j, v in enumerate(at):
        s.append(box(TR + 212 + 16 * j, y - 7, 14, 14, MINUS if v < 0 else "#ffffff", INK, 0.8, 0.45))
    over.append(word(TR + 266, y, 240, f"{tri[0]} and {tri[2]}: {2 * (tri[0] + tri[2]) - 1}", "left", 400, 11, 14, GREY, NUM))
YM = Y4 + 60 + 19 * len(show) + 6
together = [m for (nums, (m, tg)) in MORE.items() if tg]
between = [m for (nums, (m, tg)) in MORE.items() if not tg]
over.append(word(TR, YM, 506, "rounds of four, five and seven: the smallest and the largest bi-coupled,", size=11.5, h=15, color=GREY))
over.append(word(TR, YM + 17, 506, f"the two at their moment, {', '.join(str(x) for x in together)}; with others between, two on: {', '.join(str(x) for x in between)}",
                 size=11.5, h=15, color=GREY))

over.append(word(TR, YM + 52, 506, "found, and what this drawing leaves", weight=600, size=15))
found = ((f"from all {len(GRID)} locations, the two", "the 3, the 5 and the 7 bi-coupling in a round come to the two from all",
          "locations of their other-than mes, all three inverting a moment"),
         ("the spacings between set the moment", f"at {own['count']:,} locations of {own['threes']} threes: on the line of one spacing",
          "odd and the latest; off it even, the least spacing and the largest"),
         ("the outer two's moment", "at all 35 threes to 19, one − at me 1 apiece, the two at twice",
          "the smallest and the largest, less 1: the middle universe between them"),
         (f"drawn in none of the {own['boards']} ahead", "the words of the set's artboards ahead of this one draw three",
          "prime universes bi-coupling in a round in none"))
for i, (hd, l1, l2) in enumerate(found):
    y = YM + 78 + 50 * i
    s.append(f'<circle cx="{TR + 5}" cy="{y}" r="4.5" fill="none" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(TR + 16, y, 490, hd, size=12.3, weight=600, h=16))
    over.append(word(TR + 16, y + 16, 490, l1, size=11, h=14, color=GREY))
    over.append(word(TR + 16, y + 30, 490, l2, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">Three Zeros Emanating Prime Universes, Bi-Coupling in a Round</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Resolved by Exhibit ONE\'s Own Code: the 3, the 5 and the 7, the Two From All {len(GRID)} Locations, the Moment by the Spacings Between</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "Exhibit ONE's code resolves the 3, the 5 and the 7, three zeros emanating prime universes, me 1 of the three across by 10 and by 6, in a round.<br>"
           "Alone their nows, between their priors and nexts, co-sequence a quarter of a round a moment, all three in phase.<br>"
           f"Bi-coupling in a round, from all {len(GRID)} locations of their other-than mes they come to the two, at a moment the spacings between set.<br>"
           f"At one spacing for all three a line, odd and the latest, from twice the 3 and the 7 less 1; at all 35 threes to 19, the middle universe between the outer two.</div>")
ARIA = ("Four parts and a list. Five small grids of three by seven cells with moment numbers, an accent diagonal across three of them, warm and cool cells. "
        "Two strips of three rows of plus and minus cells over twenty-eight moments, the second tinted from moment nineteen. Three circles of mes in a "
        "triangle with solid and dashed arrows between their accent mes. A table of ten threes with three small cells each.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("Three Zeros Emanating Prime Universes, Bi-Coupling in a Round", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft79.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft79_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft79_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
