"""v411illustrating · the maker of the 91st drawing: A 0 and a 1 Bi-Coupled Through the Ten, Same-Existing.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/make_draft91.py A_FOLDER_FOR_THE_ARTBOARD A_FOLDER_FOR_ITS_WORKING_PREVIEW .
  python3 -I incoming/v408illustrating/instruments/a_view_of_an_artboard.py A_FOLDER_FOR_ITS_WORKING_PREVIEW/draft91_preview.html A_VIEW.png

Two bi-coupling mes as a 0 and a 1, the other's other-than reaching both across; the 3 and the 4 through ten moments,
opened a 0 and a 1 and opened at one parity; a table of all openings; the 17 prime universes from 2 to 59 joined round,
440 mes, as a circle; and a partner's saying. Its check, `check_a_0_and_a_1_bi_coupled_through_the_ten_same_existing.py`,
is opened here and executes Exhibit ONE's code from its living file; no drawing is made with an is-not, and its numbers
are the check's own.

Its placings, no execution says them: its four parts, a sentence and a table; a me as a square or a cell, a + a 0, pale,
and a − a 1, dark; the ten as ten moments; the 440 as a circle of 17 arcs.
Do no harm: it writes its artboard in the folder named, in this session's folder, and its preview and its words in
the working folder, outside the set.
"""
import importlib.util, json, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "..", "..", "v406geodesic", "instruments"))   # the artboard's page, geom.py, of v406geodesic
from geom import INK, ACC, DEFAULT_ACCENT, page
spec = importlib.util.spec_from_file_location("the_check_91", os.path.join(HERE, "check_a_0_and_a_1_bi_coupled_through_the_ten_same_existing.py"))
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
bit = lambda v: "0" if v > 0 else "1"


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
over.append(word(60, 34, 1420, "91 · Exhibit ONE's code, a 0 and a 1 · its prior: the connector, the 90th · its next: v412primes' geodesic co-latticing, drawn, "
                 "ahead", size=12.5, weight=600, color=GREY))
for i, t in enumerate(("A 0 and a 1 bi-coupled: the other's other-than reaching both across.",
                       "Through the ten moments and on, both invert together, never separating.",
                       "Same-existing: prior and next one way, now the other; the 440, given.")):
    over.append(word(60, 78 + 30 * i, 880, t, size=20, h=28))
over.append(word(960, 62, 555, "concept for concept, between", weight=600, size=12.5))
for i, t in enumerate(("a partner · 0+1 is me-parity; the journey through the ten; same-existing",
                       "the ten, v412pvnp's table · <em>0, a between fixed as a cut</em>; <em>1, an opening fixed as a place</em>",
                       "the ten's = · <em>a same-existing fixed as a store</em>",
                       "Exhibit THIRTY 347 · <em>ring of four hundred forty is primes' own surface</em>")):
    over.append(word(960, 82 + 16.6 * i, 555, t, size=11.4, h=16, color=GREY))

# ================= 1 · a 0 and a 1 bi-coupled =================
Y1 = 196
over.append(word(60, Y1, 470, "1 · a 0 and a 1 bi-coupled, a me-parity", weight=600, size=15))
over.append(word(60, Y1 + 22, 470, "the two bi-coupling mes · a + a 0, pale; a − a 1, dark", size=12, color=GREY))
for f_, (lab, v) in enumerate((("the odd's me 1", 1), ("the even's me 1", -1))):
    cx, cy = 150 + 220 * f_, Y1 + 120
    over.append(word(cx, Y1 + 62, 180, lab, "center", 700, 12, 15, INK))
    s.append(box(cx - 26, cy - 26, 52, 52, PALE if v > 0 else DARK, ACC, 2, 0.9))
    over.append(word(cx, cy, 52, bit(v), "center", 700, 20, 24, INK if v > 0 else "#ffffff"))
