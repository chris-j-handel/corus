"""The me-parity at places 0 and 1, its journey through the ten: a spiral of ten selves, 0 to 9, by Exhibit ONE's code as it is.

A spiral as Exhibit ONE has it: one sharing, a self going along with 9 to the next, 9 to 0. All 1,024 openings.
Asked of the executing, all or none:
  from which moment a self's prior is the prior of the self before it, two moments before, inverted;
  the two parities at 0 and 1 then at 1 and 2 two moments on, together, their same or other-than kept;
  the pair back at 0 and 1 as itself at twenty moments on, having passed all ten places.

    python3 -I incoming/v413lean/instruments/the_me_parity_s_journey_through_the_ten.py .
"""
import re, sys, itertools
from pathlib import Path
root = Path(sys.argv[1])
page = next(root.glob("Exhibit_ONE_Natural_Resolver_*.md"))
code = re.search(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S).group(1)
names = {}; exec(compile(code, str(page), "exec"), names)
step = names["_17_next_existing"]
S, N, T = "one sharing", 10, 60
c = {(i, 9): (i + 1) % N for i in range(N)}

start, journey_whole, back_at_twenty = 0, True, True
for bits in itertools.product((1, -1), repeat=N):
    soc = {i: ([(S, v)], []) for i, v in enumerate(bits)}
    P = [list(bits)]
    for _ in range(T):
        soc = step(soc, c); P.append([soc[i][0][0][1] for i in range(N)])
    first = next(t for t in range(2, T + 1) if all(P[u][i] == -P[u - 2][(i - 1) % N] for u in range(t, T + 1) for i in range(N)))
    start = max(start, first)
    for t in range(first, T - 1):
        for k in range(N):
            a, b = (k, (k + 1) % N), ((k + 1) % N, (k + 2) % N)
            if (P[t + 2][b[0]], P[t + 2][b[1]]) != (-P[t][a[0]], -P[t][a[1]]): journey_whole = False
    for t in range(first, T - 19):
        if (P[t + 20][0], P[t + 20][1]) != (P[t][0], P[t][1]): back_at_twenty = False

print(f"a self's prior is the prior of the self before it, two moments before, inverted: from moment {start} on, at all 1,024 openings")
print(f"the pair at k and k + 1, two moments on, at k + 1 and k + 2, both inverted, together, its same or other-than kept: {'is' if journey_whole else 'is-not'}")
print(f"the pair at 0 and 1, twenty moments on, back at 0 and 1 as itself, through all ten places: {'is' if back_at_twenty else 'is-not'}")
