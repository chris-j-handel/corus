"""v411illustrating · the maker of the 83rd drawing: A Me-Now, a Universal Set of Two Other-Than-the-Other All-Parities.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft83.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft83_preview.html A_VIEW.png

A me's now in Exhibit ONE's code, its own prior parity with the parity surfacing, as a table; the 5 and the 4 bi-coupled,
their me-nows a row a moment, a 0 a co-parity me-now; the pair's universal set of two all-parities and the odd's
bi-coupling me as strips; the pairs of 1 to 12 by the sum by four as a triangle; and the bi-coupling mes at the two. Its
check, `check_a_me_now_a_universal_set_of_two_other_than_the_other_all_parities.py`, is opened here and executes
Exhibit ONE's code from its living file; no drawing is made with an is-not, and its numbers are the check's own.

Its placings, no execution says them: its five parts and a list; the table's accent cells bi-parity; dark − and pale +;
a 0 in a cell a co-parity me-now; an accent edge two parities reaching other-than-the-other; a circle a parity, dark −,
white +; the triangle's cells by the sum by four.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_83", os.path.join(HERE, "check_a_me_now_a_universal_set_of_two_other_than_the_other_all_parities.py"))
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
MONO = "font-family: ui-monospace, SFMono-Regular, Menlo, monospace"
NUM = "font-variant-numeric: tabular-nums;"
s, over = [], []
ROWS, STRIPS, TRI, TALLY = own["rows"], own["strips"], own["tri"], own["tally"]
AT_TWO, CO_AHEAD, ALL_AHEAD = (f"{x:,}" for x in own["me_nows"])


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


# ================= its head, its three sentences, and what it is between =================
over.append(word(60, 34, 1420, "83 · Exhibit ONE's code, a me-now · its prior: the other-than-the-other bi-coupling, the 82nd · its next: a spiral "
                 "of mes squeezed inward, a me one odd and one even bi-coupled, ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("A me-now: its own parity and the parity surfacing, other-than-the-other.",
                       "At the two all me-nows are bi-parity, one inversion; ahead of it, some a 0.",
                       "One odd and one even: their two all-parities' universal set, a me-now.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 62, 550, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner's saying · a me-now, a universal set of two other-than-the-other all-parities",
                       "Natural Intelligence · a me now's two: co-parity, a 0, and bi-parity, one inversion",
                       "Exhibit THIRTY · a universal set, a set of same-existing things",
                       "the 82nd · one odd and one even, the pair inverting as one me at the two")):
    over.append(word(960, 82 + 16.6 * i, 550, t, size=11.8, h=16, color=GREY))

# ================= 1 · a me's now: two parities =================
Y1 = 196
over.append(word(60, Y1, 460, "1 · a me's now, Exhibit ONE's code: two parities", weight=600, size=15))
over.append(word(60, Y1 + 22, 460, "its own prior, its 7, and the parity surfacing, its 15", size=12, color=GREY))
TX, TY, TW, TH = 150, Y1 + 76, 120, 50
for j, lab in enumerate(("surfacing +", "surfacing −", "surfacing 0")):
    over.append(word(TX + TW * j + (TW - 4) / 2, TY - 14, TW, lab, "center", 600, 11, 14, GREY))
for i, (own_, lab) in enumerate(((1, "own +"), (-1, "own −"))):
    over.append(word(TX - 12, TY + TH * i + (TH - 4) / 2, 80, lab, "right", 600, 11.5, 14, INK))
    for j, sf in enumerate((1, -1, 0)):
        same = sf != 0 and sf == own_
        x, y = TX + TW * j, TY + TH * i
        s.append(box(x, y, TW - 4, TH - 4, PALE if same else ACC, INK if same else ACC, 1, 0.2 if same else 0.9))
        over.append(word(x + (TW - 4) / 2, y + 15, TW, "co-parity" if same else "bi-parity", "center", 700, 12, 15, INK if same else "#ffffff"))
        over.append(word(x + (TW - 4) / 2, y + 31, TW, "a 0, it stays" if same else "it inverts", "center", 400, 10.5, 13, GREY if same else "#ffffff"))
YC = TY + 2 * TH + 14
over.append(word(60, YC, 460, "_15 != 0 and (_15 > 0) == (_7 > 0): co-parity, a 0", "left", 500, 11, 15, INK, MONO + ";"))
over.append(word(60, YC + 17, 460, "else: -1 if _7 > 0 else 1, one inversion", "left", 500, 11, 15, INK, MONO + ";"))
notes(60, YC + 44, 460, (f"● at the two, all {AT_TWO} me-nows of the 66 pairs of 1 to 12 bi-parity",
                         f"● ahead of the two, {CO_AHEAD} of {ALL_AHEAD} co-parity, a 0, a me staying",
                         "● the 0 a between: no possibling at the me"))

# ================= 2 · the me-nows of the 5 and the 4, a row a moment =================
X2 = 556
over.append(word(X2, Y1, 450, "2 · the me-nows of the 5 and the 4, a row a moment", weight=600, size=15))
over.append(word(X2, Y1 + 22, 450, "dark −, pale + · a 0 a co-parity me-now · an accent edge two reaching", size=12, color=GREY))
RGX, RGY, RW, RH = X2 + 30, Y1 + 62, 17, 12.6
rows, M = ROWS["rows"], ROWS["two"]
cols = [("A", i) for i in range(1, 6)] + [("B", i) for i in range(1, 5)]
xs = {key: RGX + RW * j + (12 if key[0] == "B" else 0) for j, key in enumerate(cols)}
over.append(word(RGX + RW * 2.5, RGY - 11, 60, "the 5", "center", 600, 10.5, 12, GREY))
over.append(word(RGX + RW * 7 + 12, RGY - 11, 60, "the 4", "center", 600, 10.5, 12, GREY))
for t, row in enumerate(rows):
    y = RGY + RH * t
    over.append(word(RGX - 6, y + (RH - 1.6) / 2, 24, str(t + 1), "right", 700 if t + 1 == M else 400, 8.6, 11, ACC if t + 1 == M else GREY, NUM))
    for key in cols:
        kind_, reaching, own_, _ = row[key]
        x = xs[key]
        s.append(box(x, y, RW - 1.6, RH - 1.6, DARK if own_ < 0 else PALE, INK, 0, 0))
        if reaching == "two other-than":
            s.append(box(x + 0.6, y + 0.6, RW - 2.8, RH - 2.8, "none", ACC, 1.6, 1))
        if kind_ == "co":
            over.append(word(x + (RW - 1.6) / 2, y + (RH - 1.6) / 2, RW, "0", "center", 700, 9, 11, "#ffffff" if own_ < 0 else INK))
AX = RGX + RW * 9 + 26
ym = RGY + RH * (M - 1) + (RH - 1.6) / 2
s.append(line(AX - 12, ym, AX - 2, ym, ACC, 1.3))
over.append(word(AX + 2, ym, 230, f"{M} · the two: all me-nows bi-parity", "left", 600, 11, 14, ACC))
co_rows = sorted({t + 1 for t, row in enumerate(rows) for v in row.values() if v[0] == "co"})
ya, yb = RGY + RH * (co_rows[0] - 1) + RH / 2, RGY + RH * (co_rows[-1] - 1) + RH / 2
s.append(line(AX - 6, ya, AX - 6, yb, GREY, 1.2)); s.append(line(AX - 12, (ya + yb) / 2, AX - 2, (ya + yb) / 2, GREY, 1.2))
over.append(word(AX + 2, (ya + yb) / 2 - 8, 230, f"{co_rows[0]} to {co_rows[-1]} · a 0 at some mes:", "left", 500, 11, 14, GREY))
over.append(word(AX + 2, (ya + yb) / 2 + 8, 230, "co-parity me-nows, staying", "left", 500, 11, 14, GREY))
yt = RGY + RH * (M + 1) + (RH - 1.6) / 2
over.append(word(AX + 2, yt, 230, "the 5's me 1: two reaching,", "left", 500, 11, 14, GREY))
over.append(word(AX + 2, yt + 16, 230, "other-than-the-other", "left", 500, 11, 14, GREY))

# ================= 3 · the pair's universal set of two all-parities =================
X3 = 1040
over.append(word(X3, Y1, 470, "3 · the pair's universal set: a me-now", weight=600, size=15))
over.append(word(X3, Y1 + 22, 470, "a moment a circle, to the two and 4 on · dark −, white +", size=12, color=GREY))
CX0, CS = X3 + 76, 14.6
y = Y1 + 56
for (lo, hi) in k.STRIPS:
    st, m = STRIPS[(lo, hi)]
    oe = (lo + hi) % 2 == 1
    rel = {1: "the me's now", 3: "its inverse", 0: "given +", 2: "given −"}[(lo + hi) % 4]
    over.append(word(X3, y, 470, f"the {lo} and the {hi}, sum {lo + hi}: the pair {rel}", "left", 600, 11.5, 14, ACC if oe else INK))
    xm = CX0 + CS * (m - 1) - CS / 2
    s.append(line(xm, y + 8, xm, y + 44, ACC, 1.2, 0.9, "4 3"))
    odd_first = lo % 2 == 1
    for r_, (lab, f) in enumerate((("the pair", lambda x: x[0] * x[1]),
                                   (f"the {lo if odd_first else hi}'s me 1" if oe else f"the {lo}'s me 1", lambda x: x[2] if (odd_first or not oe) else x[3]))):
        yy = y + 17 + 16 * r_
        over.append(word(X3, yy, 76, lab, "left", 600 if r_ == 0 else 400, 10.5, 13, INK if r_ == 0 else GREY))
        for t_, x_ in enumerate(st):
            v = f(x_)
            hot = r_ == 0 and oe and t_ + 1 >= m
            s.append(dot(CX0 + CS * t_, yy, 5.2, (ACC if hot else INK) if v < 0 else "#ffffff", ACC if hot else INK, 1.1))
    y += 64
notes(X3, y - 4, 470, ("● one odd and one even: at the two the pair inverts with its me 1",
                       "● two odd or two even: the pair given, its me 1 inverting"))

# ================= 4 · any two natural numbers by the sum by four =================
Y3 = 586
over.append(word(60, Y3, 440, "4 · any two natural numbers: the pair at the two", weight=600, size=15))
over.append(word(60, Y3 + 22, 440, f"1 to 12, all {sum(TALLY.values())} pairs · by the sum of the two by four", size=12, color=GREY))
GX, GY, CW, CH = 92, Y3 + 62, 35, 18
FILL = {"+": WARM, "=": ACC, "−": COOL, "≠": TINT}
for hi in range(2, 13):
    over.append(word(GX + CW * (hi - 2) + (CW - 2) / 2, GY - 11, CW, str(hi), "center", 600, 10.5, 12, GREY, NUM))
for lo in range(1, 12):
    over.append(word(GX - 8, GY + CH * (lo - 1) + (CH - 2) / 2, 24, str(lo), "right", 600, 10.5, 12, GREY, NUM))
    for hi in range(lo + 1, 13):
        v = TRI[(lo, hi)]
        x, yy = GX + CW * (hi - 2), GY + CH * (lo - 1)
        s.append(box(x, yy, CW - 2, CH - 2, FILL[v], ACC if v in "=≠" else INK, 1, 0.9 if v in "=≠" else 0.15))
        over.append(word(x + (CW - 2) / 2, yy + (CH - 2) / 2, CW, v, "center", 700, 12, 13, "#ffffff" if v == "=" else INK))
YN4 = GY + CH * 11 + 18
notes(60, YN4, 440, ("● + given, at a sum of four times a number · = the odd's bi-coupling",
                     "  me's now, one more · − given, two more · ≠ that me's now",
                     "  inverted, three more: at one odd and one even, a me-now"))

# ================= 5 · the bi-coupling mes at the two =================
X5 = 540
over.append(word(X5, Y3, 460, "5 · the bi-coupling mes at the two: the 5 and the 4", weight=600, size=15))
over.append(word(X5, Y3 + 22, 460, f"moment {M}, its priors · the parities reaching me 1, the moment ahead", size=12, color=GREY))
row = rows[M - 1]
BX, BY5, BY4, BW = X5 + 120, Y3 + 84, Y3 + 170, 40
for tag, n, by in (("A", 5, BY5), ("B", 4, BY4)):
    over.append(word(X5, by + BW / 2, 100, f"the {n}", "left", 600, 12, 15, INK))
    for i in range(1, n + 1):
        own_ = row[(tag, i)][2]
        s.append(box(BX + (BW + 6) * (i - 1), by, BW, BW, DARK if own_ < 0 else PALE, ACC if i == 1 else INK, 2 if i == 1 else 1, 0.9 if i == 1 else 0.2))
        over.append(word(BX + (BW + 6) * (i - 1) + BW / 2, by + BW / 2, BW, f"me {i}", "center", 600, 10, 12, "#ffffff" if own_ < 0 else INK))
# along, the 5's me 5 to its me 1; across, the 4's me 1 to the 5's me 1; and the 4's along and across
x51, x55, x41, x44 = BX + BW / 2, BX + (BW + 6) * 4 + BW / 2, BX + BW / 2, BX + (BW + 6) * 3 + BW / 2
s.append(f'<path d="M{x55:.1f},{BY5 - 2:.1f} Q{(x51 + x55) / 2:.1f},{BY5 - 40:.1f} {x51 + 6:.1f},{BY5 - 3:.1f}" stroke="{ACC}" stroke-width="1.6" fill="none"></path>')
s.append(head((x51 + x55) / 2, BY5 - 30, x51 + 6, BY5 - 3, ACC))
s.append(line(x41 - 8, BY4 - 2, x51 - 8, BY5 + BW + 2, ACC, 1.6)); s.append(head(x41 - 8, BY4 - 2, x51 - 8, BY5 + BW + 4, ACC))
s.append(f'<path d="M{x44:.1f},{BY4 + BW + 2:.1f} Q{(x41 + x44) / 2:.1f},{BY4 + BW + 40:.1f} {x41 + 6:.1f},{BY4 + BW + 3:.1f}" stroke="{GREY}" stroke-width="1.4" fill="none"></path>')
s.append(head((x41 + x44) / 2, BY4 + BW + 30, x41 + 6, BY4 + BW + 3, GREY))
s.append(line(x51 + 8, BY5 + BW + 2, x41 + 8, BY4 - 2, GREY, 1.4)); s.append(head(x51 + 8, BY5 + BW + 2, x41 + 8, BY4 - 4, GREY))
over.append(word((x51 + x55) / 2, BY5 - 46, 300, "along: its own parity, its seam", "center", 600, 11, 14, ACC))
over.append(word(x51 + 22, (BY5 + BW + BY4) / 2, 330, "across: other-than-the-other · two reaching, a 0, it inverts", "left", 600, 11, 14, ACC))
over.append(word((x41 + x44) / 2, BY4 + BW + 50, 380, "the 4's me 1: along and across one, other-than its own, it inverts", "center", 500, 11, 14, GREY))
notes(X5, Y3 + 280, 460, ("● an odd's last me and its me 1, one parity at the two: its seam;",
                          "  the other's across other-than it, the two reaching a 0"))

# ================= found =================
XF = 1040
over.append(word(XF, Y3, 470, "found, and what this drawing leaves", weight=600, size=15))
found = ((f"at the two, all {AT_TWO} me-nows bi-parity", "at all 66 pairs of 1 to 12; ahead of the two,",
          f"{CO_AHEAD} of {ALL_AHEAD} a 0, co-parity"),
         ("the odd's bi-coupling me: two reaching", "along from its last me and across from the other's",
          "me 1, other-than-the-other, a 0 surfacing; the even's, one"),
         ("the pair by the sum by four", "+ given, the me's now, − given, its inverse: at one",
          "odd and one even, a me-now inverting with its me 1"),
         (f"drawn in none of the {own['boards']} ahead", "a me-now as a universal set of two other-than-the-other",
          "all-parities, in none"))
for i, (hd, l1, l2) in enumerate(found):
    yy = Y3 + 42 + 62 * i
    s.append(dot(XF + 5, yy, 4.5, "none", INK, 1.6))
    over.append(word(XF + 16, yy, 470, hd, size=12.3, weight=600, h=16))
    over.append(word(XF + 16, yy + 17, 470, l1, size=11, h=14, color=GREY))
    over.append(word(XF + 16, yy + 32, 470, l2, size=11, h=14, color=GREY))

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A Me-Now: a Universal Set of Two Other-Than-the-Other All-Parities</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Resolved by Exhibit ONE\'s Own Code: Bi-Parity at All Me-Nows of the Two; One Odd and One Even, a Me-Now</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           "In Exhibit ONE's code a me's now is two parities, its own prior and the parity surfacing: one parity, co-parity, a 0; other-than, bi-parity, one inversion.<br>"
           "At the two all me-nows are bi-parity; an odd's bi-coupling me has two parities reaching other-than-the-other, along its own and across the other's.<br>"
           "One odd and one even: the universal set of their two all-parities inverts with their bi-coupling me at all moments of the two, a me-now.<br>"
           "By the sum by four the pair is given +, the me's now, given − or its inverse: a me-now at one odd and one even alone.</div>")
ARIA = ("Five parts and a list. A two by three table, four cells in the accent. Twenty-one rows of nine cells with zeros and accent edges. Eight "
        "strips of circles with accent dashed marks. A triangle of signs in stripes. Two rows of large cells with accent and grey arrows.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("A Me-Now: a Universal Set of Two Other-Than-the-Other All-Parities", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft83.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft83_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft83_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")
