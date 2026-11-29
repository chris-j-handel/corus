"""v410illustrating · the prime interests in the illustrating: an interest a row, and its drawing.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/the_prime_interests_in_the_illustrating.py . [--lay] [--tables]

A partner's saying of 28 November: find all the possible cohering with the primes' interests, with nothing of the
primes' interests not in the illustrating; and for what is not in the work, ask for ideas. This instrument opens
v408primes' table of the 63 interests and the words of all 72 drawings, the 56 and this session's sixteen, and says
of an interest its standing in the illustrating, one of five:

  drawn, in a reduced drawing          a drawing of the 59th to the 72nd says the interest's own thing, by its numbers
  drawn, in a drawing of the 56        a drawing of the 56 says it by its numbers, and a reduced drawing gathers that drawing
  its surface drawn                    a drawing draws the form the interest is of, and not the interest's own sentence
  named in the 42nd's form alone       the 42nd drawing's table of the prime resolving form names it, and no drawing draws it
  in no drawing                        no drawing draws its surface, and an idea is asked of the sessions

The standing of an interest is this session's judging, and said as judged. What is executed: the table is 63 rows; a
drawing named for an interest says the words given for it, in its own text; and the five standings are all 63.

With --lay it writes one table in this session's folder. With --tables it says the five standings as five tables, for
this session's page, and writes in no file. Do no harm: it opens v408primes' table and the drawings,
and writes in none of them. It resolves no interest, and alters no standing of the prime table.
"""
import csv, importlib.util, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
A, B, C, D, E = ("drawn, in a reduced drawing", "drawn, in a drawing of the 56", "its surface drawn", "named in the 42nd's form alone", "in no drawing")
# a row of the prime table: its standing in the illustrating; its drawings; what is drawn; what is not, or the idea asked; and the words a drawing says, (a drawing, its words)
MAP = {
 1: (A, [60, 63, 71], "a seam's +1 crossed by none of the seam's own: 6 and 7, 30 and 31, 210 and 211", "a next me-parity at all seams is the table's own co-chain", [(71, r"seam's \+1 is crossed by none"), (60, r"\+1 is crossed by none")]),
 2: (C, [66, 71], "a prime multiplied in a number; a newborn's new crossings, itself by the prior set", "all numbers one way, and one way alone", [(66, r"prime multiplied in"), (42, r"unique parting")]),
 3: (C, [71], "1 a cell of its own: an open cell past 1 is a newborn", "1 as no prime, by its own reason", [(71, r"open cell past 1"), (42, r"1 not a prime")]),
 4: (B, [52, 65], "even, odd, even: all me-parities past 2 are odd, the 52nd", "", [(52, r"me-parities past 2")]),
 5: (C, [64, 71], "two primes, one torus; two newborns multiplied, 121, 143, 169, 187 and 209", "a crossing's two primes found from the crossing alone", [(64, r"Two Primes, One Torus"), (71, r"two newborns multiplied")]),
 6: (A, [63, 71], "silent to its square; under the next newborn's square an open cell is a newborn", "", [(71, r"[Ss]ilent to its square"), (71, r"under 121")]),
 7: (A, [72], "a cell and its other across, multiplied a 1: all the cells multiplied are a prime's −1, and 0 at a crossed number past 4", "", [(72, r"all the cells multiplied are a prime's −1")]),
 8: (C, [64, 71], "a universe's numbers, the between by the two added; two about one centre, the centre's square less 1", "a prime seen by its one between alone", [(71, r"by the two added"), (64, r"less 1")]),
 9: (A, [72], "59's tree of primes to 2: 58 is 2 by 29, 28 is 2 by 2 by 7, 6 is 2 by 3", "", [(72, r"59's tree of primes to 2")]),
 10: (A, [72], "round a crossing of two odd primes four cells are their own other: 1, 4, 11 and 14 round 15; round a prime, two", "the halving that finds them", [(72, r"four cells are their own other")]),
 11: (A, [72], "341 is 11 by 31: a doubling's round at it is 10, a part of 340; its cells multiplied are 0", "", [(72, r"a crossing passing as a prime by doubling")]),
 12: (A, [72], "across, a doubling's round is a part of the prime's prior: 10 of 10 round 11, 3 of 6 round 7", "", [(72, r"a part of the prime's prior")]),
 13: (A, [72], "a doubling passes all the cells at 9 of the sixteen odd primes of the names, and a part at 7", "with no last is a field's open asking, and no drawing says it", [(72, r"all the cells, or a part")]),
 14: (A, [69, 72], "a prime one less than a doubling, 3, 7, 31 and 127: its round across its doublings; 11 doublings less 1 is 23 by 89", "with no last is a field's open asking", [(72, r"a prime one less than a doubling")]),
 15: (D, [42], "", "a number whose parts add to its double, 6 and 28: an idea asked", [(42, r"perfect")]),
 16: (A, [69, 72], "a doubling of wires and its +1: 3, 5, 17, 257 and 65537, and at 32 wires 641 by 6700417; its round across a doubling", "the 17-sided figure is named in the 42nd alone", [(69, r"641 by 6700417"), (69, r"five primes of a doubling's \+1"), (72, r"one more than a doubling's doubling")]),
 17: (A, [72], "round a prime's own square a doubling's round is the prime's by the prime; to 10,000 the prime's own round at 1,093 and 3,511 alone", "", [(72, r"a doubling round a prime's own square")]),
 18: (A, [61, 63, 71], "rows of 30, eight mes a row; cones of 30 to 120; a seam of 24 under a seam of 30", "", [(71, r"rows of 30, eight mes a row"), (63, r"seam of 24"), (61, r"120")]),
 19: (A, [65, 71], "a me-parity past 3 is a seam of six's +1 or its −1, four and four in a row of 30", "", [(65, r"seam of six's \+1 or its −1"), (71, r"seam of six's \+1 or its −1")]),
 20: (A, [63], "a me-parity's square on the co-linear, one on from a seam of 24", "", [(63, r"one on from a seam of 24")]),
 21: (B, [46, 63], "n by n and n and 41: forty primes, and at 40 it is 41 by 41, the 46th", "rows of primes on a square spiral", [(46, r"forty primes")]),
 22: (D, [42], "", "the primes of the plane: an idea asked", [(42, r"primes of the plane")]),
 23: (B, [52, 55, 65], "a me-parity aiming prior is two me agains added, the 52nd", "", [(52, r"all are two me agains added")]),
 24: (B, [48, 64], "two primes seen from one another's sides, the quarter parted by its diagonal, the 48th", "", [(48, r"quarter parted by its diagonal"), (64, r"48th's quarter")]),
 25: (C, [63, 71], "a newborn's crossing one a column: all eight columns of a row of 30 with newborns", "newborns at all columns with no last", [(71, r"one a column"), (42, r"Dirichlet")]),
 26: (B, [49, 65], "a seam's numbers by its cells settle at no seam, the 49th", "", [(49, r"settle at no seam"), (42, r"26,861")]),
 27: (D, [42], "", "long rows of primes at one between: an idea asked", [(42, r"Green and Tao")]),
 28: (D, [42], "", "a prime one past a me again: an idea asked; the 71st draws a newborn's square, its opening", [(42, r"Landau's fourth")]),
 29: (C, [71], "a universe from a newborn's square to the next newborn's, with its newborns", "a newborn between a square and its next square", [(71, r"its universe"), (42, r"Legendre")]),
 30: (D, [42], "", "a newborn ahead of a number's double: an idea asked; this session's page of a me-parity a 0 says it to 10,000", [(42, r"Bertrand")]),
 31: (A, [65, 71], "two about one centre, a seam of six with a newborn at both its sides: a tie, 14 of 35 to 210", "with no last is a field's open asking, and no drawing says it", [(65, r"two about one centre with no last is a field's open asking"), (71, r"a tie: two newborns about one centre")]),
 32: (C, [46, 71], "betweens of 2, 4 and 6 of the seventeen universes; a round's widest gap, the 46th", "all even betweens, with no last", [(42, r"Polignac"), (46, r"widest gap goes on")]),
 33: (C, [46, 71], "the cells of two about one centre in a round: 1, 3, 15, 135 and 1485, the 46th", "societies of more than two, and their rate", [(46, r"1, 3, 15, 135 and 1485"), (42, r"Hardy and Littlewood")]),
 34: (B, [55, 62, 65], "one of three is at the me 0, crossed by 3: past 3, 5 and 7, no three, the 55th", "", [(55, r"past 3, 5 and 7, no three"), (62, r"3, 5 and 7")]),
 35: (C, [71], "two ties side by side in a row of 30: 11, 13, 17 and 19; 101 to 109; 191 to 199", "said as fours about the middle of a row", [(71, r"a tie: two newborns about one centre")]),
 36: (C, [61], "a name's prime and its podal about 30, 60 less it: pairs of primes adding to 60", "two primes added at all even numbers", [(61, r"podal about 30, 60 less it"), (42, r"Goldbach")]),
 37: (E, [], "", "three me-parities added at an odd number: an idea asked", []),
 38: (B, [46, 49, 63, 65], "the widest from a prime to its next below 4,000,000 is 148, the 49th; a round's widest gap, the 46th", "", [(49, r"widest from a prime to its next below 4,000,000 is 148"), (46, r"widest gap goes on")]),
 39: (B, [49, 65], "me-parities with their next no more than 246 on, at all spans by 4, the 49th", "", [(49, r"no more than 246")]),
 40: (C, [60, 61, 63, 71], "the seams 6, 30 and 210, drawn as seams", "the between most often, 6, then 30, then 210", [(71, r"210"), (61, r"[Ss]eam of 30")]),
 41: (D, [42], "", "the parts of one of two about one centre, added: an idea asked", [(42, r"Brun")]),
 42: (B, [36, 66], "a field's zeros on a line, next is other-than now, the 36th", "a field's arithmetic, not executed in a reduced drawing", [(36, r"Riemann's hypothesis"), (66, r"36th's zeros on a line")]),
 43: (B, [37, 66], "a field's is-not at 906,150,257, the 37th", "", [(37, r"906,150,257")]),
 44: (C, [66], "a number's living parity, a + or a −", "the living parities added along, at numbers of no prime twice", [(66, r"living parity is a \+ or a −"), (42, r"Mertens")]),
 45: (C, [39, 71], "a universe's newborns beside its round's own rate, a rate with its two numbers", "the me-parities along, as a smooth value", [(71, r"a rate, and no number of the names"), (42, r"staircase")]),
 46: (C, [63, 71], "the open cells of a round, less at a next seam: 2 of 6, 8 of 30, 48 of 210", "the me-parities' parts of one, added with no last", [(71, r"2, 8, 48, 480 and 5,760")]),
 47: (D, [36, 42], "", "the 0s on the line, spaced: an idea asked; the 36th draws 29 of them", [(42, r"Montgomery and Dyson")]),
 48: (D, [42], "", "how many primes are multiplied in a number, its spread: an idea asked; the 66th draws the living parity", [(42, r"Erd")]),
 49: (A, [66], "a number's living parity, a + or a −; at 210, 16 a − and 5 a +", "close to alike at all numbers: the 66th resolves neither", [(66, r"rows 49 and 61 are of this living parity")]),
 50: (C, [37, 66], "the living parity, stepped to a number", "the hypothesis said by the living parities added", [(66, r"living parity is a \+ or a −")]),
 51: (D, [42], "", "the hypothesis in other fields of numbers: an idea asked", [(42, r"hypothesis for pieces")]),
 52: (A, [72], "a number's own cell across is its step: round 11 by a doubling, 7 is at the 7th", "", [(72, r"a number's own cell across is its step")]),
 53: (C, [71], "on a torus of 30 by 7, the row at 1 of 7: newborns one past a crossing of 7", "one past a crossing of a prime, with no last", [(71, r"a row a cell of 7")]),
 54: (E, [], "", "curves round a prime: an idea asked", []),
 55: (E, [], "", "the largest known me-parity: an idea asked", []),
 56: (A, [72], "a path of 3 mes, a next me either but not both of two priors, passes all 7 cells of 3 binaries but the all-0", "", [(72, r"either but not both of two priors")]),
 57: (B, [46, 63], "n by n and n and 41: forty primes, and at 40 it is 41 by 41, the 46th", "", [(46, r"at 40 it is 41 by 41")]),
 58: (E, [], "", "a number as the code of a sequence, by its primes multiplied in: an idea asked", []),
 59: (D, [42], "", "the 13 and the 17 of a living thing's years: an idea asked", [(42, r"cicadas")]),
 60: (C, [41, 60], "a cube of 4, the 41st", "three of four in a cube, sixty-four, and their parities", [(41, r"a cube of 4")]),
 61: (A, [66, 71], "past the window a seam's torus says a cell between, and not its living parity", "the 66th resolves neither", [(66, r"Past the window a seam's torus says a cell between, and not its living parity"), (71, r"two newborns multiplied")]),
 62: (A, [56, 63, 71], "a newborn priming a surface: rows of 30, a cell in its copies, one crossed", "", [(71, r"one crossed"), (56, r"field's sieve, with a wheel")]),
 63: (A, [72], "a me-parity transmitting across to a larger one: 2 to 3 to 7 to 29 to 59, its giver by a number and 1", "", [(72, r"a me-parity transmitting across to a larger one")]),
}

