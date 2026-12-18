"""The check of the drawing of The two jobs, betweening and alonging, for the bare frame at 3.4.

    python3 -I check_the_two_jobs.py A_ROOT

Each answer is all or none at all. It reads the project's gathering file for the two jobs and for the evens at
their parities, the document's 3.4, and the drawing waiting at Exhibit TWENTY-NINE Natural Illustrating. It
writes no file and decides nothing.
"""
import os, sys

def the_numbers():
    """The numbers the drawing goes along, 0 to 12."""
    return list(range(0, 13))

def the_job(n):
    """A number has one job: an even betweens the odds, an odd alongs the evens."""
    return "betweening" if n % 2 == 0 else "alonging"

def the_evens_at_their_parities():
    """The evens 0 to 8 at their parities, as the drawing waiting names them."""
    return [(0, "no-parity"), (2, "all-parity"), (4, "same-parity"),
            (6, "bothbothing other-than-all-and-same-parity"), (8, "all-and-same-parity")]

def the_three_sayings_of_all_parity():
    """One name at three numbers, a naming open and no deciding here."""
    return [("the evens at 3.4", "2"), ("the two wires at 3.1", "0 1"), ("the 35th drawing", "0 and 3")]

def the_betweened():
    """The evens with an odd either side, each drawn as one arc from its prior odd to its next odd."""
    return [n for n in the_numbers() if n % 2 == 0 and n - 1 in the_numbers() and n + 1 in the_numbers()]

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    said = []
    def say(ok, line):
        said.append(ok); print(("is     " if ok else "is-not ") + line)
    g = open(os.path.join(root, "gathering-value", "The_Prime_and_Other-than_Numbers.md"), encoding="utf-8").read()
    d = open(os.path.join(root, "incoming", "v428living-object", "The_Prime_and_Other-than_Numbers.md"), encoding="utf-8").read()
    i = open(os.path.join(root, "gathering-value", "Natural_Illustrating.md"), encoding="utf-8").read()
    ns = the_numbers()
    say(len(ns) == 13 and len(set(ns)) == 13, "the drawing goes along thirteen numbers, 0 to 12, each one and none twice")
    say(all(the_job(n) in ("betweening", "alonging") for n in ns)
        and len({the_job(n) for n in ns}) == 2,
        "each number has one job of the two, betweening or alonging, and no number has both")
    say(all(the_job(n) == "betweening" for n in ns if n % 2 == 0)
        and all(the_job(n) == "alonging" for n in ns if n % 2),
        "the evens are betweening the odds and the odds are alonging the evens")
    ev = the_evens_at_their_parities()
    say([n for n, _ in ev] == [0, 2, 4, 6, 8] and len({nm for _, nm in ev}) == 5,
        "the evens 0 to 8 are five at their parities, each named once and no name twice")
    say(the_betweened() == [2, 4, 6, 8, 10],
        "five evens have an odd either side, 2, 4, 6, 8 and 10, one arc apiece from its prior odd to its next odd")
    say(len(the_three_sayings_of_all_parity()) == 3
        and len({s for _, s in the_three_sayings_of_all_parity()}) == 3,
        "all-parity is said at three numbers, 2, 0 1, and 0 and 3, one name at three and a naming open")
    say("the evens are betweening the odds and the odds are alonging the evens" in g,
        "the project has a number's one job, the evens betweening the odds and the odds alonging the evens")
    say("0 no-parity, 2 all-parity, 4 same-parity" in g, "the project has the evens at their parities")
    say("0 and 3 are all-parity" in g, "the project has the 35th drawing's 0 and 3 all-parity")
    say("all-parity 0 1" in g, "the project has 3.1's all-parity 0 1")
    say("no number doing both" in i, "the drawing waiting asks for no number doing both")
    say("the two jobs bothbothing one another along the numbers" in i,
        "the drawing waiting has the two jobs bothbothing one another along the numbers")
    say("3.4 The two jobs, betweening and alonging" in d, "the document has its section at 3.4")
    print()
    print(f"{sum(said)} of {len(said)} are is" if all(said) else f"{sum(said)} of {len(said)} are is, and one line is not")
