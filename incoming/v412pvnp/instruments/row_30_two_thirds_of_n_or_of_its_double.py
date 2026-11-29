"""Row 30's sentences 7, 9 and 10, at v408primes' The_whole_reasons_laid.md: two-thirds of n, or of 2n.

Usage, from the set's root: python3 -I incoming/v412pvnp/instruments/row_30_two_thirds_of_n_or_of_its_double.py .

The sentences say two-thirds of 2n at three places. The middle number M of the 2n-th row is set beside its
me-parities at both spans: past two-thirds of n to n, and past two-thirds of 2n to n. And sentence 10's bound with
4 to two-thirds of n, and with 4 to two-thirds of 2n, beside sentence 11's 4 to the n over 2n + 1. The row's own
instrument, incoming/v408primes/instruments/whole_reasons_laid.py, steps with 2n / 3 at its 30.9 to 30.11.
No file is written.
"""
import sys
from math import isqrt, log


def me_parities_to(m):
    s = bytearray([1]) * (m + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, isqrt(m) + 1):
        if s[i]:
            s[i * i:: i] = bytearray(len(s[i * i:: i]))
    return [i for i in range(m + 1) if s[i]]


def in_M(p, n):
    e, q = 0, p
    while q <= 2 * n:
        e += (2 * n) // q - 2 * (n // q)
        q *= p
    return e


P = me_parities_to(6000)
lines = []


def say(sentence, ok):
    lines.append(ok)
    print(("is      " if ok else "is-not  ") + sentence)


say("7, two-thirds of n: a me-parity past two-thirds of n and to n is in M at none, n from 3 to 3,000.",
    all(in_M(p, n) == 0 for n in range(3, 3001) for p in P if 3 * p > 2 * n and p <= n))
say("7, two-thirds of 2n, as worded: the span past two-thirds of 2n and to n is with no number, n from 3 to 3,000.",
    all(not (3 * p > 4 * n and p <= n) for n in range(3, 3001) for p in P))


def gap(n, of):
    part = 2 * n / 3 if of == "n" else 4 * n / 3
    return n * log(4) - log(2 * n + 1) - (2 * n) ** 0.5 * log(2 * n) - part * log(4)


start = next(n for n in range(2, 10000) if all(gap(m, "n") > 0 for m in range(n, n + 2000)))
say(f"10 and 11, 4 to two-thirds of n: 4 to the n over 2n + 1 is past M's bound from n = {start}, as 11 says.", start == 468)
say("10 and 11, 4 to two-thirds of 2n, as worded: 4 to the n over 2n + 1 is past M's bound at no n to 100,000.",
    not any(gap(n, "2n") > 0 for n in range(2, 100001)))
print(f"\n{sum(lines)} lines is, {len(lines) - sum(lines)} is-not.")
