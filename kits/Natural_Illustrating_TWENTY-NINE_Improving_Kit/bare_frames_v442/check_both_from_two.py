"""The check of the drawing of Both from two, for the bare frame at 4.3.

    python3 -I check_both_from_two.py A_ROOT

Each answer is all or none at all. It reads the project's gathering file for one observing naming a prime and
its other-than number together, the document's 4.3, and the drawing waiting at Exhibit TWENTY-NINE Natural
Illustrating. Its living numbers are by the project's own loops. It writes no file and decides nothing.
"""
import os, sys

def the_numbers():
    """The numbers the drawing goes along, 0 to 18."""
    return list(range(0, 19))

def the_arrivings(bound):
    """The loops, the project's one method: a loop of a living number arrives at it, at twice it and on.
    It gives, for each number to the bound, the living numbers whose loops arrive at it."""
    at = {n: [] for n in range(bound + 1)}
    for k in range(2, bound + 1):
        if not at[k]:
            for m in range(k, bound + 1, k):
                at[m].append(k)
    return at

def living(n, at=None):
    """A number from 2 on is living if no loop arrives at it but its own."""
    at = at or the_arrivings(max(the_numbers()))
    return n >= 2 and at[n] == [n]

def the_naming(n, at=None):
    """At 0 and 1 no location is prime or other-than; from 2 on a number is one of the two and no both."""
    if n < 2:
        return "no location"
    return "a prime" if living(n, at) else "an other-than"

def the_opening():
    """At 2 the alternation is, and both begin together: 2 the first prime, 4 the first other-than."""
    return (2, 4)

def the_one_observing():
    """One observing names a prime and names its other-than number together: no loop arrived at 17,
    and the loop of 3 arrived at 15."""
    return (17, 15, 3)

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    said = []
    def say(ok, line):
        said.append(ok); print(("is     " if ok else "is-not ") + line)
    g = open(os.path.join(root, "gathering-value", "The_Prime_and_Other-than_Numbers.md"), encoding="utf-8").read()
    d = open(os.path.join(root, "incoming", "v428living-object", "The_Prime_and_Other-than_Numbers.md"), encoding="utf-8").read()
    i = open(os.path.join(root, "gathering-value", "Natural_Illustrating.md"), encoding="utf-8").read()
    ns = the_numbers()
    at = the_arrivings(max(ns))
    say(len(ns) == 19 and len(set(ns)) == 19, "the drawing goes along nineteen numbers, 0 to 18, each one and none twice")
    say([the_naming(n, at) for n in (0, 1)] == ["no location", "no location"],
        "at 0 and 1 no location is prime or other-than, the 0 no thing and the 1 a direction")
    say(all(the_naming(n, at) in ("a prime", "an other-than") for n in ns if n >= 2),
        "from 2 on each number is a prime or an other-than, one of the two and no number both")
    say([n for n in ns if the_naming(n, at) == "a prime"] == [2, 3, 5, 7, 11, 13, 17],
        "the primes to 18 by the loops are 2, 3, 5, 7, 11, 13 and 17")
    say([n for n in ns if the_naming(n, at) == "an other-than"] == [4, 6, 8, 9, 10, 12, 14, 15, 16, 18],
        "the other-thans to 18 are 4, 6, 8, 9, 10, 12, 14, 15, 16 and 18, each a loop arriving at it")
    p0, o0 = the_opening()
    say(the_naming(p0, at) == "a prime" and the_naming(o0, at) == "an other-than" and at[o0][0] == 2,
        "at 2 both open together, 2 the first prime and the alternation itself and 4 the first other-than, 2's own arriving")
    pr, ot, lp = the_one_observing()
    say(at[pr] == [pr] and lp in at[ot],
        "one observing names 17 a prime, no loop arriving at it, and 15 an other-than, the loop of 3 arriving at it")
    say("One observing names a prime and names its other-than number together" in g,
        "the project has one observing naming a prime and its other-than number together")
    say("at 0 and 1 no location is prime or composite" in d,
        "the document has at 0 and 1 no location prime or other-than")
    say("both begin together" in d, "the document has both beginning together")
    say("opening together at 2 with the alternation" in i,
        "the drawing waiting has the two opening together at 2 with the alternation")
    say("no location at 0 and 1 prime or composite" in i,
        "the drawing waiting has no location at 0 and 1 prime or other-than")
    say("4.3 Both from two" in d, "the document has its section at 4.3")
    print()
    print(f"{sum(said)} of {len(said)} are is" if all(said) else f"{sum(said)} of {len(said)} are is, and one line is not")
