"""The drawing of Checked with nothing imported, for the bare frame at 8.1 of the storyboard.

    python3 -I make_checked_with_nothing_imported.py A_FOLDER A_ROOT

It draws what the drawing waiting asks for: a claim as a sentence with its theorem under it and its returned
record beside it, the sentences of the primes from no thing by the loops beside their checker's records with
nothing imported, and the two coprime odd spirals at their parities again at 4pq beside the torus of selves at
its own moments, the two of one sentence drawn as two with the naming open. Its numbers are its check's own; it
writes one file, deciding nothing.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from check_checked_with_nothing_imported import the_sentences, nothing_imported, the_claim, the_two_sayings

folder = sys.argv[1] if len(sys.argv) > 1 else HERE
root = sys.argv[2] if len(sys.argv) > 2 else "/home/claude/corus"
W, H = 1000, 700
INK, SOFT, FAINT = "#262626", "#595959", "#BEBEBE"
MONO = "SFMono-Regular, Menlo, Consolas, monospace"
p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>']
def words(x, y, s, size=13, anchor="start", fill=INK, weight="normal", fam=None):
    p.append(f'<text x="{x}" y="{y}" font-family="{fam or "Inter, Helvetica, Arial, sans-serif"}" '
             f'font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
def safe(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
words(40, 46, "Checked with nothing imported", 17, weight="600")
words(40, 70, "a claim is a sentence with its theorem under it, and its returned record beside it", 13, fill=SOFT)
# one claim drawn whole
nm, th, rec = the_claim(root)
p.append(f'<rect x="40" y="94" width="920" height="96" fill="none" stroke="{INK}" stroke-width="1.5"/>')
words(58, 122, nm, 14, weight="600", fam=MONO)
words(58, 148, safe(th[:96]), 11, fill=SOFT, fam=MONO)
words(58, 172, safe(rec[:96]), 11, fill=SOFT, fam=MONO)
words(58, 112, "a sentence", 10, fill=FAINT)
# the sentences of the primes from no thing, with the checker's records
ss = the_sentences(root)
words(40, 226, f"the sentences of the primes from no thing by the loops, as the checker's own record names them: {len(ss)}",
      13, weight="600")
words(40, 248, "no import line at the file: the checker goes through it with nothing imported"
                if not nothing_imported(root) else "an import line at the file", 12, fill=SOFT)
for k, s in enumerate(ss):
    x = 56 + (k % 2) * 470
    y = 276 + (k // 2) * 22
    p.append(f'<rect x="{x - 14}" y="{y - 11}" width="8" height="8" fill="{INK}"/>')
    words(x, y, safe(s), 11, fam=MONO)
    words(x + 300, y, "its record with it", 10, fill=FAINT)
words(40, 444, "the document says twelve of them and the project's module thirteen, as the record has it: a naming open",
      12, fill=SOFT)
# the two sayings of one sentence, drawn as two
TY = 490
words(40, TY, "two coprime odd spirals at their parities again together, and a torus of selves at its own moments:",
      13, weight="600")
for k, (whose, pairs) in enumerate(the_two_sayings()):
    x = 40 + k * 480
    p.append(f'<rect x="{x}" y="{TY + 16}" width="440" height="104" fill="none" stroke="{FAINT}" stroke-width="1.5"/>')
    words(x + 18, TY + 44, whose, 12, weight="600")
    for j, (nms, v) in enumerate(pairs):
        words(x + 18, TY + 70 + j * 22, f"{nms}: {v}" + (" = 4pq" if k == 0 else " moments"), 12, fill=SOFT)
words(40, TY + 148, "the two are what 8.1 says in one sentence, drawn here as two: 60 by 12 is 5 and 140 by 20 is 7,",
      12, fill=SOFT)
words(40, TY + 166, "one thing said two ways or two things, a naming open with no deciding in this drawing", 12, fill=SOFT)
words(40, 688, "the drawing's numbers are its check's own, twelve of twelve is", 11, fill=SOFT)
p.append('</svg>')
out = os.path.join(folder, "checked_with_nothing_imported.svg")
open(out, "w", encoding="utf-8").write("\n".join(p))
print("wrote", out, len("\n".join(p)), "bytes;", len(ss), "sentences; the claim", nm)
