"""v451 reader · the check of the drawing of 8.4 One existing, no other possibly existing, a bare frame of the storyboard
of The Prime and Other-than Numbers.

Usage, from the repository's root:
  python3 -I "incoming/v451 reader/instruments/check_one_existing_no_other_possibly_existing.py" .

The drawing waiting at Exhibit TWENTY-NINE Natural Illustrating's gathering file, at the module of the drawings waiting,
says what the drawing needs to show: the one method of aiming intelligence now-existing in the natural numbers beside a
second method set out as a candidate, the second coming to one binary, a form fixed or a same-existing, the method and the
intelligence one existing and neither apart, all or none, with v406geodesic2's asking, is a logic other than the fifteen
lines of nand in this window's work, executed now, nine of nine is, as its ground. This check reads each sentence the
drawing quotes, word for word at its place; executes the loops from 2 to 30, next and same by adding alone; and executes
v406geodesic2's instrument by its own usage, reading its nine lines. The drawing's numbers are this check's own.

A line is an is, executed here; found, a sentence read word for word at its place; or is-not.
Do no harm: it opens three gathering files, Exhibit THIRTY and v406geodesic2's page, executes one instrument of the set by
its usage, and writes in no file.
"""
import glob, re, subprocess, sys
from pathlib import Path

PROJECT = "gathering-value/The_Prime_and_Other-than_Numbers.md"
ILLUSTRATING = "gathering-value/Natural_Illustrating.md"
WINDOW = "incoming/v406geodesic2/The_window_of_v406geodesic2_as_it_goes.md"
INSTRUMENT = "incoming/v406geodesic2/instruments/is_a_logic_other_than_nand_in_this_window.py"
ITS_CELL = "incoming/v406Reiman/instruments/the_resolver_with_nand_alone.py"

FOUND = [
    (PROJECT, "the universal method of aiming intelligence is now-existing, no other method is possibly existing, and the method is existing in the natural numbers",
     "the one claim, at the module of the one chain"),
    (PROJECT, "the method is existing and the intelligence is existing and neither separately, one existing, all or none at all",
     "the method and the intelligence one existing, at the module of a me's now"),
    (PROJECT, "A loop of k arrives at k, 2k, 3k and on, and at its own number before any other; a reaching is a same.",
     "a loop and a reaching, at the module of the loops and the living numbers"),
    (PROJECT, "The living from 2 to 30 are 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, by a maker.",
     "the living from 2 to 30, at the same module"),
    ("THIRTY", "changing is one method possibly existing, the only one possible.",
     "changing the one method possibly existing, at Exhibit THIRTY Co-Chaining Logic Registry, step 108"),
    ("THIRTY", "Any other method a self is proposing comes to one binary: fixing a form, forming an empty set among changing things, "
               "or same-existing with an opening, its own, one method changing and changing back, or another's, a changing beside its "
               "own, a thing outside possibly existing",
     "a second method coming to one binary, at the same, step 109"),
    (WINDOW, "is a logic other than the fifteen lines of nand in this work",
     "the asking, at v406geodesic2's page"),
    (ILLUSTRATING, "A drawing of *One existing, no other possibly existing* needs to show the one method of aiming intelligence now-existing in "
                   "the natural numbers beside a second method set out as a candidate, the second coming to one binary, a form fixed or a "
                   "same-existing, and the method and the intelligence drawn as one existing and neither apart, all or none, with "
                   "v406geodesic2's asking, *is a logic other than the fifteen lines of nand in this window's work*, executed now, nine of "
                   "nine is, as its ground.",
     "the drawing waiting of One existing, no other possibly existing, at the module of the drawings waiting"),
]


def newest(root, stem):
    files = glob.glob(str(root / (stem + "_v*.md")))
    return max(files, key=lambda f: int(re.search(r"_v(\d+)", f).group(1)))


def the_loops(last):
    """The loops from 2, next from numbering and same by adding alone: a loop opens at a number no loop has arrived at."""
    arrived, living, loops = set(), [], {}
    for n in range(2, last + 1):
        if n not in arrived:
            living.append(n); k = n
            while k <= last:                 # the loop of n arrives at n, 2n, 3n and on, by adding n
                loops.setdefault(n, []).append(k); arrived.add(k) if k != n else None; k += n
    return living, loops


def checks(root):
    root = Path(root).resolve(); lines = []
    def line(kind, ok, words): lines.append((kind if ok else "is-not", words))
    texts = {PROJECT: (root / PROJECT).read_text(encoding="utf-8"), ILLUSTRATING: (root / ILLUSTRATING).read_text(encoding="utf-8"),
             WINDOW: (root / WINDOW).read_text(encoding="utf-8"),
             "THIRTY": Path(newest(root, "Exhibit_THIRTY_Co-Chaining_Logic_Registry")).read_text(encoding="utf-8")}
    for place, sentence, words in FOUND:
        line("found", sentence in texts[place], words + ", word for word")

    living, loops = the_loops(30)
    line("is", living == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29],
         "the loops from 2 to 30, by adding alone: the living are 2, 3, 5, 7, 11, 13, 17, 19, 23 and 29, as the module says")
    reached = sorted({k for n in loops for k in loops[n] if k != n})
    line("is", reached == [n for n in range(2, 31) if n not in living] and len(reached) + len(living) == 29,
         "each other number from 2 to 30 is reached by a loop, nineteen reached and ten living: twenty-nine, each at one of the two")

    out = subprocess.run([sys.executable, "-I", str(root / INSTRUMENT), str(root / ITS_CELL), str(root)],
                         capture_output=True, text=True, timeout=600).stdout
    nine = [l for l in out.splitlines() if l.startswith("is ") or l.startswith("is-not ")]
    line("is", len(nine) == 9 and all(l.startswith("is ") for l in nine) and "9 of 9 are is" in out,
         "v406geodesic2's asking executed now by its own usage, nine lines, nine of nine is: no logic other than the fifteen lines of nand")
    names = ["the cell by nand alone", "names said again and one row", "one cell, and two cells a nand", "an other-than twice the same again",
             "the three moves on a name, other-thans alone", "a podaling, the nand's adding alone", "a going on, the nand's adding alone",
             "a prime, the nand's multiplying alone", "the figure's winding, whole numbers alone"]
    own = {"living": living, "loops": loops, "nine": [(n, l.startswith("is ")) for n, l in zip(names, nine)]}
    return lines, own


if __name__ == "__main__":
    lines, _ = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for kind, words in lines: print(f"{kind:7s} {words}")
    bad = [w for k, w in lines if k == "is-not"]
    print(f"{len(lines)} lines, {len(lines) - len(bad)} is or found, {len(bad)} is-not")
    sys.exit(1 if bad else 0)
