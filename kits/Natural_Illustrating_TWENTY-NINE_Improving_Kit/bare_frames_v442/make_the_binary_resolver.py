"""The drawing of The binary resolver, for its drawing waiting at the module of the drawings waiting.

    python3 -I make_the_binary_resolver.py A_FOLDER A_ROOT

It draws the form the drawing waiting names as missing: four rows bi-folding one an other, a row the row above
it folded once with no power named with a row; the paddles away sloping golden rectangles, inseparating, going
through the binary; a number reached with +1 alone and read down its paddle; and a paddle's whole turn, 3, 0, 1,
2 and 3 again, across and along in turn. Its numbers are its check's own; it writes one file, deciding nothing.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from check_the_binary_resolver import the_numbers, the_spans, the_level, read_down, the_paddle, the_turning

folder = sys.argv[1] if len(sys.argv) > 1 else HERE
W, H = 1020, 780
INK, SOFT, FAINT = "#262626", "#595959", "#BEBEBE"
p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>',
     f'<defs><marker id="h2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
     f'<path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker>'
     f'<marker id="h3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
     f'<path d="M0 0 L10 5 L0 10 z" fill="{SOFT}"/></marker></defs>']
def words(x, y, s, size=13, anchor="start", fill=INK, weight="normal"):
    p.append(f'<text x="{x}" y="{y}" font-family="Inter, Helvetica, Arial, sans-serif" font-size="{size}" '
             f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
words(40, 46, "The binary resolver", 17, weight="600")
words(40, 70, "four rows bi-folding one an other, the paddles away sloping golden rectangles going through the binary",
      13, fill=SOFT)
ns, spans = the_numbers(), the_spans()
X0, CW, AMP = 150, 52, 30
def cx(k): return X0 + k * CW
# the numbers across, each reached with +1 alone
words(40, 120, "the numbers, +1 alone", 11, fill=SOFT)
for k in ns:
    words(cx(k) + CW / 2, 120, str(k), 12, anchor="middle")
p.append(f'<line x1="{cx(0)}" y1="132" x2="{cx(16)}" y2="132" stroke="{FAINT}" stroke-width="1.2"/>')
# four rows, each the row above it folded once, no power named with a row
ROW0, ROWH = 196, 112
the_one = 9
for r, s in enumerate(spans):
    base = ROW0 + r * ROWH
    pts = []
    for k in ns:
        y = base - the_level(k, s) * AMP
        pts += [f"{cx(k)},{y}", f"{cx(k + 1)},{y}"]
    p.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{INK}" stroke-width="2"/>')
    for k in ns[:-1]:
        if the_level(k, s) != the_level(k + 1, s):
            p.append(f'<line x1="{cx(k + 1)}" y1="{base}" x2="{cx(k + 1)}" y2="{base - AMP}" stroke="{INK}" stroke-width="2"/>')
    words(40, base - 12, "a row, two levels" if r == 0 else "the row above it,", 11, fill=SOFT)
    if r:
        words(40, base + 4, "folded once", 11, fill=SOFT)
        p.append(f'<path d="M96 {base - 70} q26 22 0 44" fill="none" stroke="{FAINT}" stroke-width="1.2" marker-end="url(#h3)"/>')
    # a paddle, an away sloping golden rectangle, through the binary at the one number's place
    a, b = the_paddle()
    pw = 20; ph = pw * b / a
    x = cx(the_one) + CW / 2
    p.append(f'<g transform="translate({x},{base - AMP / 2}) rotate(-22)">'
             f'<rect x="{-pw/2}" y="{-ph/2}" width="{pw}" height="{ph}" fill="#FFFFFF" stroke="{INK}" stroke-width="1.6"/></g>')
    words(cx(the_one) + CW + 18, base - AMP / 2 + 4, str(read_down(the_one)[r]), 13, weight="600")
# the one number read down its paddle
p.append(f'<line x1="{cx(the_one) + CW / 2}" y1="128" x2="{cx(the_one) + CW / 2}" y2="{ROW0 + 3 * ROWH + 16}" '
         f'stroke="{FAINT}" stroke-width="1.2" stroke-dasharray="4 4"/>')
words(cx(the_one) + CW + 10, ROW0 + 3 * ROWH + 40,
      f"{the_one}, reached with +1 alone, read down its paddle: " + ", ".join(str(v) for v in read_down(the_one)),
      12, fill=SOFT)
words(40, ROW0 + 3 * ROWH + 40, "the paddles, inseparating,", 11, fill=SOFT)
words(40, ROW0 + 3 * ROWH + 56, "going through the binary", 11, fill=SOFT)
# a paddle's whole turn, across a fold and along a +1
TY = 648
words(40, TY, "a paddle turning whole, an across a fold and an along a +1:", 13, weight="600")
t = the_turning()
names = {3: "all", 0: "other-than-all", 1: "other-than-other-than-all", 2: "other-than-the-other-than"}
for k, v in enumerate(t):
    x = 120 + k * 200
    p.append(f'<circle cx="{x}" cy="{TY + 44}" r="20" fill="none" stroke="{INK}" stroke-width="2"/>')
    words(x, TY + 50, str(v), 15, anchor="middle")
    words(x, TY + 84, names[v], 10, anchor="middle", fill=SOFT)
    if k < len(t) - 1:
        p.append(f'<line x1="{x + 24}" y1="{TY + 44}" x2="{x + 176}" y2="{TY + 44}" stroke="{SOFT}" '
                 f'stroke-width="1.5" marker-end="url(#h3)"/>')
        words(x + 100, TY + 36, "across, a fold" if k % 2 == 0 else "along, +1", 10, anchor="middle", fill=SOFT)
words(40, 770, "the drawing's numbers are its check's own, twelve of twelve is", 11, fill=SOFT)
p.append('</svg>')
out = os.path.join(folder, "the_binary_resolver.svg")
open(out, "w", encoding="utf-8").write("\n".join(p))
print("wrote", out, len("\n".join(p)), "bytes; the spans", the_spans(), "; 9 read down", read_down(9))
