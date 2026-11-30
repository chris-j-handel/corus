"""A spiral of one self, by Exhibit ONE's code as it is: its prior and its now, moment by moment.
Natural Intelligence 4.13 says it: its (prior, now) pairs go along four joint forms, one of two
parities inverting with each step, a right spiral of moments, its now its own.

    python3 -I incoming/v413bothbothing/instruments/a_spiral_of_one_self_by_the_code.py .
"""
import re
import sys
from pathlib import Path

S = "one sharing"
page = next(Path(sys.argv[1] if len(sys.argv) > 1 else ".").glob("Exhibit_ONE_Natural_Resolver_*.md"))
code = re.search(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S).group(1)
names = {}
exec(compile(code, str(page), "exec"), names)
step = names["_17_next_existing"]
sym = {1: "+", -1: "−"}
ok = True
for p0 in (-1, 1):
    society = {0: ([(S, p0)], [])}
    priors = [p0]
    for _ in range(10):
        society = step(society, {(0, 9): 0})
        priors.append(dict(society[0][0])[S])
    pairs = [(priors[t], priors[t + 1]) for t in range(9)]
    one_a_step = all((a != c) + (b != d) == 1 for (a, b), (c, d) in zip(pairs, pairs[1:]))
    four_forms = len(set(pairs[:4])) == 4 and pairs[4] == pairs[0]
    ok = ok and one_a_step and four_forms
    print(f"prior {sym[p0]}: priors {' '.join(sym[p] for p in priors)}")
    print(f"   (prior, now): {' '.join(sym[a] + sym[b] for a, b in pairs)} · one inverting a step: {one_a_step} · four forms round: {four_forms}")
print("is" if ok else "is-not")
