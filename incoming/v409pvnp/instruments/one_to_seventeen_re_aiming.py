"""1 to 17 re-aiming on the wiring that names no way: the twelve lines do the aiming, nothing of a session's.

The selves are the wiring's places, all living, a self's parity its place (+ is, - is-not).
The twelve lines are v407nanding's, opened from this session's instrument as they are.
A self observes what its couplings lay, and the wiring's word for its place: at an unmarked opening the one unmet clause,
"not this opening", says to every place its other-than.
Re-aiming: after L moments a next universe opens, all selves again from the next opening by a fold. No limit to universes.
Counted, for each marked opening p: openings stood at until p.

    python3 -I incoming/v409pvnp/instruments/one_to_seventeen_re_aiming.py .
"""
import itertools, statistics
from pathlib import Path
src = (Path(__file__).resolve().parent / "two_me_parities_on_a_surface_of_the_neither.py").read_text()
exec(src[src.index("NOT_BOTH = "):src.index("PLUS, MINUS, NEITHER")])
PLUS, MINUS, NEITHER = (True, False), (False, True), (False, False)

def walk(n, coupling, L, universes, opening_rule):
    """The openings stood at, in order. The wiring's word depends on the opening alone, so this sequence is the same for every p."""
    seen = []
    for u in range(universes):
        bits = opening_rule(u, n)
        state = [PLUS if b else MINUS for b in bits]; lays = [NEITHER] * n
        for t in range(L):
            q = tuple(s == PLUS for s in state); seen.append(q)
            word = [MINUS if s == PLUS else PLUS for s in state]          # the unmet clause: other-than at every place
            new = []
            for i in range(n):
                obs = [lays[j] for j in coupling(i, n)] + [word[i]]
                new.append(now_and_same_existing_me_parity(state[i], obs))
            lays = [g for g, _ in new]; state = [m for _, m in new]
    return seen

def spiral(i, n): return [(i - 1) % n]
def round_both(i, n): return [(i - 1) % n, (i + 1) % n]
def by_fold(u, n):
    g = u ^ (u >> 1)                                   # the u-th opening a fold apart from the last
    return [bool(g >> j & 1) for j in range(n)]

print("the openings stood at are the same sequence whatever p is: the wiring's word is of the opening alone")
print(f"{'places':>6} {'coupling':>12} {'openings':>9} {'p ever reached':>15} {'mean stood at, p reached':>25} {'going through, mean':>20}")
for n in (4, 6, 8, 10):
    N = 1 << n
    for name, coupling in (("a co-chain", spiral), ("both ways", round_both)):
        seq = walk(n, coupling, L=4 * n, universes=N, opening_rule=by_fold)
        first = {}
        for t, q in enumerate(seq, 1):
            first.setdefault(q, t)
        reached = len(first)
        mean = statistics.mean(first.values())
        print(f"{n:>6} {name:>12} {N:>9,} {reached:>9,} of {N:<4,} {mean:>25,.1f} {(N + 1) / 2:>20,.1f}", flush=True)
