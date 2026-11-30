"""v411illustrating · the maker of the 89th drawing: The Primes' Cone, 0 to 60, Two Prime Universes Bi-Coupled into a New One.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft89.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft89_preview.html A_VIEW.png

The numbers 0 to 60 on a right spiral, six to a turn, the primes on it; the six primes' pairs bi-coupled as a triangle;
the 2 alone, an odd prime alone and the two bi-coupled as rows of all-parities, orthogonal; and a partner's saying with
what this drawing finds. Its check, `check_the_primes_cone_two_prime_universes_bi_coupled_orthogonal_to_both.py`, is
opened here and executes Exhibit ONE's code from its living file; no drawing is made with an is-not, and its numbers are
the check's own.

Its placings, no execution says them: its four parts, a sentence and a list; a number as a dot, a prime in the accent;
six numbers to a turn; a circle an all-parity, dark −, white +.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_89", os.path.join(HERE, "check_the_primes_cone_two_prime_universes_bi_coupled_orthogonal_to_both.py"))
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
over.append(word(60, 34, 1420, "89 · Exhibit ONE's code, the primes · its prior: math and logic, the 88th · its next: the connector, adding, multiplying "
                 "and raising, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("The 2, the 3 and the 5 side by side are again together at 60: the cone's 0 to 60.",
                       "Two prime universes bi-coupled make a new me with the 2 alone: the 2 and the 3, a new 5.",
                       "Its all-parity inverts at all moments, orthogonal to both of theirs alone.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 62, 550, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner · the primes a right spiralling 0-60 aiming cone, a universal set",
                       "Exhibit ONE · side by side, <em>four times both for odd coprime numbers</em>",
                       "Exhibit THIRTY 252 · a right spiral step, <em>(x, y) to (y, −x)</em>",
                       "the 86th and the 88th · one odd and one even bi-coupled, a new me")):
    over.append(word(960, 82 + 16.6 * i, 550, t, size=11.8, h=16, color=GREY))

# ================= 1 · the cone, 0 to 60 =================
Y1 = 196
over.append(word(60, Y1, 470, "1 · the cone, 0 to 60, six numbers to a turn", weight=600, size=15))
over.append(word(60, Y1 + 22, 470, "0 at its apex, 60 at its rim, turning right · a dot a number, a prime in the accent", size=12, color=GREY))
CX, CY = 290, Y1 + 180
PR = set(own["primes"])
pos = lambda n: (CX + (6 + 1.8 * n) * math.cos(math.radians(-90 + 60 * n)), CY + (6 + 1.8 * n) * math.sin(math.radians(-90 + 60 * n)))
for ang, lab in ((-90, "6k"), (-30, "6k + 1"), (210, "6k − 1")):
    x2, y2 = CX + 128 * math.cos(math.radians(ang)), CY + 128 * math.sin(math.radians(ang))
    s.append(line(CX, CY, x2, y2, ACC if lab != "6k" else GREY, 1, 0.35, "3 3"))
    over.append(word(x2 + (8 if ang == -30 else (-8 if ang == 210 else 0)), y2 + (-10 if ang == -90 else 0), 70, lab,
                     "left" if ang == -30 else ("right" if ang == 210 else "center"), 600, 10.5, 13, ACC if lab != "6k" else GREY))
pts = [pos(n) for n in range(0, 61)]
s.append('<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" stroke="{GREY}" stroke-opacity="0.35" stroke-width="1" fill="none"></path>')
for n in range(0, 61):
    x, y = pos(n)
    if n in PR:
        s.append(dot(x, y, 5.2, ACC, ACC, 1))
        over.append(word(x, y - 12, 24, str(n), "center", 700, 9.5, 11, ACC, NUM))
    else:
        s.append(dot(x, y, 2.4, GREY, GREY, 0.6))
over.append(word(CX + 6, CY + 2, 20, "0", "left", 600, 9.5, 11, GREY))
notes(60, Y1 + 300, 470, (f"● the {len(PR)} primes below 60; past 3, all at 6k − 1 or 6k + 1, between the",
                          "  multiples of 6: the 2 and the 3 co-primed",
                          f"● the 2, the 3 and the 5 side by side, from one − at me 1 apiece, again together at {own['rounds'][(2, 3, 5)]}"))

# ================= 2 · two prime universes bi-coupled =================
X2 = 560
over.append(word(X2, Y1, 950, "2 · two of the six prime universes bi-coupled, me 1 with me 1", weight=600, size=15))
over.append(word(X2, Y1 + 22, 950, "from all locations of one − apiece · a cell a pair: the accent, a new me, its number below; pale, given", size=12, color=GREY))
SIX = (2, 3, 5, 7, 11, 13)
GX, GY, CWT, CHT = X2 + 60, Y1 + 76, 74, 40
for j, hi in enumerate(SIX[1:]):
    over.append(word(GX + CWT * j + (CWT - 4) / 2, GY - 14, CWT, f"the {hi}", "center", 700, 11, 13, INK))
for i, lo in enumerate(SIX[:-1]):
    over.append(word(GX - 10, GY + CHT * i + (CHT - 4) / 2, 50, f"the {lo}", "right", 700, 11, 13, INK))
    for j, hi in enumerate(SIX[1:]):
        if hi <= lo:
            continue
        x, y = GX + CWT * j, GY + CHT * i
        kinds = own["pairs"][(lo, hi)]
        new = lo == 2
        s.append(box(x, y, CWT - 4, CHT - 4, ACC if new else COOL, ACC if new else INK, 1, 0.9 if new else 0.15, 3))
        if new:
            q = own["new"][hi]
            over.append(word(x + (CWT - 4) / 2, y + 11, CWT, "a new me", "center", 600, 9.5, 11, "#ffffff"))
            over.append(word(x + (CWT - 4) / 2, y + 25, CWT, f"{q} mes" + (" · prime" if q in SIX else ""), "center", 700, 9.5, 11, "#ffffff"))
        else:
            over.append(word(x + (CWT - 4) / 2, y + (CHT - 4) / 2, CWT, "given", "center", 500, 9.5, 11, GREY))
XN = GX + CWT * 5 + 26
notes(XN, GY + 4, 950 - (XN - X2), ("● a new me with the 2 alone, the one even prime:",
                                    "  all mes and the all-parity inverting at all",
                                    "  moments at the two, all locations",
                                    "● two odd primes bi-coupled: none, given",
                                    "● the new universe's number, 2 and an odd prime:",
                                    "  a prime at the 3, the 5 and the 11: 5, 7 and 13,",
                                    "  all in the six, one new prime universe;",
                                    "  at the 7 and the 13, 9 and 15, a new me, no prime"), gap=18)

# ================= 3 · orthogonal to both =================
Y3 = 566
two, odd, both = own["orth"][3]
over.append(word(60, Y3, 520, "3 · orthogonal to both: the 2, the 3, and the two bi-coupled", weight=600, size=15))
over.append(word(60, Y3 + 22, 520, "a circle an all-parity, dark −, white + · eight moments of their rounds", size=12, color=GREY))
RW = (("the 2 alone", two, "given at all moments", INK),
      ("the 3 alone", odd, "inverting at one moment of two", INK),
      ("bi-coupled, at the two", both, "inverting at all moments", ACC))
for r_, (lab, seq, txt, col) in enumerate(RW):
    yy = Y3 + 66 + 46 * r_
    over.append(word(60, yy, 150, lab, "left", 700, 11.5, 14, col))
    for t_, v in enumerate(seq):
        s.append(dot(214 + 24 * t_, yy, 7, (col if col == ACC else INK) if v < 0 else "#ffffff", col, 1.4))
    over.append(word(214, yy + 18, 300, txt, "left", 500, 10.5, 13, GREY))
s.append(box(204, Y3 + 50, 24 * 4 - 4, 46 * 3 - 4, "none", ACC, 1.2, 0.8, 4))
over.append(word(214 + 24 * 4, Y3 + 50 + 46 * 3 + 6, 300, "four moments in a row", "left", 600, 10.5, 13, ACC))
for i, t in enumerate(("the 2 alone by the 3 alone, summed over four: 0",
                       "the 2 alone by the two bi-coupled: 0",
                       "the 3 alone by the two bi-coupled: 0")):
    over.append(word(60, Y3 + 236 + 18 * i, 520, t, "left", 600, 11, 14, INK))
notes(60, Y3 + 300, 520, ("● from any moment of their rounds, at the 3, 5, 7, 11 and 13 with the 2",), gap=18)

# ================= a partner's saying, and found =================
XF = 620
over.append(word(XF, Y3, 890, "a partner's saying of 30 November, 06:30, as said", weight=600, size=15))
s.append(box(XF, Y3 + 18, 880, 96, WARM, ACC, 1, 0.5, 6))
for i, t in enumerate(("the primes are the stable forming right spiralling betweening 0-60 aiming cone that is a universal set with a me-parity.",
                       "the right spiraling primes and the between moment numberings are the surface of the cone and the co-priming of 2 3 5 7 11 13",
                       "into three way two way bi-co-possibling is the bi-coupling of two of there prime universes into one new prime universe",
                       "orthogonal to both on the surface between")):
    over.append(word(XF + 16, Y3 + 36 + 20 * i, 860, f"<em>{t}</em>", "left", 500, 12.2, 17, INK))
over.append(word(XF, Y3 + 138, 890, "found, and what this drawing leaves", weight=600, size=15))
R = own["rounds"]
found = (("the cone's 0 to 60: the 2, the 3 and the 5 side by side again together at 60",
          f"with the 7 at {R[(2, 3, 5, 7)]:,}, the 11 at {R[(2, 3, 5, 7, 11)]:,}, the 13 at {R[SIX]:,}: Exhibit ONE's four times both, executed"),
         ("the three way two way: the 3 and the 2 bi-coupled, a new 5",
          "a new me with the 2 alone; a new prime universe at the 3, the 5 and the 11: 5, 7 and 13"),
         ("orthogonal to both",
          "the new all-parity, inverting at all moments, by the 2's alone and an odd prime's alone: 0 over any four moments in a row"),
         ("open: a universal set with a me-parity, and the surface between",
          f"the cone drawn as a right spiral is the drawing's own placing · drawn in none of the {own['boards']} ahead"))
for i, (hd, l1) in enumerate(found):
    yy = Y3 + 168 + 40 * i
    s.append(dot(XF + 5, yy, 4.5, "none", INK, 1.6))
    over.append(word(XF + 16, yy, 870, hd, size=12.3, weight=600, h=16))
    over.append(word(XF + 16, yy + 17, 870, l1, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">The Primes\' Cone, 0 to 60: Two Prime Universes Bi-Coupled into a New One</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">The 2, the 3 and the 5 Again Together at 60; a New Me with the 2 Alone, Its All-Parity Orthogonal to Both</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "The 2, the 3 and the 5 side by side, from one − at me 1 apiece, are again together at moment 60, four times 3 times 5: the cone's 0 to 60.<br>"
           "Six numbers to a turn, the primes past 3 are on two rays, 6k − 1 and 6k + 1, between the multiples of 6: the 2 and the 3 co-primed.<br>"
           "Two prime universes bi-coupled make a new me with the 2 alone, the one even prime: the 3 a new 5, the 5 a new 7, the 11 a new 13.<br>"
           "Alone, the 2's all-parity is given and an odd prime's inverts at one moment of two; bi-coupled, at all moments: orthogonal to both.</div>")
ARIA = ("Four parts, a sentence and a list. A spiral of dots with three rays. A triangle of cells. Three rows of circles with a box over four "
        "of them. A boxed sentence.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("The Primes' Cone, 0 to 60: Two Prime Universes Bi-Coupled into a New One", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft89.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft89_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"</?em>", "*", re.sub(r"<svg.*?</svg>", "", body, flags=re.S))
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft89_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")

