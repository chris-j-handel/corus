"""The ten rows, 0 to 9, in the living: by Exhibit ONE's code as it is.

A row is a fixing of Natural Naming 4.9, with its name now and its name 8 up, next.
Societies: spirals of 1 to 10 mes, and two prime universes bi-coupled across me 1 with me 1,
2·3, 2·5, 3·5, 2·7 and 3·7, Exhibit ONE's own wiring; all openings of + and − priors, one sharing.
And two sharings at one spiral of 2 to 6 mes, all pairs of openings.

Asked of the executing, all or none:
  the rows' names together in one moment: a now name the same through its moment, and its name 8 up
    the now with the parities going through it, by the code's own functions;
  row 0, no society the same as its next;
  row 1, a society never back at its opening;
  row 2, from moment 2 on at a spiral, a me's prior the prior of the me before it, two moments before, inverted;
  row 4, two sharings at one spiral, a sharing's priors as when alone, and the society's beat the least both beats divide;
  row 5, a 0 a me lays between two parities it lays;
  rows 6, 8 and 9, at two prime universes bi-coupled: the society again at two moments, the society at a moment
    the other-than of the one before it, and all mes inverting at all moments, from the round on.

    python3 -I incoming/v413lean/instruments/the_ten_rows_in_the_living.py .
"""
import re, sys, itertools, math
from pathlib import Path
root = Path(sys.argv[1])
page = next(root.glob("Exhibit_ONE_Natural_Resolver_*.md"))
code = re.search(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S).group(1)
names = {}; exec(compile(code, str(page), "exec"), names)
step, one, nine = names["_17_next_existing"], names["_1_now_existing"], names["_9_next_co_discovering"]
S = "one sharing"

def frozen(soc):
    return tuple((str(s), tuple(sorted(p)), tuple(sorted(r))) for s, (p, r) in sorted(soc.items(), key=lambda kv: str(kv[0])))

def spiral(n):
    return list(range(n)), {(i, 9): (i + 1) % n for i in range(n)}

def two(p, q):
    sel = [("a", i) for i in range(p)] + [("b", j) for j in range(q)]
    c = {(("a", i), 9): ("a", (i + 1) % p) for i in range(p)}
    c.update({(("b", j), 9): ("b", (j + 1) % q) for j in range(q)})
    c[(("a", 0), 10)] = ("b", 0); c[(("b", 0), 10)] = ("a", 0)
    return sel, c

def to_again(soc, c, most=400):
    seen, hist, t = {}, [soc], 0
    while t <= most:
        k = frozen(soc)
        if k in seen: return hist, seen[k], t - seen[k]
        seen[k] = t; soc = step(soc, c); hist.append(soc); t += 1
    raise RuntimeError("no again within the moments given")

def yes(b): return "is" if b else "is-not"

spirals = [("spiral of %d" % n,) + spiral(n) for n in range(1, 11)]
pairs = [("%d·%d" % pq,) + two(*pq) for pq in [(2, 3), (2, 5), (3, 5), (2, 7), (3, 7)]]

names_together, row0, row1, row2, row5 = True, True, True, True, True
zeros = parities = openings = 0
round_again_two, round_other_than_before, round_all_invert, one_parity = True, True, True, 0
for kind, sel, c in spirals + pairs:
    for bits in itertools.product((1, -1), repeat=len(sel)):
        openings += 1
        soc0 = {s: ([(S, v)], []) for s, v in zip(sel, bits)}
        hist, start, beat = to_again(soc0, c)
        hist = hist + [step(hist[-1], c)]
        k0 = frozen(soc0)
        if any(frozen(h) == k0 for h in hist[1:]): row1 = False
        if any(frozen(hist[t]) == frozen(hist[t + 1]) for t in range(len(hist) - 1)): row0 = False
        laid = {s: [] for s in sel}
        for t in range(len(hist) - 1):
            soc, nxt = hist[t], hist[t + 1]
            received_next = {s: [] for s in sel}
            for s in sel:
                p3, r2 = soc[s]
                before = (list(p3), list(r2))
                l10, n11 = one(p3, r2)
                if (list(p3), list(r2)) != before: names_together = False
                if nxt[s][0] != n11: names_together = False
                d10 = dict(l10)
                for k, v in p3:
                    want = v if d10.get(k, 0) == 0 else d10[k]
                    if dict(n11)[k] != want: names_together = False
                    if d10.get(k, 0) != 0 and d10[k] != -v: names_together = False
                laid[s].append(d10.get(S, 0))
                for key in ((s, 6), (s, 10), (s, 9)):
                    if key in c:
                        for target, parities_on in nine([(key, l10)], c):
                            received_next[target].extend(parities_on)
            for s in sel:
                if sorted(nxt[s][1]) != sorted(received_next[s]): names_together = False
        for s in sel:
            L = laid[s]
            if L and L[0] == 0: row5 = False
            if any(L[i] == 0 and L[i + 1] == 0 for i in range(len(L) - 1)): row5 = False
            zeros += L.count(0); parities += len(L) - L.count(0)
        if kind.startswith("spiral"):
            n = len(sel)
            P = [[h[i][0][0][1] for i in range(n)] for h in hist]
            for t in range(2, len(P)):
                if any(P[t][i] != -P[t - 2][(i - 1) % n] for i in range(n)): row2 = False
        else:
            if len(set(bits)) == 1:
                one_parity += 1; continue
            P = [[h[s][0][0][1] for s in sel] for h in hist]
            if beat != 2: round_again_two = False
            for t in range(start, len(hist) - 1):
                if frozen(hist[t]) == frozen(hist[t + 1]): round_other_than_before = False
                if any(P[t + 1][i] != -P[t][i] for i in range(len(sel))): round_all_invert = False

