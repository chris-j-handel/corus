"""The check of the drawing of A number a location, and one set of numbers, for the bare frame at 2.3.

    python3 -I check_a_number_a_location.py A_ROOT

Each answer is all or none at all. It reads the project's gathering file for a number a location and for a
multiplying as an area read on the surface, the document's 2.3, and the drawing waiting at Exhibit TWENTY-NINE
Natural Illustrating. It writes no file and decides nothing.
"""
import os, sys

def the_places():
    """The places the one sequencing draws, −8 to 8, the 0 at its centre, a number a location apiece."""
    return list(range(-8, 9))

def the_two_directions():
    """Both directions in the one sequencing, each a direction and no location."""
    return [("+1", 1), ("−1", -1)]

def the_observed():
    """An observing of a number is that one number: one place of the sequencing and no other."""
    return 7

def the_area():
    """A multiplying read as an area on the surface, 2 by 3, its reading a place like each other place."""
    return (2, 3, 6)

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    said = []
    def say(ok, line):
        said.append(ok); print(("is     " if ok else "is-not ") + line)
    g = open(os.path.join(root, "gathering-value", "The_Prime_and_Other-than_Numbers.md"), encoding="utf-8").read()
    d = open(os.path.join(root, "incoming", "v428living-object", "The_Prime_and_Other-than_Numbers.md"), encoding="utf-8").read()
    i = open(os.path.join(root, "gathering-value", "Natural_Illustrating.md"), encoding="utf-8").read()
    pl = the_places()
    say(len(pl) == 17 and len(set(pl)) == 17 and pl[len(pl) // 2] == 0,
        "the one sequencing draws seventeen places, each one and none twice, the 0 at its centre")
    say([v for _, v in the_two_directions()] == [1, -1],
        "both directions are in it, +1 ahead and −1 back through the 0, each a direction and no location")
    say(the_observed() in pl, "the observing is at one place of the sequencing and no other")
    a, b, r = the_area()
    say(a * b == r and r in pl,
        "the area of 2 by 3 reads 6, a place of the sequencing like each other place and no product's own place")
    say("one sequencing from no thing with both directions in it" in i,
        "the drawing waiting has the numbers one sequencing from no thing with both directions in it")
    say("an observing of a number that one number" in i,
        "the drawing waiting has an observing of a number that one number")
    say("the set of all existing integers that one set" in i,
        "the drawing waiting has the set of all existing integers that one set")
    say("with no product drawn as a location" in i,
        "the drawing waiting asks for no product drawn as a location")
    say("a number a location, next and same" in g,
        "the project has the one sequencing, a number a location, next and same")
    say("an area read on the surface and never performed" in g,
        "the project has a multiplying an area read on the surface and never performed")
    say("2.3 A number a location, and one set of numbers" in d, "the document has its section at 2.3")
    print()
    print(f"{sum(said)} of {len(said)} are is" if all(said) else f"{sum(said)} of {len(said)} are is, and one line is not")
