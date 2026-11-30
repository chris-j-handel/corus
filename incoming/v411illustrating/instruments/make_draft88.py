"""v411illustrating · the maker of the 88th drawing: Math and Logic, Away from the Origin and Bothbothing.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft88.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft88_preview.html A_VIEW.png

The origin as Exhibit ONE's cell alone, its two cases; the 4 alone and the 5 alone over sixteen moments, with their
all-parities; the 3 and the 4 bi-coupled over sixteen moments, with their all-parity; a partner's saying and the table of
what inverts at all moments, executed from all openings. Its check,
`check_math_and_logic_away_from_the_origin_and_bothbothing.py`, is opened here and executes Exhibit ONE's code from its
living file; no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its four parts, a sentence and a table; a me as a square or a cell, dark −, pale
+, dashed no thing; an accent circle a stay; a circle an all-parity, dark −, white +.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_88", os.path.join(HERE, "check_math_and_logic_away_from_the_origin_and_bothbothing.py"))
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
T = lambda *key: TL.get(key, 0)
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


def rows_of(fig):
    sizes, opening, across, r, m, g, st, ap, minus = fig
    rows, srows = [], []
    for u, n in enumerate(sizes):
        for i in range(n):
            rows.append([g[t][u][i] for t in range(len(g))])
            srows.append([st[t][u][i] for t in range(len(st))])
    return rows, srows


# ================= its head =================
over.append(word(60, 34, 1420, "88 · Exhibit ONE's code, math and logic · its prior: the even universes line the me-nows up, the 87th · its next: "
                 "the primes as all-parity bothbothings, and the connector, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("Math the evens, logic the odds: at the origin, one cell's two cases.",
                       "Away from it, alone or two of a kind, no all-parity inverts at all moments.",
                       "One odd and one even bi-coupled: all-parity prior, now and next.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 62, 550, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner · bothbothing all-parity, the one method of same-existing prior now next",
                       "v412pvnp's co-chain · math the evens, logic the odds, one cell's two cases",
                       "Exhibit THIRTY 306 · an odd spiral: it <em>sits with one like pair</em>",
                       "Exhibit THIRTY 307 · an even spiral: <em>each self inverts with each moment</em>")):
    over.append(word(960, 82 + 16.6 * i, 550, t, size=11.8, h=16, color=GREY))

# ================= 1 · the origin, one cell's two cases =================
Y1 = 196
over.append(word(60, Y1, 470, "1 · the origin, one cell's two cases", weight=600, size=15))
over.append(word(60, Y1 + 22, 470, "Exhibit ONE's cell alone · a square a prior, dark −, pale +, dashed no thing", size=12, color=GREY))
FIG = ((60, "logic's origin", ACC, 1, None, -1, "a named thing:", "its other-than next"),
       (215, "math's origin", INK, None, None, None, "no thing:", "no thing next"),
       (370, "math's origin", INK, None, 1, 1, "a + reaching no thing:", "+ next, other-than no thing"))
for x0, lab, col, prior, got, nxt, t1, t2 in FIG:
    cx, cy = x0 + 62, Y1 + 150
    over.append(word(cx, Y1 + 56, 150, lab, "center", 700, 12.5, 16, col))
    def square(y, v, dashed):
        if dashed:
            s.append(f'<rect x="{cx - 18:.1f}" y="{y - 18:.1f}" width="36" height="36" fill="#ffffff" stroke="{INK}" stroke-opacity="0.6" stroke-width="1.2" stroke-dasharray="4 3"></rect>')
        else:
            s.append(box(cx - 18, y - 18, 36, 36, PALE if v > 0 else DARK, col, 2, 0.9))
            over.append(word(cx, y, 36, pm(v), "center", 700, 14, 16, INK if v > 0 else "#ffffff"))
    square(cy, prior, prior is None)
    over.append(word(cx - 30, cy, 30, "now", "right", 500, 10, 12, GREY))
    if got is not None:
        s.append(dot(cx, cy - 52, 9, INK if got < 0 else "#ffffff", ACC, 1.8))
        over.append(word(cx, cy - 52, 20, pm(got), "center", 700, 11, 13, "#ffffff" if got < 0 else INK))
        arrow(cx, cy - 42, cx, cy - 21, ACC, 1.3)
    else:
        over.append(word(cx, cy - 52, 120, "nothing reaching", "center", 500, 10, 12, GREY))
    arrow(cx, cy + 21, cx, cy + 48, col if col != INK else GREY, 1.4)
    square(cy + 70, nxt, nxt is None)
    over.append(word(cx - 30, cy + 70, 30, "next", "right", 500, 10, 12, GREY))
    over.append(word(cx, cy + 104, 150, t1, "center", 500, 10.5, 13, GREY))
    over.append(word(cx, cy + 119, 150, t2, "center", 600, 10.5, 13, col))
notes(60, Y1 + 292, 470, ("● executed at the cell itself, as v412pvnp's co-chain: the two origins",
                          "  are one cell's two cases, and neither is the other's"))

# ================= 2 · away from the origin, alone =================
X2 = 560
over.append(word(X2, Y1, 950, "2 · away from the origin, alone: no all-parity inverts at all moments", weight=600, size=15))
over.append(word(X2, Y1 + 22, 950, "a column a moment, 1 to 16 · a cell a me, dark −, pale + · an accent circle a stay · beneath, its all-parity", size=12, color=GREY))
CW2, CH2 = 26, 16
for f_, (fig, lab, res) in enumerate(((own["figs"][0], "math alone · the 4, opening +, −, +, −", "all its mes invert at all moments; its all-parity given at all"),
                                       (own["figs"][1], "logic alone · the 5, opening +, −, +, −, +", "a like pair staying on; its all-parity inverting at one moment of two"))):
    x0 = X2 + 490 * f_
    over.append(word(x0, Y1 + 52, 460, lab, "left", 700, 12, 15, INK))
    rows, srows = rows_of(fig)
    for i in range(len(rows)):
        over.append(word(x0, Y1 + 72 + CH2 * i + 6.5, 40, f"me {i + 1}", "left", 600, 10, 12, INK))
    tops, yy = grid(x0 + 44, Y1 + 72, rows, srows, CW2, CH2)
    over.append(word(x0, yy + 12, 44, "all", "left", 600, 10, 12, ACC))
    all_parity(x0 + 44, yy + 12, fig[7], CW2)
    over.append(word(x0, yy + 34, 460, res, "left", 600, 10.5, 13, GREY))
ev, od = ("an even alone", "an odd alone")
notes(X2, Y1 + 270, 950, (f"● executed, all openings: an even universe alone, 2 to 12 mes, inverts all its mes at all moments at {T(ev, 'all mes')} of "
                          f"{T(ev, 'openings'):,}, those inverting one to the next along, its all-parity at none",
                          f"● an odd universe alone, 1 to 11 mes: all its mes at none of {T(od, 'openings'):,}, its all-parity at none. Math alone shows no "
                          "all-parity inverting; logic alone, no mes all inverting"), gap=18)

# ================= 3 · bothbothing =================
Y3 = 566
fig = own["figs"][2]
over.append(word(60, Y3, 520, "3 · bothbothing: the 3 and the 4 bi-coupled, me 1 with me 1", weight=600, size=15))
over.append(word(60, Y3 + 22, 520, "opening +, −, + and +, −, +, − · the 3 above, the 4 below · beneath, their all-parity", size=12, color=GREY))
rows, srows = rows_of(fig)
CW3, CH3 = 26, 16
for i in range(len(rows)):
    lab = f"the 3, me {i + 1}" if i < 3 else f"the 4, me {i - 2}"
    over.append(word(60, Y3 + 52 + CH3 * i + (8 if i >= 3 else 0) + 6.5, 70, lab, "left", 600, 10, 12, INK if i not in (0, 3) else ACC))
tops, yy = grid(132, Y3 + 52, rows, srows, CW3, CH3, two=fig[4], gap_after=2)
over.append(word(60, yy + 12, 70, "all-parity", "left", 600, 10, 12, ACC))
all_parity(132, yy + 12, fig[7], CW3, hot_from=fig[4])
over.append(word(132 + CW3 * (fig[4] - 1) + 2, yy + 32, 300, f"the two at {fig[4]}: prior, now and next", "left", 600, 10.5, 13, ACC))
notes(60, yy + 58, 520, ("● the 3's like pair stays on, a moment of two, to me 1; the 4's me 1 across",
                         "  parts it, and from the two all mes and the all-parity invert at all moments"))

# ================= a partner's saying, and the table =================
XF = 620
over.append(word(XF, Y3, 890, "a partner's saying of 30 November, 05:36, its last two sentences, as said", weight=600, size=15))
s.append(box(XF, Y3 + 18, 880, 76, WARM, ACC, 1, 0.5, 6))
for i, t in enumerate(("math can show away from origin logic is non existing and same for logic showing non-existing math.",
                       "bothbothing all-parity is the only method of same-existing prior now next")):
    over.append(word(XF + 16, Y3 + 40 + 24 * i, 860, f"<em>{t}</em>", "left", 600, 14, 18, INK))
over.append(word(XF, Y3 + 116, 890, "executed from all openings: what inverts at all moments of the round", weight=600, size=15))
COLS = (XF, XF + 330, XF + 610)
over.append(word(COLS[1], Y3 + 140, 270, "all mes", "left", 600, 11.5, 14, GREY))
over.append(word(COLS[2], Y3 + 140, 270, "the all-parity", "left", 600, 11.5, 14, GREY))
ROWS = (("math alone · an even universe, 2 to 12", "an even alone"), ("logic alone · an odd universe, 1 to 11", "an odd alone"),
        ("two even bi-coupled, to 10 mes", "two even"), ("two odd bi-coupled, to 10 mes", "two odd"),
        ("one odd and one even bi-coupled, to 10 mes", "one odd and one even"))
for i, (lab, key) in enumerate(ROWS):
    yy = Y3 + 164 + 24 * i
    hot = key == "one odd and one even"
    if hot:
        s.append(box(XF - 6, yy - 11, 892, 22, TINT, ACC, 1, 0.6, 4))
    n_, a_, p_ = T(key, "openings"), T(key, "all mes"), T(key, "all-parity")
    over.append(word(COLS[0], yy, 320, lab, "left", 700 if hot else 500, 11.5, 14, INK))
    over.append(word(COLS[1], yy, 270, f"{a_:,} of {n_:,}" if a_ else f"none of {n_:,}", "left", 600 if hot else 400, 11.5, 14, INK, NUM))
    pt = (f"{p_:,} of {n_:,}: all but the {T(key, 'one parity')} of one parity" if p_ else "none")
    over.append(word(COLS[2], yy, 290, pt, "left", 700 if hot else 400, 11.5, 14, ACC if hot else INK, NUM))
notes(XF, Y3 + 300, 890, ("● following v412pvnp's co-chain: its 2 to 6, 9, 11 and 13 here; its 7 and 8, the 86th; its 10 and 12 ahead",
                          f"● the all-parity is −1 raised to the number of −, its other-thans, e^(iπn) · drawn in none of the {own['boards']} ahead"), gap=18)

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">Math and Logic, Away from the Origin and Bothbothing</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Alone or Two of a Kind, No All-Parity Inverts at All Moments; One Odd and One Even Bi-Coupled: Prior, Now and Next</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "At the origin, math the evens and logic the odds are one cell's two cases: no thing and its other-than, a named thing and its other-than.<br>"
           "Away from it, an even universe alone can invert all its mes, its all-parity given; an odd universe alone has a like pair, staying on.<br>"
           "Two of a kind bi-coupled invert all their mes, an even number of them, the all-parity given: neither has an all-parity inverting at all moments.<br>"
           "One odd and one even bi-coupled, bothbothing: all mes and the all-parity invert at all moments, prior and next at one parity, now its other-than.</div>")
ARIA = ("Four parts, a sentence and a table. Three small figures of a square, a circle and arrows. Two grids of cells with circles beneath. One grid of "
        "two blocks of cells with a dashed line and circles beneath. A boxed sentence and a table of five rows.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("Math and Logic, Away from the Origin and Bothbothing", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft88.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft88_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"</?em>", "*", re.sub(r"<svg.*?</svg>", "", body, flags=re.S))
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft88_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
