"""The drawing of A number a location, and one set of numbers, for the bare frame at 2.3 of the storyboard.

    python3 -I make_a_number_a_location.py A_FOLDER A_ROOT

It draws what the drawing waiting asks for: the numbers one sequencing from no thing with both directions in it,
a number one location of it, an observing of a number that one number, the set of all existing integers that one
set, and no product drawn as a location. Its numbers are its check's own; it writes one file, deciding nothing.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from check_a_number_a_location import the_places, the_two_directions, the_observed, the_area

folder = sys.argv[1] if len(sys.argv) > 1 else HERE
W, H = 1000, 520
INK, SOFT, FAINT = "#262626", "#595959", "#BEBEBE"
p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>',
     f'<defs><marker id="h2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
     f'<path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker>'
     f'<marker id="h3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
     f'<path d="M0 0 L10 5 L0 10 z" fill="{SOFT}"/></marker>'
     f'<marker id="h1" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
     f'<path d="M10 0 L0 5 L10 10 z" fill="{INK}"/></marker></defs>']
def words(x, y, s, size=13, anchor="start", fill=INK, weight="normal"):
    p.append(f'<text x="{x}" y="{y}" font-family="Inter, Helvetica, Arial, sans-serif" font-size="{size}" '
             f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
words(40, 46, "A number a location, and one set of numbers", 17, weight="600")
words(40, 70, "one sequencing from no thing, both directions in it, a number one location of it", 13, fill=SOFT)
pl, Y = the_places(), 300
X0, STEP = 120, 47.5
def place_x(n): return X0 + (n - pl[0]) * STEP
# the set of all existing integers, one set, open either way
p.append(f'<line x1="78" y1="214" x2="922" y2="214" stroke="{FAINT}" stroke-width="1.5"/>')
p.append(f'<line x1="78" y1="372" x2="922" y2="372" stroke="{FAINT}" stroke-width="1.5"/>')
words(78, 200, "one set, all existing integers, no last either way", 12, fill=SOFT)
# the one sequencing, both directions in it
p.append(f'<line x1="{place_x(pl[0]) - 34}" y1="{Y}" x2="{place_x(pl[-1]) + 34}" y2="{Y}" stroke="{INK}" '
         f'stroke-width="2" marker-start="url(#h1)" marker-end="url(#h2)"/>')
for n in pl:
    x = place_x(n)
    if n == 0:
        p.append(f'<circle cx="{x}" cy="{Y}" r="9" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
    else:
        p.append(f'<line x1="{x}" y1="{Y - 8}" x2="{x}" y2="{Y + 8}" stroke="{INK}" stroke-width="2"/>')
    words(x, Y + 30, ("\u2212" + str(-n)) if n < 0 else str(n), 12, anchor="middle",
          fill=INK if n else SOFT)
words(place_x(0), Y + 50, "no thing", 11, anchor="middle", fill=SOFT)
# both directions, each a direction and no location
for nm, v in the_two_directions():
    x1, x2 = place_x(0) + 14 * v, place_x(0) + 2.1 * STEP * v
    p.append(f'<line x1="{x1}" y1="{Y - 40}" x2="{x2}" y2="{Y - 40}" stroke="{SOFT}" stroke-width="1.5" '
             f'stroke-dasharray="5 4" marker-end="url(#h3)"/>')
    words(x2 + 8 * v, Y - 48, nm, 12, anchor="start" if v > 0 else "end", fill=SOFT)
words(place_x(0), Y - 64, "each a direction and no location", 11, anchor="middle", fill=SOFT)
# an observing of a number is that one number
ob = the_observed()
p.append(f'<circle cx="{place_x(ob)}" cy="{Y}" r="15" fill="none" stroke="{INK}" stroke-width="2"/>')
p.append(f'<line x1="{place_x(ob) + 30}" y1="{Y + 72}" x2="{place_x(ob) + 13}" y2="{Y + 11}" stroke="{INK}" '
         f'stroke-width="1.5" marker-end="url(#h2)"/>')
words(place_x(ob) + 30, Y + 92, "an observing", 12, anchor="middle")
words(place_x(ob) + 30, Y + 110, "that one number", 11, anchor="middle", fill=SOFT)
# a multiplying, an area read on the surface and no location of its own
a, b, r = the_area()
AX, AY, C = 150, 90, 22
for i in range(a):
    for j in range(b):
        p.append(f'<rect x="{AX + i * C}" y="{AY + j * C}" width="{C}" height="{C}" fill="none" '
                 f'stroke="{FAINT}" stroke-width="1.5"/>')
words(AX + a * C + 14, AY + 20, f"{a} by {b}, an area read on the surface", 12, fill=SOFT)
words(AX + a * C + 14, AY + 40, f"its reading {r} is a location like each other location,", 12, fill=SOFT)
words(AX + a * C + 14, AY + 60, "and no product is drawn as a location of its own", 12, fill=SOFT)
words(40, 494, f"the drawing's numbers are its check's own, eleven of eleven is", 11, fill=SOFT)
p.append('</svg>')
out = os.path.join(folder, "a_number_a_location.svg")
open(out, "w", encoding="utf-8").write("\n".join(p))
print("wrote", out, len("\n".join(p)), "bytes;", len(pl), "places; the observing at", the_observed(),
      "; the area", the_area())
