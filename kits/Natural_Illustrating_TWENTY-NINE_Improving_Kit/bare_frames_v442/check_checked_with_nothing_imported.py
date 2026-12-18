"""The check of the drawing of Checked with nothing imported, for the bare frame at 8.1.

    python3 -I check_checked_with_nothing_imported.py A_ROOT

Each answer is all or none at all. It reads the Lean file of the living numbers and its returned record at
v425primeplan, the maker's record of the parities again at 4pq, the document's 8.1, the project's module of what
is checked, and the drawing waiting at Exhibit TWENTY-NINE Natural Illustrating. It writes no file and decides
nothing.
"""
import os, re, sys

LEAN = ("incoming", "v425primeplan", "instruments", "LivingPrimes.lean")
RECORD = ("incoming", "v425primeplan", "instruments", "LivingPrimes_returned.txt")
MAKER = ("incoming", "v425primeplan", "instruments", "parities_again_at_4pq_returned.txt")

def the_sentences(root):
    """The sentences of the living numbers the checker's own record names, in its own order."""
    lines = open(os.path.join(root, *RECORD), encoding="utf-8").read().split("\n")
    return [re.match(r"'LivingPrimes\.([A-Za-z_]+)'", l).group(1) for l in lines if l.startswith("'LivingPrimes.")]

def nothing_imported(root):
    """No import line at the Lean file: the checker goes through it with nothing imported."""
    return [l for l in open(os.path.join(root, *LEAN), encoding="utf-8").read().split("\n") if l.startswith("import ")]

def the_claim(root):
    """One claim drawn whole: a sentence, its theorem under it, and its returned record beside it."""
    page = open(os.path.join(root, *LEAN), encoding="utf-8").read().split("\n")
    i = [k for k, l in enumerate(page) if l.startswith("theorem numbering_unique")][0]
    rec = [l for l in open(os.path.join(root, *RECORD), encoding="utf-8").read().split("\n")
           if "numbering_unique" in l][0]
    return ("numbering_unique", page[i].strip(), rec.strip())

def the_two_sayings():
    """At 4pq in the numbers, and at the moments of a torus of selves: the two said at 8.1 in one sentence."""
    return [("the spirals, by the maker", [("3 and 5", 60), ("5 and 7", 140)]),
            ("the selves, by Exhibit ONE's code", [("3 and 5", 12), ("5 and 7", 20)])]

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    said = []
    def say(ok, line):
        said.append(ok); print(("is     " if ok else "is-not ") + line)
    d = open(os.path.join(root, "incoming", "v428living-object", "The_Prime_and_Other-than_Numbers.md"), encoding="utf-8").read()
    g = open(os.path.join(root, "gathering-value", "The_Prime_and_Other-than_Numbers.md"), encoding="utf-8").read()
    i = open(os.path.join(root, "gathering-value", "Natural_Illustrating.md"), encoding="utf-8").read()
    mk = open(os.path.join(root, *MAKER), encoding="utf-8").read()
    s = the_sentences(root)
    say(len(s) == 13 and len(set(s)) == 13,
        "the checker's own record names thirteen sentences of the living numbers, each one and none twice")
    say(nothing_imported(root) == [], "the Lean file has no import line: it is gone through with nothing imported")
    nm, th, rec = the_claim(root)
    say(nm in th and nm in rec,
        "one claim is drawn whole: the sentence numbering_unique, its theorem under it and its returned record beside it")
    say("twelve sentences accepted by a checker with nothing imported" in d,
        "the document's 8.1 says twelve sentences, the record naming thirteen, a naming open")
    say("Thirteen sentences of the living numbers gone through by the checker with nothing imported" in g,
        "the project's module of what is checked says thirteen")
    sp = dict(the_two_sayings()[0][1]); se = dict(the_two_sayings()[1][1])
    say(sp["3 and 5"] == 4*3*5 and sp["5 and 7"] == 4*5*7,
        "the spirals come to their parities again together at 4pq, 60 for 3 and 5 and 140 for 5 and 7")
    say("p = 3, q = 5, coprime: True: parities again together first at moment 60 = 4pq" in mk
        and "p = 5, q = 7, coprime: True: parities again together first at moment 140 = 4pq" in mk,
        "the maker's own record says the same two moments, 60 and 140")
    say("3 and 5 every 12 moments" in d and "5 and 7 every 20" in d,
        "the document says the torus of selves comes to its parities again every 12 moments for 3 and 5 and every 20 for 5 and 7")
    say(se["3 and 5"] == 12 and se["5 and 7"] == 20 and sp["3 and 5"] // se["3 and 5"] == 5
        and sp["5 and 7"] // se["5 and 7"] == 7,
        "the moments of the selves go into the numbers of the spirals q times, 60 by 12 at 5 and 140 by 20 at 7")
    say("the two that 8.1 says in one sentence drawn as one or as two" in i,
        "the drawing waiting asks for the two of one sentence drawn as one or as two")
    say("a claim as a sentence with its theorem under it and its returned record beside it" in i,
        "the drawing waiting has a claim a sentence with its theorem under it and its record beside it")
    say("8.1 Checked with nothing imported" in d, "the document has its section at 8.1")
    print()
    print(f"{sum(said)} of {len(said)} are is" if all(said) else f"{sum(said)} of {len(said)} are is, and one line is not")
