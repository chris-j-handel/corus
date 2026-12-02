"""The p q parity line: between -1 and N+1, 0 and N take their nexts until they gather; the lines
the walk from 0 discovers are carried from 0 and from N; at the gathering a pair of selves of
Exhibit ONE's code compares them across, numbering by numbering.

Usage:  python3 -I the_p_q_parity_line.py <the set's root> [<N> ...]
        with no N given, the nine N of the starting version: 15, 21, 35, 77, 143, 221, 323, 3599, 10403

Only the home's lines are used: the walk from 0 and the walk from N (1.2), bi-coupled (1.3); a
prime arrives at a number by adding it, again and again (1.4); from N, by N less it, again and
again; p and q alone arrive the same from 0 and from N (1.7). A numbering is a prime when no
discovered line arrives at it. From 0 the prior is -1, and from N the prior is N+1: the numberings
between them, 0 to N, are N+1, and the two walks carry them all, apart, to the gathering.
Nothing is divided, and no remainder is taken. It writes no file.
"""
import glob
import os
import re
import sys

ROOT = sys.argv[1]
page = max(glob.glob(os.path.join(ROOT, "Exhibit_ONE_Natural_Resolver_v*.md")),
           key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
code = re.search(r"```python\n(.*?)```", open(page, encoding="utf-8").read(), re.S).group(1)
ns = {}
exec(compile(code, "exhibit_one", "exec"), ns)
cell = ns["_1_now_existing"]


def same_across(a, b):
    """A self with a, receiving b, and a self with b, receiving a: both lay 0 only when the two are the same."""
    la = dict(cell([("s", a)], [("s", b)])[0]).get("s", 0)
    lb = dict(cell([("s", b)], [("s", a)])[0]).get("s", 0)
    return la == 0 and lb == 0


def gather(N):
    from_0 = 0                      # the walk from 0; its prior is -1
    from_N = N                      # the walk from N; its prior is N+1
    lines = {}                      # a discovered prime: [its next arrival from 0, its next arrival from N]
    nows = 0
    while from_N - from_0 > 1:      # 0 and N, alternating, take their nexts until they gather
        from_0 += 1
        from_N -= 1
        nows += 1
        arrived = False
        for r, line in lines.items():
            if line[0] == from_0:
                line[0] += r        # adding it again
                arrived = True
            if line[1] == from_N:
                line[1] -= r        # N less it, again
        if from_0 >= 2 and not arrived:
            lines[from_0] = [from_0 + from_0, N - from_0 - from_0]   # a new prime; it arrived here from 0, and at N less it from N
    # at the gathering, numbering by numbering across a window of the line, a pair of selves compares
    line_of = []
    for r, (next_0, next_N) in lines.items():
        last_0 = next_0 - r         # the line from 0, its arrivals about the gathering
        last_N = next_N + r         # the line from N, its arrivals about the gathering
        at_0 = {last_0, next_0}
        at_N = {last_N, next_N}
        window = range(from_0 - r + 1, from_N + r)
        if all(same_across(1 if x in at_0 else -1, 1 if x in at_N else -1) for x in window):
            line_of.append(r)
    return nows, from_0, from_N, len(lines), line_of


Ns = [int(a) for a in sys.argv[2:]] or [15, 21, 35, 77, 143, 221, 323, 3599, 10403]
print(f"Exhibit ONE's cell, as it is in {os.path.basename(page)}, comparing across at the gathering")
for N in Ns:
    nows, at_0, at_N, discovered, line_of = gather(N)
    print(f"  N = {N}: between -1 and {N + 1}, {N + 1} numberings = 2 x {nows + 1}; the walk from 0 carries 0 to {at_0}, "
          f"the walk from N carries {N} to {at_N}, gathered after {nows} nexts apiece; lines discovered from 0: {discovered}; "
          f"the lines the same from 0 and from N, the p q parity line: {line_of}")
