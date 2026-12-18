"""The drawing of Checked by calculation, a maker beside each, for the bare frame at 8.2 of the storyboard.

    python3 -I make_checked_by_calculation.py A_FOLDER A_ROOT

It draws what the drawing waiting asks for: 8.2's eight checks as eight small panels, a check with its maker
beside it and its returned record under it, all eight executed now as is. Its sentences are the document's own
and its records its check's own; it writes one file, deciding nothing.
"""
import os, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from check_checked_by_calculation import the_eight, the_records

folder = sys.argv[1] if len(sys.argv) > 1 else HERE
root = sys.argv[2] if len(sys.argv) > 2 else "/home/claude/corus"
W, H = 1000, 772
INK, SOFT, FAINT = "#262626", "#595959", "#BEBEBE"
MONO = "SFMono-Regular, Menlo, Consolas, monospace"
p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>']
def words(x, y, s, size=13, anchor="start", fill=INK, weight="normal", fam=None):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    p.append(f'<text x="{x}" y="{y}" font-family="{fam or "Inter, Helvetica, Arial, sans-serif"}" '
             f'font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
words(40, 46, "Checked by calculation, a maker beside each", 17, weight="600")
words(40, 70, "the eight of 8.2, each with its maker and its returned record, executed now as is", 13, fill=SOFT)
eight, recs = the_eight(root), the_records(root)
PW, PH, GX, GY = 450, 152, 40, 98
for k, ((checked, by), rec) in enumerate(zip(eight, recs)):
    x = GX + (k % 2) * (PW + 20)
    y = GY + (k // 2) * (PH + 10)
    p.append(f'<rect x="{x}" y="{y}" width="{PW}" height="{PH}" fill="none" stroke="{FAINT}" stroke-width="1.5"/>')
    words(x + 16, y + 26, f"{k + 1}", 11, fill=FAINT, weight="600")
    for j, line in enumerate(textwrap.wrap(checked, 52)[:3]):
        words(x + 36, y + 26 + j * 17, line, 12)
    words(x + 36, y + 84, "by " + by, 11, fill=SOFT)
    p.append(f'<line x1="{x + 16}" y1="{y + 96}" x2="{x + PW - 16}" y2="{y + 96}" stroke="{FAINT}" stroke-width="1"/>')
    for j, line in enumerate(textwrap.wrap(rec, 62)[:3]):
        words(x + 16, y + 114 + j * 14, line, 9.5, fill=SOFT, fam=MONO)
words(40, 758, "the drawing's sentences are the document's own and its records its check's own, twelve of twelve is",
      11, fill=SOFT)
p.append('</svg>')
out = os.path.join(folder, "checked_by_calculation.svg")
open(out, "w", encoding="utf-8").write("\n".join(p))
print("wrote", out, len("\n".join(p)), "bytes;", len(eight), "panels;", len(recs), "records")
