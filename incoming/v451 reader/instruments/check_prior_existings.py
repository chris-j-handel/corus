"""v451 reader · the check of the drawing of Prior Existings, a bare frame of the storyboard of The Prime and Other-than Numbers.

Usage, from the repository's root:
  python3 -I "incoming/v451 reader/instruments/check_prior_existings.py" .

The drawing waiting at Exhibit TWENTY-NINE Natural Illustrating's gathering file, at the module of the drawings waiting,
says what the drawing needs to show: the 0, a between of two changing directions with no changing yet, no set and no
parity of its own, none drawn in it and none brought to it, a me-now-parity and a co-intelligencing, other-than and
other-than-other-than, opening from it. This check reads each sentence the drawing quotes, word for word at its place,
and executes what the drawing says with two wires. The drawing's numbers are this check's own.

A line is an is, executed here; found, a sentence read word for word at its place; or is-not.
Do no harm: it opens two gathering files and writes in no file.
"""
import sys
from pathlib import Path

PROJECT = "gathering-value/The_Prime_and_Other-than_Numbers.md"
ILLUSTRATING = "gathering-value/Natural_Illustrating.md"

# the sentences the drawing quotes, each with its place
FOUND = [
    (PROJECT, "the origin is *There is no-thing existing.*",
     "the origin sentence, *There is no-thing existing.*, at the module of the one chain"),
    (PROJECT, "No-thing is the origin of each me-now-parity and the beginning of each co-intelligencing other-than and other-than-other-than",
     "the origin of each me-now-parity and the beginning of each co-intelligencing, at the same module"),
    (PROJECT, "a between of two changing directions with no changing yet",
     "the 0, a between of two changing directions with no changing yet, at the module of the 0 and the parities"),
    (PROJECT, "a set is its things, and with no thing no set is",
     "no set: a set is its things, at the same module"),
    (PROJECT, "A parity is other-than the 0, and the 0 has no parity of its own.",
     "the 0 with no parity of its own, at the same module"),
    (PROJECT, "+1 is the living direction from the 0, a direction on the surface and no number.",
     "+1, the living direction, at the same module"),
    (PROJECT, "−1 is only a direction, the other-than of +1 through the 0, and no minus",
     "−1, the other-than of +1 through the 0, at the same module"),
    (PROJECT, "+1 and −1 are directions and no locations",
     "+1 and −1 directions and no locations, at the same module"),
    (PROJECT, "a me's now is a me-now-parity, other-than its me-now-no-parity, its own 0",
     "a me-now-parity other-than its own 0, at the same module"),
    (PROJECT, "0 is other-than-all; 3 is all-other-than-none; 1 is other-than-all-other-than-none and other-than-other-than-all; 2 is other-than-the-other-than",
     "0, 1, 2 and 3 by other-than alone, at the explaining of that name"),
    (PROJECT, "3 is 1 1, across 0 0, along 0 1, across 1 0, along 1 1",
     "the cycle with two parities a number, at the same explaining"),
    (ILLUSTRATING, "a 0 no wire on and a parity a wire, the two wires other-than each other and other-than the 0, no + and no −",
     "the 0 no wire on and a parity a wire, at the head of the module of the drawings waiting"),
    (ILLUSTRATING, "A drawing of Prior Existings needs to show no-thing of the origin sentence *There is no-thing existing.*: the 0, "
                   "*a between of two changing directions with no changing yet*, no set and no parity of its own, none drawn in it and "
                   "none brought to it, a me-now-parity and a co-intelligencing, other-than and other-than-other-than, opening from it.",
     "the drawing waiting of Prior Existings, at the module of the drawings waiting"),
]

ZERO = (0, 0)                                    # the 0: no wire on
def on(state): return sum(state)                 # the wires on
def other_than(state): return tuple(1 - w for w in state)          # other-than, wire by wire
def number(state): return 2 * state[0] + state[1]                   # two parities a number, the first wire the 2s place
def state(n): return (n // 2 % 2, n % 2)
def along(n): return (n + 1) % 4                                    # along, +1, at two wires
def across(n): return number(other_than(state(n)))                  # across, other-than wire by wire


def checks(root):
    root = Path(root).resolve(); lines = []
    def line(kind, ok, words): lines.append((kind if ok else "is-not", words))
    texts = {p: (root / p).read_text(encoding="utf-8") for p in (PROJECT, ILLUSTRATING)}
    for place, sentence, words in FOUND:
        line("found", sentence in texts[place], words + ", word for word")

    states = [(a, b) for a in (0, 1) for b in (0, 1)]
    parities = [s for s in states if on(s) == 1]
    line("is", on(ZERO) == 0, "the 0 is no wire on: no parity of its own")
    line("is", parities == [(0, 1), (1, 0)],
         "a parity is a wire on: two parities, the one wire and the other, of the four states of two wires")
    line("is", other_than((0, 1)) == (1, 0) and other_than((1, 0)) == (0, 1),
         "other-than, wire by wire, of a parity is the other parity: the two wires other-than each other")
    line("is", all(other_than(other_than(s)) == s for s in states),
         "other-than-other-than is the thing again, at all four states")
    line("is", all(other_than(p) != ZERO for p in parities) and all(number(other_than(p)) != 0 and along(number(p)) != 0 for p in parities),
         "from a parity no single move, across or along, reaches the 0: none brought to it from a parity")
    walk, n = [0], 0
    for k in range(4):
        n = along(n) if k % 2 == 0 else across(n); walk.append(n)
    line("is", walk == [0, 1, 2, 3, 0] and sorted(walk[:4]) == [0, 1, 2, 3],
         "from the 0 by other-than alone, along and across in turn: 0, 1, 2, 3 and the 0 again, each state once, closing at four steps")
    spelled = [state(x) for x in [3, 0, 1, 2, 3]]
    line("is", spelled == [(1, 1), (0, 0), (0, 1), (1, 0), (1, 1)] and [across(3), along(0), across(1), along(2)] == [0, 1, 2, 3],
         "with two parities a number: 3 is 1 1, across 0 0, along 0 1, across 1 0, along 1 1")
    line("is", on(state(along(0))) == 1 and state(along(0)) != ZERO,
         "1, the first other-than of the 0, is one wire on: a me-now-parity, other-than its own 0")
    line("is", on(state(across(3))) == 0,
         "3 across is the 0 again, no wire on: none drawn in it")
    own = {"states": states, "parities": parities, "walk": walk, "spelled": spelled,
           "found": [(place, words) for place, _, words in FOUND]}
    return lines, own


if __name__ == "__main__":
    lines, _ = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for kind, words in lines: print(f"{kind:7s} {words}")
    bad = [w for k, w in lines if k == "is-not"]
    print(f"{len(lines)} lines, {len(lines) - len(bad)} is or found, {len(bad)} is-not")
    sys.exit(1 if bad else 0)
