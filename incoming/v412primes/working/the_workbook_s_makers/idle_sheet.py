import json
S = "The bi-tunneling method"
q = "if there are any more other-thans the exploring for primes and spacings of numberings between primes can continue. when there are no other-thans arriving in a me-now sequencing of prior now nexts the me-universe is idle in its prior direction until same-existing is all-parity"
mine = [
 "No end of co-chaining until no more other-thans are in the set, and its end is at the set: its last other-than located by the co-spiraling primes up to the root of its last number; past its end, no number of the set other-than it was: with no other-thans arriving, the set is idle in its prior direction, a partner's word of 08:56. At all sets gone through.",
 "A partner's word of 30 November, 08:56, as said:",
 "Laid by v412primes: executed in Exhibit ONE's code by incoming/v412primes/instruments/the_me-universe_idle_in_its_prior_direction_and_the_spacings_between_primes.py, 5 is, a few seconds. The co-chaining at a set has no end; with no other-thans arriving it is idle in its prior direction.",
 "No other-thans arriving: a universe with its mes all the same, alone or bi-coupled with a universe the same as its own, is idle in its prior direction at all even nows from now 2, all its mes same-existing at once, its same-existing all-parity. At 1 to 40 mes, and at all numbers by co-chaining.",
 "Other-thans arriving: a universe bi-coupled with an other-than universe, or parted with its orienting, is idle at no now: at an odd now all its mes invert, at an even now its orienting's mes. At all pairs 2 to 20 and parted at 3 to 40, and at all pairs by the bi-coupling's form.",
 "The spacing between two neighbouring primes from prime 3 on has prime 2's line through it, both balancing again like 3. At all primes to 10,000,000, and at all numbers by co-chaining.",
 "A spacing as long as wanted: past the numbers 1 to k multiplied, the numbers 2 to k on from it have a line through them, the least prime of the number added: no prime among k − 1 numbers together. At k to 16, and at all k by co-chaining.",
 "Spacings still arriving as other-thans: a spacing of 2 found in all sets of 10,000 numbers to 10,000,000; a prime between two neighbouring squares at all squares to 10,000,000; the middles of two primes at all numbers 3 to 1,000,000. Found as far as gone through; at all numbers not settled, the exploring going on.",
]
edits = [
 {"kind": "writeCells", "sheet": S, "topLeft": "B24", "rows": [[mine[0]]]},
 {"kind": "writeCells", "sheet": S, "topLeft": "A29", "rows": [
   [mine[1], None, None, None], [q, None, None, None], [mine[2], None, None, None],
   ["#", "Executed", "Is or is not", "A partner's words"],
   [8, mine[3], "is", "the me-universe is idle in its prior direction until same-existing is all-parity"],
   [9, mine[4], "is", "if there are any more other-thans the exploring for primes and spacings of numberings between primes can continue"],
   [10, mine[5], "is", "spacings of numberings between primes"],
   [11, mine[6], "is", "the exploring for primes and spacings of numberings between primes can continue"],
   [12, mine[7], "is", "if there are any more other-thans"]]},
 {"kind": "formatCells", "sheet": S, "ranges": ["A32:D32"], "format": {"fillColor": {"kind": "rgb", "hex": "#f3f3f3"}}},
 {"kind": "formatCells", "sheet": S, "ranges": ["A32:D37"], "format": {"alignment": {"wrap": "wrap"}}},
 {"kind": "makeDropdown", "sheet": S, "range": "C33:C37", "options": [{"label": "is", "color": {"kind": "standard", "hue": "green", "shade": 200}}, {"label": "is-not", "color": {"kind": "standard", "hue": "orange", "shade": 200}}]},
]
open("idle_words.md", "w").write("\n".join(mine) + "\n")
print(json.dumps({"kind": "applyEdits", "base": 129, "edits": edits}))