arrow(180, Y1 + 110, 340, Y1 + 110, ACC, 1.5)
arrow(340, Y1 + 132, 180, Y1 + 132, ACC, 1.5)
over.append(word(260, Y1 + 98, 170, "its other-than, across", "center", 600, 10, 12, ACC))
over.append(word(260, Y1 + 146, 170, "its other-than, across", "center", 600, 10, 12, ACC))
over.append(word(60, Y1 + 186, 470, "whatever its along brings, at Exhibit ONE's cell:", "left", 600, 11.5, 14, INK))
for i, (al, res) in enumerate((("a 0", "its other-than surfacing: it inverts"), ("its other-than", "its other-than surfacing: it inverts"),
                               ("its own parity", "a + and a −, a 0 between: it inverts"))):
    yy = Y1 + 208 + 19 * i
    over.append(word(72, yy, 150, f"along, {al}", "left", 500, 11, 14, GREY))
    over.append(word(214, yy, 300, res, "left", 600, 11, 14, ACC))
notes(60, Y1 + 280, 470, ("● opened a 0 and a 1, the two invert together from moment 1, at all",
                          "  moments: a 0 and a 1 always, the 0+1 never separating"), gap=18)

# ================= 2 · the journey through the ten =================
X2 = 560
over.append(word(X2, Y1, 950, "2 · the journey through the ten, moments 0 to 9", weight=600, size=15))
over.append(word(X2, Y1 + 22, 950, "the 3 and the 4 bi-coupled · a column a moment · a cell a me 1, 0 pale, 1 dark · beneath, a 0 and a 1 or not", size=12, color=GREY))
CW, CH = 40, 22
for b_, (tag, lab) in enumerate((("a 0 and a 1", "opened a 0 and a 1 at their me 1s"), ("one parity", "opened at one parity at their me 1s"))):
    sizes, opening, m, rows = own["shown"][tag]
    y0 = Y1 + 64 + 132 * b_
    over.append(word(X2, y0 - 6, 600, lab, "left", 700, 12, 15, ACC if b_ == 0 else INK))
    for t_ in range(10):
        over.append(word(X2 + 120 + CW * t_ + (CW - 4) / 2, y0 + 12, CW, str(t_), "center", 600, 10, 12, GREY, NUM))
    for r_, nm in enumerate(("the 3's me 1", "the 4's me 1")):
        yy = y0 + 22 + CH * r_
        over.append(word(X2, yy + (CH - 4) / 2, 110, nm, "left", 600, 10.5, 13, INK))
        for t_ in range(10):
            v = rows[t_][r_]
            s.append(box(X2 + 120 + CW * t_, yy, CW - 4, CH - 4, PALE if v > 0 else DARK, INK, 0, 0))
            over.append(word(X2 + 120 + CW * t_ + (CW - 4) / 2, yy + (CH - 4) / 2, CW, bit(v), "center", 700, 11, 13, INK if v > 0 else "#ffffff"))
    yy = y0 + 22 + CH * 2 + 14
    over.append(word(X2, yy, 110, "a 0 and a 1", "left", 600, 10.5, 13, ACC))
    for t_ in range(10):
        ok_ = rows[t_][0] != rows[t_][1]
        s.append(dot(X2 + 120 + CW * t_ + (CW - 4) / 2, yy, 6, ACC if ok_ else "#ffffff", ACC if ok_ else GREY, 1.4))
    first = next(t_ for t_ in range(10) if rows[t_][0] != rows[t_][1])
    res = "a 0 and a 1 at all ten, and on: never separating" if first == 0 else f"one parity at 0 to {first - 1}, attaching at {first}, never separating after"
    over.append(word(X2 + 540, yy, 420, res, "left", 600, 10.5, 13, ACC if first == 0 else GREY))

