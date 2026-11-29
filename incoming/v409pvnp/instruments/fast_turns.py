"""One other a moment in turn, all selves living: the twelve lines as two sentences, executed with all openings at once.

By the lines, all living (the instrument an_other_than_carried_or_lost_all_openings.py, its E1):
  a me's now is its observed self's now, with that self other-than its prior at the moment before; and its own other-than with that self the same.
  a me lays its now with its now other-than its prior, and none with the same.
A case is a self inverted with an opening; all cases are the places of one whole number, a self's parity a place a case.
"""
import itertools, math, random, sys, time

def cases(S):
    """For a self s: its opening parity in all cases, as the places of one number; cases = S * 2^S, a self inverted and an opening."""
    O = 1 << S; N = S * O
    base = [0] * S; flipped = [0] * S
    for A in range(S):
        for o in range(O):
            i = A * O + o
            for s in range(S):
                b = (o >> s) & 1
                if b: base[s] |= 1 << i
                if b ^ (s == A): flipped[s] |= 1 << i
    own = [((1 << O) - 1) << (A * O) for A in range(S)]          # the cases with the self A inverted
    return N, base, flipped, own

def unparted(turns, S, T, N, base, flipped, own):
    full = (1 << N) - 1
    s1 = list(base); s2 = list(flipped); c1 = [full] * S; c2 = [full] * S
    # moment 1: none observed, all selves their own other-than
    s1 = [full ^ x for x in s1]; s2 = [full ^ x for x in s2]
    parted = [(s1[s] ^ s2[s]) | own[s] for s in range(S)]
    for t in range(2, T + 1):
        n1 = [0] * S; n2 = [0] * S
        for s in range(S):
            f = turns[s][(t - 1) % len(turns[s])]
            n1[s] = (c1[f] & s1[f]) | ((full ^ c1[f]) & (full ^ s1[s]))
            n2[s] = (c2[f] & s2[f]) | ((full ^ c2[f]) & (full ^ s2[s]))
        c1 = [n1[s] ^ s1[s] for s in range(S)]; c2 = [n2[s] ^ s2[s] for s in range(S)]
        s1, s2 = n1, n2
        for s in range(S): parted[s] |= s1[s] ^ s2[s]
    return sum(bin(full ^ p).count("1") for p in parted)

if __name__ == "__main__":  # python3 -I incoming/v409pvnp/instruments/fast_turns.py .
    # the two sentences beside the table of the lines: the same counts as the earlier instrument's layings
    for S, T, turns in ((4, 5, [(1, 2), (3, 2, 0), (0, 1, 3), (2, 1)]), (4, 4, [(1, 2), (3, 2, 0), (0, 1, 3), (2, 1)]),
                        (5, 7, [(0, 3, 1, 0), (1, 3, 0, 2, 3), (0, 0, 4, 1, 0), (2, 0, 2, 2), (3, 0, 3, 1, 3)]),
                        (5, 6, [(0, 3, 1, 0), (1, 3, 0, 2, 3), (0, 0, 4, 1, 0), (2, 0, 2, 2), (3, 0, 3, 1, 3)]),
                        (8, 14, [((s + 1) % 8,) for s in range(8)]), (8, 13, [((s + 1) % 8,) for s in range(8)])):
        print(S, T, unparted(turns, S, T, *cases(S)))
    S = 8; args = cases(S); t0 = time.time()
    for _ in range(2000): unparted([((s + 1) % 8,) for s in range(8)], S, 13, *args)
    print("an executing of 8 selves to moment 13:", round((time.time() - t0) / 2000 * 1e6), "millionths of a second")
