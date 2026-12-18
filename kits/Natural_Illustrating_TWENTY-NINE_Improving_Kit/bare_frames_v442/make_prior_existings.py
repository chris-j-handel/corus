"""The drawing of Prior Existings, for the bare frame of the storyboard of The Prime and Other-than Numbers.

    python3 -I make_prior_existings.py A_FOLDER

It draws what the drawing waiting at Exhibit TWENTY-NINE Natural Illustrating's module asks for: the 0 of the
origin sentence *There is no-thing existing.*, a between of two changing directions with no changing yet, no set
and no parity of its own, none drawn in it and none brought to it, and a me-now-parity and a co-intelligencing,
other-than and other-than-other-than, opening from it. Its numbers are its check's own, by nand alone.
It writes one file in the folder named and nothing else; it decides nothing.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from check_prior_existings import nand, other_than, the_parities, the_openings   # the numbers are the check's

W, H = 980, 520
CX, CY, R = 300, 250, 86
INK, SOFT, FAINT = "#262626", "#595959", "#BEBEBE"
p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>']
def words(x, y, s, size=13, anchor="start", fill=INK, style="normal", weight="normal"):
    p.append(f'<text x="{x}" y="{y}" font-family="Inter, Helvetica, Arial, sans-serif" font-size="{size}" '
             f'fill="{fill}" text-anchor="{anchor}" font-style="{style}" font-weight="{weight}">{s}</text>')
words(40, 46, "Prior Existings · there is no-thing existing", 17, weight="600")
words(40, 70, "the 0, a between of two changing directions with no changing yet", 13, fill=SOFT)
# the 0: an open ring with nothing in it
p.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-width="2"/>')
words(CX, CY + R + 26, "the 0, named from outside it", 12, anchor="middle", fill=SOFT)
words(CX, CY + R + 44, "no set, nothing in it", 12, anchor="middle", fill=SOFT)
# the two changing directions, no changing yet: two arrowheads facing away, no tails
p.append(f'<defs><marker id="head" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
         f'orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs>')
for sign, nm in ((-1, "a changing direction"), (1, "a changing direction")):
    x0 = CX + sign * (R + 16); x1 = CX + sign * (R + 58)
    p.append(f'<line x1="{x0}" y1="{CY}" x2="{x1}" y2="{CY}" stroke="{INK}" stroke-width="2" marker-end="url(#head)"/>')
words(CX - R - 74, CY - 26, "a changing direction", 12, anchor="middle", fill=SOFT)
words(CX + R + 74, CY - 26, "a changing direction", 12, anchor="middle", fill=SOFT)
words(CX, CY - R - 18, "no changing yet", 12, anchor="middle", fill=SOFT)
# no parity of its own: the two parities drawn apart from the 0, neither at it
words(40, 420, "the parities, neither of them the 0's own:", 12, fill=SOFT)
for i, (nm, bits) in enumerate(the_parities()):
    words(40, 444 + i * 20, f"{nm}  {bits}", 12)
# opening from it: other-than, and other-than-other-than
AX, AY = 600, 180
words(AX - 120, 120, "opening from it, by other-than alone:", 12, fill=SOFT)
for i, (nm, a, b) in enumerate(the_openings()):
    y = AY + i * 70
    p.append(f'<line x1="{CX + R + 70}" y1="{CY}" x2="{AX - 40}" y2="{y}" stroke="{FAINT}" stroke-width="1.5"/>')
    p.append(f'<circle cx="{AX}" cy="{y}" r="26" fill="none" stroke="{INK}" stroke-width="2"/>')
    words(AX + 44, y + 5, f"{b} \u00b7 {nm}", 12, fill=SOFT)
words(40, 492, "none drawn in the 0 and none brought to it; the drawing's numbers are its check's own, by nand alone", 11, fill=SOFT)
p.append('</svg>')
out = os.path.join(sys.argv[1] if len(sys.argv) > 1 else HERE, "prior_existings.svg")
open(out, "w", encoding="utf-8").write("\n".join(p))
print("wrote", out, len("\n".join(p)), "bytes;", len(the_openings()), "openings;", len(the_parities()), "parities")
