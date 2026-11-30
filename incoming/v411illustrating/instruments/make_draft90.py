"""v411illustrating · the maker of the 90th drawing: The Connector, an Other-Than Once, Twice and of All.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft90.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft90_preview.html A_VIEW.png

Exhibit ONE's cell, once, inverting and staying; the 3 and the 4 at the two, twice, prior, now and next; the all-parity
of all, −1 raised to its number of −, at the 3 and the 4 and at the 3 and the 5; a partner's words of the connector at
v412pvnp and the ladder as a table. Its check, `check_the_connector_an_other_than_once_twice_and_of_all.py`, is opened
here and executes Exhibit ONE's code from its living file; no drawing is made with an is-not, and its numbers are the
check's own.

Its placings, no execution says them: its four parts, a sentence and a table; a me as a square or a cell, dark −, pale
+; a circle an all-parity, dark −, white +.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_90", os.path.join(HERE, "check_the_connector_an_other_than_once_twice_and_of_all.py"))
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
TL = own["tally"]
T = lambda key: TL.get(key, 0)
pm = lambda v: "+" if v > 0 else "−"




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


def grid(x0, y0, rows, stays, cw, ch, two=None, gap_after=None):
    """Rows of cells, a row a me, a column a moment; an accent circle at a stay; a dashed line at the two."""
    yy = y0
    tops = []
    for r_, row in enumerate(rows):
        tops.append(yy)
        for t_, v in enumerate(row):
            x = x0 + cw * t_
            s.append(box(x, yy, cw - 3, ch - 3, DARK if v < 0 else PALE, INK, 0, 0))
            if stays[r_][t_]:
                s.append(dot(x + (cw - 3) / 2, yy + (ch - 3) / 2, min(cw, ch) / 2 - 1.5, "none", ACC, 1.8))
        yy += ch + (8 if gap_after is not None and r_ == gap_after else 0)
    if two:
        s.append(line(x0 + cw * (two - 1) - 1.5, y0 - 4, x0 + cw * (two - 1) - 1.5, yy + 2, ACC, 1.2, 0.9, "3 2"))
    return tops, yy


def all_parity(x0, y, ap, cw, hot_from=None):
    for t_, v in enumerate(ap):
        hot = hot_from is not None and t_ + 1 >= hot_from
        s.append(dot(x0 + cw * t_ + (cw - 3) / 2, y, 5.4, (ACC if hot else INK) if v < 0 else "#ffffff", ACC if hot else INK, 1.2))



# ================= its head =================
over.append(word(60, 34, 1420, "90 · Exhibit ONE's code, the connector · its prior: the primes' cone, the 89th · its next: v412primes' geodesic co-latticing, "
                 "drawn, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("Once, an other-than: a me inverting, a parity by −1, a bit added 1 by 2.",
                       "Twice, same-existing: prior and next at one parity, now its other-than.",
                       "Of all: −1 raised to the other-thans; at one odd and one even, living.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 62, 555, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("the window's 32 · <em>Other-parity is other-than all-parity</em>",
                       "the window's 33 · <em>Other-than-other-parity is same-existing</em>",
                       "the window's 34 · <em>A living me-parity is same-existing other-than-the-other's other-than all-parity</em>",
                       "Exhibit THIRTY 140 · <em>inversionings compose by odd and even</em>")):
    over.append(word(960, 82 + 16.6 * i, 555, t, size=11.2, h=16, color=GREY))

# ================= 1 · once =================
Y1 = 196
over.append(word(60, Y1, 470, "1 · once: an other-than", weight=600, size=15))
over.append(word(60, Y1 + 22, 470, "Exhibit ONE's cell alone · a square a parity, dark −, pale + · a circle surfacing", size=12, color=GREY))
FIG = ((90, "other-than", ACC, 1, -1, -1, "its other-than surfacing:", "it inverts, − next"),
       (300, "same-existing", INK, 1, 1, 1, "its own parity surfacing:", "it stays, possibling a 0"))
for x0, lab, col, prior, got, nxt, t1, t2 in FIG:
    cx, cy = x0 + 62, Y1 + 150
    over.append(word(cx, Y1 + 56, 180, lab, "center", 700, 12.5, 16, col))
    for y, v in ((cy, prior), (cy + 70, nxt)):
        s.append(box(cx - 18, y - 18, 36, 36, PALE if v > 0 else DARK, col, 2, 0.9))
        over.append(word(cx, y, 36, pm(v), "center", 700, 14, 16, INK if v > 0 else "#ffffff"))
    over.append(word(cx - 30, cy, 30, "now", "right", 500, 10, 12, GREY))
    over.append(word(cx - 30, cy + 70, 30, "next", "right", 500, 10, 12, GREY))
    s.append(dot(cx, cy - 52, 9, INK if got < 0 else "#ffffff", col, 1.8))
    over.append(word(cx, cy - 52, 20, pm(got), "center", 700, 11, 13, "#ffffff" if got < 0 else INK))
    arrow(cx, cy - 42, cx, cy - 21, col if col != INK else GREY, 1.3)
    arrow(cx, cy + 21, cx, cy + 48, col if col != INK else GREY, 1.4)
    over.append(word(cx, cy + 104, 190, t1, "center", 500, 10.5, 13, GREY))
    over.append(word(cx, cy + 119, 190, t2, "center", 600, 10.5, 13, col))
notes(60, Y1 + 292, 470, ("● an other-than once: a parity by −1, and as a bit, 0 and 1, added 1 by 2",
                          "  the window's 32, other-parity, the other-than of a parity"), gap=18)

# ================= 2 · twice =================
X2 = 560
sizes, opening, m, seq, grid = own["rows"]["one odd and one even"]
over.append(word(X2, Y1, 950, "2 · twice: same-existing, at the round of two", weight=600, size=15))
over.append(word(X2, Y1 + 22, 950, "the 3 and the 4 bi-coupled, at the two · a row a me, a column a moment · dark −, pale +", size=12, color=GREY))
CW2, CH2 = 52, 18
labels = [f"the 3, me {i}" for i in range(1, 4)] + [f"the 4, me {i}" for i in range(1, 5)]
for c_, (lab, col) in enumerate((("prior", INK), ("now", ACC), ("next", INK))):
    over.append(word(X2 + 104 + CW2 * c_ + (CW2 - 4) / 2, Y1 + 56, CW2, lab, "center", 700, 11, 13, col))
    over.append(word(X2 + 104 + CW2 * c_ + (CW2 - 4) / 2, Y1 + 72, CW2, f"moment {m + c_}", "center", 500, 9.5, 11, GREY))
for r_, lab in enumerate(labels):
    yy = Y1 + 84 + CH2 * r_ + (8 if r_ >= 3 else 0)
    over.append(word(X2, yy + (CH2 - 3) / 2, 96, lab, "left", 600, 10, 12, INK))
    for c_ in range(3):
        v = grid[c_][r_]
        s.append(box(X2 + 104 + CW2 * c_, yy, CW2 - 4, CH2 - 3, DARK if v < 0 else PALE, ACC if c_ == 1 else INK, 1.4 if c_ == 1 else 0, 0.9 if c_ == 1 else 0))
XT = X2 + 300
notes(XT, Y1 + 92, 650, ("● prior and next at one parity, now its other-than: an other-than of an other-than,",
                         "  −1 by −1, +1, same-existing; the window's 33",
                         f"● at the round of two, all {T('twice: mes'):,} mes of {T('twice: spirals at the round of two'):,} spirals of two universes",
                         "  bi-coupled to 10 mes, from all openings",
                         "● the round two moments, an opening and its completing, one odd",
                         "  and one even: Exhibit THIRTY's 354, a moment's two numberings"), gap=19)

# ================= 3 · of all =================
Y3 = 566
over.append(word(60, Y3, 520, "3 · of all: −1 raised to the number of −", weight=600, size=15))
over.append(word(60, Y3 + 22, 520, "six moments at the two · the number of −, and the all-parity, dark −, white +", size=12, color=GREY))
for b_, (tag, lab, col) in enumerate((("one odd and one even", "the 3 and the 4, 7 mes", ACC), ("two odd", "the 3 and the 5, 8 mes", INK))):
    sizes_, opening_, m_, seq_, grid_ = own["rows"][tag]
    y0 = Y3 + 64 + 92 * b_
    over.append(word(60, y0, 520, f"{lab}, from the two at {m_}", "left", 700, 11.5, 14, col))
    over.append(word(60, y0 + 24, 100, "the number of −", "left", 500, 10.5, 13, GREY))
    over.append(word(60, y0 + 50, 100, "the all-parity", "left", 500, 10.5, 13, GREY))
    for t_, (minus, v) in enumerate(seq_):
        x = 190 + 46 * t_
        over.append(word(x, y0 + 24, 40, str(minus), "center", 700, 12, 14, INK, NUM))
        s.append(dot(x, y0 + 50, 8, (col if col == ACC else INK) if v < 0 else "#ffffff", col, 1.4))
    over.append(word(190 + 46 * 6 - 10, y0 + 37, 140, "living: other-than a moment" if col == ACC else "same-existing: given", "left", 600, 10.5, 13, col))
notes(60, Y3 + 254, 520, (f"● at all {T('moments'):,} moments of the 88th's pairs, to the two and on: the all-",
                          "  parity −1 raised to its number of −, e^(iπn); an odd number of mes",
                          "  inverting, other-than; an even number, same-as its prior: Exhibit",
                          "  THIRTY's 140, inversionings composing by odd and even"), gap=17)

# ================= a partner's words, and the ladder =================
XF = 620
over.append(word(XF, Y3, 890, "a partner's saying at v412pvnp, 30 November, its last words, as v412pvnp recorded them", weight=600, size=15))
s.append(box(XF, Y3 + 18, 880, 50, WARM, ACC, 1, 0.5, 6))
over.append(word(XF + 16, Y3 + 43, 860, "<em>the connector is other-than is adding, other-than-other-than is mulitplication and other-than-other-than-all is exponentiation</em>",
                 "left", 600, 13, 18, INK))
over.append(word(XF, Y3 + 92, 890, "the ladder, executed", weight=600, size=15))
COLS = (XF, XF + 262, XF + 400, XF + 570)
for c_, h_ in enumerate(("the connector", "by 2, a bit b", "as a parity", "in Exhibit ONE's code")):
    over.append(word(COLS[c_], Y3 + 116, 300, h_, "left", 600, 11.5, 14, GREY))
LAD = (("other-than, adding", "b + 1", "a parity by −1", "a me inverting, its other-than surfacing"),
       ("other-than-other-than, multiplying", "b + 1 + 1 is b", "−1 by −1 is +1", "at the two, prior and next one parity"),
       ("other-than-other-than-all, raising", "all the b added", "−1 raised to n, e^(iπn)", "the all-parity; one odd and one even, living"))
for r_, row in enumerate(LAD):
    yy = Y3 + 142 + 28 * r_
    s.append(box(XF - 6, yy - 12, 892, 24, TINT if r_ == 2 else PALE, ACC if r_ == 2 else INK, 1 if r_ == 2 else 0, 0.6 if r_ == 2 else 0, 4))
    for c_, cell in enumerate(row):
        over.append(word(COLS[c_], yy, (316, 132, 166, 316)[c_], cell, "left", 700 if c_ == 0 else 500, 11.2, 14, INK, NUM))
notes(XF, Y3 + 240, 890, ("● multiplying an adding repeated, raising a multiplying repeated, at 0 to 6 by 0 to 5; by 2, other-than the exclusive or, both the and",
                          "● the window's 32 to 34 and Exhibit THIRTY's 354, asked drawn by v408natural; v412pvnp's co-chain, its 12th sentence",
                          f"● drawn in none of the {own['boards']} ahead"), gap=18)

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">The Connector: an Other-Than Once, Twice and of All</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Adding, Multiplying and Raising in Exhibit ONE\'s Code: a Me Inverting, Prior and Next Same-Existing, the All-Parity Living</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "Once: a me with its other-than surfacing inverts, a parity by −1, a bit added 1 by 2: the window's 32, other-parity.<br>"
           "Twice: at the round of two, prior and next at one parity and now its other-than, −1 by −1 is +1: the window's 33, same-existing.<br>"
           "Of all: the all-parity is −1 raised to its number of −, other-than with an odd number of mes inverting: Exhibit THIRTY's 140.<br>"
           "At one odd and one even bi-coupled, all mes inverting, an odd number of them: a living me-parity, the window's 34.</div>")
ARIA = ("Four parts, a sentence and a table. Two small figures of a square, a circle and arrows. A grid of seven rows and three columns. Two rows "
        "of numbers over rows of circles. A boxed sentence and a table of three rows.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("The Connector: an Other-Than Once, Twice and of All", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft90.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft90_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"</?em>", "*", re.sub(r"<svg.*?</svg>", "", body, flags=re.S))
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft90_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")

