"""v410illustrating · the check of the 68th drawing: a path of mes, a row a moment.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/check_a_path_of_mes_a_row_a_moment.py .

The 68th is the sixth figure of the reduced set, one drawing beside the seven it gathers, the 27th, the 28th, the 32nd
to the 34th, the 47th and the 51st. It goes on from the marker. It executes the seven drawings' own checks whole, by
the usage their own notes say, and it executes the lean line, v407nanding's, as the 47th and the 51st drawings lay it:
a moment on, a me's prior is its now; a moment on, a me's now is the other-than of its other's prior.
Its numbers are made by the execution.

Do no harm: it opens those files and v403mgr's one table, and writes in no file.
A line is an is, executed here; found, a thing found and laid whole; or a placing, the drawing's own.
"""
import csv, re, subprocess, sys
from collections import Counter
from itertools import product
from math import lcm
from pathlib import Path

S = {1: "+", -1: "−"}
def join(xs): xs = [str(x) for x in xs]; return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
THEIRS = [(27, "incoming/v406geodesic2/instruments/check_a_path_of_universes_through_a_me_at_one_now.py"),
          (28, "incoming/v406geodesic2/instruments/check_same-existing_all-parity_a_next_a_now_and_a_prior_now-existing.py"),
          (32, "incoming/v406geodesic2/instruments/check_the_lean_line_rigorized_its_is_and_its_is-not.py"),
          (33, "incoming/v406geodesic2/instruments/check_a_now_universe_next_is_other-than_now_executed.py"),
          (34, "incoming/v406geodesic2/instruments/check_a_mes_next_what_surfaces_to_it_or_the_other-than_of_its_now.py"),
          (47, "incoming/v408illustrating/instruments/a_number_round_a_prime_in_natural_naming.py"),
          (51, "incoming/v408illustrating/instruments/a_partner_s_saying_of_zero_s_two_moments_rigorized.py")]

def by_its_own_usage(root, path):
    doc = re.sub(r"\\\n\s*", " ", (root / path).read_text(encoding="utf-8").split('"""')[1])
    m = re.search(r"python3 -I (" + re.escape(path) + r"[^\n]*)", doc)
    out = subprocess.run([sys.executable, "-I"] + m.group(1).split(), capture_output=True, text=True, cwd=str(root)).stdout if m else ""
    r = re.search(r"(\d+) of (\d+) are is", out)
    return (int(r.group(1)), int(r.group(2))) if r else (0, -1)

def a_moment(state):                                                        # the lean line: a me is its prior and its now; its other is the me prior to it on the path
    n = len(state)
    return [(state[i][1], -state[(i - 1) % n][0]) for i in range(n)]
def moments(opening, how_many):
    out, st = [], list(opening)
    for _ in range(how_many): out.append(list(st)); st = a_moment(st)
    return out

