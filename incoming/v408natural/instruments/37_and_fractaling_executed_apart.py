#!/usr/bin/env python3
"""37 and fractaling, executed apart.

v408natural's own program, of 27 November 2026. It opens no file of the set
and no instrument of an other session: the sentences are tested from the
numbers alone.

Usage:  python3 -I 37_and_fractaling_executed_apart.py      (numpy asked for)

1. The seventeen primes from 2 on, a name its prime: name 12 has 37.
2. A round of four primes closing at a cube's shell: prime 4k is (k+1)^3 - k^3
   at k = 1, 2 and 3, and at no k past 3 among the primes to 16,000,000.
3. 37 as 1 + 6 + 12 + 18, as 1 + 9 + 27 and as 4^3 - 3^3.
4. A me-parity's universe, from its me again to the number ahead of the next
   me-parity's me again: a number of it is a prime with no opener crossing it;
   and a twin pair in a whole universe, to a reach of 100,000,000.
5. The seam of 2 to 17 and its places no prime to 17 crosses.

A test proves nothing past its numbers.
"""
import math, sys
try:
    import numpy as np
except Exception as e:
    print('numpy missing', e); sys.exit(1)

def sieve(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return s

# --- 1. the seventeen names and the first seventeen primes
N1 = 16_000_000
s = sieve(N1); P = np.flatnonzero(s)
first17 = [int(x) for x in P[:17]]
print('1. first seventeen primes, name n with prime n:', first17)
print('   name 12 has', first17[11], '| names 3 to 16 have', first17[2], 'to', first17[15], '| names 1, 2, 17 have', first17[0], first17[1], first17[16])

# --- 2. rounds of four closing at a cube's shell: is prime 4k = (k+1)^3 - k^3 ?
shell = lambda k: (k + 1) ** 3 - k ** 3
hits = [k for k in range(1, 250_001) if 4 * k <= len(P) and int(P[4 * k - 1]) == shell(k)]
print(f'2. primes in hand: {len(P):,}. rounds k with prime 4k = shell k:', hits, '->', [(4 * k, int(P[4 * k - 1])) for k in hits])
print('   round four: prime 16 =', int(P[15]), ', shell 4 =', shell(4), ', and', shell(4), 'is prime number', int(np.searchsorted(P, shell(4))) + 1)

# --- 3. 37's two partings
print('3. 37 = 1+6+12+18:', 1 + 6 + 12 + 18 == 37, '| 37 = 1+9+27:', 1 + 9 + 27 == 37, '| 37 = 4^3-3^3:', 4 ** 3 - 3 ** 3 == 37)
print('   shells 1,7,19,37,61,91 =', [1] + [shell(k) for k in range(1, 6)], '| 91 =', '7 x 13, no prime')

# --- 4. v410primes' sentences 1 to 5 in the me-parities, to a reach
R = 100_000_000
s = sieve(R); P = np.flatnonzero(s)
roots = [int(p) for p in P[P <= int(R ** 0.5)]]
print(f'4. reach {R:,}: primes {len(P):,}; openers (primes to {int(R**0.5):,}): {len(roots):,}')
print('   universes of 2, 3, 5, 7:', [(p, p * p, q * q - 1) for p, q in zip(roots[:4], roots[1:5])])
# sentence 3 on small universes, by trial against the openers alone
ok3 = True
for p, q in zip(roots[:60], roots[1:61]):
    for n in range(p * p, q * q):
        by_openers = all(n % r for r in roots if r <= p)
        if by_openers != bool(s[n]): ok3 = False
print('   sentence 3 (a number of a universe is prime exactly with no opener to its own crossing it), first 60 universes:', ok3)
# sentence 4: where primes are born
born = {}
for x in [5, 7, 11, 13, 17, 19, 23, 37]:
    opener = max(r for r in roots if r * r <= x)
    born[x] = opener
print('   born in the universe of:', born, '| 37 opens its own universe at', 37 * 37, 'to', 41 * 41 - 1)
# twins in each whole universe within reach
tw = np.flatnonzero(s[:-2] & s[2:])          # p with p and p+2 prime
whole = [(p, q) for p, q in zip(roots[:-1], roots[1:]) if q * q - 1 <= R]
none = []
counts = []
for p, q in whole:
    lo, hi = p * p, q * q - 1
    c = int(np.searchsorted(tw, hi - 1, 'right') - np.searchsorted(tw, lo, 'left'))
    counts.append(c)
    if c == 0: none.append(p)
print(f'   whole universes within reach: {len(whole):,}; universes with no twin pair: {none[:10]} ({len(none)}); fewest twin pairs in a universe from 5 on: {min(counts[2:])}')
print('   universe of 37 (1369 to 1680): primes', int(s[1369:1681].sum()), ', twin pairs', int(np.searchsorted(tw, 1679, "right") - np.searchsorted(tw, 1369, "left")))
# the seam of 2 to 17
seam = 2 * 3 * 5 * 7 * 11 * 13 * 17
phi = 1 * 2 * 4 * 6 * 10 * 12 * 16
print(f'5. seam of 2 to 17: {seam:,}; places no prime to 17 crosses: {phi:,}; primes to 1,000,000,000 by the field: 50,847,534 (not executed here)')
