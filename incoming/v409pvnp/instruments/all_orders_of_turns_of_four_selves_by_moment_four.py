"""All orders of turns of four selves, turns of 1 to 4 apiece: is any laying with one me's other-than in all other
selves by moment 4, with all openings and all selves inverted in turn? A co-chain's moment is 6, and moment 5 is found
in all_orders_of_turns_of_a_few_selves.py beside this one.

The twelve lines, all living, as two sentences on whole numbers, from fast_turns.py beside this one, which checks them
against the counts of the instrument before it.

    python3 -I incoming/v409pvnp/instruments/all_orders_of_turns_of_four_selves_by_moment_four.py .
"""
import itertools, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fast_turns import cases, unparted

S = 4; args = cases(S)
choices = [c for k in range(1, 5) for c in itertools.permutations(range(S), k)]
t0 = time.time(); n = 0; found = []
for lay in itertools.product(choices, repeat=S):
    n += 1
    if unparted(lay, S, 4, *args) == 0: found.append(lay)
print(f"G1 of all {n:,} layings of four selves, turns of 1 to 4, none has one me's other-than in all other selves by moment 4: "
      f"{'is' if not found else 'is-not'}")
print(f"   executed in {time.time() - t0:.0f} seconds")