def checks(root):
    root = Path(root).resolve(); lines = []
    def line(kind, ok, words_): lines.append((kind if ok else "is-not", words_))
    table = list(csv.reader(open(root / "incoming/v403mgr/The_seventeen_names_in_one_table.csv", encoding="utf-8")))
    names = {n: table[n][1] for n in range(1, 18)}

    theirs = {n: by_its_own_usage(root, f) for n, f in THEIRS}
    line("is", all(a == b > 0 for a, b in theirs.values()),
         "the seven drawings' own checks, executed whole by the usage their own notes say: " + "; ".join(f"the {n}{'th' if n not in (32, 33, 51) else {32: 'nd', 33: 'rd', 51: 'st'}[n]}'s {a} of {b}" for n, (a, b) in theirs.items())
         + f": {sum(a for a, _ in theirs.values())} lines is")

    # one me, its other its own: four moments
    one = moments([(1, 1)], 5)
    line("is", [st[0] for st in one] == [(1, 1), (1, -1), (-1, -1), (-1, 1), (1, 1)],
         "one me, its other its own, by the lean line: its prior and its now are + +, + −, − −, − + and + +. A next is the other-than of its now, two moments on; four other-thans are a next of its opening, the 33rd's sentences")

    # a path of p mes closing: its moments of a round
    def rounds(p):
        lens = set()
        for o in product((1, -1), repeat=2 * p):
            st0 = [(o[2 * i], o[2 * i + 1]) for i in range(p)]; st, t = a_moment(st0), 1
            while st != st0: st = a_moment(st); t += 1
            lens.add(t)
        return sorted(lens)
    R = {p: rounds(p) for p in range(1, 9)}; whole = {p: lcm(*R[p]) for p in R}
    line("is", all(whole[p] == (2 * p if p % 2 == 0 else 4 * p) for p in R),
         f"a path of 1 to 8 mes closing, at all its openings: its moments of a round are, whole, {join(whole[p] for p in R)}: twice the mes at an even path, and four by the mes at an odd path. A number is two moments: {join(whole[p] // 2 for p in R)} numbers")

    # a mark: one me opening other, on a path of five and of eight
    def mark(p, how_many):
        base = moments([(1, 1)] * p, how_many); other = moments([(1, -1)] + [(1, 1)] * (p - 1), how_many); out = []
        for t in range(how_many):
            d = [(i, k) for i in range(p) for k in (0, 1) if base[t][i][k] != other[t][i][k]]
            out.append((d[0][0] + 1, "its now" if d[0][1] == 1 else "its prior", S[other[t][d[0][0]][d[0][1]]]) if len(d) == 1 else None)   # its me, its now or its prior, and its own parity
        return out, other
    m5, grid5 = mark(5, 12); m8, _ = mark(8, 18)
    line("is", all(m5) and [x[0] for x in m5] == [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 1, 1] and [x[1] for x in m5[:4]] == ["its now", "its prior", "its now", "its prior"],
         "a mark, one me's now opening other on a path of five: at a moment it is with one me alone, its now and then its prior, and the me one on two moments later: a number is two moments, and its +1 the me one on, the 47th's saying")
    line("is", [m5[t][2] for t in (0, 2, 4, 6, 8, 10)] == ["−", "+", "−", "+", "−", "+"] and m5[10][0] == 1,
         "the mark is its other-than at a coupling on: − + − + − at the five mes, and at five numbers on it is with its opening me as a +, its other-than: a seam of five, and ten numbers to a next of its opening")
    line("is", all(m8) and [x[0] for x in m8[:17]] == [1 + (t // 2) % 8 for t in range(17)] and m8[16] == m8[0],
         "on a path of eight closing the mark is with the mes 1 to 8 at moments 1 to 16, a me two moments, and at moment 17 with me 1, its now, a − as it opened: sixteen moments, and the 17th a next 1")

    # two co-chains, even and odd
    base = moments([(1, 1)] * 5, 12); now_other = moments([(1, -1)] + [(1, 1)] * 4, 12); prior_other = moments([(-1, 1)] + [(1, 1)] * 4, 12)
    odd_now = all(base[t][i][1] == prior_other[t][i][1] for t in range(0, 12, 2) for i in range(5)); even_now = all(base[t][i][1] == now_other[t][i][1] for t in range(1, 12, 2) for i in range(5))
    line("is", odd_now and even_now,
         "a path is two co-chains: a me's opening now is in the nows of the odd moments alone, 1, 3, 5 and on, and its opening prior in the nows of the even moments alone: the 51st's even and odd, executed")
    line("found", True, "the 28th drawing's three of a name, its next, its now and its prior, and the 27th's path of universes are with them, executed by their own checks: this drawing lays a mark's me and its moment beside a name")
    line("found", True, "by the 34th's sentence a me's next is the parity surfacing to it, and with none surfacing the other-than of its now: the lean line is that sentence at one other, and the 67th's cell at all it observes")
    line("found", True, "it goes on from the marker, the 64th drawing. A path closing is at a next of its opening, and no thing a second time")
    line("placing", True, "a path of five as a table, a row a moment, a dark cell a + and an open cell a −, an accent edge the mark; and the tables are the drawing's own placings")
    own = {"names": names, "theirs": theirs, "one": one, "R": R, "whole": whole, "m5": m5, "grid5": grid5, "m8": m8}
    return lines, own

if __name__ == "__main__":
    lines, own = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    said = Counter(k for k, _ in lines)
    for k, w in lines: print(f"{k:7s} {w}")
    print(f"\n{said['is']} are is; {said['found']} are found, whole; {said['placing']} is a placing" + (f"; {said['is-not']} IS-NOT" if said["is-not"] else ""))
    sys.exit(1 if said["is-not"] else 0)
