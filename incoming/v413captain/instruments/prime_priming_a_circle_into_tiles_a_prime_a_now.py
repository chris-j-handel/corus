#!/usr/bin/env python3
"""Prime-priming a circle of places into tiles, a prime a now: at the now of a prime p, a tile of the prior level,
a place on the circle of m, fractures into p tiles, places on the circle of m times p.

Three checks at each now, to the now of 17:
  1. one unit: all the prior tiles fracture into p tiles apiece, the same at all tiles;
  2. a bi-coupling: a new tile is one prior tile with one place on p's own circle, and a pair of the two is one new tile;
  3. the uncrossed: the tiles sharing no part with the primes to p are the prior uncrossed tiles with p's places other-than 0.
Known mathematics said again: the wheel of the primes, and the Chinese remainder theorem.
It opens no file of the set and writes no file. Usage: python3 -I prime_priming_a_circle_into_tiles_a_prime_a_now.py
"""
from math import gcd

primes = [2, 3, 5, 7, 11, 13, 17]
m = 1
whole = True
for p in primes:
    M = m * p
    children = {}
    pairs = set()
    for r in range(M):
        children.setdefault(r % m, []).append(r)
        pairs.add((r % m, r % p))
    one_unit = len(children) == m and all(len(v) == p for v in children.values())
    bi_coupling = len(pairs) == M
    uncrossed_prior = sum(1 for r in range(m) if gcd(r, m) == 1)
    uncrossed_now = sum(1 for r in range(M) if gcd(r, M) == 1)
    uncrossed = uncrossed_now == uncrossed_prior * (p - 1)
    whole = whole and one_unit and bi_coupling and uncrossed
    print(f"now of {p:>2}: {m:>6} tiles fracture into {M:>6}; "
          f"one unit: {'is' if one_unit else 'is-not'}; "
          f"a new tile a prior tile with a place on {p}'s circle: {'is' if bi_coupling else 'is-not'}; "
          f"uncrossed {uncrossed_prior} to {uncrossed_now}: {'is' if uncrossed else 'is-not'}")
    m = M
print("all is" if whole else "an is-not found")
