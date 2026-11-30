"""v411illustrating · the maker of the 84th drawing: A Spiral of Me-Nows, a Me One Odd and One Even Universe, Squeezed Inward.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft84.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft84_preview.html A_VIEW.png

The squeeze: five pairs joined round, a pair the 3 and the 2 bi-coupled; five pairs' me-nows a row a moment by a lone
spiral of 5 single mes and by five pairs of the 3 and the 5; the moments of the two at all pairs of numbers and 2 to 9
pairs. Its check, `check_a_spiral_of_me_nows_a_me_one_odd_and_one_even_universe_squeezed_inward.py`, is opened here and
executes Exhibit ONE's code from its living file; no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its three parts and a list; the pairs joined round as a figure; a circle a me-now, dark
−, white +, the accent at the two; dark − and pale + cells a lone spiral's mes; the table's accent cells one odd and one
even, grey two odd or two even.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_84", os.path.join(HERE, "check_a_spiral_of_me_nows_a_me_one_odd_and_one_even_universe_squeezed_inward.py"))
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
ROWS, TABLE, SAME, LONE_R = own["rows"], own["table"], own["same_table"], own["lone_rounds"]
M, M2 = ROWS["two"], ROWS["control_two"]


def word(x, cy, w, t, align="left", weight=400, size=14, h=20, color=INK, extra=""):
    left = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (f'<div style="position: absolute; left: {left:.0f}px; top: {cy - h / 2:.0f}px; width: {w}px; height: {h}px; line-height: {h}px; '
            f'text-align: {align}; {SANS}; font-weight: {weight}; font-size: {size}px; color: {color}; white-space: nowrap; overflow: hidden; {extra}">{t}</div>')


def box(x, y, w, h, fill, stroke=INK, sw=1, op=0.35):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-opacity="{op}" stroke-width="{sw}"></rect>'


def line(x1, y1, x2, y2, color=INK, sw=1, op=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" fill="none"{d}></path>'


def dot(x, y, r, fill, stroke, sw=1.3):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"></circle>'


def head(x1, y1, x2, y2, color=INK, size=6.5):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a) + size * 0.6 * math.sin(a), y2 - size * math.sin(a) - size * 0.6 * math.cos(a))
    p2 = (x2 - size * math.cos(a) - size * 0.6 * math.sin(a), y2 - size * math.sin(a) + size * 0.6 * math.cos(a))
    return f'<path d="M{x2:.1f},{y2:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} Z" fill="{color}"></path>'


def notes(x, y0, w, items, gap=18):
    for i, t in enumerate(items):
        over.append(word(x + (12 if t.startswith("  ") else 0), y0 + gap * i, w, t.strip(), size=11.5, h=16, color=GREY))


# ================= its head =================
over.append(word(60, 34, 1420, "84 · Exhibit ONE's code, the squeeze · its prior: a me-now, a universal set of two other-than-the-other all-parities, "
                 "the 83rd · its next: a spiral of spirals of me-nows, squeezed twice, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("Squeezed inward, a me is a pair: one odd and one even universe bi-coupled.",
                       "A spiral of such pairs comes to the two by itself, all its me-nows inverting.",
                       "Pairs of two odd or two even stay given: no spiral of me-nows.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 62, 550, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner's saying · a me-now, a universal set of two other-than-the-other all-parities",
                       "a partner's saying · the 0 to 128 spiral squeezing, the rigorizor of 1 to 17",
                       "a partner's saying · one odd and one even, the bi-coupling living conditions",
                       "the 83rd · at one odd and one even, the pair's all-parity a me-now at the two")):
    over.append(word(960, 82 + 16.6 * i, 550, t, size=11.8, h=16, color=GREY))

# ================= 1 · the squeeze: five pairs joined round =================
Y1 = 196
over.append(word(60, Y1, 500, "1 · the squeeze: a me, one odd and one even universe", weight=600, size=15))
over.append(word(60, Y1 + 22, 500, "five pairs, the 3 inward and the 2 outward · pair to pair at the odd's me 1", size=12, color=GREY))
CX, CY, R = 300, Y1 + 192, 95
pos = []
for j in range(5):
    a = -math.pi / 2 + 2 * math.pi * j / 5
    pos.append((CX + R * math.cos(a), CY + R * math.sin(a), a))
for j, (x, y, a) in enumerate(pos):
    ox, oy = x - 16 * math.cos(a), y - 16 * math.sin(a)          # the odd universe, inward
    ex, ey = x + 20 * math.cos(a), y + 20 * math.sin(a)          # the even universe, outward
    s.append(dot(ox, oy, 15, "none", GREY, 1))
    s.append(dot(ex, ey, 10, "none", GREY, 1))
    for i in range(3):
        b = a + math.pi + 2 * math.pi * i / 3
        s.append(dot(ox + 15 * math.cos(b), oy + 15 * math.sin(b), 3.6, DARK if (j == 0 and i == 0) else "#ffffff", INK, 1.1))
    for i in range(2):
        b = a + math.pi + math.pi * i
        s.append(dot(ex + 10 * math.cos(b), ey + 10 * math.sin(b), 3.2, "#ffffff", INK, 1.1))
    s.append(line(ox + 15 * math.cos(a), oy + 15 * math.sin(a), ex - 10 * math.cos(a), ey - 10 * math.sin(a), ACC, 2))
    over.append(word(x + 56 * math.cos(a), y + 56 * math.sin(a), 60, f"pair {j + 1}", "center", 600, 10.5, 13, INK))
for j in range(5):
    (x1, y1, a1), (x2, y2, a2) = pos[j], pos[(j + 1) % 5]
    p1 = (x1 - 31 * math.cos(a1), y1 - 31 * math.sin(a1))
    p2 = (x2 - 31 * math.cos(a2), y2 - 31 * math.sin(a2))
    mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    cx_, cy_ = CX + (mx - CX) * 0.55, CY + (my - CY) * 0.55
    s.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} Q{cx_:.1f},{cy_:.1f} {p2[0]:.1f},{p2[1]:.1f}" stroke="{GREY}" stroke-width="1.3" fill="none"></path>')
    s.append(head(cx_, cy_, p2[0], p2[1], GREY))
notes(60, Y1 + 338, 500, ("● a pair: the 3 and the 2 bi-coupled me 1 with me 1, the accent; its me-now",
                          "  its all-parity, the 3's and the 2's together · one − at pair 1's me 1, dark"))

# ================= 2 · five pairs, a row a moment =================
X2 = 600
over.append(word(X2, Y1, 910, "2 · a row a moment: five pairs of the 3 and the 2, a lone spiral of 5 mes, five pairs of the 3 and the 5", weight=600, size=15))
over.append(word(X2, Y1 + 22, 910, "a circle a pair's me-now, its all-parity · dark −, white +, the accent the pairs alternating at the two · a cell a lone me", size=12, color=GREY))
RGY, RH = Y1 + 66, 12.6
COLS = (("the 3 and the 2: five pairs", X2 + 40, ROWS["pairs"], M, True), ("a lone spiral of 5 mes", X2 + 260, ROWS["lone"], None, False),
        ("the 3 and the 5: five pairs", X2 + 470, ROWS["control"], M2, True))
NR = 20
for lab, x0, rows, two, circles in COLS:
    over.append(word(x0 + 40, RGY - 14, 200, lab, "center", 600, 11, 14, ACC if lab.startswith("the 3 and the 2") else INK))
    for t in range(NR):
        y = RGY + RH * t
        if x0 == X2 + 40:
            over.append(word(x0 - 8, y + RH / 2 - 1, 24, str(t + 1), "right", 700 if t + 1 == M else 400, 8.6, 11, ACC if t + 1 == M else GREY, NUM))
        row = rows[t] if t < len(rows) else rows[-1]
        for j, v in enumerate(row):
            if circles:
                hot = lab.startswith("the 3 and the 2") and t + 1 >= two
                s.append(dot(x0 + 9 + 17 * j, y + RH / 2 - 1, 5.2, (ACC if hot else INK) if v < 0 else "#ffffff", ACC if hot else INK, 1.1))
            else:
                s.append(box(x0 + 1 + 17 * j, y, 15, RH - 1.8, DARK if v < 0 else PALE, INK, 0, 0))
    if two:
        yy = RGY + RH * (two - 1) - 1
        s.append(line(x0 - 2, yy, x0 + 86, yy, ACC if lab.startswith("the 3 and the 2") else GREY, 1.2, 0.9, "4 3"))
        over.append(word(x0 + 92, yy, 120, f"the two at {two}", "left", 600, 10.5, 13, ACC if lab.startswith("the 3 and the 2") else GREY))
notes(X2, RGY + RH * NR + 18, 910, (f"● five pairs of the 3 and the 2: the two at {M}, their me-nows alternating along all five and inverting at all moments",
                                    f"● the lone 5: its one me round it, a round of {LONE_R[5]}, at no moment the two · five pairs of the 3 and the 5: the two at {M2}, all given"))

# ================= 3 · the moments of the two at all spirals =================
Y3 = 586
over.append(word(60, Y3, 700, "3 · all spirals of pairs, the link at the odd's me 1: the moment of the two", weight=600, size=15))
over.append(word(60, Y3 + 22, 700, "a row a pair of numbers, a column 2 to 9 pairs · accent one odd and one even · grey two odd or two even, given", size=12, color=GREY))
TX, TY, CW, CH = 150, Y3 + 62, 50, 13.4
PAIRS = k.ODD_EVEN + k.SAME
for c_, n in enumerate(k.SIZES):
    over.append(word(TX + CW * c_ + CW / 2, TY - 11, CW, f"{n} pairs", "center", 600, 10, 12, GREY))
for r_, p in enumerate(PAIRS):
    y = TY + CH * r_
    oe = p in k.ODD_EVEN
    over.append(word(TX - 10, y + CH / 2 - 1, 90, f"the {p[0]} and the {p[1]}", "right", 600 if oe else 400, 10, 12, INK if oe else GREY))
    for c_, n in enumerate(k.SIZES):
        m = (TABLE if oe else SAME)[(p, "odd", n)]
        s.append(box(TX + CW * c_, y, CW - 3, CH - 1.6, TINT if oe else PALE, INK, 0, 0))
        over.append(word(TX + CW * c_ + (CW - 3) / 2, y + (CH - 1.6) / 2, CW, str(m), "center", 500, 9.6, 12, INK if oe else GREY, NUM))
notes(TX + CW * 8 + 14, TY + 8, 260, ("● one odd and one even: two",
                                       "  moments more a pair, the two",
                                       "  spiralled along the pairs one",
                                       "  pair per two moments, as",
                                       "  along mes one me per two",
                                       "", "● two odd or two even: the two",
                                       "  comes, its me-nows given"))

# ================= found =================
XF = 1040
over.append(word(XF, Y3, 470, "found, and what this drawing leaves", weight=600, size=15))
OP = own["openings"]
found = ((f"{len(k.ODD_EVEN) * 2 * len(k.SIZES)} spirals from one − at pair 1, alternating", f"from {OP[0]} other openings: all come to the two, all",
          f"me-nows inverting; alternating along all pairs at {OP[2]}"),
         (f"{len(k.SAME) * 2 * len(k.SIZES)} spirals of two odd or two even, given", "the two comes; all me-nows given at it: no",
          "spiral of me-nows, as a partner's living conditions say"),
         ("a lone spiral of mes, no two", f"rounds {', '.join(str(v) for v in LONE_R.values())}: its one me round it;",
          "squeezed, its mes pairs, the spiral comes to the two"),
         (f"drawn in none of the {own['boards']} ahead", "a spiral of me-nows, a spiral of pairs, in none;",
          "the 83rd's head said it as its next"))
for i, (hd, l1, l2) in enumerate(found):
    yy = Y3 + 42 + 62 * i
    s.append(dot(XF + 5, yy, 4.5, "none", INK, 1.6))
    over.append(word(XF + 16, yy, 470, hd, size=12.3, weight=600, h=16))
    over.append(word(XF + 16, yy + 17, 470, l1, size=11, h=14, color=GREY))
    over.append(word(XF + 16, yy + 32, 470, l2, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A Spiral of Me-Nows: a Me, One Odd and One Even Universe, Squeezed Inward</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Resolved by Exhibit ONE\'s Own Code: the Two Spiralled Along the Pairs as Along Mes; Two Odd or Two Even, None</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "Squeezed inward, a me of a spiral is a pair, one odd and one even universe bi-coupled, its me-now the pair's all-parity.<br>"
           "A spiral of such pairs comes to the two by itself, all its me-nows inverting; from one − at pair 1 they alternate along all pairs.<br>"
           "The two comes two moments later a pair more, spiralled along the pairs one pair per two moments, as along mes inward.<br>"
           "A lone spiral of single mes never comes to the two; pairs of two odd or two even come to it with their me-nows given.</div>")
ARIA = ("Three parts and a list. Five pairs of small circles joined round by grey arrows. Three blocks of twenty rows: circles, cells and circles, "
        "an accent dashed mark. A table of eighteen rows and eight columns of numbers.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("A Spiral of Me-Nows: a Me, One Odd and One Even Universe, Squeezed Inward", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft84.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft84_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft84_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
