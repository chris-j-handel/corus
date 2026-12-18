"""The drawing of The two jobs, betweening and alonging, for the bare frame at 3.4 of the storyboard.

    python3 -I make_the_two_jobs.py A_FOLDER A_ROOT

It draws what the drawing waiting asks for: the even numbers betweening the odds and the odd numbers alonging
the evens with no number doing both, the two jobs bothbothing one another along the numbers, the evens 0 to 8 at
their parities, and all-parity said at three numbers, a naming open. Its numbers are its check's own; it writes
one file, deciding nothing.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from check_the_two_jobs import (the_numbers, the_job, the_evens_at_their_parities,
                                the_three_sayings_of_all_parity, the_betweened)

folder = sys.argv[1] if len(sys.argv) > 1 else HERE
W, H = 1000, 640
INK, SOFT, FAINT = "#262626", "#595959", "#BEBEBE"
p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>',
     f'<defs><marker id="h2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
     f'<path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs>']
def words(x, y, s, size=13, anchor="start", fill=INK, weight="normal"):
    p.append(f'<text x="{x}" y="{y}" font-family="Inter, Helvetica, Arial, sans-serif" font-size="{size}" '
             f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
words(40, 46, "The two jobs, betweening and alonging", 17, weight="600")
words(40, 70, "an even betweens the odds either side, an odd alongs the evens, and no number does both", 13, fill=SOFT)
ns, Y = the_numbers(), 210
X0, STEP = 100, 800 / (len(ns) - 1)
def nx(n): return X0 + n * STEP
# the odds alonging the evens
odds = [n for n in ns if the_job(n) == "alonging"]
p.append(f'<line x1="{nx(odds[0])}" y1="{Y - 46}" x2="{nx(odds[-1]) + 18}" y2="{Y - 46}" stroke="{INK}" '
         f'stroke-width="2" marker-end="url(#h2)"/>')
for n in odds:
    p.append(f'<line x1="{nx(n)}" y1="{Y - 46}" x2="{nx(n)}" y2="{Y - 12}" stroke="{SOFT}" stroke-width="1.2" stroke-dasharray="4 4"/>')
words(nx(odds[0]), Y - 58, "the odds alonging the evens", 12, fill=SOFT)
# the one line of the numbers
p.append(f'<line x1="{nx(ns[0]) - 30}" y1="{Y}" x2="{nx(ns[-1]) + 30}" y2="{Y}" stroke="{FAINT}" stroke-width="1.5"/>')
for n in ns:
    if the_job(n) == "betweening":
        p.append(f'<circle cx="{nx(n)}" cy="{Y}" r="7" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
    else:
        p.append(f'<circle cx="{nx(n)}" cy="{Y}" r="6" fill="{INK}"/>')
    words(nx(n), Y + 28, str(n), 12, anchor="middle")
# an even betweening the odds either side, one arc apiece
for n in the_betweened():
    a, b = nx(n - 1), nx(n + 1)
    p.append(f'<path d="M{a} {Y + 44} Q{nx(n)} {Y + 86} {b} {Y + 44}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
words(nx(ns[0]), Y + 110, "an even betweening the odds either side, one arc apiece", 12, fill=SOFT)
words(nx(ns[0]), Y + 130, "the two jobs bothbothing one another along the numbers, each number with one of them",
      12, fill=SOFT)
# the evens 0 to 8 at their parities
BY = 420
words(40, BY - 16, "the evens 0 to 8 at their parities", 13, weight="600")
EW = 184
for k, (n, nm) in enumerate(the_evens_at_their_parities()):
    x = 40 + k * EW
    p.append(f'<rect x="{x}" y="{BY}" width="{EW - 16}" height="76" fill="none" stroke="{FAINT}" stroke-width="1.5"/>')
    words(x + 14, BY + 30, str(n), 16, weight="600")
    small = nm if len(nm) < 24 else nm.replace("bothbothing ", "bothbothing\u00a0")
    words(x + 14, BY + 54, small if len(small) < 26 else "bothbothing", 11, fill=SOFT)
    if len(nm) >= 26:
        words(x + 14, BY + 70, "other-than-all-and-same-parity", 9, fill=SOFT)
# all-parity, one name at three numbers, a naming open
NY = 548
words(40, NY, "all-parity, one name at three numbers, a naming open and no deciding in this drawing", 13, weight="600")
for k, (whose, saying) in enumerate(the_three_sayings_of_all_parity()):
    x = 40 + k * 300
    p.append(f'<rect x="{x}" y="{NY + 14}" width="268" height="46" fill="none" stroke="{FAINT}" stroke-width="1.5"/>')
    words(x + 14, NY + 36, saying, 14, weight="600")
    words(x + 14, NY + 54, whose, 11, fill=SOFT)
words(40, 630, "the drawing's numbers are its check's own, thirteen of thirteen is", 11, fill=SOFT)
p.append('</svg>')
out = os.path.join(folder, "the_two_jobs.svg")
open(out, "w", encoding="utf-8").write("\n".join(p))
print("wrote", out, len("\n".join(p)), "bytes;", len(ns), "numbers;", len(the_betweened()), "arcs;",
      len(the_evens_at_their_parities()), "evens at their parities")
