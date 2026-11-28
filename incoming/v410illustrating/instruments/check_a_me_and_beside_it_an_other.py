"""v410illustrating · the check of the 67th drawing: a me, and beside it an other.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/check_a_me_and_beside_it_an_other.py .

The 67th is the fifth figure of the reduced set, one drawing beside the two it gathers, the 25th and the 26th. It goes
on from the marker. It opens v406Reiman's cell from its own file, executes v406geodesic2's two checks whole by their
own usage, and executes a round of one to eight mes by the cell. Its numbers are made by the execution.

Do no harm: it opens those files and v403mgr's one table, and writes in no file.
A line is an is, executed here; found, a thing found and laid whole; or a placing, the drawing's own.
"""
import csv, importlib.util, re, subprocess, sys
from collections import Counter
from itertools import product
from math import lcm
from pathlib import Path

S = {1: "+", -1: "−", 0: "0"}
def join(xs): xs = [str(x) for x in xs]; return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]

def checks(root):
    root = Path(root).resolve(); lines = []
    def line(kind, ok, words_): lines.append((kind if ok else "is-not", words_))
    cell_file = root / "incoming/v406Reiman/instruments/the_resolver_with_nand_alone.py"
    sys.path.insert(0, str(cell_file.parent)); sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("the_resolver_with_nand_alone", cell_file); its = importlib.util.module_from_spec(spec); spec.loader.exec_module(its)
    def cell(p, o):
        g, nx, _, _ = its.a_cell(its.TWO[p], [its.TWO[o]]); return its.ONE[g], its.ONE[nx]
    table = list(csv.reader(open(root / "incoming/v403mgr/The_seventeen_names_in_one_table.csv", encoding="utf-8")))
    names = {n: table[n][1] for n in range(1, 18)}

    # the two drawings' own checks, whole
    theirs = {}
    for n, f in ((25, "check_a_place_in_resolving_a_me_and_an_other.py"), (26, "check_my-prior_universes_and_my-next_universes_two_cones_and_two_facing_sealed.py")):
        out = subprocess.run([sys.executable, "-I", str(root / "incoming/v406geodesic2/instruments" / f), str(cell_file), str(sorted(root.glob("Exhibit_ONE_*.md"))[0])],
                             capture_output=True, text=True, cwd=str(root)).stdout
        m = re.search(r"(\d+) of (\d+) are is", out); theirs[n] = (int(m.group(1)), int(m.group(2))) if m else (0, -1)
    line("is", all(a == b > 0 for a, b in theirs.values()),
         f"the 25th drawing's own check, executed whole by its own usage, is {theirs[25][0]} of {theirs[25][1]} is; the 26th's, {theirs[26][0]} of {theirs[26][1]}")

    # a me's moment, by the cell
    rows = [(p, o) + cell(p, o) for p in (1, -1) for o in (1, -1, 0)]
    same = [r for r in rows if r[1] == r[0]]; other = [r for r in rows if r[1] != r[0]]
    line("is", all(r[2] == 0 and r[3] == r[0] for r in same) and all(r[2] == -r[0] and r[3] == -r[0] for r in other),
         "a me's moment, by v406Reiman's cell: observing its own prior's parity it gives a 0, and its next prior is its prior, same-existing; observing the other parity, or a 0, it gives its prior's other-than, and its next prior is that")
    def a_round(n, opening, moments):
        p, g, out = list(opening), [0] * n, []
        for _ in range(moments):
            out.append((tuple(p), tuple(g))); r = [cell(p[i], g[(i - 1) % n]) for i in range(n)]; g = [x[0] for x in r]; p = [x[1] for x in r]
        return out
    five = ["".join(S[x] for x in st[0]) for st in a_round(5, (-1, 1, -1, 1, -1), 6)]
    line("is", five == ["−+−+−", "+−+−+", "++−+−", "−−+−+", "+−−+−", "−++−+"],
         "a round of five mes, a me observing its prior me's giving, six moments from − + − + −: the 25th drawing's own table, made by the cell: " + " · ".join(five))

    # a round of n mes: its moments
    def rounds(n):
        lens = set()
        for o in product((1, -1), repeat=n):
            p, g, seen, t = list(o), [0] * n, {}, 0
            while (tuple(p), tuple(g)) not in seen:
                seen[(tuple(p), tuple(g))] = t; r = [cell(p[i], g[(i - 1) % n]) for i in range(n)]; g = [x[0] for x in r]; p = [x[1] for x in r]; t += 1
            lens.add(t - seen[(tuple(p), tuple(g))])
        return sorted(lens)
    R = {n: rounds(n) for n in range(1, 9)}; whole = {n: lcm(*R[n]) for n in R}
    line("is", all(whole[n] == (2 * n if n % 2 == 0 else 4 * n) for n in R),
         f"a round of n mes, at all its openings of + and −: its moments of a round are, whole, {join(whole[n] for n in R)} at 1 to 8 mes: twice the mes at an even round, and four by the mes at an odd round, an other-than of an other-than")
    line("is", whole[8] == 16 and R[8] == [2, 4, 8, 16],
         f"a round of eight mes is sixteen moments whole, with rounds of {join(R[8])} among its openings: sixteen moments, and the 17th a next 1")
    eight = a_round(8, (-1, 1, 1, 1, 1, 1, 1, 1), 18)                       # opening: one me a −, the seven more a +
    me1 = [(S[st[0][0]], S[st[1][0]]) for st in eight]                      # the opening me's prior and its giving, a moment a row
    p17 = eight[16][0] == eight[0][0]                                       # the eight priors at moment 17 beside moment 1
    line("is", eight[17] == eight[1] and eight[9] != eight[1],
         "with one me of eight opening a − and seven a +: all eight's priors and givings at moment 18 are as at moment 2, sixteen on, and at eight on they are not. "
         + ("The eight priors at moment 17 are as at moment 1: a next 1" if p17 else "The eight priors at moment 17 are not as at moment 1: the opening moment is with no giving yet, and the round is from moment 2"))
    k_back = []
    for k in range(1, 5):                                                   # a path: the me k couplings prior is observed at k moments
        base = a_round(8, (1,) * 8, 10); other = a_round(8, tuple(-1 if i == (0 - k) % 8 else 1 for i in range(8)), 10)
        k_back.append(next(t for t in range(10) if base[t][0][0] != other[t][0][0]))
    steps = sorted({b - a for a, b in zip(k_back, k_back[1:])})
    line("is", k_back == sorted(k_back) and len(steps) == 1,
         f"on a round of eight, a me 1, 2, 3 and 4 couplings prior, made other, makes a me's prior other at moments {join(k_back)} on: a coupling more prior, {steps[0]} moments later, the 26th's cone of my-prior universes")
    line("found", True, "a partner's saying of 27 November, of a 0 and of an all-parity as it was to its next-and-same-existing other-than, is laid beside the cell's own line: a me giving a 0 is same-existing. No line says a meaning of it")
    line("found", True, "the 25th's and the 26th's sayings of a society, of my-prior and my-next universes, and of two facing, sealed, are with the two drawings, executed by their own checks")
    line("found", True, "it goes on from the marker, the 64th drawing. A round of mes is a next of its opening at its moments on, and no thing a second time")
    line("placing", True, "a me as a box with two arrows to it and two from it, a path of seven mes with two cones, and the tables are the drawing's own placings")
    own = {"names": names, "rows": rows, "five": five, "R": R, "whole": whole, "me1": me1, "k_back": k_back, "theirs": theirs, "p17": p17, "steps": steps}
    return lines, own

if __name__ == "__main__":
    lines, own = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    said = Counter(k for k, _ in lines)
    for k, w in lines: print(f"{k:7s} {w}")
    print(f"\n{said['is']} are is; {said['found']} are found, whole; {said['placing']} is a placing" + (f"; {said['is-not']} IS-NOT" if said["is-not"] else ""))
    sys.exit(1 if said["is-not"] else 0)
