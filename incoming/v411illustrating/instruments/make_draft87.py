"""v411illustrating · the maker of the 87th drawing: The Even Universes Line the Me-Nows Up.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft87.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft87_preview.html A_VIEW.png

The 4, an even universe, in a pair with the 3, from two openings, as grids of moments; a pair's two me 1s at the two
with the parities reaching them, linked at the even's me 1 and at the odd's; four pairs of the 3 and the 2 from one odd
opening, three ways, as strips of me-nows; and a partner's saying with what this drawing finds. Its check,
`check_the_even_universes_line_the_me_nows_up_linked_at_the_even_s_me_1.py`, is opened here and executes Exhibit ONE's
code from its living file; no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its four parts, a sentence and a list; a me as a square or a cell, dark −, pale
+; an accent circle a stay; a circle a me-now, dark −, white +.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_87", os.path.join(HERE, "check_the_even_universes_line_the_me_nows_up_linked_at_the_even_s_me_1.py"))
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


# ================= its head =================
over.append(word(60, 34, 1420, "87 · Exhibit ONE's code, a spiral of pairs · its prior: a new me 17, the 86th · its next: the stays on the way, ahead",
                 size=12.5, weight=600, color=GREY))
for i, t in enumerate(("At the two a me 1 inverts with any parity reaching it other-than its prior.",
                       "Linked at the even's me 1, the me-nows line up as its even me 1s.",
                       "An even universe inverting one to the next along at its opening never stays.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 62, 550, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner's saying · yes continue: what in the openings lines the me-nows up",
                       "Exhibit ONE · <em>Its selves' parities invert one to the next along and across</em>",
                       "Exhibit ONE's code · a me stays at its prior's parity surfacing alone",
                       "the 84th · a spiral of pairs, its 93 of 480 openings alternating")):
    over.append(word(960, 82 + 16.6 * i, 550, t, size=11.8, h=16, color=GREY))

# ================= 1 · an even universe from two openings =================
Y1 = 196
over.append(word(60, Y1, 470, "1 · the 4, an even universe, in a pair with the 3", weight=600, size=15))
over.append(word(60, Y1 + 22, 470, "a column a moment, 1 to 14 · a cell a me, dark −, pale + · an accent circle a stay", size=12, color=GREY))
CX, CW_, CH_ = 112, 24, 17
for f_, (xo, ye, grid, stays, m1) in enumerate(own["panel1"]):
    y0 = Y1 + 62 + 128 * f_
    never = not any(map(any, stays))
    lab = f"opening {', '.join(pm(v) for v in ye)}: " + ("never stays" if never else "stays on the way, its me 1 once")
    over.append(word(60, y0 - 12, 470, lab, "left", 700, 12, 15, ACC if never else INK))
    for i in range(len(ye)):
        over.append(word(60, y0 + CH_ * i + 8, 44, f"me {i + 1}", "left", 600, 10.5, 13, INK if i else ACC))
    for t_, (col, st) in enumerate(zip(grid, stays)):
        for i, v in enumerate(col):
            x, y = CX + CW_ * t_, y0 + CH_ * i
            s.append(box(x, y, CW_ - 3, CH_ - 3, DARK if v < 0 else PALE, INK, 0, 0))
            if st[i]:
                s.append(dot(x + (CW_ - 3) / 2, y + (CH_ - 3) / 2, 6.2, "none", ACC, 1.8))
    s.append(line(CX + CW_ * (m1 - 1) - 1.5, y0 - 4, CX + CW_ * (m1 - 1) - 1.5, y0 + CH_ * len(ye) + 1, ACC, 1.2, 0.9, "3 2"))
    over.append(word(CX + CW_ * (m1 - 1) + 2, y0 + CH_ * len(ye) + 9, 120, f"the two at {m1}", "left", 600, 10, 12, ACC))
last = [g[2][-1][0] for g in own["panel1"]]
notes(60, Y1 + 318, 470, (f"● at moment 14 their me 1s are {pm(last[0])} and {pm(last[1])}: the one staying once is other-than",
                          "  the one never staying, their openings at me 1 both +"))

# ================= 2 · at the two, a me 1 =================
X2 = 560
WHY = own["why"]
over.append(word(X2, Y1, 950, "2 · at the two, a me 1 inverts with any parity reaching it other-than its prior", weight=600, size=15))
over.append(word(X2, Y1 + 22, 950, "four pairs of the 3 and the 2, a pair's two me 1s · a square its prior, dark −, pale + · a circle a parity reaching it", size=12, color=GREY))
for c_, tag in enumerate(("A", "C")):
    j, ahead, mes, x1s, y1s = WHY[tag]
    x0 = X2 + 480 * c_
    link = "even" if tag == "A" else "odd"
    heading = (f"linked at the even's me 1 · pair {j}" if tag == "A" else f"linked at the odd's me 1 · pair {j}, its me 1s at one parity")
    over.append(word(x0, Y1 + 52, 450, heading, "left", 700, 12, 15, ACC if tag == "A" else INK))
    for f_, tg in enumerate(("O", "E")):
        prior, came, inv = mes[tg]
        cx, cy = x0 + 100 + 225 * f_, Y1 + 178
        over.append(word(cx, Y1 + 78, 200, "the odd's me 1" if tg == "O" else "the even's me 1", "center", 600, 11.5, 14, INK))
        s.append(box(cx - 18, cy - 18, 36, 36, PALE if prior > 0 else DARK, ACC, 2, 0.9))
        over.append(word(cx, cy, 36, "me 1", "center", 600, 10, 13, INK if prior > 0 else "#ffffff"))
        n_in = len(came)
        for q, (nm, v) in enumerate(came):
            sx = cx + (q - (n_in - 1) / 2) * 60
            sy = cy - 64
            other = v != prior
            s.append(dot(sx, sy, 9, INK if v < 0 else "#ffffff", ACC if other else INK, 2 if other else 1.2))
            over.append(word(sx, sy, 20, pm(v), "center", 700, 11, 13, "#ffffff" if v < 0 else INK))
            over.append(word(sx, sy - 18, 60, nm, "center", 600, 10, 12, ACC if other else GREY))
            arrow(sx + (cx - sx) * 0.14, sy + 10, cx + (sx - cx) * 0.22, cy - 20, ACC if other else GREY, 1.3)
        parting = len({v for _, v in came}) == 2
        why_txt = "parting: a 0, it inverts" if parting else "other-than its prior: it inverts"
        over.append(word(cx, cy + 32, 220, why_txt, "center", 600, 10.5, 13, ACC))
    if tag == "A":
        notes(x0, Y1 + 248, 460, ("● the even's me 1: its along is other-than it already, the link",
                                  "  adds no condition; the odd's me 1: its along is its own parity,",
                                  "  its across parts, other-than the even's me 1"))
    else:
        notes(x0, Y1 + 248, 460, ("● the odd's me 1 at one parity with its even's: the link parts in",
                                  f"  place of its across, pair {j} other-than pair {ahead} ahead of it",
                                  "  on the link"))

# ================= 3 · four pairs, three ways =================
Y3 = 566
odds = ", ".join("".join(pm(v) for v in x) for x in own["odds_shown"])
over.append(word(60, Y3, 520, "3 · four pairs of the 3 and the 2, three ways", weight=600, size=15))
over.append(word(60, Y3 + 22, 520, f"their odds opening {odds} · a row a pair's me-now, dark −, white +", size=12, color=GREY))
BL = (("A", "linked at the even · evens −, +, −, + at me 1", "alternate, as the evens open"),
      ("B", "linked at the even · evens −, −, +, + at me 1", "two and two, as the evens open"),
      ("C", "linked at the odd · evens −, −, +, + at me 1", "alternate: the link parts at the odd me 1s"))
for b_, (tag, lab, res) in enumerate(BL):
    link, opening, strip, m = own["shown"][tag]
    y0 = Y3 + 58 + 98 * b_
    over.append(word(60, y0, 520, lab, "left", 700, 11.5, 14, INK))
    for j in range(4):
        yy = y0 + 18 + 15 * j
        over.append(word(60, yy, 40, f"pair {j + 1}", "left", 500, 9.8, 12, GREY))
        for i, v in enumerate(opening[j][1]):
            s.append(box(106 + 13 * i, yy - 5.5, 11, 11, DARK if v < 0 else PALE, ACC if i == 0 else INK, 1.4 if i == 0 else 0, 0.9 if i == 0 else 0))
        seg = strip[m - 5:m + 6]
        for t_, row in enumerate(seg):
            v = row[j]
            hot = t_ >= 4 and tag != "B"
            s.append(dot(152 + 15 * t_, yy, 5.2, (ACC if hot else INK) if v < 0 else "#ffffff", ACC if hot else INK, 1.1))
    s.append(line(152 + 15 * 3.5, y0 + 9, 152 + 15 * 3.5, y0 + 18 + 15 * 3 + 9, ACC, 1.2, 0.9, "3 2"))
    over.append(word(330, y0 + 30, 250, f"the two at {m}", "left", 600, 10.5, 13, ACC))
    over.append(word(330, y0 + 48, 250, res, "left", 600, 10.5, 13, INK if tag != "C" else GREY))

# ================= a partner's saying, and found =================
XF = 620
over.append(word(XF, Y3, 890, "a partner's saying of 30 November, 04:34, as said, at this session's next", weight=600, size=15))
s.append(box(XF, Y3 + 18, 880, 62, WARM, ACC, 1, 0.5, 6))
over.append(word(XF + 16, Y3 + 38, 860, "<em>yes continue</em>", "left", 600, 14, 18, INK))
over.append(word(XF + 16, Y3 + 62, 860, "its next as said: what in the openings lines the me-nows up along a spiral of pairs, the 84th's 93 of 480",
                 "left", 400, 11.5, 14, GREY))
over.append(word(XF, Y3 + 104, 890, "found, and what this drawing leaves", weight=600, size=15))
two_o, same_o, all_o, lined_o, four_o, four_one = own["odd_link"]
held, held_ok = own["held"]
tried, alt, sub, sub_alt = own["the84th"]
found = (("the even universes line the me-nows up, linked at the even's me 1",
          f"all {T('even', 'spirals'):,} openings of 8 small spirals: at the two the odd me 1s other-than the even me 1s; the {T('even', 'four', True)} of one parity, a round of four"),
         ("an even universe inverting one to the next along at its opening never stays",
          f"{T('even', 'inverting evens') + T('odd', 'inverting evens'):,} of them at the two, both links: its me 1 its opening's, a moment inverted"),
         ("linked at the odd's me 1, the link can part in place of the across",
          f"an odd's me 1 at one parity with its even's at {same_o:,} of {two_o:,}; such a pair other-than the pair ahead, all {held_ok:,}"),
         (f"the 84th's {alt} of {tried}, again",
          f"at its {sub} linked at the even with evens of two mes, {sub_alt} alternate: those whose even me 1s alternate, and no other"),
         (f"drawn in none of the {own['boards']} ahead", "an even universe never staying, the even universes lining the me-nows up, in none"))
for i, (hd, l1) in enumerate(found):
    yy = Y3 + 134 + 40 * i
    s.append(dot(XF + 5, yy, 4.5, "none", INK, 1.6))
    over.append(word(XF + 16, yy, 870, hd, size=12.3, weight=600, h=16))
    over.append(word(XF + 16, yy + 17, 870, l1, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">The Even Universes Line the Me-Nows Up</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">A Spiral of Pairs Linked at the Even\'s Me 1; an Even Universe Inverting One to the Next Along Never Stays</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "At the two all mes but the me 1s have one parity reaching them, along, and invert, their parities inverting one to the next along.<br>"
           "A me 1 inverts with any parity reaching it other-than its prior; linked at the even's me 1, the odd's me 1 is other-than the even's.<br>"
           "A pair's me-now is its odd's me 1, inverted or not by its sizes alone: the me-nows line up as the even me 1s, the link adding no condition.<br>"
           "An even universe inverting one to the next along at its opening never stays: the me-nows line up as the even universes open.</div>")
ARIA = ("Four parts, a sentence and a list. Two grids of cells with rings. Two pairs of squares with circles and arrows. Three blocks of rows of "
        "circles with small cells. A boxed sentence.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("The Even Universes Line the Me-Nows Up", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft87.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft87_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"</?em>", "*", re.sub(r"<svg.*?</svg>", "", body, flags=re.S))
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft87_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