# two sharings at one spiral
own_as_alone, beat_least, two_tried = True, True, 0
for n in range(2, 7):
    c = {(i, 9): (i + 1) % n for i in range(n)}
    alone = {bits: to_again({i: ([("A", v)], []) for i, v in enumerate(bits)}, c) for bits in itertools.product((1, -1), repeat=n)}
    for A in itertools.product((1, -1), repeat=n):
        for B in itertools.product((1, -1), repeat=n):
            two_tried += 1
            h, st, b = to_again({i: ([("A", A[i]), ("B", B[i])], []) for i in range(n)}, c)
            hA, stA, bA = alone[A]; hB, stB, bB = alone[B]
            for t in range(min(len(h), 60)):
                ta = t if t < len(hA) else stA + (t - stA) % bA
                tb = t if t < len(hB) else stB + (t - stB) % bB
                if [dict(h[t][i][0])["A"] for i in range(n)] != [hA[ta][i][0][0][1] for i in range(n)]: own_as_alone = False
                if [dict(h[t][i][0])["B"] for i in range(n)] != [hB[tb][i][0][0][1] for i in range(n)]: own_as_alone = False
            if b != math.lcm(bA, bB): beat_least = False

print(f"openings: {openings:,}, spirals of 1 to 10 mes and two prime universes bi-coupled, 2·3, 2·5, 3·5, 2·7 and 3·7")
print(f"the rows' names together in one moment, 1 · 9, 2 · 10, 3 · 11, 4 · 12, 5 · 13, 6 · 14, 7 · 15, 8 · 16: {yes(names_together)}"
      f"; a 0 laid {zeros:,} times and a parity {parities:,}: both ways")
print(f"row 0, a middle fixed as an end, 5 · 13: no society the same as its next: {yes(row0)}")
print(f"row 1, an opening fixed as a place, 1 · 9: a society never back at its opening: {yes(row1)}")
print(f"row 2, fixed from behind, from its prior, 2 · 10: at spirals of 1 to 10 mes, from moment 2 on, a me's prior the prior of the me before it two moments before, inverted: {yes(row2)}")
print(f"row 4, a sequencing fixed to one beat, 4 · 12: two sharings at a spiral of 2 to 6 mes, {two_tried:,} pairs of openings: a sharing's priors as when alone: {yes(own_as_alone)}; the society's beat the least both beats divide: {yes(beat_least)}")
print(f"row 5, a between fixed as a cut, 5 · 13: a 0 a me lays is between two parities it lays: {yes(row5)}")
print(f"rows 6, 8 and 9, at two prime universes bi-coupled, all openings but the {one_parity} of one parity, from the round on:")
print(f"  row 6, a completing fixed as a last, 6 · 14: the society again at two moments, again and again: {yes(round_again_two)}")
print(f"  row 8, a same-existing fixed as a store, 8 · 16: the society at a moment other than the one before it: {yes(round_other_than_before)}")
print(f"  row 9, a rate fixed as a value, 7 · 15: all mes inverting at all moments: {yes(round_all_invert)}")
