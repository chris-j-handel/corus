"""A review as one moment of Exhibit ONE's code: the living files a self's prior, incoming sayings arriving.

Use, from the set's root:
    python3 -I incoming/v413co-chaining/instruments/a_review_as_one_bi_coupling_moment.py .

Exhibit ONE's own _1_now_existing is taken from its living file and executed as it is. It writes no file and
decides nothing: a found is a candidate for a session's going through and a partner's is.

A key is the name a sentence says of; a parity is + for a saying's is and - for its is-not.
  3-now-co-observing, the prior: the living files' sayings of a name, as they are live.
  2-now-possibling, arriving: the incoming sayings of a name.
What the code gives at 12-next-co-same-existing, said for the review, a candidate:
  0, a prior the same                the saying adds nothing: it dissolves into the living sentence
  a prior inverted, an other-than    an incohering met: its two sides laid, for bothbothing
  a new name's parity                a possibling: it co-chains at its place, its priors planted on the line
  0, two arrivals parting            an asking open: two sayings part, bothbothing ahead of any entering
A living name with nothing arriving inverts at 12, the code's own going on: no found of the review.
The code's next prior is an arriving inversion; the review says it as a found alone, no living sentence moved.
"""
import glob
import os
import re
import sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
files = sorted(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")))
if not files:
    sys.exit("Exhibit ONE's living file is not at " + root)
text = open(files[-1], encoding="utf-8").read()
ns = {}
exec(compile(re.search(r"```python\n(.*?)```", text, re.S).group(1), "Exhibit_ONE", "exec"), ns)
one_moment = ns["_1_now_existing"]

prior = [
    ("0", +1),              # living: A 0 is a between of two changing directions.
    ("universal set", +1),  # living: A universal set is a set of same-existing things.
]
arriving = [
    ("0", +1),                        # A 0 is a between of two changing directions.
    ("universal set", -1),            # Natural Values 4.1: A set of all sets fails, and no universal set stands.
    ("own", +1),                      # Own is same-named.
    ("other-than-other-parity", +1),  # the third parity sentence: the same parity turning back
    ("other-than-other-parity", -1),  # the third parity sentence: the other's parity turning
]
said = {
    "0": "dissolving: the same as the living sentence",
    "universal set": "an incohering met: its two sides, for bothbothing",
    "own": "a possibling: co-chaining at its place",
    "other-than-other-parity": "an asking open: two sayings part",
}
print("Exhibit ONE:", os.path.basename(files[-1]))
print("the prior:", dict(prior))
print("arriving:", arriving)
given_across, next_observing = one_moment(prior, arriving)
print("12-next-co-same-existing, given across as 10-next-co-possibling:")
for name, parity in given_across:
    print(f"  {name:26s} {parity:+d}   {said.get(name, '')}")
print("11-next-co-observing, the self's next prior:", dict(next_observing))
print("the same at a second executing:", one_moment(prior, arriving) == (given_across, next_observing))
