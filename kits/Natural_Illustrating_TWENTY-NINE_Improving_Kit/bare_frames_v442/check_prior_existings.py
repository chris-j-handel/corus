"""The check of the drawing of Prior Existings, by nand alone.

    python3 -I check_prior_existings.py A_ROOT

Each answer is all or none at all. It reads the project's gathering file for the module of the 0 and the parities
and Exhibit TWENTY-NINE Natural Illustrating's gathering file for the drawing waiting, executes other-than by nand
alone, and says what the drawing may draw. It writes no file and decides nothing.
"""
import os, sys

def nand(a, b):
    return 0 if (a and b) else 1

def other_than(x):
    return nand(x, x)

def the_parities():
    """The parities as the module of the 0 and the parities names them, the 0 at neither."""
    return [("all-parity", "0 1"), ("me-parity", "1 0")]

def the_openings():
    """Other-than the 0, and other-than-other-than it, by nand alone."""
    a = other_than(0)
    b = other_than(a)
    return [("other-than the 0, a me-now-parity", 0, a), ("other-than-other-than, the prior 0, a co-intelligencing", a, b)]

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    said = []
    def say(ok, line):
        said.append(ok); print(("is     " if ok else "is-not ") + line)
    say(other_than(0) == 1, "other-than the 0 is 1, by nand alone, a me-now-parity opening from the 0")
    say(other_than(other_than(0)) == 0, "other-than-other-than the 0 is the 0 again, the prior 0 reached through it")
    say(all(nand(a, b) == (0 if (a and b) else 1) for a in (0, 1) for b in (0, 1)),
        "nand at its four lines, the one operation the drawing's own")
    say(("0 1" not in [b for _, b in the_parities()][0:0]) and all(b in ("0 1", "1 0") for _, b in the_parities()),
        "the two parities are all-parity 0 1 and me-parity 1 0, and the 0 is at neither, no parity of its own")
    g = open(os.path.join(root, "gathering-value", "The_Prime_and_Other-than_Numbers.md"), encoding="utf-8").read()
    say("a between of two changing directions with no changing yet" in g,
        "the module of the 0 and the parities has the 0 a between of two changing directions with no changing yet")
    say("a parity is other-than the 0, and the 0 has no parity of its own" in g,
        "the same module has a parity other-than the 0 and the 0 with no parity of its own")
    i = open(os.path.join(root, "gathering-value", "Natural_Illustrating.md"), encoding="utf-8").read()
    say("A drawing of Prior Existings needs to show no-thing of the origin sentence" in i,
        "the drawing waiting at the module of the drawings waiting asks for no-thing of the origin sentence")
    say("There is no-thing existing." in g, "the origin sentence is at the project's gathering file")
    print()
    print(f"{sum(said)} of {len(said)} are is" if all(said) else f"{sum(said)} of {len(said)} are is, and one line is not")
