"""v415 rigor: v415 fresh's wiring 2 made again from its words, four makings by eight ways, and its gate
executed again beside v415 fresh's numbers, before v415 rigor uses wiring 2.

Wiring 2, in v415 fresh's words: N's places as selves under one key, a spiral along 9, and two's alternating
as a pair of selves one parity apart, across into N's selves; Exhibit ONE's code as it is.
v415 fresh's gate, a flip at one place, the places it reaches and to what moment: 15, 2 places, to moment 4;
9, 3, to moment 4; 13, 4, to all moments, through its flip to 0101 alone; 163, 2, to moment 3; 169, 3, to
moment 4; 165, 5, to moment 6; 35, 143, 161 and 187, 2 or 3, to moment 3 to 5; 21 and 77, a difference
at their top place to all moments.

The makings: (A) the alternating's pair, turning over at all moments, arriving into N's selves at all
moments by parity; (B) the alternating arriving into N's selves at the opening alone; (C) N arriving and
the alternating laid, at the opening; (D) no alternating. The ways: the spiral along 9 up or down the
places, a 1 of N as + or -, the pair's even self opening + or -.

python3 -I wiring_2_the_gate_again.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import itertools, re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e17 = ex1["_17_next_existing"]
MOMENTS = 40
FRESH = {15: (2, 4), 9: (3, 4), 163: (2, 3), 169: (3, 4), 165: (5, 6)}


def living(n, L, making, up, one, phase):
    routes = {(("n", k), 9): ("n", (k + 1) % L if up else (k - 1) % L) for k in range(L)}
    alt = lambda k: phase if k % 2 == 0 else -phase
    dig = lambda k: one if (n >> k) & 1 else -one
    if making == "C":
        s = {("n", k): ([(0, alt(k))], [(0, dig(k))]) for k in range(L)}
    else:
        s = {("n", k): ([(0, dig(k))], [(0, alt(k))] if making == "B" else []) for k in range(L)}
    if making == "A":
        s[("a", 0)] = ([(0, phase)], [])
        s[("a", 1)] = ([(0, -phase)], [])
    rows = []
    for m in range(MOMENTS):
        if making == "A":
            s = dict(s)
            for k in range(L):
                v = dict(s[("a", k % 2)][0])[0]
                s[("n", k)] = (s[("n", k)][0], list(s[("n", k)][1]) + [(0, v)])
        s = e17(s, routes)
        rows.append(tuple(dict(s[("n", k)][0]).get(0, 0) for k in range(L)))
    return rows


def gate(n, *way):
    L = n.bit_length()
    base = living(n, L, *way)
    out = []
    for j in range(L):
        other = living(n ^ (1 << j), L, *way)
        places, last = set(), 0
        for m, (x, y) in enumerate(zip(base, other), start=1):
            d = {k for k in range(L) if x[k] != y[k]}
            if d:
                places |= d
                last = m
        out.append((len(places), "all" if last == MOMENTS else last))
    return out


like = 0
for making in "ABCD":
    for up, one, phase in itertools.product((True, False), (1, -1), (1, -1)):
        found = {n: gate(n, making, up, one, phase) for n in (*FRESH, 13)}
        best = {n: max(g, key=lambda t: (t[0], MOMENTS + 1 if t[1] == "all" else t[1])) for n, g in found.items()}
        same = all(best[n] == FRESH[n] for n in FRESH) and (4, "all") in found[13]
        like += same
        print(f"({making}) {'up' if up else 'down'}, 1 as {'+' if one == 1 else '-'}, even opening "
              f"{'+' if phase == 1 else '-'}: " + ", ".join(f"{n} {b[0]}/{b[1]}" for n, b in best.items())
              + f" | v415 fresh's gate: {'the same' if same else 'other'}")
print(f"\nmakings with v415 fresh's gate: {like} of 32")
