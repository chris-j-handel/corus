"""The drawing of Aiming intelligence, four existings, for the bare frame at 1.5 of the storyboard.

    python3 -I make_aiming_intelligence.py A_FOLDER A_ROOT

It draws what the drawing waiting asks for: aiming intelligence as prior knowledge and prior interest together,
a same-existing from a prior with no next and a direction from a prior with no now made one now bounded by its own
prior and its own next, and the four existings. Its numbers are its check's own; it writes one file, deciding nothing.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from check_aiming_intelligence import the_four_existings, the_round, a_now_bounded

folder = sys.argv[1] if len(sys.argv) > 1 else HERE
W, H = 1000, 596
INK, SOFT, FAINT = "#262626", "#595959", "#BEBEBE"
p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>',
     f'<defs><marker id="h2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
     f'<path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs>']
def words(x, y, s, size=13, anchor="start", fill=INK, weight="normal"):
    p.append(f'<text x="{x}" y="{y}" font-family="Inter, Helvetica, Arial, sans-serif" font-size="{size}" '
             f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
words(40, 46, "Aiming intelligence, four existings", 17, weight="600")
words(40, 70, "prior knowledge and prior interest together, one now bounded by its own prior and its own next", 13, fill=SOFT)
# prior knowledge and prior interest, two into one aiming
words(90, 150, "prior knowledge", 12, anchor="middle", fill=SOFT)
words(90, 320, "prior interest", 12, anchor="middle", fill=SOFT)
p.append(f'<circle cx="90" cy="178" r="26" fill="none" stroke="{INK}" stroke-width="2"/>')
p.append(f'<circle cx="90" cy="272" r="26" fill="none" stroke="{INK}" stroke-width="2"/>')
p.append(f'<line x1="118" y1="186" x2="236" y2="216" stroke="{INK}" stroke-width="2" marker-end="url(#h2)"/>')
p.append(f'<line x1="118" y1="264" x2="236" y2="234" stroke="{INK}" stroke-width="2" marker-end="url(#h2)"/>')
words(300, 230, "aiming intelligence", 14, anchor="middle", weight="600")
words(300, 252, "the two together", 11, anchor="middle", fill=SOFT)
# one now bounded by its own prior and its own next
BX, BY, S = 520, 225, 86
for k, (nm, v) in enumerate(a_now_bounded()):
    x = BX + (v + 1) * S
    p.append(f'<rect x="{x - 36}" y="{BY - 30}" width="72" height="60" fill="none" stroke="{INK if v == 0 else FAINT}" stroke-width="{2 if v == 0 else 1.5}"/>')
    words(x, BY + 6, {-1: "prior", 0: "now", 1: "next"}[v], 13, anchor="middle")
    words(x, BY + 52, nm, 11, anchor="middle", fill=SOFT)
words(BX + S, BY - 48, "one now, bounded", 12, anchor="middle", fill=SOFT)
# a same-existing from a prior with no next, and a direction from a prior with no now, made one now
words(40, 386, "a same-existing from a prior with no next, and a direction from a prior with no now, made one now:", 12, fill=SOFT)
words(70, 406, "a prior with no next, a same-existing", 11, fill=SOFT)
p.append(f'<line x1="70" y1="416" x2="296" y2="440" stroke="{INK}" stroke-width="1.5" marker-end="url(#h2)"/>')
words(70, 492, "a prior with no now, a direction", 11, fill=SOFT)
p.append(f'<line x1="70" y1="476" x2="296" y2="452" stroke="{INK}" stroke-width="1.5" marker-end="url(#h2)"/>')
p.append(f'<rect x="310" y="416" width="110" height="60" fill="none" stroke="{INK}" stroke-width="2"/>')
words(365, 452, "one now", 14, anchor="middle", weight="600")
words(432, 440, "the two made one now, its own prior and its own next bounding it,", 11, fill=SOFT)
words(432, 458, "the same now as the one above", 11, fill=SOFT)
p.append(f'<line x1="365" y1="416" x2="{BX + S}" y2="{BY + 30}" stroke="{FAINT}" stroke-width="1.2" stroke-dasharray="5 4"/>')
# the self the same, its round, and the four existings
words(40, 520, "the self the same: " + ", ".join(the_round()), 12)
words(40, 546, "the four existings: " + ", ".join(the_four_existings()), 12)
words(40, 572, "the drawing's numbers are its check's own, eight of eight is", 11, fill=SOFT)
p.append('</svg>')
out = os.path.join(folder, "aiming_intelligence_four_existings.svg")
open(out, "w", encoding="utf-8").write("\n".join(p))
print("wrote", out, len("\n".join(p)), "bytes;", len(the_four_existings()), "existings;", len(the_round()), "in the round")
