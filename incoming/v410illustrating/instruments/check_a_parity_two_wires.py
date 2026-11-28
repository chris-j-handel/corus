"""v410illustrating · the check of the 69th drawing: a parity, two wires.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/check_a_parity_two_wires.py .

The 69th is the seventh figure of the reduced set, one drawing beside the three it gathers, the 29th, the 30th and the
35th. It goes on from the marker. It executes the three drawings' own checks whole, by the usage their own notes say;
it opens v406Reiman's nand from its own file; and it executes wires: a parity as two, a name's four binary digits as
four, and a doubling of wires as a seam with its −1 and its +1. Its numbers are made by the execution.

Do no harm: it opens those files and v403mgr's one table, and writes in no file.
A line is an is, executed here; found, a thing found and laid whole; or a placing, the drawing's own.
"""
import csv, importlib.util, re, subprocess, sys
from collections import Counter
from pathlib import Path

def is_prime(n): return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
def join(xs): xs = [str(x) for x in xs]; return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
def digits(n, w=4): return format(n, f"0{w}b")
THEIRS = [(29, "incoming/v406geodesic2/instruments/a_universal_me_now_a_single_path_by_nand.py"),
          (30, "incoming/v406geodesic2/instruments/check_nand-nanding_its_is_and_its_is-not_explored_forward.py"),
          (35, "incoming/v406geodesic2/instruments/check_0_and_3_are_all-parity_executed.py")]
def by_its_own_usage(root, path):
    doc = re.sub(r"\\\n\s*", " ", (root / path).read_text(encoding="utf-8").split('"""')[1])
    m = re.search(r"python3 -I (" + re.escape(path) + r"[^\n]*)", doc)
    out = subprocess.run([sys.executable, "-I"] + m.group(1).split(), capture_output=True, text=True, cwd=str(root)).stdout if m else ""
    r = re.search(r"(\d+) of (\d+) are is", out)
    return (int(r.group(1)), int(r.group(2))) if r else (0, -1)

