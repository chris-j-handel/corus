"""Sooner together at 35, 77 and 143, by Exhibit ONE's code.

For *The Value That Remains*, the closing report of v414factoring, its opening *Sooner together, in
few moments*, from Natural Intelligence 3.5: spirals with a factor in common come to their parities
again together sooner.

A spiral of N selves sits beside the spiral of a part, a set of primes multiplied together. They
come to their parities along again together sooner than 4 x N x the part with p or q in the
part, and not sooner without them.

Exhibit ONE's code, word for word from its living file, is executed:
- a spiral of n selves, opening as Exhibit ONE's *A spiral of selves* says, is stepped with
  17-next-existing until its selves' parities are along again; its moments are found from the
  stepping;
- two spirals beside one another are together again at the least number both spirals' moments
  arrive at, Exhibit ONE's *Two spirals beside each other*, a; at 35, two pairs of spirals are
  also stepped beside one another in one executing, to see it.

Parts tried at 35, at 77 and at 143, the same 21: one or two of the odd primes 3 to 17.

Usage: python3 -I sooner_together_at_35_77_and_143.py <path to Exhibit_ONE_Natural_Resolver_v402mgr.md>
"""
import re
import sys
from itertools import combinations
from math import gcd

text = "".join(open(sys.argv[1], encoding="utf-8"))
code = re.search(r"```python\n(.*?)```", text, re.S).group(1)
ns = {}
exec(compile(code, "exhibit_one_resolver", "exec"), ns)
step = ns["_17_next_existing"]
S = "s"  # the one co-possibling


def step_moments(selves, priors, routes, moments):
    """At a moment, a self's 10-next-co-possibling and its next prior, for all selves."""
    state = {x: ([(S, priors[x])], []) for x in selves}
    out = []
    for _ in range(moments):
        after = step(state, routes)
        row = []
        for x in selves:
            ten, _ = ns["_1_now_existing"](state[x][0], state[x][1])
            row.append((dict(ten).get(S), dict(after[x][0]).get(S)))
        out.append(tuple(row))
        state = after
    return out


def spiral(n, tag):
    """A spiral of n selves: self 1 with prior -, parities inverting one to the next along. A self's
    parity passes with 9-next-co-discovering to the next self, and the last self's to self 1."""
    selves = [(tag, i) for i in range(1, n + 1)]
    priors = {(tag, i): (-1 if i % 2 == 1 else 1) for i in range(1, n + 1)}
    routes = {((tag, i), 9): (tag, i % n + 1) for i in range(1, n + 1)}
    return selves, priors, routes


def moments_to_along_again(rows):
    L = len(rows)
    for m in range(1, L // 3):
        if all(rows[t] == rows[t - m] for t in range(L // 2, L)):
            return m
    return None


cache = {}


def a_spiral_s_moments(n):
    if n not in cache:
        selves, priors, routes = spiral(n, "a")
        cache[n] = moments_to_along_again(step_moments(selves, priors, routes, 12 * n + 60))
    return cache[n]


def together(a, b):
    ma, mb = a_spiral_s_moments(a), a_spiral_s_moments(b)
    return ma * mb // gcd(ma, mb)


def stepped_beside_one_another(a, b, moments):
    sa, pa, ra = spiral(a, "a")
    sb, pb, rb = spiral(b, "b")
    rows = step_moments(sa + sb, {**pa, **pb}, {**ra, **rb}, moments)
    return moments_to_along_again(rows)


THE_N = [(35, 5, 7), (77, 7, 11), (143, 11, 13)]
PRIMES = [3, 5, 7, 11, 13, 17]
PARTS = [(k,) for k in PRIMES] + list(combinations(PRIMES, 2))

print("a spiral's moments to its parities along again, by the code:",
      ", ".join(f"{n}: {a_spiral_s_moments(n)}" for n in (3, 5, 7, 35, 77, 143)))
tried = alike = 0
for N, p, q in THE_N:
    for part in PARTS:
        P = 1
        for k in part:
            P *= k
        t = together(N, P)
        sooner = t < 4 * N * P
        with_p_or_q = (P % p == 0) or (P % q == 0)
        tried += 1
        alike += (sooner == with_p_or_q)
        print(f"{N:>4} beside {' x '.join(map(str, part)):>7} = {P:>3}: together after {t:>6}, "
              f"{'sooner' if sooner else 'at 4 x N x the part'}; p or q in the part: {'yes' if with_p_or_q else 'no'}")
for a, b in [(35, 91), (35, 33)]:
    m = stepped_beside_one_another(a, b, 3 * together(a, b) + 60)
    print(f"stepped beside one another in one executing, {a} and {b}: together after {m}; "
          f"by the least number both arrive at: {together(a, b)}")
print(f"sooner with p or q in the part, and not sooner without them: {alike} of {tried} parts tried")
print("all or none:", "ALL" if alike == tried else "NONE")
