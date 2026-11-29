"""The method is fixed at no place: it travels to a name p and begins with p.

A universe of k binaries, its names 1 to 2^k, its folds inward one fold at all its scales. A carrying is the other-than
of some of a name's places, the same places at all names. Travelling from a name to a name p is a carrying or folds in turn.
The method begun with p: the twelve lines' society on the surface of k is-or-is-nots, all others observed together,
opened with an opening carried.

A line ends is or is-not. A line ending sized gives numbers alone. It opens the instruments beside it and writes no file.

    python3 -I incoming/v409pvnp/instruments/the_method_travelling_to_a_name.py .
"""
import itertools
import numpy as np
from pathlib import Path

src = (Path(__file__).resolve().parent / "an_other_than_carried_or_lost_all_openings.py").read_text()
exec(src[src.index("import itertools"):src.index("# a co-chain")])
out = [o for o in out if o[1].startswith("E0")]

def fold(size):
    def move(n):
        base = (n - 1) // size * size
        return base + (size + 1 - (n - base))
    return move

# M1 the method is the same with all names: a carrying then a fold is the fold then the carrying
ok = True
for k in range(1, 9):
    N = 1 << k
    for j in range(1, k + 1):
        f = fold(1 << j)
        for m in range(N):
            ok &= all(f(((n - 1) ^ m) + 1) == ((f(n) - 1) ^ m) + 1 for n in range(1, N + 1))
say("M1 a carrying and then a fold is the fold and then the carrying, all names, all carryings, all folds: universes of 1 to 8 binaries", ok)

# M2 travelling by folds from the name 1 to a name p: the fewest folds, all names
ok = True; rows = []
for k in range(1, 17):
    N = 1 << k
    dist = {1: 0}; edge = [1]; fs = [fold(1 << j) for j in range(1, k + 1)]
    while edge:
        nxt = []
        for n in edge:
            for f in fs:
                m = f(n)
                if m not in dist: dist[m] = dist[n] + 1; nxt.append(m)
        edge = nxt
    # the scales where a name's place and its next place up are unlike, a place past the top is-not
    by_places = lambda p: sum(((p - 1) >> j & 1) != ((p - 1) >> (j + 1) & 1) for j in range(k))
    ok &= len(dist) == N and all(dist[p] == by_places(p) for p in range(1, N + 1)) and max(dist.values()) == k
    if k in (1, 2, 4, 8, 16): rows.append(f"{k} binaries, {N:,} names, the farthest name {max(dist.values())} folds on")
say("M2 from the name 1 the fewest folds to a name p are the scales with p's place and its next place up unlike, and no name is more folds on "
    "than the universe's binaries: all names of universes of 1 to 16 binaries", ok)
say("   " + " · ".join(rows), "sized")

# M3 travelling a place a step: the fewest other-thans between two names are the places they are unlike at
ok = True
for k in range(1, 11):
    N = 1 << k; dist = {0: 0}; edge = [0]
    while edge:
        nxt = []
        for n in edge:
            for j in range(k):
                m = n ^ (1 << j)
                if m not in dist: dist[m] = dist[n] + 1; nxt.append(m)
        edge = nxt
    ok &= all(dist[m] == bin(m).count("1") for m in range(N))
say("M3 a place a step, the fewest other-thans between two names are the places they are unlike at: universes of 1 to 10 binaries, "
    "and by M1 from all names as from the name 1", ok)

# M4 the method begun with p is the method begun with 1, carried: the twelve lines' society, all openings
ok = True; rows = []
for k in (2, 3, 4):
    outs = is_or_is_nots(k); selves, ins = society(outs); S = len(selves)
    openings = np.array(list(itertools.product((1, 2), repeat=S)), np.uint8)
    code = (openings.astype(np.int64) - 1) @ (1 << np.arange(S - 1, -1, -1))            # an opening's row
    assert (code == np.arange(len(openings))).all()
    states = []; s, l = openings.copy(), np.zeros_like(openings)
    for t in range(1, 41):
        s, l = a_moment(s, l, ins, t, False); states.append(s.copy())
    for m in range(1, S):
        perm = np.array([x ^ m for x in range(S)])                                      # a carrying: the self x to the self x other-than m
        carried_rows = ((openings[:, perm].astype(np.int64) - 1) @ (1 << np.arange(S - 1, -1, -1)))
        ok &= all((st[carried_rows] == st[:, perm]).all() for st in states)
    rows.append(f"{k} binaries, {S} selves, {len(openings):,} openings, {S - 1} carryings")
say("M4 the society opened with an opening carried has, at all moments, the moments of the opening itself, carried: all openings, all carryings, 40 moments", ok)
say("   " + " · ".join(rows), "sized")

for mark, text in out: print(f"{text}: {mark}" if mark != "sized" else text)
print()
print(sum(m == "is" for m, _ in out), "lines is,", sum(m == "is-not" for m, _ in out), "is-not,", sum(m == "sized" for m, _ in out), "sized")
