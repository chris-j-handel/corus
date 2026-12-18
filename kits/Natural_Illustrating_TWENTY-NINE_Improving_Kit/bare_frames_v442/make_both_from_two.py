"""The drawing of Both from two, for the bare frame at 4.3 of the storyboard.

    python3 -I make_both_from_two.py A_FOLDER A_ROOT

It draws what the drawing waiting asks for: a prime and an other-than opening together at 2 with the
alternation, neither existing without the other, and no location at 0 and 1 prime or other-than, the 0 no thing
and the 1 a direction. Its numbers are its check's own; it writes one file, deciding nothing.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from check_both_from_two import the_numbers, the_arrivings, the_naming, the_opening, the_one_observing

folder = sys.argv[1] if len(sys.argv) > 1 else HERE
W, H = 1000, 560
INK, SOFT, FAINT = "#262626", "#595959", "#BEBEBE"
p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>',
     f'<defs><marker id="h2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
     f'<path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs>']
def words(x, y, s, size=13, anchor="start", fill=INK, weight="normal"):
    p.append(f'<text x="{x}" y="{y}" font-family="Inter, Helvetica, Arial, sans-serif" font-size="{size}" '
             f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
words(40, 46, "Both from two", 17, weight="600")
words(40, 70, "neither a prime nor an other-than is existing without the other, and at 2 both open together",
      13, fill=SOFT)
ns = the_numbers()
at = the_arrivings(max(ns))
Y, X0, STEP = 300, 110, 790 / (len(ns) - 1)
def nx(n): return X0 + n * STEP
UP, DOWN = Y - 56, Y + 56
words(40, UP + 5, "a prime", 12, fill=SOFT)
words(40, DOWN + 5, "an other-than", 12, fill=SOFT)
# 0 and 1, no location of the two
p.append(f'<rect x="{nx(0) - 24}" y="{Y - 26}" width="{STEP + 48}" height="52" fill="none" stroke="{FAINT}" '
         f'stroke-width="1.5" stroke-dasharray="5 4"/>')
words(nx(0) - 24, Y + 100, "no location of the two:", 11, fill=SOFT)
words(nx(0) - 24, Y + 116, "the 0 no thing, the 1 a direction", 11, fill=SOFT)
# the one line and each number at its own naming
p.append(f'<line x1="{nx(0) - 46}" y1="{Y}" x2="{nx(ns[-1]) + 34}" y2="{Y}" stroke="{FAINT}" stroke-width="1.5"/>')
for n in ns:
    nm = the_naming(n, at)
    words(nx(n), Y + 5, str(n), 12, anchor="middle", fill=INK if nm != "no location" else SOFT)
    if nm == "a prime":
        p.append(f'<line x1="{nx(n)}" y1="{Y - 14}" x2="{nx(n)}" y2="{UP + 12}" stroke="{FAINT}" stroke-width="1.2"/>')
        p.append(f'<circle cx="{nx(n)}" cy="{UP}" r="9" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
    elif nm == "an other-than":
        p.append(f'<line x1="{nx(n)}" y1="{Y + 14}" x2="{nx(n)}" y2="{DOWN - 10}" stroke="{FAINT}" stroke-width="1.2"/>')
        p.append(f'<rect x="{nx(n) - 8}" y="{DOWN - 8}" width="16" height="16" fill="{INK}"/>')
# at 2 both open together, with the alternation
pr0, ot0 = the_opening()
p.append(f'<line x1="{nx(pr0)}" y1="{UP - 46}" x2="{nx(pr0)}" y2="{DOWN + 24}" stroke="{SOFT}" '
         f'stroke-width="1.5" stroke-dasharray="5 4"/>')
words(nx(pr0) + 12, UP - 50, f"at {pr0} the alternation is, and both open together", 12, fill=SOFT)
words(nx(pr0) + 14, UP - 22, "the first prime", 11, fill=SOFT)
words(nx(ot0) - 8, DOWN + 32, f"the first other-than, {pr0}'s own arriving", 11, fill=SOFT)
# one observing names a prime and names its other-than number together
pn, on, lp = the_one_observing()
OY = DOWN + 86
p.append(f'<circle cx="{(nx(pn) + nx(on)) / 2}" cy="{OY}" r="11" fill="none" stroke="{INK}" stroke-width="2"/>')
p.append(f'<line x1="{(nx(pn) + nx(on)) / 2 - 6}" y1="{OY - 9}" x2="{nx(on)}" y2="{DOWN + 16}" stroke="{INK}" '
         f'stroke-width="1.5" marker-end="url(#h2)"/>')
p.append(f'<line x1="{(nx(pn) + nx(on)) / 2 + 6}" y1="{OY - 9}" x2="{nx(pn)}" y2="{UP + 18}" stroke="{INK}" '
         f'stroke-width="1.5" marker-end="url(#h2)"/>')
words(40, OY + 4, f"one observing names {pn} a prime, no loop arriving at it, and {on} an other-than, "
                  f"the loop of {lp} arriving at it, in one act", 12, fill=SOFT)
words(40, 524, "the drawing's numbers are its check's own, thirteen of thirteen is", 11, fill=SOFT)
p.append('</svg>')
out = os.path.join(folder, "both_from_two.svg")
open(out, "w", encoding="utf-8").write("\n".join(p))
print("wrote", out, len("\n".join(p)), "bytes;", len(ns), "numbers; the primes",
      [n for n in ns if the_naming(n, at) == "a prime"])