def text_of():
    spec = importlib.util.spec_from_file_location("the_plan_s_lines", HERE / "a_reduced_drawing_by_the_plan_s_lines.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.text_of
def nth(n): return f"{n}{'th' if 10 < n % 100 < 14 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
def join(xs, last="and"):
    xs = [str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {last} " + xs[-1]

def tables(rows, k):                                                          # the five standings as five tables, for this session's page
    def ds(v): return ", ".join("the " + nth(x) for x in v) if v else "none"
    out = []; by = Counter(v[0] for v in MAP.values())
    for st, title, wide in ((A, "## 1 Drawn, in a reduced drawing", 4), (B, "## 2 Drawn, in a drawing of the 56, and gathered", 4), (C, "## 3 Its surface drawn, and its own sentence not", 5),
                            (D, "## 4 Named in the 42nd's form alone", 3), (E, "## 5 In no drawing", 3)):
        out += [f"{title}: {by[st]}", "", {4: "| Row | The field's words | Its drawings | What is drawn |", 5: "| Row | The field's words | Its drawings | What is drawn | What is not drawn |",
                                             3: "| Row | The field's words | The idea asked |"}[wide], "|" + "---|" * wide]
        for r in range(1, 64):
            s_, dr, drawn, not_, _ = MAP[r]
            if s_ != st: continue
            f = rows[r][k[2]]
            out.append(f"| {r} | {f} | {ds(dr)} | {drawn}{'; ' + not_ if not_ else ''} |" if wide == 4 else f"| {r} | {f} | {ds(dr)} | {drawn} | {not_} |" if wide == 5 else f"| {r} | {f} | {not_} |")
        out.append("")
    return "\n".join(out)

def checks(root):
    root = Path(root).resolve(); lines = []
    def line(kind, ok, words_): lines.append((kind if ok else "is-not", words_))
    table = list(csv.DictReader(open(root / "incoming/v408primes/The_interests_in_the_primes.csv", encoding="utf-8")))
    k = list(table[0].keys()); rows = {int(r["Row"]): r for r in table}
    line("is", len(table) == 63 and sorted(rows) == list(range(1, 64)) and sorted(MAP) == list(range(1, 64)),
         "v408primes' table of the interests in the primes is 63 rows, and a standing in the illustrating is said of all 63")
    text = text_of(); T = {}
    def words_of(n):
        if n not in T: T[n] = text(root, n)
        return T[n]
    line("is", all(len(words_of(n).split()) > 20 for n in range(1, 73)), "the words of all 72 drawings are opened: the 56, and this session's sixteen, the 57th to the 72nd")
    missing = [(r, n, pat) for r, (_, _, _, _, ev) in MAP.items() for n, pat in ev if not re.search(pat, words_of(n))]
    said = sum(len(ev) for _, _, _, _, ev in MAP.values())
    line("is", not missing, f"a drawing named for an interest says the words given for it, in its own text: {said} sayings in {len({n for v in MAP.values() for n, _ in v[4]})} drawings"
         + ("" if not missing else f"; not found: {missing[:4]}"))
    by = Counter(v[0] for v in MAP.values()); order = (A, B, C, D, E)
    line("is", sum(by.values()) == 63 and all(not v[1] for v in MAP.values() if v[0] == E) and all(v[1] == [42] or 42 in v[1] for v in MAP.values() if v[0] == D)
         and all(any(n >= 59 for n in v[1]) for v in MAP.values() if v[0] == A),
         "the five standings are all 63: " + "; ".join(f"{by[x]} {x}" for x in order))
    for x in order:
        rs = sorted(r for r, v in MAP.items() if v[0] == x)
        line("judged", True, f"{x}, {len(rs)}: the rows {join(rs)}")
    res = [r for r in rows if rows[r]["Standing"].startswith("resolved")]
    cross = {x: (sum(1 for r in res if MAP[r][0] == x), sum(1 for r in rows if r not in res and MAP[r][0] == x)) for x in order}
    line("found", True, "by the table's own standing, resolved and of more competency possible: " + "; ".join(f"{x}, {a} and {b}" for x, (a, b) in cross.items()))
    reduced = Counter(n for v in MAP.values() if v[0] in (A, C) for n in v[1] if n >= 59)
    line("found", True, "the reduced drawings by the interests drawn in them, or with a surface in them: " + "; ".join(f"the {nth(n)}, {c}" for n, c in sorted(reduced.items())))
    line("found", True, "a standing is this session's judging. A second session's going through is asked, and v410primes' the most: the rows are its own")
    return lines, dict(rows=rows, keys=k, by=by, order=order)

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]; root = Path(args[0] if args else ".").resolve()
    lines, own = checks(root)
    if "--tables" in sys.argv: print(tables(own["rows"], own["keys"])); sys.exit(0)
    for kind, words_ in lines: print(f"{kind:<8}{words_}")
    if "--lay" in sys.argv and not [1 for a, _ in lines if a == "is-not"]:
        out = HERE.parent / "The_prime_interests_an_interest_a_row_its_standing_in_the_illustrating.csv"; k = own["keys"]
        with open(out, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["Row", "The interest, in the prime table's own naming", "The field's words", "Its standing in the prime table", "Its standing in the illustrating, judged",
                        "Its drawings", "What is drawn", "What is not drawn, or the idea asked"])
            for r in range(1, 64):
                st, ds, drawn, not_, _ = MAP[r]; row = own["rows"][r]
                w.writerow([r, row[k[1]], row[k[2]], "resolved" if row["Standing"].startswith("resolved") else "more competency possible", st, "; ".join(map(str, ds)), drawn, not_])
        print("\nlaid: one table, an interest a row, in incoming/v410illustrating/")
    n = Counter(a for a, _ in lines)
    print(f"\n{n['is']} are is; {n['judged']} are judged, and said as judged; {n['found']} are found, whole" + (f"; {n['is-not']} IS-NOT" if n["is-not"] else ""))
    sys.exit(1 if n["is-not"] else 0)
