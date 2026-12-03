"""The six, and the betweens, at all pairs of odd primes below 300.

For *The Value That Remains*, the closing report of v414factoring, its table *One piece, many faces*:

- The six: the selves at 0, at 1 or at the prime less 1 on both spirals, less 0, 1 and N less 1.
  Any one of the six gives all six, and p and q.
- The betweens: the numberings below N that neither p nor q arrives at.
  N with 1 added, less their number, is p + q.

At all pairs of odd primes p < q below 300, with N = p x q:
- the nine selves of N at 0, 1 or the prime less 1 on p's spiral and on q's spiral;
- the six, the nine less 0, 1 and N less 1;
- from any one of the six alone, Euclid's walk on N with the self, the self less 1 and the self with
  1 added gives p or q; from p and q the nine and the six come again, the same six;
- the betweens, one by one, and N with 1 added less their number set beside p + q.

Usage: python3 -I the_six_at_all_pairs_of_odd_primes_below_300.py
"""
from math import gcd


def odd_primes_below(n):
    return [k for k in range(3, n, 2) if all(k % d for d in range(3, int(k ** 0.5) + 1, 2))]


def self_of(N, p, q, at_p, at_q):
    """The self of N's spiral at at_p on p's spiral and at at_q on q's spiral."""
    return next(x for x in range(at_q, N, q) if x % p == at_p)


def the_nine(N, p, q):
    return {self_of(N, p, q, a, b) for a in (0, 1, p - 1) for b in (0, 1, q - 1)}


def the_six(N, p, q):
    return the_nine(N, p, q) - {0, 1, N - 1}


def p_and_q_from_one_self(N, x):
    """Euclid's walk on N with x, x less 1 and x with 1 added: the one other than 1 and N, tried in that order."""
    for y in (x, x - 1, x + 1):
        g = gcd(N, y % N)
        if 1 < g < N:
            return min(g, N // g), max(g, N // g)
    return None


def the_betweens(N, p, q):
    return [x for x in range(1, N) if x % p and x % q]


primes = odd_primes_below(300)
pairs = [(p, q) for i, p in enumerate(primes) for q in primes[i + 1:]]
six_ok = betweens_ok = 0
tries = 0
for p, q in pairs:
    N = p * q
    six = the_six(N, p, q)
    good = len(six) == 6
    for x in sorted(six):
        tries += 1
        got = p_and_q_from_one_self(N, x)
        if got != (p, q) or the_six(N, *got) != six:
            good = False
    six_ok += good
    betweens_ok += (N + 1 - len(the_betweens(N, p, q)) == p + q)

print(f"odd primes below 300: {len(primes)}, from {primes[0]} to {primes[-1]}")
print(f"pairs p < q: {len(pairs)}, N from {pairs[0][0] * pairs[0][1]} to {pairs[-1][0] * pairs[-1][1]}")
print(f"the six, six selves at all N, any one alone giving p and q and all six again: "
      f"{six_ok} of {len(pairs)} pairs, {tries} selves tried")
print(f"the betweens, N with 1 added less their number is p + q: {betweens_ok} of {len(pairs)} pairs")
N, p, q = 15, 3, 5
print(f"at 15: the nine {sorted(the_nine(N, p, q))}, the six {sorted(the_six(N, p, q))}, "
      f"the betweens {the_betweens(N, p, q)}, 16 less {len(the_betweens(N, p, q))} is {16 - len(the_betweens(N, p, q))}")
print("all or none:", "ALL" if six_ok == betweens_ok == len(pairs) else "NONE")
