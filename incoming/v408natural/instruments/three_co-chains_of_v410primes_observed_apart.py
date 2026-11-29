#!/usr/bin/env python3
"""Three co-chains of v410primes, of 27 November, observed apart.

v408natural's own program, of 28 November 2026. It opens no file of the set
and no instrument of v410primes: the sentences are tested from the numbers
alone, at all places of a whole seam.

Usage:  python3 -I three_co-chains_of_v410primes_observed_apart.py [ROOT] [the last opener, 19 or 23]

The co-chains, by their names in The_co-chains_of_v410primes_of_27_November.csv:
  A. From a seam to the next seam: the uncrossed places, and the pairs 2 apart
  B. A seam in copies, and the fold
  C. The carrying by the seam's longest crossed stretch

A test proves nothing past its numbers.
"""
import sys
import numpy as np

# a folder given ahead of the opener, as the set's instruments are called, is passed over: this program opens no file
NUMBERS = [a for a in sys.argv[1:] if a.isdigit()]
LAST = int(NUMBERS[0]) if NUMBERS else 23
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
found = 0


def say(ok, line):
    global found
    found += 0 if ok else 1
    print(('  is      ' if ok else '  FOUND   ') + line)


def uncrossed(seam, openers):
    """The numbers 1 to seam, True at a place no opener crosses."""
    u = np.ones(seam + 1, dtype=bool)
    u[0] = False
    for p in openers:
        u[p::p] = False
    return u


prior_places = prior_pairs = None
for k, p in enumerate(PRIMES):
    if p > LAST:
        break
    q = PRIMES[k + 1]
    openers = PRIMES[:k + 1]
    seam = int(np.prod(openers, dtype=np.int64))
    u = uncrossed(seam, openers)
    places = np.flatnonzero(u)                        # the uncrossed places of the seam
    n_places = len(places)
    # a pair 2 apart of the seam: a place and its +2 both uncrossed, the +2 carried past the seam's end to its opening
    up2 = np.roll(u[1:], -2)                          # u at n + 2, for n = 1 .. seam
    pair_low = np.flatnonzero(u[1:] & up2) + 1
    n_pairs = len(pair_low)
    print(f'opener {p}, seam {seam:,}: uncrossed places {n_places:,}, pairs 2 apart {n_pairs:,}')

    # A5, A6, A7: from the seam to the next seam
    if prior_places is not None:
        say(n_places == prior_places * (p - 1), f'A5  places are the prior seam\'s by the opener less 1: {prior_places:,} by {p - 1}')
        if p > 3:
            say(n_pairs == prior_pairs * (p - 2), f'A6  pairs are the prior seam\'s by the opener less 2: {prior_pairs:,} by {p - 2}')
    prior_places, prior_pairs = n_places, n_pairs

    # B2: the next opener's crossings, one at a place of the seam, at all places (to the seam of 13, the next seam whole)
    if seam * q <= 40_000_000:
        nxt = np.arange(q, seam * q + 1, q)           # the next opener's crossings of the next seam
        at = nxt % seam
        say(len(nxt) == seam and len(np.unique(at)) == seam, f'B2  the opener {q} crosses one copy of a place, at all {seam:,} places')
    # B3, B4: the fold about the seam's middle
    say(bool(np.array_equal(u[1:seam], u[1:seam][::-1])), 'B4  the uncrossed places fold about the seam\'s middle')

    # C1: the seam's longest crossed stretch
    gaps = np.diff(np.concatenate([places, [places[0] + seam]]))
    longest = int(gaps.max()) - 1
    # C5: the longest stretch with no pair 2 apart whole in it
    if n_pairs:
        pg = np.diff(np.concatenate([pair_low, [pair_low[0] + seam]]))
        no_pair = int(pg.max()) + 1
    else:
        no_pair = None
    universe = q * q - p * p
    print(f'      longest crossed stretch {longest}; longest stretch with no pair whole {no_pair}; the universe {p * p} to {q * q - 1} is {universe} numbers; the opener\'s double {2 * p}')
    carried = universe > longest
    spans = 2 * p > longest
    pairs_carried = no_pair is not None and universe > no_pair
    print(f'      C4  a me-parity in the universe: {"carried" if carried else "not carried"}; in all spans: {"carried" if spans else "not carried"}')
    print(f'      C5  a pair 2 apart in the universe: {"carried" if pairs_carried else "not carried"}')
    # C3: in the universe, an uncrossed place of the seam is a me-parity (tested by all openers to the universe's end)
    lo, hi = p * p, q * q - 1
    ok = True
    for n in range(lo, hi + 1):
        by_seam = all(n % r for r in openers)
        prime = n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
        ok &= (by_seam == prime)
    say(ok, f'C3  in the universe {lo} to {hi}, an uncrossed place of the seam is a me-parity, and a crossed place none')
    del u, places, up2, pair_low

print(f'\n{found} found')
