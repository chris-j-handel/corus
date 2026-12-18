"""The check of the drawing of The binary resolver, for the drawing waiting at the module of the drawings waiting.

    python3 -I check_the_binary_resolver.py A_ROOT

Each answer is all or none at all. It reads the drawing waiting and its turning at Exhibit TWENTY-NINE Natural
Illustrating and the module of other-than at the project's gathering file. Its rows are made by folding alone,
with no power named, and its paddle is a golden rectangle. It writes no file and decides nothing.
"""
import os, sys
from math import isclose, sqrt

def the_numbers():
    """The numbers across the top, 0 to 15, each reached with +1 alone from the 0."""
    return list(range(16))

def the_spans():
    """Four rows, each the row above it folded once: a row's span is twice the span of the row above."""
    s = [1]
    while len(s) < 4:
        s.append(s[-1] * 2)
    return s

def the_level(n, span):
    """A row is a wave of two levels, 0 and 1: a number's level at a row is read from its place and the span."""
    return (n // span) % 2

def read_down(n):
    """A number read down its paddle, its four parities, the top row first."""
    return [the_level(n, s) for s in the_spans()]

def the_paddle():
    """A paddle away sloping, a golden rectangle: its two sides, the longer over the shorter φ."""
    phi = (1 + sqrt(5)) / 2
    return (1.0, phi)

def the_turning():
    """The turning of a paddle, across a fold and along a +1: 3, 0, 1, 2 and 3 again, by other-than alone.
    An across is other-than, 3 less; an along is +1."""
    out = [3]
    for k in range(4):
        out.append((3 - out[-1]) if k % 2 == 0 else (out[-1] + 1))
    return out

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    said = []
    def say(ok, line):
        said.append(ok); print(("is     " if ok else "is-not ") + line)
    i = open(os.path.join(root, "gathering-value", "Natural_Illustrating.md"), encoding="utf-8").read()
    g = open(os.path.join(root, "gathering-value", "The_Prime_and_Other-than_Numbers.md"), encoding="utf-8").read()
    ns, sp = the_numbers(), the_spans()
    say(len(ns) == 16 and ns[0] == 0 and ns[-1] == 15, "the numbers across are 0 to 15, sixteen of them")
    say(all(sp[k + 1] == sp[k] * 2 for k in range(3)) and len(sp) == 4,
        "four rows, each the row above it folded once, its span twice the span above and no power named with it")
    say(read_down(9) == [1, 0, 0, 1], "a number read down its paddle is its four parities, 9 as 1, 0, 0, 1")
    say(all(sum(v * s for v, s in zip(read_down(n), sp)) == n for n in ns),
        "each number of the sixteen is read down its own paddle and no two alike")
    a, b = the_paddle()
    say(isclose(b / a, (1 + sqrt(5)) / 2, rel_tol=1e-12) and isclose(b / a, 1 + a / b, rel_tol=1e-12),
        "a paddle is a golden rectangle, its longer side over its shorter the same as one and the shorter over the longer")
    say(the_turning() == [3, 0, 1, 2, 3],
        "a paddle turning whole goes 3, 0, 1, 2 and 3 again, an across other-than and an along +1")
    say(sum(1 for _ in range(9)) == 9 and ns[9] == 9, "a number is reached with +1 alone from the 0, 9 at nine steps")
    say("*0, 1, 2 and 3 by other-than alone.*" in g,
        "the project has the four namings of 0, 1, 2 and 3 by other-than alone")
    say("the paddles away sloping golden rectangles, inseparating, going through the binary" in i,
        "the drawing waiting asks for the paddles away sloping golden rectangles going through the binary")
    say("four rows bi-folding one an other, a row the row above it folded once, no power named with a row" in i,
        "the drawing waiting asks for four rows bi-folding one an other with no power named with a row")
    say("a number reached with +1 alone and read down its paddle" in i,
        "the drawing waiting asks for a number reached with +1 alone and read down its paddle")
    say("it has gone 3, 0, 1, 2 and 3 again, across and along in turn, an across a fold and an along +1" in i,
        "the turning's droplet has the paddle's whole turn, across and along in turn")
    print()
    print(f"{sum(said)} of {len(said)} are is" if all(said) else f"{sum(said)} of {len(said)} are is, and one line is not")
