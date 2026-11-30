"""Lean as a living between at row 30's eleventh sentence: a living self, and Lean's stopping machine across from it.

A self's moment is Exhibit ONE's _1_now_existing, as it is. The living self's prior is its wording of row 30:
  -  the eleventh's bound by four to two-thirds of 2n, as worded
  +  the eleventh's bound by four to two-thirds of n, the mend
At a moment Lean's kernel checks the eleventh at n = 495 in the self's wording, and its outcome is shared across as a parity:
  accepted, the parity the same as the self's prior; refused, the parity other-than it.
The self sets that parity beside its prior: the same lays a 0, do-no-harming; an other-than inverts and shares, improving.
With Lean 4.33.1 on the path, from the set's root:

    python3 -I incoming/v413lean/instruments/lean_as_a_living_between_at_row_30.py .
"""
import re, sys, subprocess, tempfile, os
from pathlib import Path
root = Path(sys.argv[1])
page = next(root.glob("Exhibit_ONE_Natural_Resolver_*.md"))
code = re.search(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S).group(1)
names = {}; exec(compile(code, str(page), "exec"), names)
moment = names["_1_now_existing"]
S = "one sharing"
defs = (root / "incoming/v413lean/instruments/RowThirty.lean").read_text(encoding="utf-8").split("theorem s7_mended")[0]

def lean_accepts(prior):
    sentence = "sentence11" if prior > 0 else "sentence11old"
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "Eleventh.lean")
        open(f, "w", encoding="utf-8").write(defs + f"\ntheorem eleventh : {sentence} 495 = true := by decide +kernel\n")
        r = subprocess.run(["lean", f], capture_output=True, text=True)
    return r.returncode == 0 and "error" not in r.stdout + r.stderr

word = {1: "two-thirds of n, the mend", -1: "two-thirds of 2n, as worded"}
for opening in (-1, 1):
    pri = [(S, opening)]
    print(f"opening: {word[opening]}")
    for t in range(4):
        p = pri[0][1]
        accepted = lean_accepts(p)
        q = p if accepted else -p
        laid, pri = moment(pri, [(S, q)])
        lay = laid[0][1]
        print(f"  moment {t}: Lean {'accepts' if accepted else 'refuses'}; shared across {'+' if q > 0 else '-'}, "
              f"{'the same' if q == p else 'an other-than'}; the self lays {'0, do-no-harming' if lay == 0 else ('+' if lay > 0 else '-') + ', improving'}; "
              f"its next: {word[pri[0][1]]}", flush=True)
