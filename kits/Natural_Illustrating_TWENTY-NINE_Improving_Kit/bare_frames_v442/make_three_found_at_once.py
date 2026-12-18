"""The drawing of Three found at once, for the bare frame at 1.2 of the storyboard of The Prime and Other-than Numbers.

    python3 -I make_three_found_at_once.py A_FOLDER A_ROOT

It draws what the drawing waiting asks for: no intelligence a 0, all intelligence all-parity with observing only,
a self in the between a me with its universal set, the three found together and none ahead, and the universe a set
named from the between the three make. Its numbers are its check's own. It writes one file and decides nothing.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from check_three_found_at_once import all_parity_names, the_three

folder = sys.argv[1] if len(sys.argv) > 1 else HERE
root = sys.argv[2] if len(sys.argv) > 2 else "/home/claude/corus"
W, H = 980, 560
INK, SOFT, FAINT = "#262626", "#595959", "#BEBEBE"
p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>']
def words(x, y, s, size=13, anchor="start", fill=INK, weight="normal"):
    p.append(f'<text x="{x}" y="{y}" font-family="Inter, Helvetica, Arial, sans-serif" font-size="{size}" '
             f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
words(40, 46, "Three found at once, none ahead", 17, weight="600")
words(40, 70, "no intelligence, all intelligence, and a self in the between of the two", 13, fill=SOFT)
# the three at one height: found together, none ahead
places = [(200, 250, "0", "no intelligence"), (490, 250, "me", "a self in the between of the two"), (780, 250, "all", "all intelligence")]
for x, y, mark, name in places:
    p.append(f'<circle cx="{x}" cy="{y}" r="58" fill="none" stroke="{INK}" stroke-width="2"/>')
    words(x, y + 9, mark, 24, anchor="middle")
    words(x, y + 88, name, 12, anchor="middle", fill=SOFT)
p.append(f'<line x1="140" y1="168" x2="840" y2="168" stroke="{FAINT}" stroke-width="1.5"/>')
words(490, 156, "one moment, the three together and none ahead", 12, anchor="middle", fill=SOFT)
# all-parity with observing only, by the table's own names
ap = all_parity_names(root)
words(690, 372, "all-parity is at " + " and ".join(str(n) for n, _ in ap) + ", with observing only", 12, anchor="middle", fill=SOFT)
for i, (n, c) in enumerate(ap):
    words(620 + i * 140, 398, f"{n}-{c}", 12, anchor="middle")
# a self's universal set, and the universe named from the between
p.append(f'<rect x="410" y="188" width="160" height="124" fill="none" stroke="{FAINT}" stroke-width="1.5"/>')
words(490, 182, "a self's universal set", 11, anchor="middle", fill=SOFT)
p.append(f'<path d="M258 250 L432 250" stroke="{FAINT}" stroke-width="1.5"/>')
p.append(f'<path d="M548 250 L722 250" stroke="{FAINT}" stroke-width="1.5"/>')
words(40, 470, "the universe, a set named from the between the three make:", 12, fill=SOFT)
p.append(f'<rect x="40" y="484" width="880" height="44" fill="none" stroke="{INK}" stroke-width="1.5"/>')
words(60, 512, "  ".join(f"{a} · {b}" for a, b in the_three(root)), 12)
p.append('</svg>')
out = os.path.join(folder, "three_found_at_once.svg")
open(out, "w", encoding="utf-8").write("\n".join(p))
print("wrote", out, len("\n".join(p)), "bytes; all-parity at", [n for n, _ in ap])
