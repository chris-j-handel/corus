"""v411illustrating · the maker of the 80th drawing: The Universe of 128, the 105 Locations and the Vertex 23.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft80.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft80_preview.html A_VIEW.png

The universe of 128: the 3, the 5 and the 7's 105 locations up from 0, and their moments of the two up from 128 the other
way, the vertex 23 at 105; the vertex's location, and the other way along; the vertex's bi-folding, 64 up and 128 less;
and all-parity spirals of 2 to 128 mes. Its check, `check_the_universe_of_128_the_105_locations_and_the_vertex_23.py`, is
opened here and executes Exhibit ONE's code from its living file; no drawing is made with an is-not, and its numbers
are the check's own.

Its placings, no execution says them: its four parts; the universe of 128 as a line; a warm band the 105 locations; a
bar a moment of the two, its height its number of locations, at 128 less the moment; an accent the vertex and the line's
odd moments; the bi-folding as four names at a square's corners.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_80", os.path.join(HERE, "check_the_universe_of_128_the_105_locations_and_the_vertex_23.py"))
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
COUNTS, V, LOC, CYC, ROUNDS, OTHERS = own["counts"], own["vertex"], own["locations"], own["cycle"], own["rounds"], own["others"]
ALL = 128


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


def arrow(x1, y1, x2, y2, color=INK, sw=1.6, pad=14):
    a = math.atan2(y2 - y1, x2 - x1)
    xa, ya, xb, yb = x1 + pad * math.cos(a), y1 + pad * math.sin(a), x2 - pad * math.cos(a), y2 - pad * math.sin(a)
    s.append(line(xa, ya, xb, yb, color, sw)); s.append(head(xa, ya, xb, yb, color))


# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "80 · Exhibit ONE's code, the universe of 128 · its prior: three zeros emanating prime universes in a round, the 79th · "
                 "its next: the universe of 128 bi-folded, all its names, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate((f"128 is all-parity: the 3, the 5 and the 7's {LOC} locations, up from 0.",
                       f"Their moments of the two, up from 128 the other way: the vertex {V}, at 128 less {LOC}.",
                       f"Two folds alternating, 64 up and 128 less: {', '.join(str(x) for x in CYC[:3])} and {CYC[3]}, one bi-folding.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 62, 550, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner's saying · 128 all-parity; 128 less the 105 locations, 23",
                       "Exhibit ONE · 1-9-8-16, 8 up and 17 less: a bi-folding at 16",
                       "the 79th · the 3, the 5 and the 7 in a round, the two from all 105",
                       "v410primes' asking · 3 by 5 by 7, 105")):
    over.append(word(960, 82 + 16.6 * i, 550, t, size=11.8, h=16, color=GREY))

# ================= 1 · the universe of 128 =================
over.append(word(60, 196, 1400, "1 · the universe of 128: up from 0, and up from 128 the other way", weight=600, size=15))
over.append(word(60, 218, 1400, f"a warm band the {LOC} locations of the 3, the 5 and the 7 · a bar a moment of the two, at 128 less the moment, "
                 "its height its locations", size=12, color=GREY))
X0, X1, LY = 110, 1410, 372
SC = (X1 - X0) / ALL
xa = lambda v: X0 + SC * v
s.append(line(X0, LY, X1, LY, INK, 1.6))
for v in (0, 16, 32, 48, 64, 80, 96, 105, 112, 128):
    s.append(line(xa(v), LY - 5, xa(v), LY + 5, INK, 1.2))
    over.append(word(xa(v), LY + 16, 40, str(v), "center", 600 if v in (0, 64, 105, 128) else 400, 11.5, 14, ACC if v == 105 else INK, NUM))
s.append(box(xa(0), LY - 34, xa(LOC) - xa(0), 26, WARM, ACC, 1, 0.5))
over.append(word(xa(0) + 10, LY - 21, 560, f"the {LOC} locations of the 3, the 5 and the 7, up from 0 →", "left", 600, 12, 16, INK))
HMAX = max(COUNTS.values())
for m, n in COUNTS.items():
    x = xa(ALL - m)
    hgt = 104 * n / HMAX
    odd = m % 2 == 1
    s.append(box(x - 4, LY - 40 - hgt, 8, hgt, ACC if odd else GREY, ACC if odd else GREY, 0.5, 0.8))
    over.append(word(x, LY - 48 - hgt, 30, str(n), "center", 600, 9.5, 12, ACC if odd else GREY, NUM))
    over.append(word(x, LY + (46 if odd else 32), 24, str(m), "center", 600 if m == V else 400, 10, 12, ACC if odd else GREY, NUM))
over.append(word(xa(ALL), LY + 62, 420, "the moments of the two, 10 to 23, up from 128 the other way ←", "right", 600, 11, 14, GREY))
s.append(line(xa(LOC), LY - 150, xa(LOC), LY + 6, ACC, 1.6, 0.9, "5 4"))
over.append(word(xa(LOC) - 8, LY - 142, 360, f"{V}, the vertex: 128 less {V} is {LOC}", "right", 700, 13, 16, ACC))
over.append(word(xa(LOC) - 8, LY - 122, 360, f"the two ways at {LOC} →", "right", 600, 11.5, 15, ACC))
YN1 = LY + 86
for i, t in enumerate((f"● the moments of the two at the {LOC} locations: " + ", ".join(f"{m} at {n}" for m, n in COUNTS.items()),
                       f"● the latest, {V}, at one location, the line of one spacing's: up from 128 the other way it is at {LOC}, the locations' own number")):
    over.append(word(60, YN1 + 18 * i, 1400, t, size=11.5, h=16, color=GREY))

# ================= 2 · the vertex's location, and the other way =================
Y2 = YN1 + 44
over.append(word(60, Y2, 470, "2 · the vertex: one location of the 105", weight=600, size=15))
over.append(word(60, Y2 + 22, 470, "the 5's spacing 2, a row the 3's, a column the 7's: the 79th's panel", size=12, color=GREY))
GX, GY, CW, CH = 110, Y2 + 52, 46, 34
grid = own["grid"]
for a in range(3):
    over.append(word(GX - 10, GY + CH * a + CH / 2, 24, str(a), "right", 600, 11, 14, GREY, NUM))
    for t_ in range(7):
        m = grid[(a, 2, t_)]
        vx = (a, 2, t_) == tuple(own["at"])
        s.append(box(GX + CW * t_, GY + CH * a, CW - 2, CH - 2, ACC if vx else (COOL if t_ <= min(a, 2) else WARM), ACC if vx else INK, 1, 0.9 if vx else 0.18))
        over.append(word(GX + CW * t_ + (CW - 2) / 2, GY + CH * a + (CH - 2) / 2, CW, str(m), "center", 700 if vx else 500, 13, 16, "#ffffff" if vx else INK, NUM))
for t_ in range(7):
    over.append(word(GX + CW * t_ + (CW - 2) / 2, GY - 10, CW, str(t_), "center", 500, 9.5, 12, GREY, NUM))
YN2 = GY + 3 * CH + 18
mes, mo = own["mes"], own["other_way"]["vertex_mes"]
for i, t in enumerate((f"● the vertex's other-than mes: the 3's me {mes[0]}, the 5's me {mes[1]}, the 7's me {mes[2]}",
                       f"● the other way, me i to me i less 1 by 9: at all 105 the two, its moments",
                       f"  by the mes along from me 1 to its other-than me; the vertex at me {mo[0]} of all three",
                       "● the second other-than, this drawing's own concept: the round the other way")):
    over.append(word(60, YN2 + 18 * i, 470, t, size=11.5, h=16, color=GREY))

# ================= 3 · the vertex's bi-folding =================
MX = 560
over.append(word(MX, Y2, 430, "3 · the vertex's bi-folding in the universe of 128", weight=600, size=15))
over.append(word(MX, Y2 + 22, 430, "two folds alternating, 64 up and 128 less, a cycle of four", size=12, color=GREY))
SQ = {0: (640, Y2 + 82), 1: (850, Y2 + 82), 2: (850, Y2 + 222), 3: (640, Y2 + 222)}
for j in range(4):
    x, y = SQ[j]
    s.append(f'<circle cx="{x}" cy="{y}" r="24" fill="{ACC if CYC[j] in (V, LOC) else "#ffffff"}" stroke="{ACC}" stroke-width="1.8"></circle>')
    over.append(word(x, y, 48, str(CYC[j]), "center", 700, 16, 20, "#ffffff" if CYC[j] in (V, LOC) else INK, NUM))
for j in range(4):
    (x1, y1), (x2, y2) = SQ[j], SQ[(j + 1) % 4]
    arrow(x1, y1, x2, y2, ACC, 1.8, 28)
    lab = "64 up" if j % 2 == 0 else "128 less"
    mx_, my_ = (x1 + x2) / 2, (y1 + y2) / 2
    dx = 0 if x1 == x2 else 0
    over.append(word(mx_ + (36 if x1 == x2 and x1 > 700 else (-36 if x1 == x2 else 0)), my_ + (0 if x1 == x2 else (-14 if y1 < Y2 + 150 else 14)),
                     80, lab, "center", 600, 11, 14, GREY))
EX, EY = 952, Y2 + 82
over.append(word(EX, EY - 34, 80, "at 16", "center", 600, 11, 14, GREY))
for j, (nm, dy) in enumerate(((1, 0), (9, 30), (8, 60), (16, 90))):
    over.append(word(EX, EY + dy, 80, f"{nm}" + (" ↓ 8 up" if j == 0 else (" ↓ 17 less" if j == 1 else (" ↓ 8 up" if j == 2 else " ↑ 17 less"))), "center",
                     600 if j in (0, 3) else 400, 11, 14, INK, NUM))
YN3 = Y2 + 270
for i, t in enumerate((f"● {V} and {LOC} podal, 128 less; {CYC[1]} and {CYC[2]} podal", "● Exhibit ONE's 1-9-8-16 at 16, 8 up and 17 less")):
    over.append(word(MX, YN3 + 18 * i, 430, t, size=11.5, h=16, color=GREY))

# ================= 4 · all-parity, and other threes =================
TR = 1004
over.append(word(TR, Y2, 506, "4 · all-parity: spirals of 2 to 128 mes", weight=600, size=15))
over.append(word(TR, Y2 + 22, 506, "one − at me 1 · their opening's all-parity at all moments", size=12, color=GREY))
for t_, x, w in (("mes", TR, 60), ("its round", TR + 70, 80), ("its all-parity", TR + 160, 200)):
    over.append(word(x, Y2 + 44, w, t_, size=11, h=14, color=GREY, extra="font-weight: 600;"))
s.append(line(TR, Y2 + 54, 1510, Y2 + 54, INK, 1, 0.5))
for i, (n, r) in enumerate(ROUNDS.items()):
    y = Y2 + 66 + 18 * i
    if i % 2 == 0:
        s.append(box(TR - 4, y - 9, 510, 18, PALE, PALE, 0, 0))
    over.append(word(TR, y, 60, str(n), "left", 600, 11.5, 15, ACC if n == 128 else INK, NUM))
    over.append(word(TR + 70, y, 80, str(r), "left", 400, 11.5, 15, INK, NUM))
    over.append(word(TR + 160, y, 300, "−, given", "left", 400, 11.5, 15, INK))
YO = Y2 + 66 + 18 * len(ROUNDS) + 14
over.append(word(TR, YO, 506, "other threes: the next all-parity less the locations, other-than the vertex", size=11.5, h=15, weight=600))
for i, ((a, b, d), (L, lt, nx, g)) in enumerate(OTHERS.items()):
    over.append(word(TR, YO + 20 + 17 * i, 506, f"the {a}, the {b} and the {d}: {L} locations, its vertex {lt}; {nx} less {L}, {g}", size=11.5, h=15, color=GREY))

# ================= found =================
YF = YN2 + 18 * 4 + 12
over.append(word(60, YF, 470, "found, and what this drawing leaves", weight=600, size=15))
found = ((f"{LOC} and {V} are 128", f"its {LOC} locations and its vertex {V}, the latest moment of the two,",
          "at one location: podal in the universe of 128"),
         ("the other way along, at all 105", "me i to me i less 1: the two from all 105, a moment by its spacings",
          f"the other way; the vertex at me {mo[0]} of all three"),
         (f"drawn in none of the {own['boards']} ahead", "the words of the set's artboards ahead of this one draw",
          "the universe of 128 and the vertex in none"))
for i, (hd, l1, l2) in enumerate(found):
    y = YF + 24 + 46 * i
    s.append(f'<circle cx="{65}" cy="{y}" r="4.5" fill="none" stroke="{INK}" stroke-width="1.6"></circle>')
    over.append(word(76, y, 450, hd, size=12.3, weight=600, h=16))
    over.append(word(76, y + 16, 450, l1, size=11, h=14, color=GREY))
    over.append(word(76, y + 30, 450, l2, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">The Universe of 128: the {LOC} Locations and the Vertex {V}</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Resolved by Exhibit ONE\'s Own Code: Up From 0, Up From 128 the Other Way, the Two Ways at {LOC}; One Bi-Folding of Four</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           f"Exhibit ONE's code resolves the 3, the 5 and the 7 bi-coupling in a round: from all {LOC} locations of their other-than mes, the two.<br>"
           f"In the universe of 128 the {LOC} locations are up from 0, and the moments of the two up from 128 the other way, a moment at 128 less it.<br>"
           f"The latest moment, {V}, at one location, is at {LOC}: 128 less {LOC} is {V}, the vertex; the other way along, the vertex at me {mo[0]} of all three.<br>"
           f"Two folds alternating, 64 up and 128 less, bi-fold {CYC[0]}, {CYC[1]}, {CYC[2]} and {CYC[3]}, as Exhibit ONE's 1, 9, 8 and 16 at 16; 128 is all-parity.</div>")
ARIA = ("Four parts and a list. A number line from 0 to 128 with a warm band from 0 to 105 and bars of moments from 105 to 118, an accent dashed mark at "
        "105. A three by seven grid with one accent cell. Four numbers at a square's corners joined by arrows. A table of seven spirals and four threes.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page(f"The Universe of 128: the {LOC} Locations and the Vertex {V}", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft80.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft80_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft80_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
