"""v411illustrating · the maker of the 81st drawing: The 0 to 128 Spiral Squeezing, Any Two Natural Numbers, the Betweens Spiralled.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft81.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft81_preview.html A_VIEW.png

The 0 to 128 spiral squeezing: Exhibit ONE's 1 to 17 with 0 on 1 and 128 on 17, its eight 1 to 17s inward; two natural
numbers with 0 on the one and 128 on the other, their betweens; the band between 23 and 105. Any two natural numbers 1
to 12 bi-coupling, their vertices as a triangle; the 3 and the 7's surface crossing map; and the 3, the 5 and the 7 at
their vertex's spacings, a row a moment, the alternation spiralled from the bi-coupling mes. Its check,
`check_the_0_to_128_spiral_squeezing_any_two_natural_numbers_the_betweens_spiralled.py`, is opened here and executes
Exhibit ONE's code from its living file; no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its four parts; the squeezing as three lines, 0 to 128; a warm band between 23 and
105; the vertices as a triangle, an accent at 23; the crossings as a map, a warm cell the 3's crossing alone, a cool cell
the 7's, an accent cell both together; the moments as rows, dark − and pale +, the alternation in the accent.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_81", os.path.join(HERE, "check_the_0_to_128_spiral_squeezing_any_two_natural_numbers_the_betweens_spiralled.py"))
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
SQ, TRI, MAP, ROWS = own["squeeze"], own["tri"], own["map"], own["rows"]
ALL, BAND = k.ALL, k.BAND
PAIRS, LOCS = own["pairs"], own["locations"]
CROSS, TWO, WHOLE, TOG = ROWS["crossing"], ROWS["two"], ROWS["whole"], ROWS["together"]


def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')


def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35, dash="", fop=1):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    f = f' fill-opacity="{fop}"' if fop != 1 else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"{f} stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"{d}></rect>'


def line(x1, y1, x2, y2, color=INK, sw=1, op=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" fill="none"{d}></path>'


def dot(x, y, r, fill, stroke, sw=1.6):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"></circle>'


# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "81 · Exhibit ONE's code, the 0 to 128 spiral squeezing · its prior: the universe of 128, the 105 locations and the "
                 "vertex 23, the 80th · its next: the surface crossing map in rounds of four and more, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("0 on one natural number, 128 on the other: Exhibit ONE's 1 to 17, squeezed.",
                       f"Any two, 1 to 12, from all {LOCS:,} locations: the two, an alternation spiralled.",
                       "Its moment: the crossing, 1, and twice the most mes yet to alternate.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 62, 550, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner's saying · 0 on one, 128 on the other; between 23 and 105",
                       "a partner's saying · the 0 to 128 spiral squeezing, the rigorizor of 1 to 17",
                       "Exhibit ONE · the next scale inward, eight 1 to 17s: n is 8n − 7",
                       "the 77th and the 79th · the moment of the two by the spacings between")):
    over.append(word(960, 82 + 16.6 * i, 550, t, size=11.8, h=16, color=GREY))

# ================= 1 · the 0 to 128 spiral squeezing =================
over.append(word(60, 196, 1400, "1 · the 0 to 128 spiral squeezing: 0 on one, 128 on the other", weight=600, size=15))
over.append(word(60, 218, 1400, "Exhibit ONE's 1 to 17, eight 1 to 17s inward · two natural numbers and their betweens · a warm band between 23 and 105, "
                 "a partner's prime interest universe", size=12, color=GREY))
X0, X1 = 250, 1410
SC = (X1 - X0) / ALL
xa = lambda v: X0 + SC * v
YA, YB, YC, YX = 284, 336, 382, 412
s.append(box(xa(BAND[0]), 246, xa(BAND[1]) - xa(BAND[0]), YX - 246, WARM, ACC, 0, 0, fop=0.9))
for v in BAND:
    s.append(line(xa(v), 246, xa(v), YX, ACC, 1.4, 0.9, "5 4"))
    over.append(word(xa(v), 238, 40, str(v), "center", 700, 12, 14, ACC, NUM))
over.append(word((xa(BAND[0]) + xa(BAND[1])) / 2, 238, 520, "between 23 and 105: a partner's prime interest universe", "center", 600, 11.5, 14, ACC))
# row A · Exhibit ONE's 1 to 17, 0 on 1 and 128 on 17, its eight 1 to 17s inward
over.append(word(60, YA - 8, 180, "Exhibit ONE's 1 to 17", "left", 600, 12.5, 16, INK))
over.append(word(60, YA + 9, 180, "0 on 1, 128 on 17", "left", 400, 11, 14, GREY))
s.append(line(X0, YA, X1, YA, INK, 1.6))
for n, v in SQ["names"].items():
    s.append(line(xa(v), YA - 5, xa(v), YA + 5, INK, 1.2))
    over.append(word(xa(v), YA - 15, 30, str(n), "center", 700 if n in (1, 9, 17) else 500, 11, 13, INK, NUM))
for a, b, n9 in SQ["inward"]:
    x1_, x2_ = xa(a), xa(b)
    s.append(f'<path d="M{x1_:.1f},{YA + 2:.1f} Q{(x1_ + x2_) / 2:.1f},{YA + 26:.1f} {x2_:.1f},{YA + 2:.1f}" stroke="{GREY}" stroke-width="1.1" fill="none"></path>')
    s.append(dot(xa(n9), YA + 14, 2.6, GREY, GREY, 0.8))
over.append(word(X1 + 6, YA + 14, 100, "eight inward", "left", 500, 10, 12, GREY))
# rows B and C · two natural numbers, 0 on the one and 128 on the other
for y, (lo, hi) in ((YB, (3, 7)), (YC, (2, 9))):
    pos = own["squeezed"][(lo, hi)]
    over.append(word(60, y - 8, 180, f"the {lo} and the {hi}", "left", 600, 12.5, 16, INK))
    over.append(word(60, y + 9, 180, f"0 on {lo}, 128 on {hi}", "left", 400, 11, 14, GREY))
    s.append(line(X0, y, X1, y, INK, 1.2, 0.7))
    for b, v in pos.items():
        end = b in (lo, hi)
        s.append(dot(xa(v), y, 10.5 if end else 9, ACC if end else "#ffffff", ACC, 1.6))
        over.append(word(xa(v), y, 24, str(b), "center", 700, 11.5, 14, "#ffffff" if end else INK, NUM))
s.append(line(X0, YX, X1, YX, GREY, 1))
for v in (0, 16, 32, 48, 64, 80, 96, 112, 128):
    s.append(line(xa(v), YX - 4, xa(v), YX + 4, GREY, 1))
    over.append(word(xa(v), YX + 14, 40, str(v), "center", 600 if v in (0, 64, 128) else 400, 11, 13, GREY, NUM))
YN1 = YX + 38
band = SQ["band"]
for i, t in enumerate((f"● Exhibit ONE's 1 to 17: with 0 on 1, n at 8n − 8; eight 1 to 17s inward, their 9s at its even names, their 17s at its odd; "
                       f"between 23 and 105, its {band[0]} to {band[-1]}",
                       f"● the 3 and the 7: the {', the '.join(str(b) for b in own['with23'][(3, 7)][:-1])} and the {own['with23'][(3, 7)][-1]} at 32, 64 "
                       f"and 96, the vertex 23 at all three · the 2 and the 9: the 3 to the 8, the vertex 23 at all six")):
    over.append(word(60, YN1 + 18 * i, 1440, t, size=11.5, h=16, color=GREY))

# ================= 2 · any two natural numbers: their vertices =================
Y2 = YN1 + 52
over.append(word(60, Y2, 430, "2 · any two natural numbers: the two", weight=600, size=15))
over.append(word(60, Y2 + 22, 430, f"1 to 12, all {PAIRS} pairs, from all {LOCS:,} locations · a cell the vertex", size=12, color=GREY))
GX, GY, CW, CH = 92, Y2 + 62, 35, 21
for hi in range(2, 13):
    over.append(word(GX + CW * (hi - 2) + (CW - 2) / 2, GY - 11, CW, str(hi), "center", 600, 10.5, 12, GREY, NUM))
for lo in range(1, 12):
    over.append(word(GX - 8, GY + CH * (lo - 1) + (CH - 2) / 2, 24, str(lo), "right", 600, 10.5, 12, GREY, NUM))
    for hi in range(lo + 1, 13):
        v, _ = TRI[(lo, hi)]
        hot = v == 23 and lo > 1
        x, y = GX + CW * (hi - 2), GY + CH * (lo - 1)
        s.append(box(x, y, CW - 2, CH - 2, ACC if hot else (COOL if lo == 1 else WARM), ACC if hot else INK, 1, 0.9 if hot else 0.15))
        over.append(word(x + (CW - 2) / 2, y + (CH - 2) / 2, CW, str(v), "center", 700 if hot else 500, 10.5, 13, "#ffffff" if hot else INK, NUM))
over.append(word(GX + CW * 11 + 4, GY - 11, 60, "larger", "left", 500, 10, 12, GREY))
over.append(word(GX - 8, GY + CH * 11 + 4, 40, "less", "right", 500, 10, 12, GREY))
YN2 = GY + CH * 11 + 24
for i, t in enumerate(("● from the 2: four times the less, twice the larger, less 3, at one",
                       "  location; the 77th's sayings at all 2,640 of their locations",
                       "● the 1, one me, no betweens of its own: a cool row",
                       "● 23 at the 2 and the 9, the 3 and the 7, the 4 and the 5")):
    over.append(word(60 + (12 if t.startswith("  ") else 0), YN2 + 18 * i, 430, t.strip(), size=11.5, h=16, color=GREY))

# ================= 3 · the surface crossing map of the 3 and the 7 =================
MX = 528
lo, hi = k.ENDS
over.append(word(MX, Y2, 440, f"3 · the surface crossing map: the {lo} and the {hi}", weight=600, size=15))
over.append(word(MX, Y2 + 22, 440, f"a cell a location, a row the {lo}'s spacing, a column the {hi}'s", size=12, color=GREY))
MGX, MGY, MW, MH = MX + 28, Y2 + 62, 54, 50
for t_ in range(hi):
    over.append(word(MGX + MW * t_ + (MW - 2) / 2, MGY - 11, MW, str(t_), "center", 600, 10.5, 12, GREY, NUM))
for a in range(lo):
    over.append(word(MGX - 8, MGY + MH * a + (MH - 2) / 2, 24, str(a), "right", 600, 10.5, 12, GREY, NUM))
    for t_ in range(hi):
        crossing, two, case, _ = MAP[(a, t_)]
        vx = case == "together" and two == max(v[1] for v in MAP.values())
        fill = ACC if vx else {"less": WARM, "larger": COOL, "together": TINT}[case]
        x, y = MGX + MW * t_, MGY + MH * a
        s.append(box(x, y, MW - 2, MH - 2, fill, ACC if case == "together" else INK, 1.2 if case == "together" else 1, 0.9 if case == "together" else 0.15))
        over.append(word(x + (MW - 2) / 2, y + 17, MW, str(crossing), "center", 700, 15, 18, "#ffffff" if vx else INK, NUM))
        over.append(word(x + (MW - 2) / 2, y + 36, MW, f"two {two}", "center", 500, 10, 12, "#ffffff" if vx else GREY, NUM))
YL = MGY + MH * lo + 18
legend = ((WARM, INK, f"the {lo}'s other-than me crossing the bi-coupling me alone: twice its spacing and 1"),
          (COOL, INK, f"the {hi}'s crossing alone: twice its spacing and 1"),
          (TINT, ACC, f"both together, in phase: the {lo}'s coming round, twice the spacing and {2 * lo}"))
for i, (f, st, t) in enumerate(legend):
    s.append(box(MX, YL + 20 * i - 6, 12, 12, f, st, 1, 0.6))
    over.append(word(MX + 20, YL + 20 * i, 420, t, size=11.5, h=16, color=GREY))
YE = YL + 70
over.append(word(MX, YE, 440, f"a cell's number the crossing; the two: the crossing, 1 and twice", weight=600, size=12, h=16))
over.append(word(MX, YE + 17, 440, f"the {hi}'s mes yet to alternate", weight=600, size=12, h=16))
for i, t in enumerate(("● the 77th's four sayings, one explaining, at all 2,717 locations",
                       "● the 79th's, other-than at 91 locations of threes: the between",
                       "  the larger less 1, spiralled last; the explaining at all")):
    over.append(word(MX + (12 if t.startswith("  ") else 0), YE + 42 + 18 * i, 440, t.strip(), size=11.5, h=16, color=GREY))

# ================= 4 · the betweens spiralled: the 3, the 5 and the 7, a row a moment =================
RX = 1004
over.append(word(RX, Y2, 506, "4 · the betweens spiralled: the 3, the 5 and the 7", weight=600, size=15))
over.append(word(RX, Y2 + 22, 506, "the spacings 2, 2 and 2 · a row a moment · dark −, pale + · the accent an alternation", size=12, color=GREY))
RGX, RGY, RW, RH, GAP = RX + 26, Y2 + 62, 11.5, 12.2, 8
nums = k.ROWS
starts, x = [], RGX
for n in nums:
    starts.append(x); x += RW * n + GAP
for u, n in enumerate(nums):
    over.append(word(starts[u] + RW * n / 2, RGY - 11, 40, f"the {n}", "center", 600, 10.5, 12, GREY))
for j, (row, alts) in enumerate(zip(ROWS["rows"], ROWS["alts"])):
    y = RGY + RH * j
    t = j + 1
    over.append(word(RGX - 6, y + RH / 2, 24, str(t), "right", 700 if t in (CROSS, TWO) else 400, 8.6, 11, ACC if t in (CROSS, TWO) else GREY, NUM))
    for u, n in enumerate(nums):
        for i in range(n):
            minus = row[u][i] < 0
            on = alts[u] > 1 and i < alts[u]
            fill = (ACC if minus else TINT) if on else (DARK if minus else PALE)
            s.append(box(starts[u] + RW * i, y, RW - 1.6, RH - 1.6, fill, INK, 0, 0))
AX = starts[-1] + RW * nums[-1] + 14
notes = ((TOG[0], TOG[-1], f"{TOG[0]} to {TOG[-1]} · crossing together, in phase", GREY),
         (CROSS, CROSS, f"{CROSS} · the 3's comes round: the crossing", ACC),
         (WHOLE[0], WHOLE[0], f"{WHOLE[0]} · the 3's mes all alternating", GREY),
         (WHOLE[1], WHOLE[1], f"{WHOLE[1]} · the 5's, the between, ahead of the 7", GREY),
         (WHOLE[2], WHOLE[2], f"{WHOLE[2]} · the 7's mes all alternating", GREY),
         (TWO, TWO, f"{TWO} · the two: {CROSS}, 1 and twice 6", ACC))
for a, b, t, col in notes:
    ya, yb = RGY + RH * (a - 1) + RH / 2, RGY + RH * (b - 1) + RH / 2
    if a != b:
        s.append(line(AX - 6, ya, AX - 6, yb, col, 1.2))
    s.append(line(AX - 10, (ya + yb) / 2, AX + 2, (ya + yb) / 2, col, 1.2))
    over.append(word(AX + 6, (ya + yb) / 2, 1510 - AX - 6, t, "left", 600 if col == ACC else 500, 11, 14, col))
YN4 = RGY + RH * len(ROWS["rows"]) + 16
over.append(word(RX, YN4, 506, "● the 5, a between, spiralled in the bi-coupling of the 3 and the 7", size=11.5, h=16, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">The 0 to 128 Spiral Squeezing: Any Two Natural Numbers, the Betweens Spiralled</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Resolved by Exhibit ONE\'s Own Code: 0 on One, 128 on the Other; the Surface Crossing Map, the Two Spiralled</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "Exhibit ONE's living file squeezes its 1 to 17 as a universe: the next scale inward, eight 1 to 17s, with 0 on 1 and 128 on 17.<br>"
           "Any two natural numbers bi-coupling come to the two from all locations: an alternation spiralled from the bi-coupling mes, one me per two moments.<br>"
           "Its moment is the crossing, the earliest moment the bi-coupling mes are other-than one another, 1 and twice the most mes yet to alternate.<br>"
           "Two ends and a between: the between spiralled ahead of the larger end, the two ends' own vertex at all betweens; the 3 and the 7's, 23.</div>")
ARIA = ("Four parts. Three number lines from 0 to 128 with a warm band from 23 to 105 and circles at natural numbers. A triangle of numbers, three of "
        "them in the accent. A three by seven grid of crossings. Twenty-four rows of cells, an accent alternation growing from the left.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("The 0 to 128 Spiral Squeezing: Any Two Natural Numbers, the Betweens Spiralled", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft81.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft81_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft81_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
