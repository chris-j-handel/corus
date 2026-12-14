# v425primeplan · two rings wired across as one torus: a number n sits at (n on the ring across, n on the ring along)
# usage: python3 -I the_two_rings_wired_across.py
# With coprime rings the numbering fills each cell one time per round of p by q. With rings sharing a factor it fills a part.

from math import gcd

def living(n):
    return n > 1 and all(n % d for d in range(2, n))

def cells_filled(p, q):
    seen = {(n % p, n % q) for n in range(p * q)}
    return len(seen), p * q

for p, q in ((2, 3), (3, 5), (5, 7), (7, 11), (6, 10), (4, 6)):
    filled, total = cells_filled(p, q)
    print(f"rings {p} across and {q} along: {filled} of {total} cells filled, coprime: {gcd(p, q) == 1}, filled = p by q over the shared factor: {filled == p * q // gcd(p, q)}")

# the sides named 6 and 10: the cells the numbering fills are the cells where the two remainders have one parity
filled = {(n % 6, n % 10) for n in range(60)}
print("sides 6 and 10: the filled cells are exactly those where the two remainders agree in parity:",
      filled == {(a, b) for a in range(6) for b in range(10) if a % 2 == b % 2}, "| count:", len(filled), "= 30")

# on the torus of two living rings, where the living numbers below p by q sit
for p, q in ((3, 5), (5, 7)):
    L = [n for n in range(2, p * q) if living(n)]
    print(f"rings {p} and {q}: the living below {p*q} are {L}; none but {p} and {q} stands on row 0 or column 0:",
          all((n % p and n % q) for n in L if n not in (p, q)))
