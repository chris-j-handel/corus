"""A one-way across between two spirals, by Exhibit ONE's code as it is: for Natural Biology's 5.5, the germline's wall, at v410opusbio's asking.

Two spirals of p and q mes, a me going along with 9 to the next, the last to the earliest.
One way across: me 1 of spiral a reaches me 1 of spiral b with 10, and none goes back from b to a.
Beside it, with no across: the two spirals beside each other.

Asked of the executing, all or none, at all openings of + and − priors, 60 moments:
  spiral a's priors with the one-way across as with no across, at all moments;
  spiral b's priors other than with no across, at some moment: at how many openings.

    python3 -I incoming/v413lean/instruments/a_one_way_across_between_two_spirals.py .
"""
import re, sys, itertools
from pathlib import Path
root = Path(sys.argv[1])
page = next(root.glob("Exhibit_ONE_Natural_Resolver_*.md"))
code = re.search(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S).group(1)
names = {}; exec(compile(code, str(page), "exec"), names)
step = names["_17_next_existing"]
S, T = "one sharing", 60

def wiring(p, q, one_way):
    c = {(("a", i), 9): ("a", (i + 1) % p) for i in range(p)}
    c.update({(("b", j), 9): ("b", (j + 1) % q) for j in range(q)})
    if one_way: c[(("a", 0), 10)] = ("b", 0)
    return c

def priors(p, q, bits, c):
    sel = [("a", i) for i in range(p)] + [("b", j) for j in range(q)]
    soc = {s: ([(S, v)], []) for s, v in zip(sel, bits)}
    H = []
    for _ in range(T):
        H.append({s: soc[s][0][0][1] for s in sel}); soc = step(soc, c)
    return H

for p, q in [(2, 3), (3, 2), (3, 5), (5, 3)]:
    a_as_with_none, b_reached, n = True, 0, 0
    for bits in itertools.product((1, -1), repeat=p + q):
        n += 1
        one, none = priors(p, q, bits, wiring(p, q, True)), priors(p, q, bits, wiring(p, q, False))
        if any(one[t][("a", i)] != none[t][("a", i)] for t in range(T) for i in range(p)): a_as_with_none = False
        if any(one[t][("b", j)] != none[t][("b", j)] for t in range(T) for j in range(q)): b_reached += 1
    print(f"{p}·{q}, {n} openings: spiral a with the one-way across as with no across, at all moments: {'is' if a_as_with_none else 'is-not'}; "
          f"spiral b other than with no across at some moment: {b_reached} of {n} openings")