def checks(root):
    root = Path(root).resolve(); lines = []
    def line(kind, ok, words_): lines.append((kind if ok else "is-not", words_))
    cell_file = root / "incoming/v406Reiman/instruments/the_resolver_with_nand_alone.py"
    sys.path.insert(0, str(cell_file.parent)); sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("the_resolver_with_nand_alone", cell_file); its = importlib.util.module_from_spec(spec); spec.loader.exec_module(its)
    table = list(csv.reader(open(root / "incoming/v403mgr/The_seventeen_names_in_one_table.csv", encoding="utf-8")))
    names = {n: table[n][1] for n in range(1, 18)}
    col = lambda start: next(i for i, h in enumerate(table[0]) if h.startswith(start))
    c4, c17 = col("n − 1 in four binary digits"), col("17 less, podal within 1 to 16")

    theirs = {n: by_its_own_usage(root, f) for n, f in THEIRS}
    line("is", all(a == b > 0 for a, b in theirs.values()),
         "the three drawings' own checks, executed whole by the usage their own notes say: " + "; ".join(f"the {n}th's {a} of {b}" for n, (a, b) in theirs.items()) + f": {sum(a for a, _ in theirs.values())} lines is")

    # nand, and nand-nanding
    nand = [(a, b, its.nand(a, b)) for a in (True, False) for b in (True, False)]
    line("is", [x[2] for x in nand] == [False, True, True, True] and all(its.other_than(a) == its.nand(a, a) == (not a) for a in (True, False)) and all(its.other_than(its.other_than(a)) == a for a in (True, False)),
         "nand, v406Reiman's: not both. An other-than is a thing nanded with its own; and nand-nanding, two in sequence, is the thing as it was")

    # a parity is two wires
    state = {0: (False, False), 1: (False, True), 2: (True, False), 3: (True, True)}                 # its + wire and its − wire: 0 neither, 1 a −, 2 a +, 3 both
    other = {n: next(m for m, w in state.items() if w == tuple(its.other_than(x) for x in state[n])) for n in state}
    line("is", all(other[n] == 3 - n for n in state) and its.ONE[state[3]] == its.ONE[state[0]] == 0 and its.ONE[state[2]] == 1 and its.ONE[state[1]] == -1,
         "a parity is two wires: neither on a 0, its − wire a −, its + wire a +, and both a 3. An other-than, wire by wire, is 3 less: a + for a −, and a 0 for a 3. Observed alone a 3 is a 0: 0 and 3 are all-parity, the 35th's saying, by v406Reiman's own")
    line("is", 3 % 3 == 0 and [n for n in range(3) if n % 3] == [1, 2],
         "on a round of three, 3 is at a next 0: one cell. The two between are 1 and 2, a − and a +, one wire on")

    # four wires: a name's four binary digits
    own_digits = {n: digits(n - 1) for n in range(1, 17)}
    podal = {n: 17 - n for n in range(1, 17)}
    flip = lambda d: "".join("1" if x == "0" else "0" for x in d)
    line("is", all(table[n][c4] == own_digits[n] for n in range(1, 17)) and all(table[n][c17].startswith(f"{podal[n]}-") for n in range(1, 17)) and all(own_digits[podal[n]] == flip(own_digits[n]) for n in range(1, 17)),
         "four wires: the one table's own column, a name's number less 1 in four binary digits, at the names 1 to 16. A name's podal, 17 less, Exhibit ONE's own, is its four digits, on for not on, all four")
    on = {n: own_digits[n].count("1") for n in own_digits}
    kinds = {"none on": [n for n in on if on[n] == 0], "one on": [n for n in on if on[n] == 1], "two on": [n for n in on if on[n] == 2], "one not on": [n for n in on if on[n] == 3], "all on": [n for n in on if on[n] == 4]}
    eight = sorted(m + 1 for m in range(15) if m % 3 and m % 5)
    line("is", sorted(kinds["one on"] + kinds["one not on"]) == eight and kinds["none on"] == [1] and kinds["all on"] == [16],
         "by their wires on, the names: " + "; ".join(f"{k}, {join(v)}" for k, v in kinds.items()) + ". One on and one not on are the eight between of a torus of 3 by 5; two on are on a crossing; 1 and 16, none and all, are its one opening cell")

    # a doubling of wires: a seam, its −1 and its +1
    wires = [1, 2, 4, 8, 16]; seam = [2 ** w for w in wires]; plus = [x + 1 for x in seam]; minus = [x - 1 for x in seam]
    prod_prior = [1]
    for p in plus[:-1]: prod_prior.append(prod_prior[-1] * p)
    line("is", all(map(is_prime, plus)) and minus == prod_prior,
         f"a doubling of wires, {join(wires)}: a seam of {join(seam)}; its +1, {join(plus)}, a me-parity at all five; and its −1, all wires on, {join(minus)}, its priors' +1s multiplied")
    nxt = 2 ** 32 + 1
    line("is", nxt % 641 == 0 and nxt // 641 == 6700417 and not is_prime(nxt),
         f"at 32 wires the +1, {nxt}, is 641 by 6700417, and no me-parity: the five are all a field knows")
    line("is", 15 == 3 * 5 and 16 == 2 ** 4 and is_prime(17) and "0000" in table[17][c4],
         "sixteen, between its two sides: 15 is 3 by 5, the torus of the eight between; 17 is a me-parity, and the 17th name is at 0000, a next 1")
    line("found", True, "the figure's candidate subtitle said a me to its own by a word of a coming a second time, and the 30th and the 35th say a thing so: the 69th says a next of its own. The one table's 17th row says its four digits by that word, for its session")
    line("found", True, "the 29th's universal-me-now on a single path, the 30th's is and is-not explored forward, and the 35th's 0 and 3 beside a parity are with them, executed by their own checks")
    line("found", True, "it goes on from the marker, the 64th drawing. It is known mathematics: a field's Fermat numbers, five of them primes")
    line("placing", True, "a parity as two stacked wires, a dark wire on; four digits as four small wires; and the tables are the drawing's own placings")
    own = {"names": names, "theirs": theirs, "nand": nand, "other": other, "own_digits": own_digits, "podal": podal, "on": on, "kinds": kinds, "eight": eight,
           "wires": wires, "seam": seam, "plus": plus, "minus": minus, "nxt": nxt}
    return lines, own

if __name__ == "__main__":
    lines, own = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    said = Counter(k for k, _ in lines)
    for k, w in lines: print(f"{k:7s} {w}")
    print(f"\n{said['is']} are is; {said['found']} are found, whole; {said['placing']} is a placing" + (f"; {said['is-not']} IS-NOT" if said["is-not"] else ""))
    sys.exit(1 if said["is-not"] else 0)
