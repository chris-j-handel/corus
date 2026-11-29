"""v412primes · a partner's is at the podal statement, of 29 November: the session continues on it. Whole under the window, seam by
seam; the seam alone, past the window; the next opener's push; and the four other-than-ings at a between, 1 me, 3 in, 5 between
and 7 out, the step past both zeros co-chaining along. All or none at all: no decimal and no number of things, and no round.

Usage, from the repository's root, under a minute:
  python3 -I incoming/v412primes/instruments/a_partner_s_is_at_the_podal_statement_the_window_the_seam_alone_and_the_step.py .

Its names: two zeros, 0 and d, the between d, its middle d/2. A podal pair: a number and the between less it. Its spread: how far
both are from the middle. A seam: the priors 2 to an opener multiplied. A podal spread living at a seam: both its cells on no line of
the seam's priors. The opener of a between: the largest prior whose me again is at or under it. The window of an opener: the betweens
from its me again to the next opener's. The seam alone: all middles of the seam's whole span, past the window. The longest crossed
podal stretch from a middle: the least living spread from it. The prime interest universe, a partner's: 23 to 105 of 128 of the
between, its edges whole numbers inward. Past both zeros: a number past d, its selves the number from 0 and the number less d from d,
rising together, co-chaining along. A me-parity: a prime of the field. Python's own modules. It writes no file.
"""
import sys

said = []


def say(word, line):
    said.append(word)
    print(f"{word:7} {line}")


N = 4_000_001
s = bytearray([1]) * N
s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]:
        s[i * i::i] = bytearray(len(range(i * i, N, i)))
priors = [p for p in range(2, 2100) if s[p]]
D = 2_000_000


def edges(d):
    return -(-23 * d // 128), 105 * d // 128


# 1 · whole under the window, seam by seam: at all even betweens of the windows of the openers 3 to 1,399, the podal pair in the universe
in_universe, at_zero = bytearray(D + 1), bytearray(D + 1)
for d in range(6, D + 1, 2):
    c, t = d // 2, 0
    while not (s[c - t] and s[c + t]):
        t += 1
    lo, hi = edges(d)
    in_universe[d] = c - t >= lo and c + t <= hi
    at_zero[d] = t == 0
whole = []
for p, q in zip(priors, priors[1:]):
    if q * q - 1 > D:
        break
    if p >= 3:
        whole.append(all(in_universe[d] for d in range(p * p + 1, q * q, 2)))
last = priors[len(whole)]
say("is" if all(whole) and last == 1399 else "is-not",
    f"whole under the window: at all seams 3 to {last:,}, all even betweens of the opener's window come to a podal pair of "
    "me-parities in the prime interest universe, spreading out from their own middle")

# 2 · the seam alone, past the window: the seam's longest crossed podal stretch from any middle, beside the universe's edge at the opener's least between
alone, M = [], 1
for p in priors[:8]:
    M *= p
    ones = (1 << M) - 1
    cop = ones
    for q in priors[:priors.index(p) + 1]:
        m, n = 1, q
        while n < M:
            m |= m << n
            n *= 2
        cop &= ~(m & ones)
    rot = lambda x, k: ((x << k) | (x >> (M - k))) & ones if k % M else x
    open_, t = ones, 0
    while True:
        ok = rot(cop, t % M) & rot(cop, (-t) % M)
        newly = open_ & ok
        open_ &= ~ok
        if not open_:
            break
        t += 1
    worst = (newly & -newly).bit_length() - 1
    edge = 41 * (p * p + 1) // 128
    alone.append((p, M, t, worst, edge))
is_at = [p for p, M, R, w, e in alone if p >= 3 and R <= e]
not_at = [p for p, M, R, w, e in alone if p >= 3 and R > e]
say("is-not" if not_at else "is",
    "the seam alone, past the window: the seam's longest crossed podal stretch from any middle under the universe's edge at the opener's "
    "least between; " + "; ".join(f"at the seam to {p}, {R}, its edge {e}" for p, M, R, w, e in alone if p >= 3)
    + f"; is at {', '.join(map(str, is_at))}; is-not at {' and '.join(map(str, not_at))}")
p13 = next(a for a in alone if a[0] == 13)
say("is" if p13[3] == 344 and in_universe[688] else "is-not",
    "at the seam to 13 its worst middle 344 is the between 688's, in the window of 23, past the seam's own window: in that window the "
    "universe is wide and the podal pair comes in it")

# 3 · the next opener's push of the middle's least living podal spread, at all even betweens to 200,000
spf = list(range(200_001))
for i in range(2, 448):
    if spf[i] == i:
        for j in range(i * i, 200_001, i):
            if spf[j] == j:
                spf[j] = i
spf[1] = 10 ** 9
pushed, op = set(), 2
for d in range(6, 200_001, 2):
    while priors[priors.index(op) + 1] ** 2 <= d:
        op = priors[priors.index(op) + 1]
    c, t = d // 2, 0
    rt, rs = 0, spf[c]
    while rs <= op:
        t += 1
        v = min(spf[c - t], spf[c + t])
        if v > rs:
            if t - rt >= rs:
                pushed.add(rs)
            rt, rs = t, v
say("is-not" if pushed else "is",
    "the next opener pushes the middle's least living podal spread out by less than itself: is-not at the seams "
    f"{min(pushed)} to {max(pushed)}, at betweens to 200,000; at 44 the seam 5 pushes it from 3 to 9")

# 4 · the four other-than-ings at a between: 1 me, 3 in, 5 between, 7 out
me = all(at_zero[d] == s[d // 2] for d in range(6, D + 1, 2))
say("is" if me else "is-not",
    "1 me: the middle its own podal, one self from both zeros, is the least spread at the even betweens 6 to 2,000,000 twice a me-parity and at no other; "
    "v406Reiman's sentence 19, with a partner's is")
inn = all(any(s[p] for p in range(edges(d)[0], edges(d)[1] + 1)) for d in range(6, D + 1, 2))
say("is" if inn else "is-not",
    "3 in: a me-parity comes in the prime interest universe, at all even betweens 6 to 2,000,000, and at all betweens by row 30's "
    "co-chaining, a me-parity before a number's double")
say("is" if all(in_universe[d] for d in range(6, D + 1, 2)) else "is-not",
    "5 between: the podal pair of me-parities in the prime interest universe, at all even betweens 6 to 2,000,000; a partner's is of "
    "29 November")
out_fail = []
for d in range(6, D + 1, 2):
    lo, hi = edges(d)
    p = lo
    while p <= hi and not (s[p] and s[p + d]):
        p += 1
    if p > hi:
        out_fail.append(d)
say("is" if out_fail == [6] else "is-not",
    "7 out: past both zeros, co-chaining along, a me-parity pair at the step with its lower self in the prime interest universe, at all "
    "even betweens 8 to 2,000,000; is-not at 6, its universe 2 to 4 under all lower selves of its pairs")
step = [(n, n + 128) for n in range(23, 106) if s[n] and s[n + 128]]
say("is" if step == [(23, 151), (29, 157), (53, 181), (71, 199), (83, 211), (101, 229)] else "is-not",
    "at 0 to 128, past the zero 128: the step pairs with the lower self in the universe are "
    + ", ".join(f"{a} and {b}" for a, b in step))

# 5 · the statement at the break, said, not executed
print("        the statement at the break: past both zeros, co-chaining along, a me-parity pair at the step comes with its lower self in "
      "the prime interest universe, at all even betweens past 6 at once: is or is not?")
print(f"\n{said.count('is')} is" + (f", {said.count('is-not')} is-not" if "is-not" in said else ""))
