#!/usr/bin/env python3
# The low-column lift, executed on N = p*q (odd semiprime).
# A second hand runs this and finds the same.
#
# Theorem (is): q's low k bits are fixed once p's low k bits are given -- the low
#   end is free and local.
# Theorem (is-not): the low end fixes p and q with no search -- with neither given,
#   the odd factor-pairs mod 2^k double with each column (2^(k-1): 1,2,4,...,128 at k=8),
#   so the count does not collapse; the high end holds the hardness (the generate-vs-test line).

def odd_pairs_mod(N, k):
    m = 1 << k
    Nm = N % m
    return [(a, b) for a in range(1, m, 2) for b in range(1, m, 2) if (a * b) % m == Nm]

def q_candidates_given_p(N, p, k):
    m = 1 << k
    Nm = N % m
    pk = p % m
    return [b for b in range(1, m, 2) if (pk * b) % m == Nm]

def run(N, p, q, label):
    print(f"{label}: N={N} = {p}*{q}")
    print(f"  {'k':>2} {'odd pairs mod 2^k':>18} {'q fixed once p low-k given':>28}")
    for k in range(1, 9):
        pairs = len(odd_pairs_mod(N, k))
        qc = len(q_candidates_given_p(N, p, k))
        print(f"  {k:>2} {pairs:>18} {qc:>28}")
    print()

if __name__ == "__main__":
    run(3233, 53, 61, "the running N")
    # a larger balanced semiprime: the doubling is structural, not special to 3233
    run(1000003 * 1000577, 1000003, 1000577, "a larger balanced semiprime")