# ================= 3 · executed, all openings =================
Y3 = 566
over.append(word(60, Y3, 520, f"3 · executed: all openings, two universes bi-coupled to 10 mes", weight=600, size=15))
over.append(word(60, Y3 + 22, 520, "any parity at any me, to the two and on", size=12, color=GREY))
TB = (("opened a 0 and a 1", "a 0 and a 1 at all moments", f"{T('a 0 and a 1 at all moments'):,} of {T('opened a 0 and a 1'):,}", True),
      ("opened at one parity", "attaching once, never separating after", f"{T('attaching once, never separating'):,}", False),
      ("opened at one parity", "never attaching", f"{T('never attaching')}", False),
      ("all", "separating and re-attaching", "none" if T("separating and re-attaching") == 0 else str(T("separating and re-attaching")), True))
for i, (a_, b_, c_, hot) in enumerate(TB):
    yy = Y3 + 62 + 30 * i
    s.append(box(54, yy - 12, 528, 24, TINT if hot else PALE, ACC if hot else INK, 1 if hot else 0, 0.6 if hot else 0, 4))
    over.append(word(64, yy, 150, a_, "left", 600, 11.2, 14, INK))
    over.append(word(214, yy, 260, b_, "left", 500, 11.2, 14, INK))
    over.append(word(574, yy, 110, c_, "right", 700, 11.2, 14, ACC if hot else INK, NUM))
nv = [(k_, v) for k_, v in TL.items() if isinstance(k_, str) is False]
notes(60, Y3 + 196, 520, ("● never attaching: openings of one parity; two even universes both",
                          "  inverting one to the next along; two of a kind with one opening",
                          f"● same-existing: opened a 0 and a 1, the two at their round of two",
                          f"  from moment 1, prior and next one way, now the other, all {T('opened a 0 and a 1'):,}"), gap=18)

# ================= 4 · the 440 joined round, and a partner's saying =================
XF = 620
over.append(word(XF, Y3, 890, "a partner's saying of 30 November, 07:55, as said", weight=600, size=15))
s.append(box(XF, Y3 + 18, 880, 56, WARM, ACC, 1, 0.5, 6))
for i, t in enumerate(("the ten between math and logic are 0-9. 0+1 is me-parity. this 0+1 bi-coupling needs to survive the journey through the ten",
                       "without separating and re attaching. this is same-existing. there are 440 other-thans in 0-17")):
    over.append(word(XF + 16, Y3 + 36 + 20 * i, 860, f"<em>{t}</em>", "left", 500, 12.4, 17, INK))
over.append(word(XF, Y3 + 98, 890, "4 · 440 other-thans: the 17 prime universes, 2 to 59, joined round", weight=600, size=15))
RCX, RCY, RR = XF + 116, Y3 + 210, 86
acc = 0
for i, p in enumerate(k.PRIMES):
    a0, a1 = -90 + 360 * acc / 440, -90 + 360 * (acc + p) / 440
    acc += p
    x0_, y0_ = RCX + RR * math.cos(math.radians(a0)), RCY + RR * math.sin(math.radians(a0))
    x1_, y1_ = RCX + RR * math.cos(math.radians(a1 - 0.6)), RCY + RR * math.sin(math.radians(a1 - 0.6))
    large = 1 if (a1 - a0) > 180 else 0
    s.append(f'<path d="M{x0_:.1f},{y0_:.1f} A{RR},{RR} 0 {large} 1 {x1_:.1f},{y1_:.1f}" stroke="{ACC if i % 2 == 0 else INK}" stroke-width="10" fill="none" stroke-opacity="{0.85 if i % 2 == 0 else 0.6}"></path>')
    am = math.radians((a0 + a1) / 2)
    if p >= 11:
        over.append(word(RCX + (RR + 18) * math.cos(am), RCY + (RR + 18) * math.sin(am), 26, str(p), "center", 600, 9.5, 11, INK, NUM))
