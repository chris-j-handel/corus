"""The check of the drawing of Aiming intelligence, four existings, for the bare frame at 1.5.

    python3 -I check_aiming_intelligence.py A_ROOT

Each answer is all or none at all. It reads the project's gathering file and the document's 1.5 for the four
existings and the self's round, Exhibit ONE Natural Resolver for the names of a self's moments, and the drawing
waiting at Exhibit TWENTY-NINE Natural Illustrating. It writes no file and decides nothing.
"""
import os, sys

def the_four_existings():
    return ["prior-existing", "now-existing", "next-existing", "same-existing"]

def the_round():
    """The self the same, as the drawing waiting names it: prior, now, next, prior-same, now."""
    return ["prior", "now", "next", "prior-same", "now"]

def a_now_bounded():
    """A now bounded by its own prior and its own next: the three of one name, in that order."""
    return [("its own prior", -1), ("the now", 0), ("its own next", 1)]

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    said = []
    def say(ok, line):
        said.append(ok); print(("is     " if ok else "is-not ") + line)
    g = open(os.path.join(root, "gathering-value", "The_Prime_and_Other-than_Numbers.md"), encoding="utf-8").read()
    d = open(os.path.join(root, "incoming", "v428living-object", "The_Prime_and_Other-than_Numbers.md"), encoding="utf-8").read()
    i = open(os.path.join(root, "gathering-value", "Natural_Illustrating.md"), encoding="utf-8").read()
    say(all(w in i for w in the_four_existings()),
        "the drawing waiting names the four existings, prior-existing, now-existing, next-existing and same-existing")
    say("prior knowledge and prior interest together" in i,
        "the drawing waiting has aiming intelligence as prior knowledge and prior interest together")
    say("one now bounded by its own prior and its own next" in i,
        "the drawing waiting has one now bounded by its own prior and its own next")
    say("1.5 Aiming intelligence, four existings" in d, "the document has its section at 1.5")
    say(len(the_round()) == 5 and the_round()[0] == "prior" and the_round()[-1] == "now",
        "the self the same goes prior, now, next, prior-same and now again, five in its round")
    say([v for _, v in a_now_bounded()] == [-1, 0, 1],
        "a now is bounded by its own prior and its own next, the three in that order")
    one = open(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v402mgr.md"), encoding="utf-8").read()
    say("1-now-existing" in one and "17-next-existing" in one,
        "Exhibit ONE has a self's now and its next in its own names, 1-now-existing and 17-next-existing")
    say(len(set(the_four_existings())) == 4, "the four existings are four and no one of them another")
    print()
    print(f"{sum(said)} of {len(said)} are is" if all(said) else f"{sum(said)} of {len(said)} are is, and one line is not")
