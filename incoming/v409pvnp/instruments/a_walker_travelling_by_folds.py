"""A walker travelling by folds, aiming its next by the wiring, beside a walker travelling a place a step.

The surface: the openings of n is-or-is-nots. A wiring: 3-clauses, 4.2 a place, with a marked place by a whole search.
Both walkers go the same way: at a clause not met, of the moves that other-than one of the clause's places, the move leaving
the fewest clauses not met, one time in two, and any of those moves the other time.
  the walker by folds:   a move is a fold, the other-than of all a place's lower places with it
  the walker a place a step: a move is the other-than of one place
Counted: moves to a marked place. Wirings and choices are drawn; sized, and no line.

    python3 -I incoming/v409pvnp/instruments/a_walker_travelling_by_folds.py .
"""
import random, statistics
from pathlib import Path
src = (Path(__file__).resolve().parent / "a_walker_aiming_its_next_beside_the_table.py").read_text()
exec(src[src.index("import random"):src.index("def walker_a")])

def walk(st, cap, by_folds):
    st.open_at(); moves = 0; n = st.n
    while moves < cap:
        if not st.unmet: return moves
        c = st.clauses[st.rng.choice(st.unmet)]
        if by_folds: cands = sorted({j for j in range(min(v for v, _ in c) + 1, n + 1)})    # a fold of j low places other-thans a place of the clause
        else: cands = [v for v, _ in c]
        def do(m):
            if by_folds:
                for v in range(m): st.step(v)
            else: st.step(m)
        if st.rng.random() < 0.5:
            best = None; bests = []
            for m in cands:
                do(m); u = len(st.unmet); do(m)                                             # a move done again is undone
                if best is None or u < best: best, bests = u, [m]
                elif u == best: bests.append(m)
            do(st.rng.choice(bests))
        else: do(st.rng.choice(cands))
        moves += 1
    return cap

rng = random.Random(17)
print(f"{'places':>7} {'the table':>14} {'a place a step':>15} {'by folds':>10}   at the cap of 200,000 moves")
for n in (10, 14, 18, 22):
    kept = []
    while len(kept) < 16:
        w = wiring(n, 3, 4.2, rng)
        if has_a_marked_place(n, w): kept.append(w)
    got = {False: [], True: []}
    for w in kept:
        st = Standing(n, w, rng)
        for by_folds in (False, True):
            got[by_folds] += [walk(st, 200_000, by_folds) for _ in range(3)]
    print(f"{n:>7} {2**n:>14,} {statistics.median(got[False]):>15,.0f} {statistics.median(got[True]):>10,.0f}   "
          f"{sum(g >= 200_000 for g in got[False])} and {sum(g >= 200_000 for g in got[True])} of 48", flush=True)
