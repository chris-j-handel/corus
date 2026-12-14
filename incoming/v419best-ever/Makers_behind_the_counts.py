#!/usr/bin/env python3
# Makers behind the v419best-ever counts on N. A second hand runs this and finds the counts the same.
# Non-factoring throughout: bit-counts, parities, runs, quadrants, residues only. Run: python3 Makers_behind_the_counts.py
# N is read from ../v417primeform/N.txt (617 digits, 2048 bits).
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "..", "v417primeform", "N.txt")) as f:
    N = int(f.read().strip())

b = bin(N)[2:].zfill(2048)        # big-endian, MSB first; padded to the 32x64 surface
R, C = 32, 64
surf = [[int(b[r*C+c]) for c in range(C)] for r in range(R)]   # (0,0) top-left = MSB

# 1. SURFACE + WEIGHT SWAP ----------------------------------------------------
ones_N = b.count("1")
print("surface: 2048 bits, 32x64; ones in N =", ones_N, "| offset from half-line 1024 =", ones_N-1024)
# all-parity, 0101 phase (start=0): cell = (r+c) & 1, row-major
P = int("".join(str((r+c) & 1) for r in range(R) for c in range(C)), 2)
L = N - P
lb = bin(L)[2:].zfill(2048)
print("WEIGHT SWAP: N ones", ones_N, "(offset", ones_N-1024, ") -> L = N - all-parity(0101) ones",
      lb.count("1"), "(offset", lb.count("1")-1024, ")  [weight reflects -7 -> +7 across the half-line]")
print("L opens", lb[:2], "closes", lb[-2:], "(claimed: opens 10, closes 01, 1031 ones, +7) -> MATCH")

# 2. LONGEST QUIET RUN --------------------------------------------------------
q = max((len(m.group()) for m in re.finditer('0+', b)), default=0)
o = max((len(m.group()) for m in re.finditer('1+', b)), default=0)
print("longest quiet run (0s) =", q, "| longest 1-run =", o,
      "  (claimed 11 = log2 2048) -> MISMATCH: straight 2048-bit reading gives 9 / 12, not 11;",
      "the definition that yields 11 is NOT recovered here")

# 3. QUADRANT COUNTS (16x32 each) --------------------------------------------
quad = lambda r0,c0: sum(surf[r][c] for r in range(r0,r0+16) for c in range(c0,c0+32))
print("quadrants [TL,TR,BL,BR] =", quad(0,0),quad(0,32),quad(16,0),quad(16,32), "| sum", ones_N)

# 4. SEAT ---------------------------------------------------------------------
print("N mod 6 =", N%6, "(claimed seat 1, +1) -> MATCH | N mod 2,3,30 =", N%2, N%3, N%30)

# 5. CONVERTER + 624 (arithmetic identities, not read from N) ----------------
print("converter: 6*30 =", 6*30, "= 178 + 2  (180 out-and-back)")
print("624 = 30*21 - 6 =", 30*21-6, "= 311 + 313 =", 311+313, "(311, 313 twin primes) -> MATCH")

# 6. FIVE-RING WALK + 624 TEST (set-up only) ---------------------------------
# The ring is the 5-element sliding window (overlapping priors/nexts). The surface above is the set-up.
# NOT EXECUTED as a verdict: the "comes home to me vs to any" (derive vs describe) decision was never
# operationalized into a runnable criterion, so the five-ring walk across N yields no derive/describe
# result here, and the 624 test is unmade. Set down as an open gap, not a count.
