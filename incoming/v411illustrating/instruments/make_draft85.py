"""v411illustrating · the maker of the 85th drawing: Co-Co-Tri and Tri-Co-Co, 7 to 11 the Bothbothing Between, in Right Spiral.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft85.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft85_preview.html A_VIEW.png

Exhibit ONE's 17 names on the 0 to 128 line, a prefix a name, the two triples and the between 7 to 11 marked; the
between in Exhibit ONE's code, four pairs of two numbers in a row, the me-now at the higher; the triples' pairs given;
and two in a row from 1 to 16, the me-now one up. Its check,
`check_co_co_tri_and_tri_co_co_seven_to_eleven_the_bothbothing_between.py`, is opened here and executes Exhibit ONE's
code from its living file; no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its four parts; a prefix as a chip, co cool, bi warm, tri the accent; a circle a
parity, dark −, white +, the accent at the two; the brackets of the triples and the between.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_85", os.path.join(HERE, "check_co_co_tri_and_tri_co_co_seven_to_eleven_the_bothbothing_between.py"))
k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)

if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(0)
OUT, WORK = sys.argv[1], sys.argv[2]; ROOT = sys.argv[3] if len(sys.argv) > 3 else "."
lines, own = k.checks(ROOT)
assert not [x for x, _ in lines if x == "is-not"], "the check is with an is-not: no drawing is made"
W, H = 1520, 1150
GREY, PALE, DARK, TINT, WARM, COOL = "#4a5160", "#eef0f5", "#5b6272", "#f6c9b0", "#fdeee5", "#dfe6f1"
SANS = "font-family: Inter, system-ui, sans-serif"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
FIRST, AT0, STRIPS, GIVEN, IN_A_ROW = own["first"], own["at0"], own["strips"], own["given"], own["in_a_row"]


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


def notes(x, y0, w, items, gap=18):
    for i, t in enumerate(items):
        over.append(word(x + (12 if t.startswith("  ") else 0), y0 + gap * i, w, t.strip(), size=11.5, h=16, color=GREY))


CHIP = {"co": (COOL, INK), "bi": (WARM, INK), "tri": (ACC, "#ffffff")}

# ================= its head =================
over.append(word(60, 34, 1420, "85 · Exhibit ONE's names and code, co-co-tri and tri-co-co · its prior: a spiral of me-nows, squeezed inward, the 84th · "
                 "its next: the between 7 to 11 as a spiral of me-nows, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("3, 5 and 7 are co, co, tri; from 15 down, 15, 13 and 11 are tri, co, co.",
                       "Between them, 7 to 11 is tri, bi, co, bi, co: odd and even, one and then the other.",
                       "Two numbers in a row bi-coupled: their me-now at the higher, one up, a right spiral.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 62, 550, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner's saying · 3 5 7 co-co-tri, 15 13 11 tri-co-co, 7-11 the bothbothing between",
                       "Exhibit ONE · a name's prefix of an eight, co bi co bi co bi tri bi",
                       "Exhibit ONE · a pair (x, y) to (y, −x) a moment: a right spiral",
                       "the 81st · Exhibit ONE's 1 to 17 on the 0 to 128 line, a name n at 8n − 8")):
    over.append(word(960, 82 + 16.6 * i, 550, t, size=11.8, h=16, color=GREY))

# ================= 1 · the names on the 0 to 128 line, a prefix a name =================
Y1 = 196
over.append(word(60, Y1, 1400, "1 · Exhibit ONE's 17 names on the 0 to 128 line, a prefix a name", weight=600, size=15))
over.append(word(60, Y1 + 22, 1400, "co me-parity, cool · bi other-parity, warm · tri all-parity, the accent · Exhibit ONE's own, its eight from 1 and again from 9",
                 size=12, color=GREY))
X0, X1, LY = 150, 1410, Y1 + 150
xa = lambda v: X0 + (X1 - X0) * v / 128
s.append(line(X0, LY, X1, LY, INK, 1.6))
for n in range(1, 18):
    x = xa(AT0[n])
    s.append(line(x, LY - 5, x, LY + 5, INK, 1.2))
    over.append(word(x, LY - 15, 30, str(n), "center", 700 if n in (3, 5, 7, 9, 11, 13, 15) else 500, 11.5, 14, INK, NUM))
    f, tc = CHIP[FIRST[n]]
    s.append(box(x - 17, LY + 12, 34, 20, f, ACC if FIRST[n] == "tri" else INK, 1, 0.9 if FIRST[n] == "tri" else 0.2, 4))
    over.append(word(x, LY + 22, 34, FIRST[n], "center", 700, 11, 14, tc))
    over.append(word(x, LY + 46, 40, str(AT0[n]), "center", 400, 9.5, 12, GREY, NUM))
# the triples above, and the between below
def bracket(a, b, y, label, color, up=True):
    xa_, xb_ = xa(AT0[a]), xa(AT0[b])
    d = 8 if up else -8
    s.append(line(xa_, y + d, xa_, y, color, 1.4)); s.append(line(xa_, y, xb_, y, color, 1.4)); s.append(line(xb_, y, xb_, y + d, color, 1.4))
    over.append(word((xa_ + xb_) / 2, y - 12 if up else y + 12, 520, label, "center", 600, 12, 15, color))
bracket(3, 7, LY - 44, "3, 5, 7: co, co, tri · up from 0 →", INK)
bracket(11, 15, LY - 44, "← 15, 13, 11: tri, co, co · up from 128 the other way", INK)
bracket(7, 11, LY + 66, "7 to 11: tri, bi, co, bi, co · the bothbothing between, about the 9 at 64", ACC, up=False)
notes(60, LY + 98, 1400, ("● the eight, co bi co bi co bi tri bi, from 1 to 8 and again from 9 to 16: 3, 5 and 7 and 11, 13 and 15 one pattern up, 8 on; "
                          "from 15 down, the other way, tri, co, co",))

# ================= 2 · the between in Exhibit ONE's code =================
Y2 = 520
over.append(word(60, Y2, 700, "2 · the between in Exhibit ONE's code: two in a row, the me-now one up", weight=600, size=15))
over.append(word(60, Y2 + 22, 700, "one − at me 1 apiece · a moment a circle, dark −, white + · the accent the pair's me-now at the two", size=12, color=GREY))
CX0, CS = 168, 12.8
y = Y2 + 54
for (lo, hi) in sorted(STRIPS):
    rows, m = STRIPS[(lo, hi)]
    over.append(word(60, y, 700, f"{lo} and {hi}, {FIRST[lo]} and {FIRST[hi]}: the me-now at the {hi} · the two at {m}", "left", 600, 11.5, 14, INK))
    xm = CX0 + CS * (m - 1) - CS / 2
    s.append(line(xm, y + 8, xm, y + 44, ACC, 1.2, 0.9, "4 3"))
    for r_, (lab, j) in enumerate((("the pair", 1), (f"the {hi}'s me 1", 3))):
        yy = y + 18 + 16 * r_
        over.append(word(60, yy, 100, lab, "left", 600 if r_ == 0 else 400, 10.5, 13, INK if r_ == 0 else GREY))
        for t, row in enumerate(rows):
            v = row[j]
            hot = row[0] >= m
            s.append(dot(CX0 + CS * t, yy, 4.6, (ACC if hot else INK) if v < 0 else "#ffffff", ACC if hot else INK, 1.0))
    y += 78

# ================= 3 · the triples in Exhibit ONE's code =================
X3 = 800
over.append(word(X3, Y2, 710, "3 · the triples in Exhibit ONE's code: co with co", weight=600, size=15))
over.append(word(X3, Y2 + 22, 710, "all odd · the pair's all-parity at the two, from all locations", size=12, color=GREY))
for i, (lo, hi) in enumerate(k.TRIPLE_PAIRS):
    col, row = i // 3, i % 3
    x, yy = X3 + 340 * col, Y2 + 56 + 26 * row
    v = GIVEN[(lo, hi)][0]
    over.append(word(x, yy, 150, f"the {lo} and the {hi}", "left", 600, 12, 15, INK))
    s.append(dot(x + 160, yy, 7, INK if v < 0 else "#ffffff", INK, 1.3))
    over.append(word(x + 176, yy, 160, "given +, in phase" if v > 0 else "given −, podal", "left", 400, 11.5, 15, GREY))
notes(X3, Y2 + 148, 710, ("● no me-now in a triple: two odd at the two, both inverting, their pair given",))

# ================= 4 · two in a row, 1 to 16 =================
Y4 = Y2 + 196
over.append(word(X3, Y4, 710, "4 · two in a row, 1 to 16: the me-now at the higher, one up", weight=600, size=15))
over.append(word(X3, Y4 + 22, 710, f"the 1 and the 2 to the 16 and the 17, from all {IN_A_ROW:,} locations · an arrow a pair, to its me-now", size=12, color=GREY))
RX, RY, RS = X3 + 16, Y4 + 74, 41.5
for n in range(1, 18):
    x = RX + RS * (n - 1)
    f, tc = CHIP[FIRST[n]]
    s.append(dot(x, RY, 12, f, ACC if FIRST[n] == "tri" else INK, 1.2))
    over.append(word(x, RY, 24, str(n), "center", 700, 10.5, 13, tc, NUM))
    if n < 17:
        s.append(f'<path d="M{x + 8:.1f},{RY - 12:.1f} Q{x + RS / 2:.1f},{RY - 34:.1f} {x + RS - 8:.1f},{RY - 13:.1f}" stroke="{ACC}" stroke-width="1.4" fill="none"></path>')
        s.append(head(x + RS / 2, RY - 30, x + RS - 8, RY - 13, ACC))
for n in (7, 8, 9, 10, 11):
    x = RX + RS * (n - 1)
    s.append(box(x - 17, RY + 18, 34, 6, ACC, ACC, 0, 0))
over.append(word(RX + RS * 8, RY + 36, 300, "7 to 11, the bothbothing between", "center", 600, 11, 14, ACC))
notes(X3, RY + 62, 710, ("● one odd and one even in a row: the me-now at the higher at all moments of the two, one up at a time",
                         "● Exhibit ONE's right spiral: a pair (x, y) to (y, −x) a moment, its prior and its next"))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">Co-Co-Tri and Tri-Co-Co: 7 to 11, the Bothbothing Between, in Right Spiral</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Resolved by Exhibit ONE\'s Own Names and Code: Two Numbers in a Row, the Me-Now One Up; the Triples Co With Co</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "Exhibit ONE's names have a prefix of an eight, co bi co bi co bi tri bi: 3, 5 and 7 are co, co, tri, and 15, 13 and 11, from 15 down, tri, co, co.<br>"
           "Between them 7 to 11 is tri, bi, co, bi, co, odd and even one and then the other, about the 9 at 64 on the 0 to 128 line.<br>"
           "In Exhibit ONE's code two numbers in a row bi-coupled have their me-now at the higher's bi-coupling me: up 7 to 11, at the 8, the 9, the 10 and the 11.<br>"
           "The triples' pairs, all odd, are given at the two, in phase or podal: co with co, no me-now.</div>")
ARIA = ("Four parts. A number line from 0 to 128 with seventeen names and a chip under each, two brackets above and an accent bracket below. "
        "Four pairs of strips of circles with accent dashed marks. Six pairs with a circle apiece. Seventeen circles joined by accent arrows.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("Co-Co-Tri and Tri-Co-Co: 7 to 11, the Bothbothing Between, in Right Spiral", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft85.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft85_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft85_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