over.append(word(RCX, RCY - 8, 80, "440", "center", 700, 22, 26, INK, NUM))
over.append(word(RCX, RCY + 14, 120, "mes, 17 universes", "center", 500, 10, 12, GREY))
RG = own["ring"]
r1 = RG["one − at me 1 apiece"]
notes(XF + 250, Y3 + 134, 640, ("● the 17 primes from 2 to 59 add to 440, Exhibit THIRTY's 347",
                                "● their universes linked one to the next at their me 1s, joined",
                                f"  round, from one − at me 1 apiece: the round of two from {r1[1]}",
                                "● all 440 mes invert at all moments, and the all-parity, −1",
                                "  raised to 440, an even number of other-thans, is same-existing",
                                "● and from one − at the 2's me 1 alone, from "
                                f"{RG['one − at the 2' + chr(39) + 's me 1'][1]}",
                                f"● drawn in none of the {own['boards']} ahead"), gap=19)

# ================= its title, its subtitle and its lines =================
title = (f'<div style="position: absolute; left: 0px; top: 918px; width: {W}px; height: 46px; line-height: 46px; text-align: center; {SANS}; font-weight: 600; '
         f'font-size: 32px; color: {INK}">A 0 and a 1 Bi-Coupled Through the Ten: Same-Existing</div>')
subtitle = (f'<div style="position: absolute; left: 0px; top: 964px; width: {W}px; height: 30px; line-height: 30px; text-align: center; {SANS}; font-weight: 600; '
            f'font-size: 21px; color: {ACC}">Opened Other-Than, Two Bi-Coupling Mes Invert Together at All Moments, Never Separating; the 440 Joined Round, Given</div>')
caption = (f'<div style="position: absolute; left: 0px; top: 1004px; width: {W}px; height: 108px; line-height: 27px; text-align: center; {SANS}; font-size: 17px; color: {GREY}">'
           f"A + a 0 and a − a 1: two universes bi-coupled, their me 1s opened a 0 and a 1, are a 0 and a 1 at all moments, all {T('opened a 0 and a 1'):,} openings to 10 mes.<br>"
           "Both have the other's other-than reaching them across: both invert whatever their along brings, together from moment 1.<br>"
           "Opened at one parity they attach once or never, and none separates and re-attaches: the 0+1 bi-coupling survives the journey, same-existing.<br>"
           "The 17 primes from 2 to 59 add to 440: joined round, all 440 mes invert at all moments, the all-parity, −1 raised to 440, same-existing.</div>")
ARIA = ("Four parts, a sentence and a table. Two squares with arrows between them. Two grids of two rows of cells with circles beneath. A table of four "
        "rows. A circle of seventeen arcs. A boxed sentence.")
svg = (f'<svg role="img" aria-label="{ARIA}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; width: {W}px; height: {H}px">'
       + "".join(s) + "</svg>").replace(ACC, "{{accent}}")
props = {"accent": {"editor": "color", "default": DEFAULT_ACCENT, "options": [DEFAULT_ACCENT, "#1d4ed8", "#0f766e", "#7c3aed"]}, "$preview": {"width": W, "height": H}}
body = svg + "\n" + "\n".join(over).replace(ACC, "{{accent}}") + "\n" + title + "\n" + subtitle.replace(ACC, "{{accent}}") + "\n" + caption
html_ = page("A 0 and a 1 Bi-Coupled Through the Ten: Same-Existing", W, H, body, json.dumps(props, ensure_ascii=False))
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
open(os.path.join(OUT, "Draft91.dc.html"), "w", encoding="utf-8").write(html_)
pv = (f'<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>'
      f'<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #ffffff; {SANS}; color: {INK}">'
      + body.replace("{{accent}}", DEFAULT_ACCENT) + '</div></body></html>')
open(os.path.join(WORK, "draft91_preview.html"), "w", encoding="utf-8").write(pv)
words = re.sub(r"</?em>", "*", re.sub(r"<svg.*?</svg>", "", body, flags=re.S))
words = [re.sub(r"<[^>]+>", "", w).strip() for w in re.sub(r"<br>", "\n", re.sub(r"</div>", "\n", words)).split("\n")]
open(os.path.join(WORK, "draft91_words.md"), "w", encoding="utf-8").write("\n".join(w for w in words if w) + "\n")
print(len(html_), "bytes;", len([w for w in words if w]), "lines of words")


