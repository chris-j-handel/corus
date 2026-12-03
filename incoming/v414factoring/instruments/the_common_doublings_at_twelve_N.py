"""The common doublings at twelve N.

For *The Value That Remains*, the closing report of v414factoring, its table *One piece, many faces*:

- The common doublings: doubling 1 on N's spiral until it is at 1 again.
- At the common doublings bi-folded, doubling is at N less 1, the span or N less the span.
  The span is a self other than 1 and N less 1 whose times-itself is 1.
- At the span or N less the span, Euclid's walk on N with the self less 1 gives p or q.

The common doublings and their bi-folding come from N alone. p and q are used only to check.

Beside the check, not the check: at all twelve N, of the starts 2 to N less 2 that p and q do not
arrive at, how many reach the span or N less the span at their own common doublings bi-folded.
The field's theorem says one start in two at least; it is not in our Lean.

Usage: python3 -I the_common_doublings_at_twelve_N.py
"""
from math import gcd

TWELVE = [(15, 3, 5), (21, 3, 7), (35, 5, 7), (77, 7, 11), (143, 11, 13), (221, 13, 17),
          (323, 17, 19), (3599, 59, 61), (10403, 101, 103), (1111, 11, 101), (2227, 17, 131),
          (3027, 3, 1009)]


def common_doublings(N, start=2):
    """From N alone: multiplying by the start from 1 until at 1 again; its number of steps."""
    x, k = start % N, 1
    while x != 1:
        x, k = x * start % N, k + 1
    return k


def the_four_selves_whose_times_itself_is_1(N):
    return [x for x in range(1, N) if x * x % N == 1]


def a_start_s_return(N, a, p, q):
    """Beside the check only, with p and q: a start's return, the least d with the start's power at
    d at 1. Such a d arrives at lam, the least numbering that p less 1 and q less 1 both arrive at,
    and only the d arriving at lam are tried."""
    lam = (p - 1) * (q - 1) // gcd(p - 1, q - 1)
    for d in range(1, lam + 1):
        if lam % d == 0 and pow(a, d, N) == 1:
            return d


rows_ok = 0
for N, p, q in TWELVE:
    assert p * q == N
    k = common_doublings(N)
    four = the_four_selves_whose_times_itself_is_1(N)
    spans = [x for x in four if x not in (1, N - 1)]
    if k % 2:
        print(f"{N:>6} = {p} x {q}: common doublings {k}, odd, no bi-folding")
        continue
    h = pow(2, k // 2, N)
    if h == N - 1:
        said, found = "N less 1", "-"
        ok = True
    elif h in spans:
        g = gcd(N, h - 1)
        said, found = "the span or N less the span", f"{g} and {N // g}"
        ok = sorted((g, N // g)) == [p, q]
    else:
        said, found, ok = "neither", "-", False
    rows_ok += ok
    starts = [a for a in range(2, N - 1) if gcd(a, N) == 1]
    reaching = 0
    for a in starts:
        r = a_start_s_return(N, a, p, q)
        if r % 2 == 0 and pow(a, r // 2, N) in spans:
            reaching += 1
    print(f"{N:>6} = {p} x {q}: common doublings {k}; at {k // 2}, doubling is at {h}: {said}; "
          f"Euclid's walk gives {found}; starts reaching the span: {reaching} of {len(starts)}")

print(f"at the common doublings bi-folded, N less 1, the span or N less the span: {rows_ok} of {len(TWELVE)} N")
print("all or none:", "ALL" if rows_ok == len(TWELVE) else "NONE")
